# Formats and Audiences

Before editing, name the format and the reader. The same facts read differently in an email to a manager, a Word report for a review board and a slide a presenter speaks to. The writer's house style
(required headings, no contractions, local spelling) wins over everything here.

## Contents

- [Email](#email)
- [Chat and Teams messages](#chat-and-teams-messages)
- [Word documents and reports](#word-documents-and-reports)
- [Presentations](#presentations)
- [Spreadsheets](#spreadsheets)
- [Audiences](#audiences)
- [Measuring by format](#measuring-by-format)

## Email

- **How it is read:** in a preview pane, often on a phone, top first. The first two lines decide whether the rest is read.
- **Open with the point:** what happened or what you need, in one plain sentence. No "I hope you are well" unless the writer always says it.
- **Structure:** short paragraphs; bold labels and bullets are fine when the writer likes them. Vary the bullets: different openings, some short. Two or three sections at most.
- **Ask clearly:** a request goes in its own sentence or bullet, with the date. Say "nothing needed from you" when that is the case.
- **Attachments:** say what each one is for in a few words, not what it contains in full.
- **Close:** the writer's usual sign-off. No summary paragraph repeating the email; no "Let me know if you have any questions" unless it is the writer's habit.
- **Paste-ready:** for Outlook, Markdown pastes as formatting; one line per paragraph or bullet, no hard wraps.

## Chat and Teams messages

- One to four short lines. Lead with the answer or the ask. No headings, rarely bullets.
- First person, plain words, the names people use in that chat ("Sam", not "Sam Lee").
- A follow-up question belongs in its own line at the end.

## Word documents and reports

- **How it is read:** skimmed first by headings, then read in parts. Headings must say something ("Two sites still fail after the card swap"), not announce ("Findings").
- **Front-load:** a short summary at the top with the decision or result, then the detail behind it.
- **Paragraphs over bullets** for reasoning; bullets for parallel facts, steps and options. A table when readers compare items across the same columns.
- **Evidence beside the claim:** a date, a number, a source, a name. Remove claims the document cannot support.
- **Sentence length can run longer** than in an email, but keep most under 25 words and none over 40.
- No "This document outlines"; no closing "In conclusion" section that repeats the summary.

## Presentations

- **Slides are not documents.** A slide carries a headline and a few short lines; the presenter's notes carry the sentences.
- **Headline:** a statement of what the slide shows ("Monitoring drew the most comments"), not a topic word ("Monitoring").
- **Lines:** fragments are fine on a slide; 12 words or fewer per line, at most five lines. No sub-bullets under sub-bullets.
- **One idea per slide.** Split a slide that needs a second headline.
- **Speaker notes:** full, spoken sentences in the presenter's voice; read them aloud.
- No slogans or promises in a working session; facts, trade-offs and open questions.

## Spreadsheets

- **How it is read:** a tab at a time, a row at a time, often filtered or sorted, often on a laptop screen with narrow columns. Each cell must make sense
  on its own, out of order.
- **Tab names and headers:** short nouns the reader already uses ("Problem Statements", "Confirmed by this person"). No "Overview of..." or "Details".
- **Instruction row:** two or three plain sentences at the top of the sheet: what to do, which columns are yours, by when. Say what any shading or
  colour means in that row.
- **Cell text:** one statement per cell, a full plain sentence for anything a reviewer judges (a problem, a point, a requirement); fragments are fine for
  labels and statuses. Keep statements under 30 words; put evidence in its own column, not in the statement.
- **Drop-downs and statuses:** single words or short phrases that read as answers ("Agree", "Change", "Not relevant"), the same wording everywhere.
- **Comments and review notes:** prefix with the writer's initials and date when the sheet's users do ("AB (18 Dec): reworded ..."), matching the
  team's own convention. One fact per note: what changed and why. No greeting, no sign-off.
- **Names and blame:** a point carries the name of the person who raised it; a problem describes the situation, not who caused it.
- **Numbers:** a number in a cell says its unit and its date or period ("20 to 40 minutes per build, Dec 2026").

## Audiences

| Reader                               | Give them                                                                        | Avoid                                                                      |
| ------------------------------------ | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Manager or executive, not technical  | What happened, what it means for the business, what (if anything) they must      | Package names, settings, acronyms without a plain word, technical          |
|                                      |   decide, and when                                                               |   proposals they are asked to approve                                      |
| Technical peers                      | The facts, the evidence, the trade-offs, the exact names and versions            | Simplifying away the detail they need to act; selling                      |
| The team being asked to do something | What to do, by when, where, and how long it takes; credit for their input        | Blame; vague asks ("please review") without the scope                      |
| Customer or external party           | What they get, what you need from them, dates                                    | Internal names, internal disagreements, unexplained codes                  |
| Vendor or supplier                   | The exact question or order, references, deadline                                | Background they do not need                                                |

For any reader: use the words they use. Spell out an acronym the first time unless the reader uses it daily. One idea per sentence for a reader outside the field.

## Measuring by format

`python3 scripts/slop_metrics.py <draft> --format email|chat|doc|slides|sheet --audience general|manager|team|technical|customer` sets what counts as
long for the format (a question to ask, not a cut) and the readability grade for the reader; see [metrics.md](metrics.md).
