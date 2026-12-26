# GE2260 Agentic Study

**Adaptive 9-chapter revision for CityUHK GE2260.** Practise single-amount calculations (with Python `Decimal` verification and Plot → Pin → Hop diagnosis on TVM, bonds and DDM), MCQs and Section B 3-mark True/False drills, and resume cleanly from a new chat. An independent open-source student project.

[简体中文](README.zh-CN.md) · [繁體中文](README.zh-HK.md) · [Setup guide](docs/setup.md) · [Test on Antigravity](docs/antigravity.md)

**Revision notes (all 9 chapters, original HKD examples):**
[Ch 1 Finance & Money](notes/01-financial-management.md) · [Ch 2 TVM Lump Sums](notes/02-tvm-lump-sums.md) · [Ch 3 Annuities & Loans](notes/03-time-value-of-money.md) · [Ch 4 Rates & Inflation](notes/04-interest-rates-and-loans.md) · [Ch 5 Markets & Margin](notes/05-financial-markets-and-margin.md) · [Ch 6 Bonds](notes/06-bonds.md) · [Ch 7 Stocks & EMH](notes/07-stock-valuation-and-emh.md) · [Ch 8 Risk & Portfolios](notes/08-risk-and-returns.md) · [Ch 9 FX & PPP](notes/09-international-finance-and-fx.md)

## Try the full 9-chapter course without an account

In an agent with a writable local folder, open this project and paste:

> Read AGENTS.md. Start a new local adaptive GE2260 demo (`--adaptive --chapters all`) outside Git for 14 days, 15 minutes per burst. Give me one question at a time, wait for my attempt, explain TVM/bond/DDM misses with Plot → Pin → Hop, and keep my results local.

Or run manually from the project root with Python 3.10+ (choose a new folder outside any Git checkout; on Windows use `py -3` if needed):

```sh
python3 tools/study.py --state ../ge-demo init --local --adaptive --chapters all --days 14 --minutes 15
python3 tools/study.py --state ../ge-demo next --demo
```

Copy `id` and `question_id` from `next` and grade according to `drill` (`--amount N` for calculations, `--choice A` for MCQs, or `--verdict true|false --length-ok yes|no --mechanism-ok yes|no` for Section B True/False). For TVM, bond and DDM calculations, generate a post-attempt timeline HTML with `timeline ID > ../timeline.html`. You can also narrow exam scope with `--chapters 2,3,6-7` or add `--exam-date YYYY-MM-DD`.

## Adaptive practice and exam scope

- **Plan `v3` (`--adaptive --chapters all`):** covers all 9 chapters / 32 assessed topics across single-amount calculations, MCQs and Section B True/False, loading only the active note section per burst.
- **Legacy Chapter 3 plans (`v1` fixed / `v2` `--adaptive`):** remain fully supported and unchanged in existing folders.
- **Practice modes:** open-book by default, advancing to blind retries after correct attempts and blind practice on the final study day or within two days of `--exam-date`. See [adaptive setup](docs/setup.md#full-9-chapter-adaptive-course-plan-v3) for full commands.

## Review mistakes

Ask “What keeps tripping me up?” after a few rounds. The tutor can spot patterns such as a result that matches the value before the last interest period. It asks how you worked it out and tracks later correct attempts on the same topic. Your progress stores short numerical observation codes alongside grades. It omits typed answers and explanations.

If you use multiple devices, update the public teaching project everywhere before your next grade. This version reads old attempts. Earlier versions cannot read new attempts.

## Study across devices

You need a GitHub account, a supported agent workspace, Python 3.10+, Git and an authenticated [GitHub CLI](https://cli.github.com/) in that workspace. Linking GitHub in the app may leave the CLI unauthenticated. Ask the agent to check before starting. Never paste a token in chat.

1. [Create a repository](https://github.com/new?name=my-study) under your own account. Name it **my-study**, choose **Private** and use `main` as the default branch. **Add a README** is optional. If your agent can open an empty repo, its first verified sync creates `main`. Keep it dedicated to studying.
2. Open a project with this public repository and your private one. Use [the setup guide for your agent](docs/setup.md). Keep public code and private progress in separate folders. No fork needed.
3. Keep a permitted copy of your formula sheet outside both repositories. The tutor will [match 33 formulas](docs/import.md) to their numbers on your sheet. You just check each row. No coding or typing formulas required.
4. Send the message below. Replace OWNER with your GitHub username.

> Read the public GE2260-Agentic-Study AGENTS.md. My private repo is OWNER/my-study. Check both checkouts, initialise a 14-day full-course adaptive plan (`--adaptive --chapters all`) with three 15-minute bursts a day and prepare a private list of formula names, expressions and numbers from my sheet. Wait for me to check every row before importing. Sync only my progress. Start with one question.

5. Wait for a verified private commit before closing the session. Tomorrow, open a fresh chat in the same project and say **“Read the GE2260 tutor instructions and resume.”** If setup fails, try the local demo while you resolve access.

| In the public project | In your private repo | Outside both repos |
|---|---|---|
| Notes, Python checks and tutoring instructions | Study plan, verified label numbers and attempt outcomes | Course sources, transcriptions, personal notes and generated HTML |

## Scope and development

A study day is three completed bursts. Plan `v3` (`--adaptive --chapters all` or a chapter subset) covers all 9 chapters (32 assessed topics) across single-amount calculations, MCQs and Section B 3-mark True/False drills. Python verifies calculations with `Decimal` arithmetic, diagnoses TVM/bond/DDM pin-and-hop errors from the submitted amount, and flags the three unlisted formulas to memorise. Legacy Chapter 3 `v1`/`v2` plans stay supported. Use it for revision and follow your course's AI rules.

[Release notes and checks](docs/release.md) cover private sync and fresh-chat recovery in Codex. The trial used a synthetic formula sheet and only one human answer. Native Antigravity phone preview and host token counts remain unverified.

Run `python3 -B -m unittest discover -s tests -v` from the root. No network or third-party Python packages required.

[Architecture](ARCHITECTURE.md) · [Roadmap](TASKS.md) · [Handoff](HANDOFF.md) · [MIT](LICENSE)

Original project code and notes are MIT licensed. The licence does not cover imported course material. Please keep private records and teaching materials out of issues and contributions.
