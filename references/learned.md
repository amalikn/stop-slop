# Learned

Dated write-back entries from real drafts, newest last. Each follows the contract in [SKILL.md](../SKILL.md#standing-write-back-contract). Entries are generic: no customer, company or person names, no hostnames, no private details (this
repository is public).

## Contents

- [2026-12-18: a structured status email rated human](#2026-12-18-a-structured-status-email-rated-human)
- [2026-12-18: an earlier AI draft is not a voice sample](#2026-12-18-an-earlier-ai-draft-is-not-a-voice-sample)
- [2026-12-18: the writer's format wins](#2026-12-18-the-writers-format-wins)
- [2026-12-18: a writer's own sentences are longer than the drafts](#2026-12-18-a-writers-own-sentences-are-longer-than-the-drafts)
- [2026-12-18: comparing drafts needs tidy input](#2026-12-18-comparing-drafts-needs-tidy-input)
- [2026-12-18: a bulk punctuation fix needs a word-for-word proof](#2026-12-18-a-bulk-punctuation-fix-needs-a-word-for-word-proof)
- [2026-12-18: one readiness claim per piece of work](#2026-12-18-one-readiness-claim-per-piece-of-work)

## 2026-12-18: a structured status email rated human

> **Learned 2026-12-18** · status email to a non-technical manager · VERIFIED_PRIMARY (detector report on the sent draft; `slop_metrics.py` agreed on word
> length 4.2 and 8.4% long words) · Source: an operator's email, rewritten twice in one session · Falsifier: the same detector rating a draft with these measures as AI
>
> A first draft with parallel
> bold-label bullets, semicolons, colon-led lists and abstract phrases ("sharpen the wording") was flagged 72% AI. The rewrite that passed kept the writer's bold headings and bullets but: varied
> bullet openings and lengths; used a concrete case instead of an abstraction; named people; used first person for the writer's own actions ("I will check"); used one casual phrase that fits the
> register ("my first go"); had no em dashes, no semicolons, no stock AI words. Measures of the passing draft: mean sentence 11 to 13.5 words, 41% of sentences under 8 words, none over 35, mean word
> 4.2 letters, 8.4% of words with 8+ letters. The detector cited exactly these signals, plus a dated concrete detail, as human.

## 2026-12-18: an earlier AI draft is not a voice sample

> **Learned 2026-12-18** · voice matching · VERIFIED_PRIMARY (observed) · Source: the same session · Falsifier: none needed; it is a rule
>
> The writer's "sent" emails in the record had been drafted by an assistant and carried the same patterns. Before using a sample for voice, check who wrote it; prefer the writer's own chat messages,
> replies and hand edits. When no clean sample exists, write plainly and ask the writer to change a line or two into their own words, which helps more than any imitation.

## 2026-12-18: the writer's format wins

> **Learned 2026-12-18** · house style · USER_STATED (operator, 18 Dec 2026: "I like headings and bullets. Use them but humanize it.") · Source: the same
> session · Falsifier: none needed; it is a preference rule
>
> Stripping headings and bullets to look less machine-made was rejected. Keep the structure the writer wants and remove the tells inside it.
> The writer's no-contractions rule also stays, even though contractions read as more human.

## 2026-12-18: a writer's own sentences are longer than the drafts

> **Learned 2026-12-18** · voice from sent mail · VERIFIED_PRIMARY (45 sent emails, 7 draft-to-sent pairs, measured with slop_metrics.py) · Source: one
> writer's corpus · Falsifier: a second writer whose own sentences are shorter than the assistant's drafts
>
> The writer's own sentences averaged about 18 words, longer and less varied than the assistant's drafts (about 12), yet read as plainly human: short words
> (4.4 letters), no semicolons, no stock words. Do not shorten a writer's sentences to "sound human"; keep their length and make the words plain. Across 7
> pairs the writer never added or removed a contraction, so contraction counts were house style, not voice. Several "sent" emails mixed the writer's lines
> with pasted assistant text: check authorship before learning from a sent message.

## 2026-12-18: comparing drafts needs tidy input

> **Learned 2026-12-18** · compare_drafts.py · VERIFIED_PRIMARY (a real pair went from 6 false differences to 0) · Source: this repository's tests ·
> Falsifier: a sent .eml whose bullets survive as their own lines
>
> Outlook's plain-text part puts each bullet marker on its own line, drafts are hard-wrapped, unfenced drafts carry front matter, and signatures differ.
> Start at the greeting, cut at the sign-off, join lone markers and wrapped lines, and keep short headings as their own lines; otherwise most "removed and
> added" sentences are artefacts.

## 2026-12-18: a bulk punctuation fix needs a word-for-word proof

> **Learned 2026-12-18** · spreadsheet built from a markdown source · VERIFIED_PRIMARY (65 lines changed, 0 word changes, team text identical) · Source: a
> team review workbook · Falsifier: a semicolon-to-full-stop pass that changes a word
>
> The measures found about 130 semicolons in the writer's own cells and almost none in the reviewers' comments, so the fix belonged to one author only.
> Change only the author's columns (statements, evidence, notes, the writer's paraphrased points, requirements, instruction rows); leave the team's comments
> and the rows they typed exactly as written. Turn "; x" into ". X" except before lower-case codes the project keeps lower-case; join name lists with commas
> and "and". Prove it: every changed line has the same words in the same order, and the team's text is byte for byte the same. A first check that said
> "changed" was a bug in the check itself (a regex that mangled rows); read the actual difference before believing either result.

## 2026-12-18: one readiness claim per piece of work

> **Learned 2026-12-18** · status email to a manager · VERIFIED_PRIMARY (draft and sent copy compared with compare_drafts.py) · Source: a sent status email ·
> Falsifier: a writer merging two workstreams' states into one claim
>
> The draft said two pieces of work were "both ready for January"; the writer sent "the first is ready for January, as well as further work on the second". A
> humanized sentence that bundles two items under one state upgrades the weaker one. Give each piece of work its own state (Technical coherence). The writer
> also softened "I am working through the break" to "I am aiming to", and removed a claim about other people's plans: keep commitments as firm as the writer
> can make them, and do not speak for others.
