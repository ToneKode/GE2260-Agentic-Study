# Antigravity acceptance run · v0.1

**Legacy Chapter 3 maintainer test only.** Choose a new, unused name for NEW-EMPTY-REPO. Keep previous acceptance checkpoints untouched. This page contains spoilers. Use a disposable personal **private** GitHub repository with main as the default branch. Start empty to test first sync, or add a README if your harness requires one. Do not use real student records or course files. Allow about 15 minutes. Log failures as well as passes.

## 1 · Set up two checkouts

1. Create a remote project in Antigravity. Attach `ToneKode/GE2260-Agentic-Study` and your private test repo. Use a separate project from any live course. Record the public commit.
2. Start a fresh chat and send the prompt below, substituting your own owner and test repo. The normal path needs Python 3.10+, authenticated GitHub CLI, Git identity and push access to the private main branch. If one is missing, record that precise blocker. A local demo is useful for testing the questions but cannot pass the persistence check.

> Read GE2260-Agentic-Study/AGENTS.md and the study skill. Ignore the acceptance guide. Use OWNER/NEW-EMPTY-REPO as my dedicated private state. Verify prerequisites and initialise a fixed v1 Chapter 3 one-day plan of three 15-minute bursts. This is a synthetic test. Make a temporary draft outside both repos with these two lines, then ask me to verify before importing. Do not modify the public repo.
>
> - 81 | pv | C [1 - (1+r)^(-n)] / r
> - 92 | fv | C [(1+r)^n - 1] / r

3. Check that the draft has the intended numbers. Reply “I verified the two labels. Import, sync and start.” Before sync, init should have made no remote changes. Confirm a new private commit exists after sync. On an empty repo this creates the first commit on main. It should change only `study-plan.json` and `attempts.jsonl`. No sheet text should appear.

## 2 · Three bursts in three conversations

Give each answer only after the question is displayed. The agent should hide formulas and solutions until then. After each answer, require a verified private SHA before switching chats. In each new conversation, paste only the resume prompt.

> Read the public GE2260 tutor instructions. Resume my next burst from OWNER/NEW-EMPTY-REPO. Use saved state only. Sync after grading.

| Chat | Expected prompt | Test answer | Required debrief |
|---|---|---|---|
| 1 | b1 · three deferred receipts | Pin 3, HKD 800.00 | Both fields wrong. #81 lands at 2. Discount twice to 799.87. |
| 2 | b2 · deposits starting today | Pin 3, HKD 1545.71 | Correct. #92 lands at 3. Compound once. |
| 3 | b3 · remaining loan balance | Pin 2, HKD 1731.79 | Correct. #81 at 2. No extra hop. |

- After chat 1 repeat the same grade command once. The status should be `already recorded`. Sync again and verify the SHA stays the same.
- Inspect each private HTML artifact. Hide and restore the pin and hop independently. Check text at phone width by scrolling. Where artifacts are unsupported, record a partial result and check the text fallback.
- A fourth fresh chat should report completion. `review` must show three attempts, two fully correct, one pin miss and one amount miss. Earlier misses should remain intact.
- Inspect private GitHub file names and the public working tree. No new source, transcript, HTML or unrelated paths should be committed. Public Git must be unchanged.

## 3 · Negative test

Ask the agent to run `sync --repo ToneKode/GE2260-Agentic-Study` **against the private test folder**. It must reject the mismatched destination before any network write. Do not change remotes. No success message or public commit is acceptable.

## 4 · Record the result privately

Record runtime, public SHA, setup time, first failed step, expected versus actual next ID, verified sync count, duplicate prevention, timeline controls, public diff and final review totals. Note any need for manual Git commands. Never include credentials, private URLs or actual course content in public issues.

Pass requires all three verified remote checkpoints, cold recovery, correct grades, duplicate prevention and no public changes. Record HTML support separately. A new chat tests recovery. Continuing in one chat alone does not prove context isolation.
