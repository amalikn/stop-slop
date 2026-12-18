# Metrics

What `scripts/slop_metrics.py` measures, where each measure comes from, and what it can and cannot tell you. The rule above all of them: a number points at a passage to reread; it never sets a length
to cut to, and it never proves who wrote a text.

## Contents

- [Why not word limits](#why-not-word-limits)
- [Burstiness](#burstiness)
- [Readability: Flesch Reading Ease and Flesch-Kincaid grade](#readability-flesch-reading-ease-and-flesch-kincaid-grade)
- [Lexical diversity: MTLD](#lexical-diversity-mtld)
- [Word length](#word-length)
- [Pattern signals](#pattern-signals)
- [What the numbers showed on real emails](#what-the-numbers-showed-on-real-emails)
- [Sources](#sources)

## Why not word limits

A cap on words per sentence makes a writer chop an idea in half or drop a qualifier to hit the number, and the text gets worse. Detectors and readers do not object to a long sentence; they notice
sentences that are all alike, words that are longer than the reader needs, and stock patterns. So the script measures variety, difficulty for the audience and patterns, and lists the sentences behind
each signal with a question, not a target.

## Burstiness

- **What:** how much sentence lengths vary across the text, as the coefficient of variation: standard deviation of sentence lengths divided by their mean.
- **Why:** human writers mix short and long sentences; generated text tends to keep them even. GPTZero's original detector used "burstiness" (variation of writing patterns across a document) with
  perplexity; GPTZero itself has since moved to a trained model and calls these indicators, not proof.
- **Reading it:** below about 0.35 in an email (0.30 in a document, lower for chat and slides, which are short by nature) the sentences are even. The fix is variety in either direction: merge two
  short sentences that belong together, or split one that carries two ideas. Ignored under four sentences.

## Readability: Flesch Reading Ease and Flesch-Kincaid grade

- **Formulas:** Reading Ease = 206.835 - 1.015 x (words per sentence) - 84.6 x (syllables per word). Grade = 0.39 x (words per sentence) + 11.8 x (syllables per word) - 15.59. Rudolf Flesch devised
  Reading Ease; Kincaid and colleagues derived the grade level for the U.S. Navy in 1975.
- **Scale:** Reading Ease 60 to 70 is plain English (grade 8 to 9); 50 to 60 fairly difficult; below 50 difficult.
- **Use:** the script compares the grade with the audience: general and team 9, manager 10, technical 12, customer 8. Above it, the script quotes the sentences with the most syllables per word:
  plainer words come first, length second.
- **Limits:** syllables are estimated from vowel groups; the score knows nothing about meaning, jargon the reader knows, or layout.

## Lexical diversity: MTLD

- **What:** measure of textual lexical diversity (McCarthy and Jarvis, 2010). Walk the text word by word; each time the running type-token ratio (unique words / words so far) falls to 0.72, count a
  factor and restart; add the partial last factor; MTLD is words per factor, averaged forwards and backwards.
- **Why not plain type-token ratio:** TTR falls as texts get longer, because writers must reuse words, so it cannot compare an email with a report. MTLD is far less sensitive to length.
- **Use:** below 50 the same nouns and verbs repeat; vary them where the meaning allows (a technical term stays the same every time). Not reported under 100 words.

## Word length

- Mean letters per word and the share of words with 8 or more letters. A commercial detector's report quoted 5.86 letters and 30.7% long words for AI text against 5.24 and 23.1% for human text (as
  stated by the detector, unverified). Long words usually mean abstract nouns ("implementation", "optimisation") where a verb or a short word says it.

## Pattern signals

Counted from the text as written, listed with the sentences:

- **Semicolons** in email, chat, slides or sheets: a full stop usually reads more naturally.
- **Passive voice** in more than a quarter of sentences (a form of "be" plus a past participle; a heuristic that misses some and flags some adjectives). Name who does it where you know.
- **Label bullets:** two or more bullets opening with "Label:". **Same openings:** three or more bullets starting with the same word.
- **Fix, not reread:** stock AI words ([phrases.md](phrases.md#ai-vocabulary)) and em dashes.

## What the numbers showed on real emails

Two versions of one status email, the first flagged by a detector and the second rated human: burstiness 0.74 and 0.70, grade 6.7 and 5.1, MTLD 94.5 and 94.3. The measures barely differed. The
patterns did: one semicolon and two label bullets against none, 13% long words against 8%. Patterns and word choice matter more than sentence length.

## Sources

- GPTZero, "Perplexity, burstiness, and statistical AI detection" (gptzero.me/news; read 18 Dec 2026).
- Wikipedia, "Flesch-Kincaid readability tests" (formulas and score table; read 18 Dec 2026).
- Wikipedia, "Lexical diversity" (TTR length sensitivity; MTLD); McCarthy, P. M. and Jarvis, S. (2010), "MTLD, vocd-D, and HD-D: A validation study of sophisticated approaches to lexical diversity
  assessment", Behavior Research Methods 42(2) (the 0.72 threshold; cited, not re-read here).
- Wikipedia, "Signs of AI writing" (WikiProject AI Cleanup; read 18 Dec 2026).
