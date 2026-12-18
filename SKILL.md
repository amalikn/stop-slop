---
name: stop-slop
description: Remove AI writing patterns from prose so it reads like the person who wrote it, without changing what it says. Use when drafting, editing, or reviewing emails, messages, reports and posts for AI tells (stock words, not-X-but-Y, triads, dashes, inflated claims, identical bullets, chatbot residue).
metadata:
  trigger: Writing prose, editing drafts, humanizing text, reviewing content for AI patterns
  author: Hardik Pandya (https://hvpandya.com); extended with the humanizer skill (blader/humanizer, MIT) and Wikipedia "Signs of AI writing"
---

# Stop Slop

Rewrite prose so it sounds like the person who wrote it. Keep what they mean. Judge each edit by what it does for the reader.

## Contents

- [Before you edit](#before-you-edit)
- [Core rules](#core-rules)
- [How to edit](#how-to-edit)
- [Measure](#measure)
- [Learn from sent text](#learn-from-sent-text)
- [Technical coherence](#technical-coherence)
- [Quick checks](#quick-checks)
- [Do not overcorrect](#do-not-overcorrect)
- [Scoring](#scoring)
- [Standing write-back contract](#standing-write-back-contract)
- [References](#references)
- [License](#license)

## Before you edit

1. **Protect the facts.** These outrank every pattern below. Keep names, dates, numbers, claims, attributions, quotations (character for character), requests, deadlines and anything the reader must
   act on. Keep the strength of the writer's conclusion, and the difference between a plan and a promise, an attempt and a result, a cause and a correlation.
2. **Find the reader and the point.** Who is writing to whom, and what should the reader know or do after reading? A status email to a manager, a Teams reply and a report each have their own register. Email, chat, Word, slides and spreadsheets each have their
   own rules, and so does each audience: [formats-and-audiences.md](references/formats-and-audiences.md).
3. **Keep the house style.** The writer's required format and rules win over this skill: headings and bullets they asked for, no contractions, local spelling. Humanize inside that format; do not strip
   structure the writer wants.
4. **Learn the voice.** If the writer has sent emails or messages before, read two or three. Copy their sentence length, greeting and sign-off, how they name people, and the words they use. A sample
   is for style only; take no facts from it.

## Core rules

1. **Cut filler.** Throat-clearing openers, emphasis crutches, adverbs that add nothing, chatbot residue ("I hope this helps"). See [phrases.md](references/phrases.md).
2. **Cut stock AI words.** delve, pivotal, landscape, underscore, robust, seamless, leverage, foster, crucial, additionally, and the rest of the list in [phrases.md](references/phrases.md#ai-vocabulary). Use the plain word ("is", "use",
   "important", "also").
3. **Break formulaic structures.** Not-X-but-Y, negative listings, dramatic fragments, rhetorical setups, forced triads, identical bullets, "-ing" tails, "serves as" for "is". See [structures.md](references/structures.md).
4. **Name the actor.** Prefer a person doing something: "Sam added two points", not "two points were added". No objects doing human things ("the data tells us").
5. **Be specific.** Replace vague declaratives and inflated significance with the specific thing: a name, a date, a number, what happened.
6. **Vary rhythm.** Mix short and longer sentences. Two items often beat three. Bullets in one list should not all have the same shape or length. No em dashes.
7. **Write to the reader.** First person for what you did and will do ("I will check"), "you" for the reader. State facts directly; skip hand-holding.
8. **Cut quotables.** If a line sounds like a pull-quote or a closing slogan, rewrite or drop it.

## How to edit

1. **Read the whole piece.** Find the point. Notice paragraphs that make the same move in the same order.
2. **Rewrite the affected passages.** Merge, split or reorder sentences. Add a concrete detail only when it is true and known.
3. **Read it aloud.** Would this writer say it to this reader? Check the rewrite for the patterns again; a fix can create a new tell.
4. **Compare with the original.** Every name, date, number, quotation, request and conclusion is still there and still means the same.
5. **Measure** (next section) and reread the passages behind any missed target.

## Measure

Numbers describe the text; they never set a length to cut to. A sentence that carries one complete idea stays whole, however long. Run
`python3 scripts/slop_metrics.py <draft> --format email|doc|chat|slides|sheet --audience general|manager|team|technical|customer`. It prints:

- **Fix** (always): stock AI words and em dashes. Each has a plain alternative.
- **Reread** (judge each): the sentences behind a signal, quoted, with the question to ask. Signals: sentences too even (low burstiness: merge two short
  related ones or split one that carries two ideas); a sentence long for the format (does it carry one idea?); a readability grade above what the
  audience reads comfortably (plainer words first); semicolons in email, chat, slides or sheets; passive in more than a quarter of sentences; bullets
  opening with "Label:" or with the same word; repeated vocabulary (MTLD, over 100 words only).

The method behind each measure, its source and its limits: [references/metrics.md](references/metrics.md). On real emails the patterns (semicolons, label
bullets, passive, long words) separated a draft a detector flagged from one it passed; burstiness and readability barely moved. Treat the numbers as a
pointer to passages, never as proof of who wrote the text.

## Learn from sent text

The writer's own sent messages are the best evidence of their voice. Profiles are private: keep them in a voices folder outside this public repository
(for example a sibling `stop-slop-voices/<writer>.md` in a private repository), never here.

1. **Pair** each draft you proposed with what the writer sent (the sent copy, usually an .eml filed in the project's communications tracker).
2. **Compare:** `python3 scripts/compare_drafts.py <proposed.md> <sent.eml>` lists sentences kept, reworded, removed and added, the word swaps, and how
   the measures moved.
3. **Classify every change:** VOICE (how they prefer to say it: word swaps, greeting, sign-off, structure, tone), FACT (a corrected name, date or number:
   fix the project record, not the profile), TECHNICAL (a corrected term or claim: a coherence lesson, below), SLIP (a typo or grammar slip: never copy
   it as style).
4. **Read self-written messages** (no draft behind them) for voice the same way; check first that an assistant did not draft them.
5. **Record** VOICE findings in the writer's profile with the evidence (date, the swap, the count). A habit seen once is a candidate; seen in two or more
   messages it becomes a rule in the profile. Generic lessons (no names, no content) also go to [references/learned.md](references/learned.md).
6. **Apply:** before drafting for that writer, read their profile; it outranks the generic rules here where they differ.

## Technical coherence

A natural draft that is wrong is worse than a stiff one that is right. Before handing a draft over:

- Every technical claim, figure, date and name matches the project's own records (the facts file, the tracker, the source document). Use the term the
  project uses, the same way every time.
- A simplification for a non-technical reader keeps the claim true ("we cannot recover it remotely", not "it cannot be fixed").
- Claims carry their state: designed, tested, in place, planned. Do not upgrade a plan into a result while making it sound human.
- After rewording, run the "compare with the original" step again for facts.

## Quick checks

- Any stock AI word or chatbot phrase? Replace it with the plain word or delete it.
- Any "not X, it's Y" or "rather than X"? State Y.
- A list of exactly three, or three sentences of the same length? Break one.
- Every bullet starting the same way, or the same length? Vary them; a short bullet is fine.
- A heading repeated in the first sentence under it? Start with the content.
- Writing about the document ("This email outlines")? Say the thing.
- Inflated stakes ("plays a pivotal role", "marks a significant milestone")? Say what happened.
- "-ing" tail ("..., highlighting the need for")? End the sentence, or make it its own sentence.
- "serves as", "stands as", "boasts"? Use "is" or "has".
- Passive with a known actor? Name the actor. Inanimate thing with a human verb? Name the person.
- Em dash, or a semicolon where a full stop works? Use the full stop.
- Paragraph ending in a punchy one-liner? Vary the ending.
- Facts, names, dates and requests the same as the original? They must be.

## Do not overcorrect

- Do not add fake quirks, slang, typos or a string of fragments to sound human. Plain and clear is the target.
- Some patterns are fine alone: one passive sentence, one list of three, a needed adverb ("only", "now"). Act when they cluster.
- Keep the writer's own humour, asides and uncertainty. Keep headings and bullets when the writer wants them.
- A technical term is not jargon when the reader uses it daily.

## Scoring

Rate 1-10 on each dimension:

| Dimension    | Question                      |
| ------------ | ----------------------------- |
| Directness   | Statements or announcements?  |
| Rhythm       | Varied or metronomic?         |
| Trust        | Respects reader intelligence? |
| Authenticity | Sounds like this writer?      |
| Density      | Anything cuttable?            |

Below 35/50, or anything left under "fix": revise. Each "reread" item gets a decision, not necessarily a change.

## Standing write-back contract

Every use of this skill on a real draft can teach it something. When the writer corrects a draft, rejects a style, or a detector or reviewer reports on
one, add a dated entry to [references/learned.md](references/learned.md) the same session, and a line under `## Unreleased` in CHANGELOG.md:

```text
> **Learned YYYY-MM-DD** · <format and audience> · <VERIFIED_PRIMARY | VERIFIED_SECONDARY | USER_STATED | UNVERIFIED> · Source: <where it came from> · Falsifier: <what would prove it wrong>
>
> <the lesson, generic: no customer, company or person names, no private details; this repository is public>
```

Evidence goes with each entry: the before and after lines that matter (a few, anonymised), and the measures from `scripts/slop_metrics.py` when a detector
or reviewer judged the text. A lesson that contradicts an existing rule is a `Disputed` entry beside it; never delete the old text silently. When a lesson
holds across several drafts, promote it into the core rules, a reference file or the metrics targets, and say so in the entry.

## References


- [references/phrases.md](references/phrases.md): phrases and words to remove, including the AI vocabulary list and chatbot residue.
- [references/structures.md](references/structures.md): structures to avoid, including triads, identical bullets, "-ing" tails and decorative formatting.
- [references/examples.md](references/examples.md): before and after, including a status email.
- [references/formats-and-audiences.md](references/formats-and-audiences.md): email, chat, Word, slides, spreadsheets; managers, peers, teams, customers.
- [references/learned.md](references/learned.md): dated lessons from real drafts.
- [references/metrics.md](references/metrics.md): the measures, their formulas, sources and limits.
- [scripts/](scripts): `slop_metrics.py` (measures), `compare_drafts.py` (proposed versus sent), tests.
- Sources: Wikipedia, [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (WikiProject AI Cleanup, CC BY-SA; read 18 Dec 2026); [humanizer](https://github.com/blader/humanizer) 5.0.0 (MIT; read 18 Dec 2026).

## License

MIT
