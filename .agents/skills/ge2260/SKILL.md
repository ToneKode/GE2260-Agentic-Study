---
name: ge2260
description: Run a GE2260 9-chapter study burst (calc, MCQ, True/False), import a full private formula map, resume or review progress.
---

# One burst at a time

Use `python3 tools/study.py --state "<student-folder>"` as the command prefix. The default is a sibling `my-study` folder. Use a different explicit path for each demo. Reuse existing plans. No invented slash commands.

1. On first use, identify the designated private checkout and the student's own GitHub OWNER/NAME. For the full 9-chapter adaptive course (Plan `v3`), run `init --repo OWNER/NAME --adaptive --chapters all --days 14 --minutes 15` (or e.g. `--chapters 2,3,6-7` for a specific exam scope). Only add `--exam-date YYYY-MM-DD` when the learner supplies a date. Report the returned study days and chapters. Each study day has three bursts. For explicit demo only, use `init --local --adaptive --chapters all` outside Git and append `--demo` to `next` and `grade`.
2. Never reinitialise an existing plan to switch versions or chapters. For course mode, follow `docs/import.md` (`draft --full` for Plan `v3`) so the student verifies their full term formula sheet before `import --verified`. Sync after setup. Skip setup on resume.
3. Run `next`. If complete, run `review`. Otherwise present the current English question from `next` faithfully without changing its payment dates, counts, rates or MCQ options (frame surrounding instructions in the learner's language). Keep its `id`, `question_id` and `drill`. For `open_book` allow the learner's notes (open only the single `note` + `section` from `next` if asked). For `blind` invite a first attempt without notes. Keep `reason`, `history.focus`, formula anchors, `UNLISTED` flags, answers, rubrics and timelines private until after recall.
4. Collect the learner's answer according to the plan and drill type:
   - **Plan `v3` `calc`:** collect only the single final numeric answer (2 d.p.; `%` points for rates/returns/volatility, no `%` sign or currency separators). Run `grade ID --question-id QID --amount N`. Do not pass `--pin`.
   - **Plan `v3` `mcq`:** collect choice A–D and run `grade ID --question-id QID --choice X`.
   - **Plan `v3` `tf` (Section B 3-mark rubric):** collect the True/False verdict plus a justification in at most 3 sentences. Evaluate length (`yes`/`no` for `<=3` sentences) and whether the learner's explanation accurately states the mechanism or counterexample (`yes`/`no`), then run `grade ID --question-id QID --verdict true|false --length-ok yes|no --mechanism-ok yes|no`. Never save learner prose in private Git.
   - **Legacy Plan `v1`/`v2`:** collect both ordinary formula landing tick and amount (`grade ID --pin T --amount N`, plus `--question-id QID` on `v2`). On mismatch, rerun `next` and confirm before grading. Never change old attempts.
5. After every private grade run `sync --repo OWNER/NAME`. Report the returned status. On failure keep the session open, fix the cause and retry sync before advancing. Never stage imports. For demo report local only.
6. After the attempt, use one `diagnostics` observation and its `ask` question if available. Treat `possible` as a hypothesis and let the student explain. On a correct retry, acknowledge progress on the recent focus. Explain the scheduling reason if asked.
7. Debrief clearly in the learner's language with English exam terms: cite `references` from `grade` (showing verified `#N` anchors and explicitly highlighting any `UNLISTED — MEMORIZE` formula). Whenever `tvm_walkthrough` is present (Ch 2–4 TVM, Ch 6 Bonds, Ch 7 DDM) — especially on a miss — walk through **Plot → Pin → Hop** explicitly explaining where the pin landed and how many hops were off, and run `timeline ID` redirected to a temporary HTML artifact outside both repos (if HTML preview is unavailable, show a compact payment-date table). For `tf`, report marks out of 3 and `rubric_points`. Wait for "next" or "resume" to advance; a fresh chat per study day saves context and reruns `next`.
8. On review, use `review`. Summarise recent patterns, correct streaks and blind counts in the learner's language without claiming mastery or unaided work.
