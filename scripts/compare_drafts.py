#!/usr/bin/env python3
"""Compare a proposed draft with what the writer actually sent, sentence by sentence, so the writer's own edits can be learned as style.

Why: the writer's changes to a draft are the best evidence of how they sound. This lists every sentence kept, reworded, removed or added, the word swaps
inside reworded sentences, and how the measures moved (slop_metrics.py). It does not decide what the changes mean: the agent classifies each one as voice,
fact correction, technical correction or slip (SKILL.md, "Learn from sent text") and records only voice in the private voice profile.

Run:
    python3 scripts/compare_drafts.py proposed.md sent.eml
    python3 scripts/compare_drafts.py proposed.md sent.txt --format email
A .eml is read for its plain-text part with the quoted thread removed; a .md draft from its first ```markdown or ```text block, or else from its greeting
line. Both are cut at the sign-off line (signatures differ) and Outlook's lone "*" bullets and hard-wrapped lines are joined before comparing.

Safety: reads two files; writes nothing. No network. Runtime: well under 1 s.
Exit: 0 report printed; 2 unreadable input.
"""

from __future__ import annotations

import argparse
import difflib
import email
import email.policy
import importlib.util
import re
import sys
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("slop_metrics", Path(__file__).with_name("slop_metrics.py"))
sm = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sm)

QUOTE_START = re.compile(r"^(From: .+|-{3,} ?Original Message ?-{3,}|On .+ wrote:|_{10,})\s*$", re.M)
CONTRACTION = re.compile(r"\b\w+'(?:ll|re|ve|t|d|m|s)\b", re.I)
GREETING = re.compile(r"^(?:Hi|Hello|Hey|Dear|Good (?:morning|afternoon))\b.*$", re.M | re.I)
SIGN_OFF = re.compile(r"^(?:Best regards|Kind regards|Regards|Many thanks|Thanks|Thank you|Cheers)\b[^\n]{0,40}$", re.M | re.I)


def tidy(text: str) -> str:
  """Make a message comparable: keep greeting to sign-off, join Outlook's lone "*" bullets and hard-wrapped lines.

  Why: Outlook's plain-text part puts each bullet marker on a line of its own, drafts are often wrapped at a fixed width, and signatures differ between
  copies; without this, sentences split differently and show as removed and added when nothing changed.

  Args:
    text: a message body or draft text.

  Returns:
    The body from the greeting (when there is one) to the sign-off line, with bullets and wrapped lines joined into one line each.
  """
  g = GREETING.search(text)
  if g:
    text = text[g.start() :]
  s = SIGN_OFF.search(text)
  if s:
    text = text[: s.end()]
  text = re.sub(r"^\s*[*•-]\s*\n(?=\S)", "- ", text, flags=re.M)  # Outlook: "*" alone, item on the next line
  paras = re.split(r"\n\s*\n", text)
  out = []
  for para in paras:
    lines = [ln.strip() for ln in para.splitlines() if ln.strip()]
    merged: list[str] = []
    for ln in lines:
      starts_item = re.match(r"([-*+•]|\d+\.)\s", ln) or ln.endswith(":") or GREETING.match(ln) or SIGN_OFF.match(ln)
      heading = len(merged[-1].split()) <= 4 and not merged[-1].endswith((".", "!", "?")) if merged else False
      if merged and not starts_item and not heading and not merged[-1].endswith((":", ",")) and not SIGN_OFF.match(merged[-1]):
        merged[-1] += " " + ln
      else:
        merged.append(ln)
    out.append("\n".join(merged))
  return "\n\n".join(out).strip()


def read_text(path: Path) -> str:
  """Read a draft or a sent message as plain prose.

  Args:
    path: a .eml (plain-text part, quoted thread removed), a .md (first markdown or text fence if any) or any text file.

  Returns:
    The message text.

  Raises:
    OSError: when the file cannot be read.
  """
  raw = path.read_bytes()
  if path.suffix.lower() == ".eml":
    msg = email.message_from_bytes(raw, policy=email.policy.default)
    part = msg.get_body(preferencelist=("plain", "html"))
    text = part.get_content() if part else ""
    if part is not None and part.get_content_type() == "text/html":
      text = re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>|</p>", "\n", text))
    m = QUOTE_START.search(text)
    return tidy(text[: m.start()] if m else text)
  text = raw.decode("utf-8", errors="replace")
  m = re.search(r"^(`{3,})(?:markdown|text)\n(.*?)^\1\s*$", text, re.S | re.M)
  if m:
    return tidy(m.group(2))
  text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)  # an unfenced draft: drop front matter; tidy() starts at the greeting
  return tidy(text)


def word_swaps(a: str, b: str) -> list[str]:
  """List word-level replacements between two versions of one sentence.

  Args:
    a: proposed sentence.
    b: sent sentence.

  Returns:
    Lines such as "'validated' -> 'checked'", one per replaced, removed or added run of words.
  """
  wa, wb = a.split(), b.split()
  out = []
  for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=wa, b=wb).get_opcodes():
    if op != "equal":
      out.append(f"'{' '.join(wa[i1:i2])}' -> '{' '.join(wb[j1:j2])}'")
  return out


def compare(proposed: str, sent: str) -> dict:
  """Align the two texts by sentence and collect the differences.

  Args:
    proposed: the draft text.
    sent: the sent text.

  Returns:
    {"kept": n, "reworded": [(a, b, swaps)], "removed": [a], "added": [b], "contractions": (proposed, sent)}.
  """
  pa = sm.sentences(sm.plain_text(proposed))
  pb = sm.sentences(sm.plain_text(sent))
  result = {"kept": 0, "reworded": [], "removed": [], "added": [], "contractions": (len(CONTRACTION.findall(proposed)), len(CONTRACTION.findall(sent)))}
  for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=pa, b=pb, autojunk=False).get_opcodes():
    if op == "equal":
      result["kept"] += i2 - i1
      continue
    a_part, b_part = pa[i1:i2], pb[j1:j2]
    for a in a_part:
      best = max(b_part, key=lambda b: difflib.SequenceMatcher(a=a, b=b).ratio(), default=None)
      if best is not None and difflib.SequenceMatcher(a=a, b=best).ratio() >= 0.5:
        result["reworded"].append((a, best, word_swaps(a, best)))
        b_part = [b for b in b_part if b is not best]
      else:
        result["removed"].append(a)
    result["added"] += b_part
  return result


def main(argv: list[str] | None = None) -> int:
  """Print the comparison and the change in measures.

  Args:
    argv: command-line arguments (proposed, sent, --format).

  Returns:
    Exit code: 0, or 2 when a file cannot be read.
  """
  parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
  parser.add_argument("proposed", type=Path)
  parser.add_argument("sent", type=Path)
  parser.add_argument("--format", choices=sorted(sm.FORMATS), default="email")
  args = parser.parse_args(argv)
  try:
    proposed, sent = read_text(args.proposed), read_text(args.sent)
  except OSError as exc:
    print(f"cannot read: {exc}", file=sys.stderr)
    return 2
  r = compare(proposed, sent)
  print(f"kept {r['kept']}, reworded {len(r['reworded'])}, removed {len(r['removed'])}, added {len(r['added'])}")
  print(f"contractions: proposed {r['contractions'][0]}, sent {r['contractions'][1]}")
  for a, b, swaps in r["reworded"]:
    print(f"\nREWORDED\n  - {a}\n  + {b}\n  swaps: {'; '.join(swaps)}")
  for a in r["removed"]:
    print(f"\nREMOVED\n  - {a}")
  for b in r["added"]:
    print(f"\nADDED\n  + {b}")
  ma, mb = sm.measure(proposed), sm.measure(sent)
  print("\nmeasures (proposed -> sent):")
  for key in ("mean_sentence_words", "burstiness", "flesch_kincaid_grade", "mean_word_letters", "long_word_share", "semicolons", "passive_sentences"):
    print(f"  {key:22} {ma[key]} -> {mb[key]}")
  return 0


if __name__ == "__main__":
  sys.exit(main())
