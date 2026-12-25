# GE2260 Agentic Study

**Three short practice sessions for Chapter 3.** Work out where a cash flow belongs, check your answer in Python, and resume from a new chat. An independent student project for CityUHK. This pilot covers deferred receipts, deposits starting today and outstanding loan balances.

[Read the revision notes](notes/03-time-value-of-money.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-HK.md) · [Test on Antigravity](docs/antigravity.md)

## Try one question without an account

In an agent with a writable local folder, open this project and paste:

> Read AGENTS.md and run a GE2260 demo in a new temporary folder outside Git. Give me one problem at a time. Wait for my attempt, then show me the payment timeline. Keep my results local.

Or run the following from the project root with Python 3.10+. Choose a new folder outside any Git checkout. On Windows use `py -3` in place of `python3` if needed.

```sh
python3 tools/study.py --state ../ge-demo init --local
python3 tools/study.py --state ../ge-demo next --demo
```

Reply with the tick where the **ordinary annuity formula** puts its value and the final amount. To run manually, replace T and N with your tick and amount (such as `3` and `800.00`). After grading, run `next --demo` again. Your last question stays active until graded.

```sh
python3 tools/study.py --state ../ge-demo grade b1 --pin T --amount N --demo
python3 tools/study.py --state ../ge-demo timeline b1 > ../timeline.html
python3 tools/study.py --state ../ge-demo review
```

Open the HTML locally. The pin and hop can be hidden for self-testing. A local demo survives only while its folder exists.

## Try adaptive practice

Start a new plan with this message if you want more practice on topics you miss.

> Read AGENTS.md. Start a new local adaptive GE2260 demo outside Git for 14 days, 15 minutes per burst. Give me one question at a time. Tell me when to try without notes. Keep it local.

You will try each topic once before the order changes. After a miss, you practise at least one other topic before returning to it with a new question. Every five consecutive questions cover all three topics. The final study day uses blind practice. You can give the tutor your exam date to bring that forward. See [adaptive setup](docs/setup.md#adaptive-practice) for the exact rules and commands.

Existing plans keep their original order. Use a separate folder for a new demo.

## Review mistakes

Ask “What keeps tripping me up?” after a few rounds. The tutor can spot patterns such as a result that matches the value before the last interest period. It asks how you worked it out and tracks later correct attempts on the same topic. Your progress stores short numerical observation codes alongside grades. It omits typed answers and explanations.

If you use multiple devices, update the public teaching project everywhere before your next grade. This version reads old attempts. Earlier versions cannot read new attempts.

## Study across devices

You need a GitHub account, a supported agent workspace, Python 3.10+, Git and an authenticated [GitHub CLI](https://cli.github.com/) in that workspace. Linking GitHub in the app may leave the CLI unauthenticated. Ask the agent to check before starting. Never paste a token in chat.

1. [Create a repository](https://github.com/new?name=my-study) under your own account. Name it **my-study**, choose **Private** and use `main` as the default branch. **Add a README** is optional. If your agent can open an empty repo, its first verified sync creates `main`. Keep it dedicated to studying.
2. Open a project with this public repository and your private one. Use [the setup guide for your agent](docs/setup.md). Keep public code and private progress in separate folders. No fork needed.
3. Attach a permitted formula sheet outside Git. [Review your private transcription](docs/import.md). The tutor uses your term's labels.
4. Send the message below. Replace OWNER with your GitHub username.

> Read the public GE2260-Agentic-Study AGENTS.md. My private repo is OWNER/my-study. Check both checkouts, initialise a 14-day plan with three 15-minute bursts a day and guide me through my formula import. Ask me to verify the labels before saving. Sync only my progress. Start with one question.

5. Wait for a verified private commit before closing the session. Tomorrow, reopen the same project and say **“Read the GE2260 tutor instructions and resume.”** If setup fails, try the local demo while you resolve access.

| In the public project | In your private repo | Outside both repos |
|---|---|---|
| Notes, Python checks and tutoring instructions | Study plan, verified label numbers and attempt outcomes | Course sources, transcriptions, personal notes and generated HTML |

## Scope and development

A study day is three completed bursts. The default plan rotates through the three topics in order. Adaptive plans can revisit a topic within the same day. The agent adapts follow-up questions to recent mistakes. Python checks the pin and final amount. Use it for revision and follow your course's AI rules.

Run `python3 -m unittest discover -s tests -v` from the root. No network or third-party Python packages required.

[Architecture](ARCHITECTURE.md) · [Roadmap](TASKS.md) · [Handoff](HANDOFF.md) · [MIT](LICENSE)

Original project code and notes are MIT licensed. The licence does not cover imported course material. Please keep private records and teaching materials out of issues and contributions.
