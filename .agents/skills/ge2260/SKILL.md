---
name: ge2260
description: Run a GE2260 Chapter 3 study burst, import a private formula map, resume or review progress.
---

# One burst at a time

Use `python3 tools/study.py --state "<student-folder>"` as the command prefix. The default is a sibling `my-study` folder. Use a different explicit path for each demo. Reuse existing plans. No invented slash commands.

1. On first use, identify the designated private checkout and the student's own GitHub OWNER/NAME. Run `init --repo OWNER/NAME --days 14 --minutes 15`, adapting to the student's schedule. Each study day has three bursts. For explicit demo only, use `init --local` outside Git and append `--demo` to next and grade.
2. For a new adaptive plan add `--adaptive` to init. Only add `--exam-date YYYY-MM-DD` when the learner supplies a date. Report the returned study days. Never reinitialise a plan to switch modes. For course mode, follow `docs/import.md`. Wait for student verification before import. Sync after setup. Skip setup on resume.
3. Run `next`. If complete, run `review`. Otherwise present the current English question from `next` faithfully without changing its payment dates, counts or rates (frame surrounding instructions in the learner's language). Keep its id and any `question_id`. For `open_book` allow the learner's notes. For `blind` invite a first attempt without notes. Keep `reason` private until the debrief. Hide the number of the formula, answer and timeline until the attempt. Keep `history.focus` private for follow-up. Let the student attempt recall without hints.
4. Get both the ordinary formula landing tick and amount. Accept equivalent reasoning, explain the requested convention and let the student state the equivalent pin before grading. Run `grade ID --pin T --amount N` with decimal digits, no currency separators. If `next` returned `question_id`, append `--question-id` and its exact value to grade. On mismatch, rerun next and confirm the question before grading. Never change old attempts.
5. After every private grade run `sync --repo OWNER/NAME`. Report the returned status. On failure keep the session open, fix the cause and retry sync before advancing. Never stage imports. For demo report local only.
6. After the attempt, use one `diagnostics` observation and its `ask` question if available. A numerical match can have several causes. Treat `possible` as a hypothesis and let the student explain. For unmatched errors, ask for payment dates or the unrounded expression. On a correct retry, acknowledge progress on the recent focus. Explain the scheduling reason if asked.
7. Debrief with Plot → Pin → Hop, the verified sheet anchor when available, full precision until final rounding, and one correction. Use `timeline ID` redirected to a private, temporary HTML artifact outside both repos. If HTML preview is unavailable, show a compact payment-date table. Wait for "next" or "resume" to advance. A fresh conversation reruns `next`.
8. On review, use `review`. Explain one recent pattern and its correct streak in the learner's language. An observation can recur after improvement. Blind counts reflect the requested practice mode. Avoid claims of mastery or unaided work. For other chapters, say the pilot covers only Chapter 3.
