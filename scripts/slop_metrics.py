#!/usr/bin/env python3
"""Diagnose a draft with published text measures and point at the sentences to reread; never prescribe a length to cut to.

Why: a word limit per sentence makes writers chop meaning to hit a number. The measures here describe the text as a whole and pick out passages; the
writer decides what each passage needs. Two kinds of result:

- Fix: stock AI words and em dashes. These are tells with a plain alternative, whatever the format.
- Reread: signals that something may read as machine-made or too hard for the reader. The script lists the sentences behind each signal and why.

Measures (sources in references/metrics.md):
- Burstiness: coefficient of variation of sentence lengths (standard deviation / mean). Human writing mixes short and long sentences; generated text is
  even (GPTZero, "Perplexity, burstiness, and statistical AI detection"). Low burstiness means "vary", which can mean merging as well as splitting.
- Flesch Reading Ease and Flesch-Kincaid grade (Flesch; Kincaid et al. 1975, U.S. Navy), compared with the grade the audience can read comfortably.
- MTLD, measure of textual lexical diversity (McCarthy and Jarvis 2010, factor threshold 0.72): low values mean words repeat; unreliable under 100 words.
- Word length and the share of words with 8+ letters, as a commercial detector reported for AI and human text (unverified figures).

Run:
    python3 scripts/slop_metrics.py draft.md                                  # email to a general reader
    python3 scripts/slop_metrics.py draft.md --format email --audience manager
    python3 scripts/slop_metrics.py slides.md --format slides --audience team --strict
    cat draft.txt | python3 scripts/slop_metrics.py -

Safety: reads one file or stdin; writes nothing. No network. Runtime: well under 1 s for an email or a short document.
Exit: 0 report printed (with --strict: nothing to fix and no reread signal); 1 a fix or reread signal with --strict; 2 bad input.
"""

from __future__ import annotations

import argparse
import re
import statistics
import sys
from pathlib import Path

# Stock words that LLM output overuses (Wikipedia "Signs of AI writing", AI vocabulary; humanizer pattern 12). Lower-case stems.
AI_WORDS = (
  "additionally",
  "align with",
  "boasts",
  "bolster",
  "comprehensive",
  "crucial",
  "delve",
  "elevate",
  "embark",
  "enduring",
  "foster",
  "garner",
  "groundbreaking",
  "holistic",
  "intricate",
  "interplay",
  "landscape",
  "leverag",
  "meticulous",
  "nestled",
  "pivotal",
  "realm",
  "resonat",
  "robust",
  "seamless",
  "showcas",
  "streamlin",
  "tapestry",
  "testament",
  "transformative",
  "underscor",
  "unlock",
  "vibrant",
)
# Flesch-Kincaid grade the reader handles comfortably, by audience (references/formats-and-audiences.md). Plain English is grade 8 to 9.
AUDIENCE_GRADE = {"general": 9.0, "manager": 10.0, "team": 9.0, "technical": 12.0, "customer": 8.0}
# Per format: (lowest burstiness before a reread, a sentence this long is listed for a reread).
FORMATS = {"email": (0.35, 30), "doc": (0.30, 35), "chat": (0.25, 20), "slides": (0.20, 15), "sheet": (0.25, 30)}
MTLD_TTR = 0.72  # McCarthy and Jarvis (2010) factor threshold
MTLD_MIN_WORDS = 100  # below this MTLD is not reported as a signal
MTLD_LOW = 50.0  # below this words repeat noticeably (typical prose is well above; heuristic)
LONG_WORD = 8  # letters
WORD = re.compile(r"[A-Za-z][A-Za-z'-]*")
# Passive voice: a form of "be" followed by a past participle (regular -ed, or a common irregular). A heuristic; it misses some and flags adjectives.
PASSIVE = re.compile(
  r"\b(?:is|are|was|were|be|been|being|get|gets|got)\s+(?:\w+ly\s+)?(?:\w+ed|done|given|made|known|seen|shown|sent|taken|built|kept|left|told|found|held|"
  r"written|run|set|put|brought|raised|caught)\b",
  re.I,
)
PASSIVE_SHARE = 0.25  # more than a quarter of sentences passive: reread (Plain English guidance prefers active voice; heuristic threshold)
LABEL_BULLET = re.compile(r"^\s*(?:[-*+•]|\d+\.)\s+(?:\*\*)?[A-Z][^:.!?]{0,40}:(?:\*\*)?\s")
BULLET = re.compile(r"^\s*(?:[-*+•]|\d+\.)\s+(?:\*\*)?(\w+)")


def plain_text(text: str) -> str:
  """Strip markdown that is not prose: front matter, code fences, link targets, emphasis marks and list markers.

  Args:
    text: the draft as written.

  Returns:
    The prose only, one paragraph or list item per line.
  """
  text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
  text = re.sub(r"^(`{3,}|~{3,})(?!markdown|text).*?^\1\s*$", "", text, flags=re.S | re.M)  # drop code, keep markdown/text email blocks
  text = re.sub(r"^(`{3,}|~{3,}).*$", "", text, flags=re.M)
  text = re.sub(r"^\s*\|?\s*:?-{3,}.*$", "", text, flags=re.M)  # table separator rows
  text = re.sub(  # a table row: each cell becomes its own line; cells of two words or fewer (IDs, numbers, labels) are not prose
    r"^\s*\|(.*)\|\s*$",
    lambda m: "\n".join(c.strip() for c in m.group(1).split("|") if len(c.strip().split()) > 2),
    text,
    flags=re.M,
  )
  text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
  text = re.sub(r"[*_`#>]", "", text)
  return re.sub(r"^\s*([-+•]|\d+\.)\s+", "", text, flags=re.M)


def sentences(text: str) -> list[str]:
  """Split prose into sentences; a line without end punctuation (a heading, a greeting, a list label) counts as one.

  Args:
    text: plain prose from plain_text.

  Returns:
    Non-empty sentences, in order.
  """
  out: list[str] = []
  for line in text.splitlines():
    line = line.strip()
    if line:
      out += [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", line) if s.strip()]
  return out


def syllables(word: str) -> int:
  """Estimate syllables in an English word (vowel groups, a silent final e dropped); good enough for readability scores.

  Args:
    word: one word.

  Returns:
    At least 1.
  """
  w = word.lower().strip("'-")
  groups = len(re.findall(r"[aeiouy]+", w))
  if w.endswith("e") and not w.endswith(("le", "ee")) and groups > 1:
    groups -= 1
  return max(groups, 1)


def mtld_pass(words: list[str]) -> float:
  """One direction of MTLD: count the segments over which the type-token ratio stays above the threshold.

  Args:
    words: lower-case tokens in order.

  Returns:
    Tokens per factor for this direction.
  """
  factors, types, count = 0.0, set(), 0
  for w in words:
    count += 1
    types.add(w)
    if len(types) / count <= MTLD_TTR:
      factors, types, count = factors + 1, set(), 0
  if count:
    factors += (1 - len(types) / count) / (1 - MTLD_TTR)
  return len(words) / factors if factors else float(len(words))


def bullet_shapes(text: str) -> tuple[int, int, str]:
  """Look at the list items as written: how many open with a "Label:" and how many share one opening word.

  Args:
    text: the draft as written, list markers included.

  Returns:
    (label bullets, most bullets sharing one first word, that word).
  """
  lines = text.splitlines()
  labels = sum(bool(LABEL_BULLET.match(line)) for line in lines)
  firsts: dict[str, int] = {}
  for line in lines:
    m = BULLET.match(line)
    if m:
      firsts[m.group(1).lower()] = firsts.get(m.group(1).lower(), 0) + 1
  word, top = max(firsts.items(), key=lambda kv: kv[1]) if firsts else ("", 0)
  return labels, top, word


def measure(text: str) -> dict:
  """Compute the measures for one draft.

  Args:
    text: the draft as written (markdown or plain text).

  Returns:
    Measure name to value, plus "sentence_list" (the sentences with their word and syllable counts) and "ai_words_found".
  """
  prose = plain_text(text)
  sents = sentences(prose)
  rows = []
  for s in sents:
    ws = WORD.findall(s)
    if ws:
      rows.append((s, len(ws), sum(syllables(w) for w in ws)))
  words = WORD.findall(prose)
  n_w, n_s = max(len(words), 1), max(len(rows), 1)
  lengths = [n for _, n, _ in rows]
  syl = sum(sy for *_, sy in rows)
  mean = sum(lengths) / n_s
  low = prose.lower()
  found = sorted({w for w in AI_WORDS if w in low})
  lower_words = [w.lower() for w in words]
  mtld = (mtld_pass(lower_words) + mtld_pass(lower_words[::-1])) / 2 if lower_words else 0.0
  return {
    "words": len(words),
    "sentences": len(rows),
    "mean_sentence_words": round(mean, 1),
    "burstiness": round(statistics.pstdev(lengths) / mean, 2) if len(lengths) > 1 and mean else 0.0,
    "flesch_reading_ease": round(206.835 - 1.015 * mean - 84.6 * syl / n_w, 1),
    "flesch_kincaid_grade": round(0.39 * mean + 11.8 * syl / n_w - 15.59, 1),
    "mtld": round(mtld, 1),
    "mean_word_letters": round(sum(len(w.replace("'", "").replace("-", "")) for w in words) / n_w, 2),
    "long_word_share": round(sum(len(w) >= LONG_WORD for w in words) / n_w, 3),
    "em_dashes": prose.count("—") + prose.count(" -- "),
    "semicolons": prose.count(";"),
    "passive_sentences": sum(bool(PASSIVE.search(s)) for s, _, _ in rows),
    "label_bullets": bullet_shapes(text)[0],
    "same_opening_bullets": bullet_shapes(text)[1],
    "same_opening_word": bullet_shapes(text)[2],
    "ai_words_found": found,
    "sentence_list": rows,
  }


def review(m: dict, fmt: str = "email", audience: str = "general") -> tuple[list[str], list[str]]:
  """Turn the measures into things to fix and sentences to reread.

  Args:
    m: output of measure.
    fmt: a key of FORMATS.
    audience: a key of AUDIENCE_GRADE.

  Returns:
    (fix, reread): lines naming tells to fix, and lines naming a signal with the sentences behind it.

  Raises:
    KeyError: when fmt or audience is unknown.
  """
  min_burst, long_at = FORMATS[fmt]
  grade = AUDIENCE_GRADE[audience]
  fix, reread = [], []
  if m["ai_words_found"]:
    fix.append("stock AI words: " + ", ".join(m["ai_words_found"]) + " (use the plain word; references/phrases.md)")
  if m["em_dashes"]:
    fix.append(f"em dashes: {m['em_dashes']} (use a full stop or a comma)")
  rows = m["sentence_list"]
  if m["sentences"] >= 4 and m["burstiness"] < min_burst:
    reread.append(f"sentences are even (burstiness {m['burstiness']} < {min_burst}): merge two short related ones or split one that carries two ideas")
  longest = [r for r in sorted(rows, key=lambda r: -r[1]) if r[1] > long_at][:3]
  for s, n, _ in longest:
    reread.append(f"long for {fmt} ({n} words): does it carry one idea? {s[:110]}")
  if m["flesch_kincaid_grade"] > grade:
    hardest = sorted(rows, key=lambda r: -(r[2] / max(r[1], 1)))[:2]
    reread.append(f"grade {m['flesch_kincaid_grade']} is above {grade} for a {audience} reader; plainer words first, in:")
    reread += [f"  {s[:110]}" for s, _, _ in hardest]
  semis = [s for s, _, _ in rows if ";" in s]
  if semis and fmt in ("email", "chat", "slides", "sheet"):
    reread.append(f"semicolons in {fmt} ({len(semis)}): a full stop usually reads more naturally, in:")
    reread += [f"  {s[:110]}" for s in semis[:3]]
  passive = [s for s, _, _ in rows if PASSIVE.search(s)]
  if m["sentences"] and len(passive) / m["sentences"] > PASSIVE_SHARE:
    reread.append(f"passive in {len(passive)} of {m['sentences']} sentences: name who does it where you know, in:")
    reread += [f"  {s[:110]}" for s in passive[:3]]
  if m["label_bullets"] >= 2:
    reread.append(f"{m['label_bullets']} bullets open with 'Label:': drop the label where the first words already say it, or vary them")
  if m["same_opening_bullets"] >= 3:
    reread.append(f"{m['same_opening_bullets']} bullets open with '{m['same_opening_word']}': vary the openings")
  if m["words"] >= MTLD_MIN_WORDS and m["mtld"] < MTLD_LOW:
    reread.append(f"words repeat (MTLD {m['mtld']} < {MTLD_LOW}): vary the repeated nouns and verbs where the meaning allows")
  return fix, reread


def main(argv: list[str] | None = None) -> int:
  """Print the measures, what to fix and what to reread for one draft.

  Args:
    argv: command-line arguments (path or "-", --format, --audience, --strict).

  Returns:
    Exit code: 0, 1 (something to fix or reread with --strict) or 2 (unreadable input).
  """
  parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
  parser.add_argument("path", help="draft file, or - for stdin")
  parser.add_argument("--format", choices=sorted(FORMATS), default="email", help="email (default), doc, chat, slides or sheet")
  parser.add_argument("--audience", choices=sorted(AUDIENCE_GRADE), default="general", help="who reads it; sets the readability grade")
  parser.add_argument("--strict", action="store_true", help="exit 1 when anything is listed to fix or reread")
  args = parser.parse_args(argv)
  try:
    text = sys.stdin.read() if args.path == "-" else Path(args.path).read_text(encoding="utf-8")
  except OSError as exc:
    print(f"cannot read {args.path}: {exc}", file=sys.stderr)
    return 2
  m = measure(text)
  for key, value in m.items():
    if key != "sentence_list":
      print(f"{key:22} {', '.join(value) if isinstance(value, list) else value}")
  fix, reread = review(m, args.format, args.audience)
  print(f"format: {args.format}; audience: {args.audience}")
  print("fix: none" if not fix else "fix:\n  " + "\n  ".join(fix))
  print("reread: none" if not reread else "reread (judge each; never cut meaning to move a number):\n  " + "\n  ".join(reread))
  return 1 if args.strict and (fix or reread) else 0


if __name__ == "__main__":
  sys.exit(main())
