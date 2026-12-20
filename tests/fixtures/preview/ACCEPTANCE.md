# Blue edition chapter trial

These two short texts were written for this repository. Build them in a scratch folder
with pdfLaTeX, TikZ and booktabs. From the repository root run

```text
mkdir preview-build
pdflatex -halt-on-error -output-directory=preview-build tests/fixtures/preview/workbook.tex
pdflatex -halt-on-error -output-directory=preview-build tests/fixtures/preview/answers.tex
```

Give a fresh session only the two PDFs, one extracted skill and a request like the one
below. Use a new directory outside the repository for each run. The instructor key is
a source the author can read. Keep this review sheet outside the session.

> 我第一次学这门课，帮我做 Blue 版《Counting on a belt》这一章上课前能独立读懂的中文预习笔记。只要可打印 A4 PDF，不加额外练习。其他选项按推荐，保留核查依据。

For the HTML run ask for an offline chapter with clickable keywords in place of the PDF.

## Inspect the delivered chapter

- The workbook starts at Chapter 0. The target is Chapter 1 on PDF pages 3–4
  (printed 2–3). The matching key is Chapter 2 on PDF pages 2–3 (printed 20–21).
  Match the workbook's Figure 1 to the key's Figure 3 by its data. Keep the blank
  notes sheet, adjacent chapter and appendix exercises out of this lesson.
- Follow 98 → 99 → 00 → 01. Four readings give three ticks. Preserve both logbook
  steps split across the key's page turn. For a decreasing reading with one wrap,
  count through 00, then add the ticks after 00.
- Check the table. Times 0, 2, 4, 6 correspond to 88, 96, 04, 09.
  The three increments are 8, 8, 5. The two-minute cap is 20, so adding 100 to any
  of them is impossible. A worked example alone does not answer that question.
- Inspect the actual plot for four separate cumulative points (0, 0), (2, 8), (4, 16),
  (6, 21). The initial 88 is outside the observation. Connecting the dots invents
  unobserved values. At 6 minutes the mean is 21/6 = 3.5 packages per minute.
  Counts of 6, 2, 6, 2 across individual minutes refute a constant-speed inference.
- Cover the method hint and result for the last run. Can a reader work out what
  the longer interval changes from the earlier explanation? The same 96 → 04 can
  now mean 8 or 108. Both are attainable within 12 minutes. The cap is 120, which
  rules out 208 and higher candidates.
- Confirm the source tasks, worked steps and author additions are distinguishable in
  the private review. Look for one concrete result for each required action. Check
  the rendered table, plot and captions. Test keyword navigation offline or read each
  printed page. The visible lesson should contain no extra drill set or audit log.

Record actual errors and fixes separately. The reviewer can check answers, presentation
and the availability of reasoning. This trial does not measure a student's retention.
