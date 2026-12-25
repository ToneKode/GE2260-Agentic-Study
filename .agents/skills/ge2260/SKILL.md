---
name: ge2260
description: Run a GE2260 Chapter 3 study burst, import a private formula map, resume or review progress.
---

# One burst at a time

Use `python3 tools/study.py --state "<student-folder>"` as the command prefix. The default is a sibling `my-study` folder. Use a different explicit path for each demo. Reuse existing plans. No invented slash commands.

1. On first use, identify the designated private checkout and the student's own GitHub OWNER/NAME. Run `init --repo OWNER/NAME --days 14 --minutes 15`, adapting to the student's schedule. Each study day has three bursts. For explicit demo only, use `init --local` outside Git and append `--demo` to next and grade.
2. For course mode, follow `docs/import.md`. Wait for student verification before import. Sync after setup. Skip setup on resume.
3. Run `next`. If complete, run `review`. Otherwise ask just the current question in natural language. Keep its id. Hide the number of the formula, answer and timeline until the attempt. If recent pin errors recur, ask for the student's payment dates first. For amount errors, request the unrounded expression. Let them solve independently.
4. Get both the ordinary formula landing tick and amount. Accept equivalent reasoning, explain the requested convention and let the student state the equivalent pin before grading. Run `grade ID --pin T --amount N` with decimal digits, no currency separators. Use the returned errors as observations. Ask before inferring why. Never change old attempts.
5. After every private grade run `sync --repo OWNER/NAME`. Report the returned status. On failure keep the session open, fix the cause and retry sync before advancing. Never stage imports. For demo report local only.
6. Debrief with Plot → Pin → Hop, the verified sheet anchor when available, full precision until final rounding, and one correction. Use `timeline ID` redirected to a private, temporary HTML artifact outside both repos. If HTML preview is unavailable, show a compact payment-date table. Wait for "next" or "resume" to advance. A fresh conversation reruns `next`.
7. On review, use `review`. Discuss observed errors and successes without implying proficiency from a single answer. For other chapters, say the pilot covers only Chapter 3.
