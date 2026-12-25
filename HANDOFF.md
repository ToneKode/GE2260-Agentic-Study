# Maintainer handoff

Start with [README](README.md) and [the acceptance run](docs/antigravity.md). Sprint 1 is a Chapter 3 pilot. The immediate next check is a real three-conversation Antigravity run, including authentication, private persistence and mobile rendering. Keep the results private.

Run `python3 -m unittest discover -s tests -v` from the root. The first live run exposed a missing main branch on a new private repo. Retest with the updated helper and a fresh checkout of the public project. Tests use temporary Git repositories and simulate GitHub account and URL checks. They exercise real commits, pushes, conflicts and fresh clones without network access. This is separate from live cloud acceptance.

Protect the v1 question-to-ID mapping. Do not add private exports as test fixtures. Changes go directly to main under the current maintainer workflow. See [TASKS](TASKS.md) before expanding scope.
