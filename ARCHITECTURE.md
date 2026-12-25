# GE2260 · Chapter 3 design

The public checkout contains deterministic Python, Markdown and no user data. An agent handles explanations and orchestrates commands. Each command runs from the teaching root with an explicit separate student path. The tutor never needs to read a whole attempt log into chat.

| Module | Boundary |
|---|---|
| `tools/study.py` | CLI, 3 bursts per study day, cold resume, bounded recent evidence, debrief |
| `tools/evidence.py` | Decimal comparisons, observation codes, follow-up questions and derived recovery trends |
| `tools/finance.py` | Decimal arithmetic, deterministic questions, independent cash-flow and closed-form results |
| `tools/sheet.py` | Draft extraction and reviewed number mapping. No stored source text |
| `tools/storage.py` | Plan validation, append-only event semantics, local locking and verified Git sync |
| `tools/timeline.py` | Post-attempt HTML/SVG with native controls, no network calls |

## State contract

The private checkout still has two progress files. `study-plan.json` version 1 fixes the exercise mapping, schedule, destination and reviewed anchor numbers. `attempts.jsonl` has one line per completed burst. Its length is the checkpoint. The examples below show a legacy attempt followed by a newly graded attempt.

```jsonl
{"errors":["pin"],"id":"b1"}
{"errors":["amount"],"evidence":["amount_at_subtotal"],"id":"b2","v":2}
```

A crash before grading regenerates the question. A crash after grading resumes at the next ID. Replays compare the recorded outcome, including ordered evidence on v2 rows. A conflict cannot replace a saved result. Earlier rows retain their exact bytes. Legacy attempts have no detailed evidence, even if replayed. Update every device before grading since older checkouts reject v2 rows.

## Observations and recovery

Python checks both fields before comparing wrong values with the [catalogue](tools/evidence.py). Pin matches use the first payment or the target. Amount matches use the subtotal, reversed time movement, one more or fewer payments at the end, or including the payment just made on a loan. Each comparison uses full Decimal precision until rounding to cents. Exclude alternatives that round to the correct amount. Keep all matching codes when alternatives coincide. A wrong answer can also have no matches.

Each v2 row has only an ID, error tags, version and the ordered observation codes. Loading checks that each combination is possible for that exercise and the reported errors. The codes can reveal a particular wrong value given the exercise, so keep them private. Raw answers, proposed explanations, prompts and summaries stay out of the log. The post-grade debrief derives possible misconception IDs and questions. Ask the student about their reasoning before drawing conclusions.

`review` groups attempts by the exercise topic and summarises each observed pattern. One match is `observed`. Repeats are `recurring`, or `recurred` when a fully correct attempt separates the latest two matches. A current streak of one fully correct answer on the topic gives `recovery_started`, two or more give `recovery_reinforced`. Any error on the topic breaks the streak. These are practice signals. A correct result alone cannot establish mastery or whether the student used help.

`next` includes the question, schedule and aggregate outcomes from the last three attempts on the same topic. At most one recent match and its trend appear in `history.focus`. Ties use observation order. Reinforced patterns drop out of focus. Keep focus private until after recall. The command leaves existing conversation history intact. A new conversation remains the portable isolation boundary.

## Sprint 2 experiment · context isolation

The default on Codex and Antigravity is focused tutoring with no delegation. In an explicitly authorised experiment the coordinator retains the student conversation and alone runs study commands. A fresh tutor receives one bounded question and recent topic evidence. The harness controls history inheritance. Treat any delegated response as a draft. Python remains authoritative for grading and checkpoints. If delegation is unavailable, use the original skill in the current conversation or resume in a new chat.

[The maintainer probe](docs/context.md) uses `tools/context_probe.py` outside the student flow. It shares `study.context` and the storage lock, reads only a synthetic local demo and writes one temporary `.context-probe.json` in that folder. The file holds pending code digests and a consecutive miss count. Codes appear once at setup. The probe consumes each scheduled code once and compares the coordinator’s next ID and topic prediction with the v1 checkpoint. It never grades, syncs, resets a session or changes the two progress files. The isolation marker is separate from these recall codes.

## Privacy and failure handling

The sync command checks the recorded owner, fetch and push URLs, active branch, GitHub account, push permission and private visibility. It compares remote history before pushing and verifies the remote tip afterwards. It accepts only the two schema-checked state files. An empty remote must return a successful empty ref listing. Only the two validated progress files may be in the first parentless commit. A remote change can still race with a push. Ordinary Git fast-forward rules and the final tip check guard against overwriting new history. Resolve conflicts manually.

Run only in a trusted workspace with a dedicated student checkout. Git hooks, runtime permissions and remote configuration belong to the user. This helper does not sandbox other commands or guarantee privacy if repository settings change. No telemetry, embedded credentials, server, vector database or automatic upstream updater.

## Review criteria

Keep the test suite offline. Use original examples and synthetic data. Check numbers, source provenance, public file list, fresh-session recovery and actual harness behaviour before claiming support. Never publish real study records or redistributed course files.
