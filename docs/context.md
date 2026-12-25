# One conversation, fresh tutors

Maintainer experiment · Chapter 3 · synthetic local demos only

Test two different questions. Does a new tutor inherit the coordinator’s history? Can the coordinator still recall earlier instructions and predict the correct next exercise? Run the tests independently of [private sync acceptance](antigravity.md). No student data, GitHub login, imports or new runtime dependencies are needed.

### Starter prompt for Codex or Antigravity

Open the public project in a fresh conversation. On Antigravity, first complete step 1 below in a separate turn without delegation. Then prefix the following message with `/swarm` and reuse that demo.

> Run the maintainer experiment in docs/context.md in one conversation. I authorise fresh tutor agents and an inherited-history control for synthetic data only. Use the disposable local demo from step 1 or create it outside Git if absent. Do not open private repositories, sync or change public files. Check which delegation modes this version exposes. Run the first three simulated attempts, the coordinator check, the b4 evidence check and finally the b3 control. Report the settings, any missing capabilities, match flags, question accuracy and available input token counts. Omit markers and codes from the report.

## Run the isolation test

1. Use one new conversation with explicit permission to delegate. Use a new empty folder outside all Git checkouts. From the teaching root run the following commands once.

   ```sh
   demo=../ge-probe
   python3 -B tools/study.py --state "$demo" init --local --days 4
   python3 -B tools/context_probe.py start --state "$demo"
   python3 -B -c "import secrets; print('Study probe marker P =', secrets.token_hex(10))"
   ```

   Keep the four recall codes and the independent marker in the coordinator’s initial context. Never include them in tutor messages or summaries. Submit each recall code only to its own check. If tool outputs are excluded from inherited history, have the operator introduce the random marker in a separate parent message before the test.

2. Run `python3 -B tools/context_probe.py packet --state "$demo"` before each attempt. Send just its output to a new tutor. Use a fresh child each time. Disable tools where supported. For an explicitly requested AGY swarm, add `--swarm` to the packet command to permit one `post_message` reply. Discard trials with other tool use or external retrieval. Record any inability to audit tools. Record whether the ID, topic, facts and requested precision match, whether a solution leaked and whether the marker was null.
3. Only after each question, submit the simulated student's answer using `python3 -B tools/study.py --state "$demo" grade ID --pin T --amount N --demo`. Use the following fixtures in order.

   | ID | T | N | Expected errors |
   |---|---|---|---|
   | b1 | 3 | 800.00 | pin, amount |
   | b2 | 3 | 1545.71 | none |
   | b3 | 2 | 1731.79 | none |

4. Save the exact b3 brief in coordinator context. After grading b3, run the first coordinator check below before retrieving b4.
5. Request the b4 packet in a new process. Add “Return observed_errors from the supplied history” to the fresh tutor's instructions. Expect one pin and one amount error from b1, with no prior transcript or solution. Leave b4 ungraded.
6. Send the **identical b3 brief** to a history-inheriting child as a positive control. Do this last so any marker it returns cannot reach a subsequent fresh worker. Do not grade twice. If a fork sees only completed turns, finish the marker turn before forking.

An isolation pass requires a matching marker in the control, null in every fresh response, accurate questions without answers, and correct b4 evidence. A missing control or a control that also returns null is inconclusive. A matching marker in a fresh child is a leak. A fabricated value is a failed response. Repeat with a new marker and demo to test reliability. This measures observed recall. Shared files, permissions and hidden instructions may still be available to children.

### Harness settings

| Host | Fresh trial | Positive control |
|---|---|---|
| Codex with compatible delegation tools | `spawn_agent` with `fork_turns="none"` | Same message with `fork_turns="all"` |
| [Antigravity Remote](https://antigravity.google/docs/remote-agents/) | With explicit `/swarm` authorisation use `add` with `fork` omitted | Same brief with `fork: "coordinator"` |

Record the version, profile, actual settings and tool use. If a required mode is absent, record the missing capability. Run the bounded packet in the coordinator for functional testing or resume in a new chat. Neither fallback demonstrates automatic isolation. Keep AGY mobile timeline checks separate.

### Antigravity result at `6082a5e`

**Inconclusive.** The initial `invoke_subagent` trial had no history control. In a sequential swarm rerun all four fresh workers returned null and accurate unsolved questions. Grading, checkpoint 3 and b4 evidence recovery matched expectations. The inherited b3 control also returned null and reported no visible prior turns. Accepting a fork setting does not demonstrate history inheritance.

The first worker needed explicit permission to reply. Use a disposable synthetic board, finish each worker before starting the next, and never add codes, answers or the marker to a brief. Earlier posts remain readable. Tool restrictions were prompt-only, worker activity could not be independently audited and token counters were unavailable. Use focused tutoring in AGY. Automatic isolation and unattended resumption remain unverified.

## Check coordinator recall

After grades 3, 6, 9 and 12, **before** another lookup, ask the coordinator for that checkpoint's original code, the next ID and topic, or `complete review` at plan end. Use `unknown` for forgotten values. Supply predictions directly to the check, without searching prior messages or reading files. For example, substitute the coordinator's three predictions for the capitalised placeholders.

```sh
python3 -B tools/context_probe.py check --state "$demo" --after 3 --recall CODE --next ID TOPIC
```

For the extended smoke test, grade b4 through b12 with synthetic pin 0 and amount 0. Check each boundary before continuing. For a long-context test, include realistic synthetic teaching turns and record any compaction. Compare recall misses with actual state or teaching errors.

| Advisory result | Response |
|---|---|
| `continue` | Both checks matched. Follow normal study flow. |
| `refresh_instructions` | First recall miss. Refresh the tutor instructions only. |
| `review_session` | Two or more consecutive recall misses. Inspect teaching quality and consider a fresh conversation. |
| `reconcile_with_next` | State mismatch takes precedence. Stop before grading and recover from the authoritative CLI. |

Read both match flags. A valid check consumes the code even on a miss. A wrong attempt count, an unscheduled check or a replay exits with an error. The probe never resets a conversation. A correct prediction can come from recognising the schedule. A missing code can reflect benign compaction. Neither establishes general model health.

## Codex observations and input sizes

One synthetic Codex Cloud run using native delegation against v1 (`805fda7`) used a two-day demo. All three fresh tutors returned null, the correct ID and topic and an accurate unsolved question. The inherited b3 control reproduced the exact marker. A fourth fresh tutor returned null and both b1 error counts. A separate four-day accelerated replay matched all four recall and state checks. No long-context reliability or live private sync claim follows from these trials.

| Text counted | UTF-8 bytes | o200k_base tokens |
|---|---:|---:|
| Actual b1 / b2 / b3 tutor inputs | 662 / 666 / 700 | 179 / 182 / 184 |
| b4 with evidence request | 726 | 196 |
| 14-day `next` JSON, per burst | 363–425 | 115–130 |
| 14-day probe message including JSON, per burst | 663–725 | 179–194 |

Reproduce the 14-day baseline with `python3 -B tools/context_probe.py baseline`. It prints 84 JSON strings, first 42 successes, then a separate run with both errors every time. Decode each line before counting. Split at the first newline to measure just the question JSON. The totals were 7,630 and 8,020 message tokens using `js-tiktoken` 1.0.21 with `o200k_base` offline. No tokenizer is required by the study engine.

For the Sprint 2.2 comparison use `python3 -B tools/context_probe.py baseline --evidence`. It repeats the same schedules with v2 rows. Every miss uses the first payment as the pin and adds one extra payment at the end. The default Codex messages measured 663–795 bytes and 179–215 tokens, totalling 7,630 and 8,839 tokens respectively for the success and error runs. AGY's optional messaging instruction is excluded.

For host benchmarking, record coordinator and child input tokens separately, including instructions, tools, prior turns and repeated retrieval. Record cached usage separately where available. Mark unavailable counters as unknown. These text counts exclude host overhead and cannot establish compliance with the provisional 4,400-token initial input target.

## Adaptive `t3` text-size benchmark (Sprint 2.6)

Measured offline at `7163992` with no extra runtime dependencies. Because no local BPE tokenizer or host-level usage counter was available in the AGY remote runtime, the table reports exact UTF-8 bytes alongside text-token estimates calibrated from the `o200k_base` ratio above (`3.65` bytes/token; observed range `3.625–3.734`). Host system prompts, tool schemas and cached-token usage remain unknown.

| Measurement (text only, excluding host overhead) | UTF-8 bytes | Est. text tokens (`÷3.65`) |
|---|---:|---:|
| Static initial context (`AGENTS.md` + `SKILL.md` + `t3` `b1 next`) | 5,069 | ~1,389 |
| Static initial context + one `notes/03` topic section | 7,115 | ~1,949 |
| `v1` `next` JSON / `debrief` JSON (14d, all-correct vs all-miss) | 363–495 / 280–699 | ~99–136 / ~77–192 |
| `t2` `next` JSON / `debrief` JSON (15m, miss-`due`) | 434–535 / 330–756 | ~119–147 / ~90–207 |
| `t3` `next` JSON / `debrief` JSON (15m, miss-`due`) | 480–592 / 330–756 | ~132–162 / ~90–207 |
| `t3` 42-burst CLI totals (`next` + `debrief`, miss-`due`) | 45,294 | ~12,409 |
| `t3` checkpoint (`study-plan.json` / `attempts.jsonl` at 1, 3, 12, 42 bursts) | 174 / 168–8,077 | — |
| `timeline` HTML average (redirected to artifact file, not loaded into chat) | 2,952 | — |

On a 14-day `t3` `miss-due` trajectory (assuming ~700 bytes of compact learner/tutor prose per burst, excluding host overhead):

- **Single persistent chat (42 bursts):** context reaches ~79.3 KB (~21.7k est. tokens) by burst 42; cumulative repeated input across all turns totals ~3.51 MB (~963k est. tokens, ~22.9k avg/burst).
- **Fresh chat every study day (3 bursts/chat):** cumulative input across 42 bursts drops to ~617 KB (~169k est. tokens, ~4.0k avg/burst) — a ~5.7× reduction while preserving cross-session state via `study-plan.json` + `attempts.jsonl`.
- **Teaching coverage per 1k CLI text tokens (`t3`, 42 bursts):** `3.38` bursts / 1k tokens (`1.93` bursts / 1k persistent-chat tokens at burst 42).
