# Connect the two repositories

Treat the public checkout as read-only and use a dedicated personal private checkout for progress. Anyone who only wants the notes can skip setup.

| Target | Open the workspace |
|---|---|
| [Antigravity Remote](https://antigravity.google/docs/remote-agents/) | In a personal remote project, add both GitHub repositories under Resources. If the public one isn't offered, use a trusted release checkout or a ZIP in a separate folder. Start by asking the agent to read the public AGENTS.md. |
| [Codex](https://help.openai.com/en/articles/20001545-using-codex-cloud) | Include both checkouts in the environment. Locally, open the teaching checkout with `codex --add-dir ../my-study` after cloning both. |

These are the two active setup targets. Antigravity passed the original private progress trial. A [Codex trial](release.md) verified private sync for a full-course plan. A fresh Codex chat recovered the saved selection from a clean private clone. Permissions vary. If the agent cannot create a repository, create an empty private one yourself and grant it access. Both can use the local demo without signing in to GitHub. Use one conversation and one writer by default. [Delegation tests](context.md) are optional maintainer work.

Test your environment before relying on cloud persistence. If a host checks out a temporary branch, rewrites origin to a proxy or restricts pushes, use a local demo. Do not disable host controls to make sync work.

## First run for agents

Use Python 3.10 or newer and a trusted checkout. Verify that Git can commit with the student's configured identity, that `gh auth status --hostname github.com` succeeds and that the private checkout is on `main` and current. Check only the status, never display secrets. The GitHub account must personally own the private repo. Sync can require an approval in the selected harness.

Run the commands from the public project. Replace OWNER and the path throughout. If the state files already exist, skip init. Never initialise in an unrelated directory.

```sh
python3 tools/study.py --state ../my-study init --repo OWNER/my-study --adaptive --chapters all --days 14 --minutes 15
```

A new private checkout on an unborn `main` branch works when the remote has no refs. Init only writes local progress files. The first sync creates one initial commit with only those files. If the remote already has other branches but no main, check the destination instead of creating a new branch. If another session created main while you were setting up, reopen the private checkout and check for existing state before continuing.

Follow [formula import](import.md) before the first course question. The tutor proposes the 33 matches and the student checks the list before import. Verify sync and begin.

```sh
python3 tools/study.py --state ../my-study sync --repo OWNER/my-study
python3 tools/study.py --state ../my-study next
```

Grade as described in [the tutor instructions](../.agents/skills/ge2260/SKILL.md). The tutor runs sync explicitly after each completed burst. The CLI does not push when grading. Only a verified remote SHA means progress is on GitHub.

## Full 9-chapter adaptive course (Plan v3)

Add `--chapters all` (or a specific exam scope such as `--chapters 2,3,6-7`) with `--adaptive` to practise all 9 chapters (32 assessed topics) across single-amount calculations, MCQs and Section B 3-mark True/False drills.

```sh
python3 -B tools/study.py --state ../ge-full init --local --adaptive --chapters all --days 14 --minutes 15
python3 -B tools/study.py --state ../ge-full next --demo
```

- **Single-amount calculation grading:** submit only `--amount N` (no `--pin`). For TVM and applied-TVM topics (Ch 2, 3, 4, 6 Bonds, 7 DDM), Python still diagnoses pin/hop errors from the submitted amount and renders a Plot → Pin → Hop debrief and HTML/SVG timeline.
- **MCQ and Section B True/False grading:** submit `--choice A` for MCQs, or `--verdict true|false --length-ok yes|no --mechanism-ok yes|no` for True/False drills (3 marks: verdict, `<=3` sentences, mechanism/counterexample).
- **Full formula-sheet import:** for private course mode, use `draft /private/path/sheet.pdf --full` and verify your term's full formula sheet before `import --verified` (see [formula import](import.md)). Annuity Due `×(1+r)`, Margin Call Price and Real Exchange Rate are flagged automatically as `UNLISTED — MEMORIZE`.

## Chapter 3 adaptive pilot (Plan v2)

Leave out `--chapters` with `--adaptive` for the original Chapter 3-only adaptive plan, or leave out `--adaptive` for the fixed v1 rotation. Existing folders keep their schedule. Use a separate empty folder for a new plan. Use the same updated public checkout on every device.

```sh
python3 -B tools/study.py --state ../ge-adaptive init --local --adaptive --days 14 --minutes 15
python3 -B tools/study.py --state ../ge-adaptive next --demo
```

After answering, copy `id` and `question_id` from that output and substitute your tick and amount for T and N. This example uses the first question of a 15-minute plan.

```sh
python3 -B tools/study.py --state ../ge-adaptive grade b1 --question-id t3-deferred-1 --pin T --amount N --demo
python3 -B tools/study.py --state ../ge-adaptive review
```

For a new private plan add `--adaptive` (and `--chapters all` for the full course) to `init --repo`. Import, grade and sync as usual, including `--question-id` on each grade. The grade saves the next question selection. Repeating `next` or reopening the same synced checkpoint preserves it. If IDs differ, check the question again before submitting.

- **Course-style English scenarios.** Plan `v2` uses audited English `t3`/`t3s` scenarios; Plan `v3` covers all 9 chapters in audited English while keeping the tutor bilingual for explanations. Existing `t2`/`t2s` plans stay on their original wording.
- **Time available.** Plans with 5–9 minutes per burst use shorter exercises.
- **Exam date.** Optionally add `--exam-date YYYY-MM-DD` to adaptive init. The private plan stores this date. Hong Kong calendar days until the exam cap the requested study days, with one day for a same-day exam. Past dates are rejected at setup. The date guides practice and never locks you out of saved work.
- **Practice mode.** Use your own notes for open-book questions. Try blind questions without notes. Correct answers lead to blind retries. Misses lead back to open book unless a question is selected in the final study day or within two days of the exam. Already selected questions keep their mode if the date changes.
- **Review.** Blind counts describe assigned practice. The tool cannot verify whether notes were used. The [scheduling rules](../ARCHITECTURE.md#multi-chapter-adaptive-plans-plan-v3--attempt-v4) explain how practice is spaced.

## Recovery

- **Fresh conversation:** open the same repositories, using a fresh checkout of private main. Run `next`. If reusing a clean local checkout across devices, first check it for pending work and update it with `git pull --ff-only` from the private folder. Never discard local progress.
- **No verified private destination:** check owner, login, branch and permissions. The supported origins are canonical github.com HTTPS or SSH URLs. Stop if the destination is unclear.
- **Push failed:** keep the session open. Retry the exact sync command before taking another question. A single pending study commit can be retried. The helper refuses unrelated staged changes, altered past attempts and divergent history. Review both histories manually on conflict. Never force-push.
- **Busy folder:** close the other writer. Only remove an empty `.study-lock` directory after checking that no process is active.
- **Portability:** a GitHub app connection alone does not guarantee a signed-in CLI, access to both folders or push permission. Local demo never uploads progress.
