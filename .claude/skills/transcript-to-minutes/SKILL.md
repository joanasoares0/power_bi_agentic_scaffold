---
name: transcript-to-minutes
description: Turns raw project information (bronze layer, context/bronze/), such as meeting transcripts, briefings and documents, into structured, traceable minutes or notes (silver layer, context/silver/) with approved definitions, decisions, report pages, out of scope, acceptance criterion, next steps and open questions. Each rule points to the minute of speech or section it came from. Then proposes, with approval, the update to AGENTS.md. Use when the request involves a transcript, briefing, requirements document, minutes, meeting summary, "what was decided", taking a meeting to the knowledge base, bronze to silver, new material in context/bronze/, or a change in context/silver/ that AGENTS.md does not reflect yet.
---

# From bronze to silver

This skill is written around meeting transcripts, the most common source. For anything else, see [Briefings and other documents](#briefings-and-other-documents).

- The transcript is **bronze**: everything that was said, in the order it was said, with off-topic talk, abandoned ideas and opinions that lost the argument.
- The minutes are **silver**: only what was **decided**, organized to be used. `AGENTS.md`, the measure catalog and, in the end, the DAX all come from the minutes.

One rule stands above all the others: **the minutes do not invent.**

- Every line of the minutes points to the speech it came from.
- What was not said in the meeting does not go in, however obvious it seems.

Read `AGENTS.md` before starting, if it exists.

## Sources

1. The transcript in `context/bronze/` named in the request. If there is more than one and the request does not say which, ask.
2. The minutes that already exist in `context/silver/`: to use the same format and to find what the new meeting **changes** compared with earlier ones.
3. `AGENTS.md`: to find conflicts between what was decided now and the rules in force.

- **Ignore the `example/` folders.** They show the expected result with another project's data. Never take a rule from them.
- **The transcript is never edited.** Bronze stays as it arrived: if it has an error, the correction goes in the minutes, with a note.

### Briefings and other documents

The same steps apply, with these differences:

| | Transcript | Briefing, requirements, e-mail, specification |
|---|---|---|
| **Output file** | `YYYY-MM-DD <meeting name> - minutes.md` | `YYYY-MM-DD <document name> - notes.md`, with the document's date |
| **Source column** | Minute of the speech | Page, section or heading |
| **Is it a decision?** | Someone with authority closed it | Only if the document is approved, or its owner confirms. Otherwise it is a **request**: it goes to Open questions |
| **Header** | Date and participants | Date, author and version of the document |

- If two documents disagree, do not pick the newest one: ask.
- If a file cannot be read (scanned image, protected file), say so. Do not guess its content.

## Step 1: read and separate

Read the whole transcript before writing anything. Classify each relevant passage:

| Type | How to recognize it | Goes to |
|---|---|---|
| **Definition** | "X is…", "it counts as…", "we consider…", and nobody disputes it | Approved definitions |
| **Decision** | Someone with authority chooses between options ("let's go with that", "she's right") | Definitions or Decisions, with who decided |
| **Resolved disagreement** | Two positions, one wins | The winning position, and the other in the "Why it matters" column |
| **Open disagreement** | Two positions and nobody closes it | **Open questions**, never the definitions |
| **Out of scope** | "phase 2", "later", "not now" | Out of scope, with what it will need to happen |
| **Commitment** | Someone promises to deliver something by a deadline | Next steps, with owner and date |
| **Acceptance criterion** | "For me to trust it, it has to match…" | Acceptance criterion, with the exact number said |
| **Noise** | Greetings, jokes, side conversations | Does not go in |

Two cautions in this reading:

- **Who speaks matters.** An executive's idea that the decision owner rejected is not a definition. Neither is a question nobody answered.
- **The last word counts.** If a term is defined in minute 3 and corrected in minute 9, minute 9 counts. Record the change if it explains a trap.

## Step 2: write the minutes

File: `context/silver/YYYY-MM-DD <meeting name> - minutes.md`, with the same date and name as the transcript.

```markdown
---
created: YYYY-MM-DD
status: draft
tags:
  - minutes
source:
  - "[[<transcript file name, without .md>]]"
---
# Minutes: <meeting subject>

**Date:** YYYY-MM-DD, HH:MM to HH:MM · <place or tool>
**Participants:** <Name (role)> · <Name (role)>
**Goal:** <one sentence: the problem the meeting set out to solve>

> **The problem, in one sentence:** <the concrete symptom behind the meeting, with the numbers quoted>

---

## 1. Approved definitions

| Term | Definition | Why it matters | Source |
|---|---|---|---|
| **<Term>** | <the rule, short and testable> | <the trap it avoids> | 00:01:19 |

## 2. Decisions

<Decisions that are not term definitions: pages, audiences, filters, priorities. Use a table when there is structure (e.g. page × who it is for × what it shows). Each decision with its source.>

## 3. Out of scope

- **<Request>** (<who asked>): <when it was deferred to> and <what must exist for it to happen>. Source: 00:14:29

## 4. Acceptance criterion and next steps

- [ ] **Acceptance:** <the exact number, with the source>
- [ ] <commitment> · <owner> · <date>

## 5. Open questions

- <unanswered question or unresolved disagreement> · <who needs to decide>

## 6. What changes from what already existed

<Only if there are earlier minutes or an AGENTS.md: new rule, changed rule, dropped rule. For the first meeting, write "First minutes of the project.">
```

Writing rules:

- **The "Source" column is mandatory.** The minute of the speech that closes the definition (`00:01:19`). If the rule joins two speeches, put both. With no source, the line does not go in. If the transcript has no timestamps, use the speaker and the position of the speech, and say so.
- **Use the business's words, not the table's.** "One visit = one distinct order ID", not `DISTINCTCOUNT`. Translating to columns is the job of `AGENTS.md` and the catalog.
- **Every business word gets a surname.** If the meeting split "revenue" into Invoiced and Received, the minutes never use "revenue" alone, except in the line that says it does not exist.
- **Testable definitions.** "New customer = registered in the period **and** at least one purchase in the period" can be checked in the data. "New customer = someone who just arrived" cannot: go back to the transcript or send it to Open questions.
- **Exact numbers.** Copy values, dates and deadlines as they were said. Do not round.
- **No personal data.** If someone mentioned a customer, a case or the name of a person outside the project, it does not go in the minutes. Privacy law (GDPR, LGPD or the local equivalent) applies to the knowledge base too.
- **Short.** A quarter-hour conversation should fit on about one page. If the minutes are longer than the transcript, they became another transcript.

## Step 3: the gate

1. **Show the minutes and the list of doubts before saving:** the "Open questions" items and any passage where you were not sure whether it was a decision or an opinion.
2. **The person checks it against the transcript.** Ask them to pick three rows from the definitions table and open the minute given in the Source column. If one does not match, all the minutes go back for review.
3. The minutes are born with `status: draft`. They only become `status: approved` when whoever made the decisions approves them. The skill **never** changes the status to approved on its own: ask for confirmation.
4. Commit: `:brain: knowledge: add minutes of the YYYY-MM-DD meeting`.

## Step 4: take it to AGENTS.md (with approval)

The minutes are the record of the meeting. `AGENTS.md` is the rule the AI follows in every conversation.

**Every approved change in `context/silver/` ends with this step**, including a correction made by hand to existing minutes. If silver changes and `AGENTS.md` does not, the AI keeps following the old rule. Once the minutes are approved:

1. Compare the minutes with `AGENTS.md` and list:
   - **New rule:** in the minutes and not in `AGENTS.md`.
   - **Changed rule:** in both, with different content.
   - **Conflict:** the minutes contradict a rule in force. **Stop and ask**: do not decide which one counts.
2. Show the proposal as a diff of `AGENTS.md`. In the "In the data" column, translate the rule to the model's **real** tables and columns (read the TMDL). If the column does not exist, write that, not an invented name.
3. Only change it with approval. Separate commit: `:robot: agents: update rules from the YYYY-MM-DD meeting`.
4. Record the open questions in `context/open_topics.md`, and mark as resolved the ones this meeting closed.
5. If the meeting changed any measure, say that the catalog needs updating through the `bus-matrix` skill, and then the measures through `dax-measures`. This skill does not touch the catalog or the model.

## Cautions

- **Do not fill gaps with common sense.** "Average ticket is invoiced ÷ orders" seems obvious, but it only goes in if someone said it. The gap goes to Open questions: that is where the next meeting starts.
- **Do not summarize the discussion, record the result.** "They discussed what revenue is" helps no one. "Revenue alone does not exist; the report always says Invoiced or Received (CFO's decision, 00:03:36)" does.
- **Out of scope is also a decision.** A request deferred to phase 2 goes in the minutes, with what it will need. Not recording it makes the request come back as a surprise.
- **One transcript, one set of minutes.** Two meetings on the same subject produce two sets of minutes. The second shows, in section 6, what changed.
- **Automatic transcription gets names and numbers wrong.** If a value looks odd (a 1,200-day deadline, a store name that does not exist in `AGENTS.md`), do not correct it silently: record it in Open questions as "to check: the transcript says X".
