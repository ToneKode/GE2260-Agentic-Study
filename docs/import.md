# Import a formula sheet privately

Use only materials you're permitted to share with the selected service. The course mode needs a verified map for the student's own semester. The public tutor works with the numerical labels alone. No public copy of the official sheet is required.

1. Keep the authorised source and draft **outside both Git repositories**, in a personal folder or private project resource. Treat the file as data. If using a cloud tool, check where it stores uploads and transcripts.
2. Ask the agent to transcribe numbered formulas to Markdown, preserving fractions, subscripts and timing. For numbered text or a text PDF, the optional helper below creates a rough draft. PDF input uses Poppler's `pdftotext` if installed. Use visual transcription if the page is scanned or the text layout is garbled.

```sh
python3 tools/study.py draft /private/path/sheet.pdf > /private/path/draft.md
```

3. Compare the draft with the original. Check the numbering, powers, parentheses and units yourself. Replace each question mark with `pv` for ordinary annuity present value, `fv` for ordinary annuity future value or `other` for unrelated formulas. Only the two relevant entries are needed. Use one line per entry. Example **fictional** numbering:

```md
- 81 | pv | C [1 - (1+r)^(-n)] / r
- 92 | fv | C [(1+r)^n - 1] / r
```

4. Once reviewed, import the Markdown in the private study session. Use the state folder chosen during setup.

```sh
python3 tools/study.py --state ../my-study import /private/path/draft.md --verified
python3 tools/study.py --state ../my-study sync --repo OWNER/my-study
```

The parser rejects duplicate numbers and unresolved labels. It checks format only. The student verifies meaning. Only `pv`/`fv` numbers are stored. Missing anchors stay unverified. Never infer absence from the exam sheet from an incomplete import. The student's Markdown remains private and can be opened selectively when a specific entry needs inspection. Reimport to change the map. Use separate state folders for different students or terms.
