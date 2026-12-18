# Changelog

## 2026-12-18

### Added

- Before you edit: protect facts, find the reader and the point, keep the writer's house style, learn the voice from a sample.
- references/formats-and-audiences.md: email, chat, Word documents, presentations, spreadsheets; manager, technical, team, customer and vendor readers.
- references/metrics.md and scripts/slop_metrics.py: burstiness, Flesch Reading Ease and grade by audience, MTLD, word length, and pattern signals
  (semicolons, passive, label bullets, same openings); prints what to fix and the sentences to reread, never a length to cut to.
- scripts/compare_drafts.py: a proposed draft against the sent message (.eml), sentence by sentence, with word swaps and measure changes.
- Learn from sent text (voice profiles kept privately, outside this repository), Technical coherence, Standing write-back contract, references/learned.md.
- phrases.md: AI vocabulary, chatbot residue, inflated significance and sales language, copula avoidance. structures.md: forced triads, identical bullets,
  "-ing" tails, staged run-ups, heading echo, decorative formatting. examples.md: a status email to a non-technical manager.

### Changed

- Core rules soften absolutes that caused overcorrection (adverbs and passive act when they cluster); "Do not overcorrect" section.
- Sources: Wikipedia "Signs of AI writing" (CC BY-SA, paraphrased), humanizer 5.0.0 (MIT), GPTZero on burstiness, Flesch-Kincaid, McCarthy and Jarvis
  (2010) on MTLD.

## 2026-01-13

### Added

**Phrases (references/phrases.md)**
- Throat-clearing: "Here's what I find interesting", "Here's the problem though"
- Performative emphasis: "creeps in", "I promise", "They exist, I promise"
- Telling instead of showing: "This is genuinely hard", "This is what leadership actually looks like"

**Structures (references/structures.md)**
- Binary contrasts: "Not X. But Y.", "It's not this. It's that.", "stops being X and starts being Y"
- Rhythm patterns: staccato fragmentation, dashes for dramatic pause, hedging as reassurance
- Word patterns: absolute words (always, never, everyone, etc.), AI-overused intensifiers (deeply, truly, fundamentally, inherently, simply, literally, inevitably)

## 2026-01-12

- Restructured skill following Claude Code best practices (PR #1)
- Split into SKILL.md and references/ folder

## 2025-01-12

- Initial release
