# Evidence for the chain-stops spec

The dubplate cleanup chain, `docs/specs/2026-11-23-architecture-cleanup.md`, on 2026-11-29 (times UTC).

| Time | Event | Source |
| --- | --- | --- |
| 08:13:57 | PR #33 (`server-data`) merges | `gh pr list --repo glw907/dubplate --state all` |
| 08:14 | `engine` launches; `web` (`Parent: server-data`) does not | `claude agents --json --all`; tick replies in session `399c5386` |
| 11:04 | `engine`'s last commit (`d5bc645d`) | `git log -1 --format=%ci d5bc645d` |
| 11:30:49 | PR #34 goes ready | `gh api repos/glw907/dubplate/issues/34/timeline` |
| 11:21 to 20:02 | no tick reply; the loop had ended at "Chains" step 7 | tick replies in session `399c5386` |
| 20:02:20 | Geoff's merge of PR #34; `harness-shape` launches | PR timeline; `claude agents` |
| 20:11 | `web` launches after Geoff's go-ahead | `claude agents` |

Every tick from 08:22 to 11:21 reported "Nothing is ready to merge or launch". STATUS's "Next action" listed the
remaining six tasks as one line "in merge order", with `web` last.

The serial amendment `ac5ec2a9` (2026-11-28) gave no task a `Tier:` line. Commit `087d0e4f` (2026-11-29) marked
`harness-corpus` `Tier: show`. The other nine stay Ask, since each touches a glob that `claude-show-merge
--ask-only glw907/dubplate` prints (`internal/store/**`, `internal/serve/**`, `scripts/**`, `Makefile`,
`.claude/**`, or the sign-in web routes). So tiers account for one stop in ten, and the missed launch for most
of the idle time.

PR #34's three `## For Geoff` questions belonged there under `SKILL.md:152-153`: one was a fix that adds
behavior the spec didn't name.
