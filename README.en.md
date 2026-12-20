# Pre-Review Notes

[中文](./README.md) | **English**

Turn textbooks, slides, readings and exercises into standalone study notes. Choose **preview,
knowledge consolidation or exam revision**, then choose printable PDF or screen-friendly HTML.

**Preview the Chinese examples** · [One-page A4 handout (PDF)](./examples/regression/regression.pdf) · [Nine-section offline notes (HTML download guide)](./examples/regression/README.md)

This is an Agent Skill: instructions and supporting tools for an AI agent that can read files
and create artifacts. It is not a standalone application.

**Current version [v0.3.7](https://github.com/liquidtoy001/PRN/releases/tag/v0.3.7)**
Textbook previews check the edition and chapter title, then use the original examples to explain why a method fits and when a changed condition leads to a different conclusion. Both PDF and offline HTML support this workflow. [Release notes](docs/releases/v0.3.7.md)

The layout defaults to a course handout with a single reading column, bold headings,
displayed equations and lightly shaded table headers. Each worked subpart keeps its solution
nearby. HTML uses the same hierarchy with optional folded answers and a dark theme.

## Choose a purpose: which preset fits?

| Preset | Your situation | How the notes teach | Useful inputs |
|---|---|---|---|
| **Preview** | A new chapter, unfamiliar prerequisites, or preparation before class | Restore prerequisites, introduce concepts through a concrete problem and small examples, then connect the lesson and identify points to notice in class | Upcoming slides, lecture notes or assigned reading |
| **Knowledge consolidation** | You attended the lecture but understanding is fragmented; you remember a formula without knowing why; you want to relearn after a gap | Explain definitions, mechanisms, derivations and conditions, and use examples to connect related concepts | Studied slides, notes and exercises; optionally describe what confuses you |
| **Exam revision** | You want to follow an exam outline, apply knowledge to questions or build a standalone revision guide | Organise knowledge using actual assessment evidence, explain selected questions and subparts, and tailor answer wording to the response type | Course material plus any available past paper, syllabus or topic checklist; solutions or marking guides help when available |

For the same chapter on conditional probability, preview would establish events and what
"given" means; consolidation would connect conditional and joint probability and the derivation;
exam revision would also use supplied questions to explain how to interpret the task, set up
the calculation and explain the result.

**All presets retain the distinct knowledge, conditions, source examples and useful figures
within the agreed scope, with the same coverage and review requirements.** Preview introduces
prerequisites earlier. When time is limited, agree a smaller scope and identify deferred content.

Defaults and customisation:

- **Extra practice defaults to none.** Source exercises and selected past-paper questions
  still receive explanations. Quizzes, flashcards or folded HTML questions can be added.
- **Paper enrichment:** off for preview/exam; a reading list is recommended for consolidation.
  The confirmed setting controls execution. Request "paper enrichment off" to use only supplied material.
- **Code, source indexes and process explanations default to off in the body.** Explain lab
  mechanisms in the notes, retain necessary citations/figure attribution, and keep full mappings in companions.
- **Existing choices take precedence.** Changing purpose preserves your language, layout and
  practice choices. Explicitly request a reset when you want the new preset's defaults.

If unsure, describe your situation and the agent will recommend a preset alongside the other
choices. Slides alone can support exam-oriented study notes, but cannot establish exam
structure, question frequency or this year's emphasis.

## Choose an output: PDF or HTML

| Reading context | v0.3.7 package | Skill name |
|---|---|---|
| Printable PDF; optional Markdown / LaTeX | [pre-review-notes-v0.3.7.zip](https://github.com/liquidtoy001/PRN/releases/download/v0.3.7/pre-review-notes-v0.3.7.zip) | pre-review-notes |
| Offline HTML with keyword navigation and optional folded answers | [pre-review-notes-html-v0.3.7.zip](https://github.com/liquidtoy001/PRN/releases/download/v0.3.7/pre-review-notes-html-v0.3.7.zip) | pre-review-notes-html |

**All three presets work with either entry.** Preview can use PDF; exam revision can use HTML.
Install either package or both. When requesting both outputs, each keeps its own configuration
and artifacts.

Use the download links above, or select the appropriate ZIP under Assets on the
[v0.3.7 Release page](https://github.com/liquidtoy001/PRN/releases/tag/v0.3.7).
Follow the [beginner installation guide](./USAGE.md).
The `.sha256` file checks integrity; GitHub's automatic Source code download is the repository
archive. Neither is the named skill installation ZIP.

### Find a concept in an HTML note

All three presets recommend **sections and keywords**. Open the generated folder’s `index.html` in your browser.

1. Find **In this chapter** in the sidebar. On a phone, tap it to open the outline.
2. Select a term such as **least-squares slope**. Its entry stays selected and the matching heading or term in the text is highlighted in bold. The derivation or definition is right there. Use your browser’s Back button to return.
3. Clear **Show keywords** to see just the sections. To generate this simpler outline from the start, tell the agent “Use sections only for navigation.”

![In a Chinese regression note, the selected least-squares slope entry and its matching heading above the derivation](docs/images/html-keyword-navigation.png)

## Choose the scope and pace

| Choice | When it fits | What happens |
|---|---|---|
| **First chapter** (lightweight, default) | An initial trial or one bounded chapter | Complete the selected files/pages with full teaching depth |
| **Course in chapters** (full) | Building a maintainable set over time | Plan the course, then generate chapters incrementally with saved progress |
| **Time-limited revision** (exam-cram) | A known deadline and available study hours | Prioritise using evidence and prerequisite dependencies; state scope trade-offs and deferred content |

Purpose and pace are independent. Exam revision can start weeks ahead and proceed chapter by
chapter; preview can focus on the section you plan to study in one hour. Choosing exam revision
still allows a normal, systematic study pace.

## Start with a request you can copy

Attach your materials or provide their local directory. Replace the filenames, chapters and
page ranges below with the actual scope; no internal configuration keys need to be memorised.

**Preview · printed notes**

```text
Use pre-review-notes with the preview preset, English notes and PDF output.
This chapter is new to me. Start with [filename / chapter / page range].
Restore the prerequisites and explain concepts through examples while retaining the selected details and source exercises.
Show all settings and recommendations together for confirmation.
```

**With a textbook and a solutions manual**, try “Preview Chapter 2, Exponents and Logarithms, in the third edition. Use the solutions manual to check the examples. Skip the end-of-chapter drills.” You can give the chapter title without counting PDF pages. If two editions still match, the agent can show a distinguishing example and ask which one you meant.

**Knowledge consolidation · screen reading**

```text
Use pre-review-notes-html with the knowledge consolidation preset and English notes.
Start with [filename / chapter / page range]. I am confused about [concept or specific difficulty].
Explain mechanisms, derivations and connections between related concepts. Use sections and keywords for navigation. Deliver the entire offline HTML folder.
Show all settings and recommendations together for confirmation.
```

To add self-tests, append: "Add folded questions with answers initially closed."

**Exam revision · organised around course requirements**

```text
Use pre-review-notes with the exam revision preset, English explanations and PDF output.
Use my supplied syllabus, topic checklist or past papers to organise [chapter / scope].
Teach the knowledge needed for the selected questions and follow any evidenced assessment-language requirements.
Show the complete configuration together and use the recommendations for remaining settings.
```

For a time-limited plan, add the actual deadline and available study hours. Answer-language
snippets follow the question type and assessment requirements. Calculations and ordinary choice items retain reasoning
and results in the note language without an extra translation by default.

## What the first configuration exchange shows

The agent displays **every setting, alternative and recommendation** for the selected entry
in four visible groups:

1. **Core choices:** purpose, material scope, note language and deliverables.
2. **Learning options:** pace, depth, papers, practice and time.
3. **Layout and presentation:** paper size or HTML appearance and navigation, density, code, source displays and review.
4. **Exam settings:** organisational evidence and answer language, visible but inactive for other purposes.

Advanced options remain visible. Accept with "Use this preset and the other recommendations",
or change several together: "Papers off, A5, the rest as recommended" for PDF, or
"Dark theme and folded questions" for HTML. If your initial
request already delegates the remaining choices, the agent shows the resolved settings and
continues. Saved settings carry forward on resume. See the [complete Chinese intake examples](./examples/intake/README.md).

## What you receive

- **PDF entry:** the requested PDF and any selected editable sources. Check equations, figures
  and pagination before printing.
- **HTML entry:** a complete folder; open `index.html` and retain its images and other assets.
  Answers can be expanded when self-tests were selected.
- **Companion records and progress:** source mappings, coverage and review records that support
  continuation and later chapter revisions.

After drafting, the agent announces and performs a second pass over knowledge and questions,
then reads the whole chapter for prerequisite gaps and continuity. Corrections are rebuilt and
inspected; unresolved or unprocessed material is disclosed at delivery. Past papers are checked
for duplicates before question frequency is counted; copies count once, while variants and
uncertain cases are recorded separately.

The PDF entry also offers optional learning banks, Anki export and retests. Folded HTML
questions currently do not track mastery.

PDF generation needs a working typesetting environment. If a required tool is missing, the
agent should identify the missing step and describe what it actually produced.

## Examples and limits

The [regression examples](./examples/regression/README.md) use the same four observations. Follow the table in the PDF to calculate the slope and residual by hand. In the HTML notes, select “最小二乘斜率” to revisit the derivation, then expand question 3 to check your answer.

We tried both formats with the same original workbook and reviewed the reasoning, figures and tasks split across pages. The [validation record](docs/testing/v0.3.7.md) describes the test boundaries. Retention and independent transfer need separate evaluation with learners.

Keep private course materials local. Source slides are excluded from installation packages.
The [MIT License](./LICENSE) covers project code and original templates, not third-party material.

## Versions and development

The current version is **v0.3.7**. See [release notes and upgrade guidance](docs/releases/v0.3.7.md).
Use the same skill names when upgrading. Existing course progress remains readable.
Preserve old outputs and progress before using the new workflow for subsequent chapters.
Historical chapters are never automatically credited with passing the new review.

See the [development guide](./docs/development.md) for shared resources and packaging.
The [documentation index](./docs/README.md) lists test reports and release notes. See the
[changelog](./CHANGELOG.md) for version history.
