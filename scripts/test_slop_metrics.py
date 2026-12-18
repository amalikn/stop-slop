#!/usr/bin/env python3
"""Offline tests for slop_metrics.py and compare_drafts.py: plain text gives nothing to fix, stock text is caught, signals point at sentences, drafts align.

Run: python3 -m unittest discover -s scripts -p "test_*.py"   (from the skill root)
Safety: reads nothing outside this file; writes only in a temporary folder. No network. Runtime: under 1 s.
"""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


def load(name: str):
  """Load a module from this folder by file name.

  Args:
    name: module file stem.

  Returns:
    The loaded module.
  """
  spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f"{name}.py"))
  mod = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(mod)
  return mod


sm = load("slop_metrics")
cd = load("compare_drafts")

HUMAN = """Hi Sam,

All nine of us went through the list. Most agreed with it, and nobody asked to drop anything.

- The hung box is a good example. The NOC gets told, but we cannot fix it remotely and someone has to drive out.
- I will check the certificates with the team next week.

Thanks,
Alex
"""
AI = (
  "Additionally, the comprehensive review underscores the pivotal role of robust monitoring in the evolving landscape — a crucial need for seamless"
  " alerting. The team provided valuable feedback; the changes were requested by reviewers. The results were shared with stakeholders.\n"
  "- **Engagement:** the reviewers engaged.\n- **Refinements:** the wording was refined.\n- **Additions:** new points were added.\n"
)


class SlopMetrics(unittest.TestCase):
  """The measures point at passages; they never demand a length."""

  def test_plain_draft_has_nothing_to_fix_or_reread(self) -> None:
    """A short, concrete email gives no fix and no reread.

    Returns:
      None.
    """
    self.assertEqual(sm.review(sm.measure(HUMAN), "email", "manager"), ([], []))

  def test_stock_text_is_caught_with_its_sentences(self) -> None:
    """Stock words and dashes are fixes; semicolons and label bullets are rereads that quote the sentence.

    Returns:
      None.
    """
    fix, reread = sm.review(sm.measure(AI), "email", "general")
    self.assertTrue(any("pivotal" in f for f in fix))
    self.assertTrue(any("em dashes" in f for f in fix))
    text = "\n".join(reread)
    self.assertIn("semicolons", text)
    self.assertIn("valuable feedback", text)  # the sentence itself is quoted
    self.assertIn("Label:", text)

  def test_long_sentence_is_a_question_not_a_cut(self) -> None:
    """A long sentence is listed with a question for slides and left alone as a document.

    Returns:
      None.
    """
    text = "Monitoring drew the most comments from the reviewers this month, and two people asked for more detail on alerts.\n"
    _, reread = sm.review(sm.measure(text), "slides", "team")
    self.assertTrue(any("does it carry one idea?" in r for r in reread))
    self.assertEqual(sm.review(sm.measure(text), "doc", "technical"), ([], []))

  def test_readability_and_diversity_are_reported(self) -> None:
    """Flesch scores, burstiness and MTLD are computed.

    Returns:
      None.
    """
    m = sm.measure(HUMAN)
    for key in ("flesch_reading_ease", "flesch_kincaid_grade", "burstiness", "mtld"):
      self.assertIn(key, m)
    self.assertGreater(m["flesch_reading_ease"], 60)

  def test_code_is_not_prose_and_missing_file_exits_2(self) -> None:
    """Code blocks do not count; an unreadable file exits 2.

    Returns:
      None.
    """
    self.assertEqual(sm.measure("```python\nleverage = robust()\n```\n")["ai_words_found"], [])
    self.assertEqual(sm.main(["/nonexistent/draft.md"]), 2)


class Tables(unittest.TestCase):
  """Table cells are measured as separate pieces of text; short label cells and separators are not prose."""

  def test_cells_split(self) -> None:
    """A table gives its long cells as sentences and drops IDs and labels.

    Returns:
      None.
    """
    text = "| No. | Problem | Coverage |\n|---|---|---|\n| 1.1 | Updating equipment is risky on every box. | Partly covered |\n"
    rows = sm.measure(text)["sentence_list"]
    self.assertEqual([r[0] for r in rows], ["Updating equipment is risky on every box."])


class CompareDrafts(unittest.TestCase):
  """Proposed and sent versions align sentence by sentence."""

  def test_rewording_and_contractions(self) -> None:
    """A word swap is reported as a rewording and contractions are counted.

    Returns:
      None.
    """
    r = cd.compare("The settings are not validated after install. I will check.", "The settings are not checked after install. I'll check. Cheers.")
    self.assertTrue(any("'validated' -> 'checked'" in s for *_, swaps in r["reworded"] for s in swaps))
    self.assertEqual(r["contractions"], (0, 1))

  def test_markdown_fence_is_read(self) -> None:
    """A draft file is read from its markdown fence.

    Returns:
      None.
    """
    with tempfile.TemporaryDirectory() as tmp:
      path = Path(tmp) / "draft.md"
      path.write_text("# Notes\n\n````markdown\nHi Sam,\n\nThe body.\n````\n\nmore notes\n", encoding="utf-8")
      self.assertEqual(cd.read_text(path).strip(), "Hi Sam,\n\nThe body.")


class Tidy(unittest.TestCase):
  """Outlook bullets, wrapped lines, front matter and signatures do not create false differences."""

  def test_outlook_bullets_and_wrapping(self) -> None:
    """A lone "*" bullet and a wrapped draft line compare equal to the one-line form; the signature is cut.

    Returns:
      None.
    """
    sent = "Hi Sam,\n\n  *\nThe settings are not checked after install.\n\nBest regards,\nAlex Smith\nMobile 0400\n"
    draft = "---\nTitle: x\n---\n\n# Draft\n\nHi Sam,\n\n- The settings are not checked\n  after install.\n\nBest regards,\n"
    with tempfile.TemporaryDirectory() as tmp:
      a, b = Path(tmp) / "d.md", Path(tmp) / "s.txt"
      a.write_text(draft, encoding="utf-8")
      b.write_text(sent, encoding="utf-8")
      r = cd.compare(cd.read_text(a), cd.read_text(b))
    self.assertEqual((r["reworded"], r["removed"], r["added"]), ([], [], []))


if __name__ == "__main__":
  unittest.main()
