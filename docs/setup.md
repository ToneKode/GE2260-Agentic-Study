# Connect the two repositories

Treat the public checkout as read-only and use a dedicated personal private checkout for progress. Anyone who only wants the notes can skip setup.

| Target | Open the workspace |
|---|---|
| [Antigravity Remote](https://antigravity.google/docs/remote-agents/) | In a personal remote project, add both GitHub repositories under Resources. If the public one isn't offered, use a trusted release checkout or a ZIP in a separate folder. Start by asking the agent to read the public AGENTS.md. |
| [Codex](https://help.openai.com/en/articles/20001545-using-codex-cloud) | Include both checkouts in the environment. Locally, open the teaching checkout with `codex --add-dir ../my-study` after cloning both. |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/guide/index.zh.md) | Open the public folder as the main workspace. Use Edit workspace to add the private checkout. The Git panel can show just the main folder. The helper selects the private path explicitly. |

These are setup targets. Test your environment before relying on cloud persistence. If a host checks out a temporary branch, rewrites origin to a proxy or restricts pushes, use a local demo. Do not disable host controls to make sync work.

## First run for agents

Use Python 3.10 or newer and a trusted checkout. Verify that Git can commit with the student's configured identity, that `gh auth status --hostname github.com` succeeds and that the private checkout is on `main` and current. Check only the status, never display secrets. The GitHub account must personally own the private repo. Sync can require an approval in the selected harness.

Run the commands from the public project. Replace OWNER and the path throughout. If the state files already exist, skip init. Never initialise in an unrelated directory.

```sh
python3 tools/study.py --state ../my-study init --repo OWNER/my-study --days 14 --minutes 15
```

A new private checkout on an unborn `main` branch works when the remote has no refs. Init only writes local progress files. The first sync creates one initial commit with only those files. If the remote already has other branches but no main, check the destination instead of creating a new branch. If another session created main while you were setting up, reopen the private checkout and check for existing state before continuing.

Follow [formula import](import.md) before the first course question. Once imported, verify sync and begin.

```sh
python3 tools/study.py --state ../my-study sync --repo OWNER/my-study
python3 tools/study.py --state ../my-study next
```

Grade as described in [the tutor instructions](../.agents/skills/ge2260/SKILL.md). The tutor runs sync explicitly after each completed burst. The CLI does not push when grading. Only a verified remote SHA means progress is on GitHub.

## Recovery

- **Fresh conversation:** open the same repositories, using a fresh checkout of private main. Run `next`. If reusing a clean local checkout across devices, first check it for pending work and update it with `git pull --ff-only` from the private folder. Never discard local progress.
- **No verified private destination:** check owner, login, branch and permissions. The supported origins are canonical github.com HTTPS or SSH URLs. Stop if the destination is unclear.
- **Push failed:** keep the session open. Retry the exact sync command before taking another question. A single pending study commit can be retried. The helper refuses unrelated staged changes, altered past attempts and divergent history. Review both histories manually on conflict. Never force-push.
- **Busy folder:** close the other writer. Only remove an empty `.study-lock` directory after checking that no process is active.
- **Portability:** a GitHub app connection alone does not guarantee a signed-in CLI, access to both folders or push permission. Local demo never uploads progress.
