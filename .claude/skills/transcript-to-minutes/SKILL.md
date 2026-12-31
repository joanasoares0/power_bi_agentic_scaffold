---
name: transcript-to-minutes
description: Extracts what was really decided from raw project material in context/bronze/ (meeting transcripts, briefings, e-mails, requirement documents) and writes it as short minutes in context/silver/, with the source of every rule, the open questions and the acceptance criterion. After approval, proposes the matching change to AGENTS.md. Use for a new transcript or document, "write the minutes", "what did we decide", "summarize this meeting", going from bronze to silver, or when context/silver/ changed and AGENTS.md did not.
---

# From bronze to silver

A meeting produces an hour of talk and perhaps ten rules. This skill finds the ten rules, says where each one was said, and leaves everything else in bronze.

**The test for every line you write: can someone open the source and find it there?** If not, the line does not go in. It does not matter how reasonable it sounds.

| Layer | Contains | Who changes it |
|---|---|---|
| `context/bronze/` | The material as it arrived, mistakes included | Nobody |
| `context/silver/` | What was agreed, short and organized | This skill, with approval |
| `AGENTS.md` | The rules in force, translated to the model | This skill proposes, a person approves |

## Prepare

1. **Find the file.** If the request does not say which, and there are several, ask.
2. **Read what already exists:** earlier minutes and `AGENTS.md`. You need them to notice what changes.
3. **Skip the `example/` folders.** They belong to an invented company.
4. **If a file cannot be read** (scanned, protected, cut in the middle), say it. Do not reconstruct it.

## 1. Read everything, then sort it

People change their minds during a meeting. So read to the end before writing, and then ask three questions about each relevant passage.

**Was it settled?**

| What happened | Goes to |
|---|---|
| Someone explained a term and everyone went on with it | Terms |
| People disagreed, and whoever can decide did | Terms or decisions. Mention the version that lost, if someone could bring it back |
| People disagreed and changed the subject | Still open |
| A question got no answer, or "ask someone else" | Still open |
| "Later", "next year", "not now" | Not in this version, with what is missing for it |
| "I'll send it on Friday" | Next steps, with name and date |
| "I'll believe it when it shows this number" | How we know it is right, with the exact number |

**Who said it?** A suggestion from someone who cannot decide it is not a decision, even without objections. If it is not clear who decides, that is an open question too.

**Was it the last time?** When a rule is corrected later in the meeting, the later version counts. Cite both moments if the first one might confuse someone.

Leave out greetings, jokes and side subjects.

## 2. Write the minutes

Same date and name as the source: `context/silver/YYYY-MM-DD <name> - minutes.md`. For a finished one, see `context/silver/example/`.

```markdown
---
created: <today>
status: draft
tags:
  - minutes
source:
  - "[[<source file, without .md>]]"
---
# Minutes: <subject>

**Meeting:** <date, start and end> · <where>
**Present:** <name (role)> · <name (role)>
**Why we met:** <the problem, with the numbers that were mentioned>

## 1. What each term means

| Term | Rule | Without it | Said at |
|---|---|---|---|
| **<term>** | <short, and possible to check in the data> | <the mistake it prevents> | <00:00:00> |

## 2. Other decisions

<Pages and their readers, filters, access, priorities. Each one with its source.>

## 3. Not in this version

- **<request>** (<who asked>): <until when, and what it needs>. <source>

## 4. How we know it is right, and what comes next

- [ ] **The model is right when** <measure and period> = **<exact number>**. <source>
- [ ] <task> · <who> · <date>. <source>

## 5. Still open

- **<question>** · <who can answer>. <source>

## 6. Changes to earlier rules

<New, changed and dropped rules, compared with the earlier minutes and AGENTS.md. Or: "None: these are the first minutes of the project.">
```

How to write it:

| Do | Instead of |
|---|---|
| A rule that data can confirm: "came at least once in the last 90 days" | "comes regularly" |
| Their words: "a visit" | The formula: `DISTINCTCOUNT ( ... )`. That belongs in `AGENTS.md` |
| The full name each time: "Invoiced Revenue" | "Revenue", when the meeting separated two kinds |
| The number as it was said: 6,318,402.17 | "about 6.3 million" |
| The outcome: "Refunded tickets are not sales" | The discussion: "They talked about refunds" |

- **No source, no line.** No times in the transcript? Use who spoke and roughly where, and say so at the top.
- **A number or name that looks wrong** is probably the transcription. Do not repair it: put it under "Still open", as "the transcript says 1,200 days, please confirm".
- **Personal data stays out:** no customer, patient or employee who came up as a case.
- **One meeting, one file,** even when two meetings are about the same subject. Section 6 connects them.
- **One or two pages.** Longer than that, you are copying the conversation.

### When it is not a meeting

| | Briefing, e-mail, requirements document |
|---|---|
| **File name** | `YYYY-MM-DD <document> - notes.md`, with the date of the document |
| **Source** | Page or section, in place of the time |
| **At the top** | Author, date and version, in place of who was present |
| **Is it decided?** | Only if the document was approved or its owner confirms it. If not, it is a request: "Still open" |

Two documents that contradict each other are a question. The newest is not always the right one.

## 3. Get it approved

1. Before saving, show the minutes, the open questions, and any line where you hesitated between decision and opinion.
2. Ask the person to pick three rules at random and check them in the source. **If one is wrong, review all of them.**
3. Save it with `status: draft`. It becomes `approved` when whoever decided says so. Never change it by yourself.
4. Suggest the commit: `:brain: knowledge: add minutes of the YYYY-MM-DD meeting`.

## 4. Bring AGENTS.md up to date

The agent follows `AGENTS.md`, not the minutes. **Every approved change in silver ends here**, including one made by hand. If not, the old rule stays in force.

1. Compare the two:

   | Found | Do |
   |---|---|
   | A rule that is only in the minutes | Propose adding it |
   | A rule that is different, and the minutes say it changed | Propose the change |
   | A contradiction that nobody mentioned in the meeting | **Stop and ask** which one is valid |

2. Fill in the column "In the data" with real tables and columns, read from the model. If one does not exist, write that it does not exist.
3. Show the difference and wait. It gets its own commit: `:robot: agents: update rules from the YYYY-MM-DD meeting`.
4. Update `context/open_topics.md`: add the new questions and close the ones that were answered.
5. If a measure is affected, say so. The next steps are `bus-matrix` and then `dax-measures`: this skill does not change the catalog or the model.
