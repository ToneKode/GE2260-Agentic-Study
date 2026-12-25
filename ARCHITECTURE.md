# GE2260 · Chapter 3 design

The public checkout contains deterministic Python, Markdown and no user data. An agent handles explanations and orchestrates commands. Each command runs from the teaching root with an explicit separate student path. The tutor never needs to read a whole attempt log into chat.

| Module | Boundary |
|---|---|
| `tools/study.py` | CLI, 3 bursts per study day, cold resume, bounded recent evidence, debrief |
| `tools/evidence.py` | Decimal comparisons, observation codes, follow-up questions and derived recovery trends |
| `tools/schedule.py` | Adaptive order, study mode and versioned Chapter 3 exercise IDs |
| `tools/scenarios.py` | Audited English course-style scenarios for `t3`/`t3s`, deterministic by topic visit |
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

## Adaptive plans

Opt in with `init --adaptive`. A version 2 plan adds an optional `exam_date` and a `first` selection. Keep the default version 1 plan and its exercise mapping frozen. There is no in-place conversion.

The burst ID identifies a slot in the log. A separate `question_id` identifies the exact exercise. New adaptive plans use the audited English course-style bank `t3` (and `t3s` for bursts under ten minutes); for example, `t3-due-2` is the second visit to deposits starting today in the regular bank. Existing `t2`/`t2s` plans remain frozen on their original wording and cash flows, and each plan is locked to its initial bank family so upgrades never mutate saved exercises or allow cross-bank switching. Each ID fixes the topic, scenario, cash flows, dates and rate. Both banks vary landing dates across visits. Keep the generators and scheduling policy versioned together. Future changes that could affect replay need a new version.

Chapter 3 calculation wording uses audited English templates in `tools/scenarios.py` (eight original course-style stems per topic) rather than unrestricted LLM paraphrasing. Automated checks cannot prove semantic equivalence of arbitrary natural-language timing prose (such as off-by-one phrasing shifts or cross-language translation drift), while the GE2260 exam itself is in English and does not require personalised stories. The tutor still explains and debriefs in the learner's language. No prose is stored in private progress files.

A selection stores the question ID, practice stage and scheduling reason. Each v3 attempt includes the four v2 fields plus the assigned `question_id`, `stage` and the following selection in `next` (null at completion). The grade and successor are saved in one atomic replacement. The first selection is already saved at init. Reading `next` never writes a cursor. Replays use the saved successor. Grading, evidence checks, review and timelines use the selected question. The debrief omits the upcoming selection.

### Selection policy

1. Cover all three topics. Exclude the immediately preceding topic. Revisit a topic by the fifth slot after its last attempt.
2. Among eligible topics prioritise a repeat of a numerical match from either of the previous two same-topic attempts, then any recent miss on the latest attempt, then a correct retry needing another check. In final practice, topics last attempted open book also qualify for this last priority.
3. Break ties by longest time since practice, then the fixed order of deferred receipts, deposits starting today and loan balances.
4. Start open book. A correct attempt moves the next visit to blind practice. A miss returns it to open book. The final planned day and selections within two days of the exam use blind practice throughout. See [setup](docs/setup.md#adaptive-practice) for calendar handling.

Only init and new grades consult the Hong Kong date. Validation checks the selection against the history prefix and permissible practice windows without reading the current date. It cannot attest to the historical time. Crossing midnight, re-importing formula anchors or retrying a grade cannot change the saved selection. Sync protects prior rows and the original adaptive plan except for reviewed anchors. These scheduling thresholds are teaching heuristics.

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
