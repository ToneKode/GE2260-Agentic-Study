# GE2260 v1.0.0 release candidate

## Draft release notes

Practise nine chapters with 32 assessed topics, single-answer calculations, multiple choice and three-mark True/False questions. Review payment dates with interactive timelines. Use a local demo or resume from verified private GitHub progress. Existing Chapter 3 plans keep their question banks and schedules.

The tutor now prepares a readable formula checklist. A rejected incomplete import preserves the saved map. Calculations and multiple choice reject stray True/False grading flags.

## Sprint 6 checks

- **Onboarding.** In one Codex workspace, the learner created an empty private repository after the integration could not create one. A full adaptive plan used 14 days and 15 minutes per burst. The learner checked 33 synthetic matches and answered the first MCQ. No official sheet was used. “33 keys” was unclear, so the guides now explain the student's task in English, Simplified Chinese and Traditional Chinese. The first private setup command now explicitly selects the full course.
- **Persistence.** The first verified sync produced a parentless commit with just the plan and attempt log. Replaying the same grade added no entry. Sync to a different destination was refused. Fresh clones recovered the expected next question after the first attempt and again after the retry. A field check confirmed that the log contained structured outcomes and no learner prose.
- **Simulated practice.** After the first question, generated answers exercised grading and verified sync after each attempt. A deliberate annuity subtotal miss triggered the two-period discount explanation. A later correct calculation on the same topic started recovery. Unseen topics took priority, so the return visit was classified as coverage. Margin and real FX showed memorisation reminders only after submission. A synthetic correct verdict with both rubric flags earned three marks. These checks exercise software behaviour. They cannot measure student learning or assess a tutor's judgment of real prose.
- **Display.** Headless Chromium toggled the pin and hop independently and scrolled the SVG inside its section at 375 pixels on both the miss and return visit.
- **Open checks.** A genuine fresh-chat Plan v3 resume, independent first-time learner trials across languages, physical Antigravity mobile preview and host token counters remain unverified. [Antigravity history isolation](context.md) remains inconclusive.

## Public tree and offline checks

The release review covers the current tracked tree. Inventory with `git ls-files`, check ignored and untracked files with `git status --short --ignored`, and inspect text, links, synthetic fixtures, Python imports and subprocess calls. No course source files, official numbered mappings, private destinations, personal records or credentials were identified. The nine notes credit the project under the [MIT licence](../LICENSE). Imported materials remain outside this licence.

Python uses the standard library and project modules. Private sync needs Git and GitHub CLI. PDF extraction optionally uses Poppler. The CI runner obtains Python and the checkout before the offline commands. Run these on Python 3.10 and 3.12 from the root.

```sh
python3 -B -W error -m py_compile tools/*.py tests/*.py
python3 -B -m unittest discover -s tests -v
```

The local checks passed 104 tests on each version. Verify hosted Actions separately on the intended main commit. Confirm the learner's onboarding and audit approval before tagging. Keep private reports and course sources out of the release.
