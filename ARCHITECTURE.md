# GE2260 v0.1 design

The public checkout contains deterministic Python, Markdown and no user data. An agent handles explanations and orchestrates commands. Each command runs from the teaching root with an explicit separate student path. The tutor never needs to read a whole attempt log into chat.

| Module | Boundary |
|---|---|
| `tools/study.py` | CLI, 3 bursts per study day, cold resume, bounded recent evidence, debrief |
| `tools/finance.py` | Decimal arithmetic, deterministic questions, independent cash-flow and closed-form results |
| `tools/sheet.py` | Draft extraction and reviewed number mapping. No stored source text |
| `tools/storage.py` | Plan validation, append-only event semantics, local locking and verified Git sync |
| `tools/timeline.py` | Post-attempt HTML/SVG with native controls, no network calls |

## State contract

`study-plan.json` stores version, number of days, minutes per burst, destination and course-specific numerical anchors. `attempts.jsonl` has one row per completed burst, e.g. `{"errors":["pin"],"id":"b1"}`. An empty errors array records success. Tags reflect the reported tick and amount only. The log length is the checkpoint. A second mutable cursor could disagree with the log.

IDs start at b1. Plan version 1 maps every ID to a stable exercise. Preserve that mapping or migrate versions explicitly. A crash before grading regenerates the same question. A crash after grading resumes at the next ID. Exact replays and submissions with the same outcome are idempotent. Conflicting outcomes cannot replace a saved grade. The tool does not retain typed answers.

`next` returns a single question, current slot and aggregate evidence from the most recent three attempts at that topic. No other chapter files or past chats are needed. The command does not erase existing model history. A new conversation remains the portable isolation boundary.

## Sprint 2 experiment · context isolation

The coordinator retains the student conversation and alone runs study commands. A fresh tutor receives one bounded question and recent topic evidence. The harness controls history inheritance. Treat any delegated response as a draft. Python remains authoritative for grading and checkpoints. If delegation is unavailable, use the original skill in the current conversation or resume in a new chat.

[The maintainer probe](docs/context.md) uses `tools/context_probe.py` outside the student flow. It shares `study.context` and the storage lock, reads only a synthetic local demo and writes one temporary `.context-probe.json` in that folder. The file holds pending code digests and a consecutive miss count. Codes appear once at setup. The probe consumes each scheduled code once and compares the coordinator’s next ID and topic prediction with the v1 checkpoint. It never grades, syncs, resets a session or changes the two progress files. The isolation marker is separate from these recall codes.

## Privacy and failure handling

The sync command checks the recorded owner, fetch and push URLs, active branch, GitHub account, push permission and private visibility. It compares remote history before pushing and verifies the remote tip afterwards. It accepts only the two schema-checked state files. An empty remote must return a successful empty ref listing. Only the two validated progress files may be in the first parentless commit. A remote change can still race with a push. Ordinary Git fast-forward rules and the final tip check guard against overwriting new history. Resolve conflicts manually.

Run only in a trusted workspace with a dedicated student checkout. Git hooks, runtime permissions and remote configuration belong to the user. This helper does not sandbox other commands or guarantee privacy if repository settings change. No telemetry, embedded credentials, server, vector database or automatic upstream updater.

## Review criteria

Keep the test suite offline. Use original examples and synthetic data. Check numbers, source provenance, public file list, fresh-session recovery and actual harness behaviour before claiming support. Never publish real study records or redistributed course files.
