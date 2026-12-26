# GE2260 v1.0.0 release candidate

**Pending maintainer approval.** See the [release checklist](#release-checklist) before tagging.

## Release notes

- **Choose your scope.** [Try a local demo](../README.md#try-the-full-9-chapter-course-without-an-account) or [set up private progress](setup.md). Plan v3 offers all nine chapters or a chapter subset. The catalogue has 40 topics, 32 assessed. Three bursts make a study day.
- **Practise exam formats.** Enter one amount for calculations across 19 topics. The English banks include 87 multiple-choice questions across 31 topics and 44 three-mark True/False questions across 22 topics. Topics can support more than one format. The tutor assesses the explanation for True/False. Python scores the verdict and rubric flags.
- **Review mistakes.** Explore payment dates on interactive timelines for TVM, bonds and dividend discount models. The scheduler uses prior outcomes to select coverage, retries and blind practice. With many unseen topics, a retry can come several study days later.
- **Check your own sheet.** The tutor prepares a [readable checklist](import.md) of 33 matches for the full course. Verify each name, expression and number before import. An incomplete import leaves the saved map intact. Annuity due, margin call price and real exchange rate get separate memorisation reminders after submission.

### Upgrading and resuming

Update the teaching checkout on every device before grading. Existing Chapter 3 fixed and adaptive plans keep their question banks and schedules. Older readers can reject newer attempts. Use a separate folder for a new plan. There is no in-place conversion.

Keep one writer. Wait for a verified private commit before switching devices. In a fresh chat, [resume with `next`](setup.md#recovery) on the same checkpoint. The plan and attempt log retain the selected exercise without storing the conversation. Treat both files as sensitive. An observation code can reveal a particular wrong answer.

## Sprint 6 acceptance evidence

- **Onboarding.** In one Codex workspace, the learner created an empty private repository after the integration could not create one. A full adaptive plan used 14 days and 15 minutes per burst. The learner checked 33 synthetic matches and answered the first MCQ. No official sheet was used. “33 keys” was unclear, so the guides now explain the student's task in English, Simplified Chinese and Traditional Chinese. The first private setup command now explicitly selects the full course.
- **Persistence.** The first verified sync produced a parentless commit with just the plan and attempt log. Replaying the same grade added no entry. Sync to a different destination was refused. Fresh clones recovered the expected next question after the first attempt and again after the retry. A field check confirmed that the log contained structured outcomes and no learner prose.
- **Simulated practice.** After the first question, generated answers exercised grading and verified sync after each attempt. A deliberate annuity subtotal miss triggered the two-period discount explanation. A later correct calculation on the same topic started recovery. Unseen topics took priority, so the return visit was classified as coverage. Margin and real FX showed memorisation reminders only after submission. A synthetic correct verdict with both rubric flags earned three marks. These checks exercise software behaviour. They cannot measure student learning or assess a tutor's judgment of real prose.
- **Display.** Headless Chromium toggled the pin and hop independently and scrolled the SVG inside its section at 375 pixels on both the miss and return visit.

### Fresh-chat recovery

**Passed in a new Codex conversation.** A clean clone matched the verified private branch. Two independent `next` calls returned the same saved selection. The review totals agreed with the attempt count and the earlier numerical observation showed recovery had started. The checkout stayed clean, the commit and both file hashes were unchanged, and no new answer was submitted.

To repeat the check, use the designated private checkout at the verified commit. Check the branch, clean status and both file hashes. From the public root, run the following in a fresh conversation with the private path substituted.

```sh
python3 -B tools/study.py --state ../my-study next
python3 -B tools/study.py --state ../my-study review
python3 -B tools/study.py --state ../my-study next
```

Compare both selections with the saved successor, including burst, question ID, drill and practice stage. Check that review totals match the log length and both files, HEAD and status are unchanged. Stop before answering. Keep IDs, hashes, questions and review details private.

### Limits of the evidence

Independent first-time learner trials across languages, workload near exams, physical Antigravity mobile preview and measured host token usage remain open. [Antigravity history isolation](context.md) remains inconclusive. A successful resume tests checkpoint recovery without establishing context isolation or learning outcomes.

## Public tree and offline checks

The review covers the tracked release tree. Inventory with `git ls-files` and `git status --short --ignored`. Inspect text, links, synthetic fixtures, Python imports and subprocess calls. The 53 tracked files contain no identified course source files, official numbered mappings, private destinations, personal records or credentials. The nine original notes and project code use the [MIT licence](../LICENSE). Imported materials remain outside this licence.

Python uses the standard library and project modules. Private sync needs Git and authenticated GitHub CLI. PDF extraction optionally uses Poppler. The [workflow](../.github/workflows/test.yml) obtains the checkout and Python before the offline steps. Run both commands from the root on Python 3.10 and 3.12.

```sh
python3 -B -W error -m py_compile tools/*.py tests/*.py
python3 -B -m unittest discover -s tests -v
```

Python 3.10.22 and 3.12.14 each passed compilation and 104 tests. Temporary demo folders must be outside Git. If a host mounts a `.git` marker in the temporary directory, use an isolated test environment with a writable temporary directory outside Git. Keep the demo safeguard enabled.

[Hosted run 51913141325](https://github.com/ToneKode/GE2260-Agentic-Study/actions/runs/51913141325) passed on `0112cc5`. That result covers the code before these documentation updates.

## Release checklist

1. Repeat the tree review and offline checks after changes. Verify the hosted Python matrix on the exact final `main` commit.
2. Obtain explicit maintainer approval of onboarding and the final audit. If the candidate changes, review the changes before tagging.
3. After approval, confirm the tag is unused, tag the reviewed commit as `v1.0.0` and verify the remote tag resolves to that commit. Keep private reports and course material out of release assets.
