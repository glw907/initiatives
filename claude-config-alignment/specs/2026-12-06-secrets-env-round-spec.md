# Geoff's shell stops loading the secrets, and the spec guide gains `Exempt:` and a cap read

Status: approved 2026-12-06. Geoff: "Approved, launch both tasks".

## Intent

Asked on 2026-12-06 what the next round holds, Geoff asked "Can 1 and 2 run as a single spec?" (#33, then
#161 and #162), and on the played-back design said "Settled, write it". Asked "1. Stop loading the file in
`.bashrc`. 2. Keep the spec's unexport line.", he answered "1".

- Goals: no child of Geoff's shell inherits a secret; the guide lists `Exempt:`; the overrun cap is traced.
- Non-goals: #115, #146, #160, and outside fixes.
- Failure: a reader of the file breaks unnoticed, or a guide or runner change follows the final run.

## Approaches considered

1. `.bashrc` stops sourcing `~/.local/secrets`, the pick, invented. The file and its generator don't change. The
   cost: Geoff's prompt no longer holds the values, and a command he types that needs a token sources the file
   first.
2. Keep loading it and end the file with one `export -n` of every name. That defeats the `set -a` in cairn-cms's
   gate, and ecxc-ski's e2e test would skip silently.
3. Plain `NAME=value` lines. Nine readers in three repos parse only `export NAME=`.
4. `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1`, documented (<https://code.claude.com/docs/en/env-vars>,
   <https://code.claude.com/docs/en/sandboxing>). A summary of those pages, not a quote, says that on Linux it
   also sandboxes Bash and isolates the PID namespace, blinding `claude-worktree-busy`. It matches credentials
   by name or shape, and covers only a session's children.
5. A clean launch for GUI apps alone, #33's suggestion. Every other child still inherits.

## Mechanisms

- Documented, bash's `help export`: "Marks each NAME for automatic export to the environment of subsequently
  executed commands". A script that sources the file still exports to its children.
- Documented, `proc_pid_environ(5)`: "This file contains the initial environment that was set when the
  currently executing program was started via execve(2)."

## When it goes wrong

- A reader the sweep misses fails on its next run from a new terminal; a revert restores the line.
- Open terminals, and sessions started from them, keep the values until reopened.

## Assumptions

`launch-env` assumes the Bash tool inherits the `claude` process's environment: both read 122 names, and no
docs page says so.

## Files and searches

`../research/2026-12-06-secrets-env-sweep.md` holds the searches and the refusals that shaped the commands.
Files naming a secret: 707, 266 left for the sweep. Code that sources or parses the file: 65, all left working.
Readers that relied on Geoff's shell: `sync.sh`'s two `wrangler` calls, ecxc-ski's e2e test, poplar's token
fallback, and 29 environment readers. Scripts calling `wrangler` or `gws`: 68, 25 with no token source. Units
and package scripts: 0. No choice passes `planning-a-system.md`'s screen.

## Before approval

For Geoff, information only: the last full run, on Fable, took 7 points of the all-models week and 13 of
Fable's. `guide-cap`'s run writes on Opus, so its spend falls mostly on the all-models week, by an unmeasured
amount. `claude -p "/usage"` reads 34 and 51 percent.

At `edc4c3ac`, level with `origin/main`, no session works in `~/.dotfiles`; two work in cairn-cms.

## Tasks

Stops: `launch-env`, Geoff's merge, which nothing waits on; then `guide-cap`, Geoff's merge, which nothing
waits on. Neither is Show, since `claude-show-merge --ask-only glw907/workstation` lists `bash/.bashrc` and
`claude/.claude/skills/building-from-specs/**`. Both build on Opus at medium. Done items run from the worktree's
root on the final commit, after this block:

```bash
export PYTHONDONTWRITEBYTECODE=1; S=claude/.claude/skills/building-from-specs
G=$S/references/writing-a-spec.md; E=$S/evals; F=$E/results/2026-12-06/guide-cap
```

### Task 1: Geoff's shell loads no secret

Name: launch-env
Tier: ask
Files: `bash/.bashrc`, `scripts/secrets/sync.sh`, `scripts/check.sh`, `tests/bashrc-secrets.test.sh`, `tests/secret-*.test.sh`, `bin/.local/bin/claude-tooling-sync`, `claude/.claude/docs/bluefin-admin/**`, `claude/.claude/CLAUDE.md`, `claude/.claude/skills/claude-infra/SKILL.md`, `claude/.claude/tooling/mcp-servers.json`, `secrets/registry.md`
Parent: none

1. `.bashrc` stops sourcing the file. The `claude` function keeps `env -u ANTHROPIC_API_KEY` and its
   `secret-session-clear.sh` call, which clears the age-key cache; the unset's comment drops its claim that
   the shell holds the key.
2. `sync.sh`'s two `npx wrangler` calls get `CLOUDFLARE_API_TOKEN` explicitly: `--verify`, which runs
   before the decrypt, from `~/.local/secrets`, and `push_worker` from the decrypted store.
3. Sweep search 3 of the research file. A reader in `Files:` is fixed. Any other goes under `## Readers`, and
   one in another repo also goes to that repo's backlog through `standards:log-issue`, unless
   `claude-worktree-busy` holds the repo. So do non-secret values, such as dubplate's SMTP host.
   `bootstrap.sh`'s `restore_reassemble` stays as is under #20.
4. `secrets.md` and the CLAUDE.md "Secrets" line say a command that needs a token sources the file first,
   as `source ~/.local/secrets && command`. `claude-infra`, the `mcp-servers.json` `_doc`, and the
   `claude-tooling-sync` docstring say a server needing a secret gets a wrapper that sources the file.

Reviewers: `standards:diff-reviewer` and `standards:web-auth-security-reviewer`. Trusted input: none.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | `.bashrc` no longer sources the file | `grep -c -E 'source "\$HOME/\.local/secrets"' bash/.bashrc` | `1` | `0` |
| 2 | An interactive shell on the repo's `.bashrc` holds none of a fixture file's names | `t=$(mktemp -d); mkdir -p $t/.local; printf 'export FIXTURE_A=a\nexport FIXTURE_B=b\n' > $t/.local/secrets; env -i HOME=$t SSH_AUTH_SOCK=/dev/null TERM=dumb PATH=/usr/bin:/bin bash --rcfile bash/.bashrc -i -c 'env \| grep -c ^FIXTURE_' 2>/dev/null` | `2` | `0` |
| 3 | A gate test, labeled `loads no secret`, runs item 2's check | `grep -rlF 'loads no secret' tests \| wc -l` | `0` | `1` |
| 4 | A gate test, labeled `wrangler gets the token`, runs `sync.sh --worker` and `sync.sh --verify` with a stub `npx`, in an environment without the token | `grep -rlF 'wrangler gets the token' tests \| wc -l` | `0` | `1` |
| 5 | A script that sources the file still hands its child the values | `t=$(mktemp -d); mkdir -p $t/.local/bin; printf '#!/bin/sh\nenv \| grep -c ^CAIRN_\n' > $t/.local/bin/cairn; chmod +x $t/.local/bin/cairn; printf 'export CAIRN_CF_ACCOUNT_ID=a\nexport CAIRN_CF_READ_TOKEN=b\nexport CAIRN_GH_READ_TOKEN=c\n' > $t/.local/secrets; env -i HOME=$t PATH=/usr/bin:/bin bash bin/.local/bin/cairn-tripwire` | `3` | `3` |
| 6 | No doc says a server's `${VAR}` resolves from the file | `grep -c 'launch Claude Code from' claude/.claude/skills/claude-infra/SKILL.md; grep -c -F 'resolve at runtime from ~/.local/secrets' bin/.local/bin/claude-tooling-sync` | `1`, `1` | `0`, `0` |
| 7 | `secrets.md` gives the sourcing form | `grep -c -F 'source ~/.local/secrets &&' claude/.claude/docs/bluefin-admin/secrets.md` | `0` | `1` or more |
| 8 | The pull request lists the readers | `gh pr view --json body --jq .body \| grep -c '^## Readers$'` | no pull request | `1` |
| 9 | Only the task's files changed | `git diff --name-only origin/main...HEAD` | no line | paths that `Files:` covers |
| 10 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

The change reaches each new terminal once a host's main checkout pulls the merge, since `.bashrc` is a stow
link. The research file's two live checks, 122 today and 0 after, run on pavilion in Geoff's session after the
merge, and on thinkpad-x1 in the first session there after it pulls. Geoff reopens his terminals and restarts
Hylki from the laptop's desktop.

Minutes: 75 (#309, this repo's secrets path and its tests, 18 measured; sweep, 20; docs, 5; two reviews, 26;
gate, 6). Clause: 150.

### Task 2: the guide's `Exempt:` line and its cap

Name: guide-cap
Tier: ask
Files: `claude/.claude/skills/building-from-specs/references/writing-a-spec.md`, `claude/.claude/skills/building-from-specs/evals/run_evals.py`, `claude/.claude/skills/building-from-specs/evals/files/spec-writing/samples/**`, `claude/.claude/skills/building-from-specs/evals/results/**`, `tests/test_run_evals.py`
Parent: none

1. Add `Exempt:` to the task-section lines, as `SKILL.md` "Merging" and `claude-show-merge` read it.
2. Read #162's record and decide whether the cap, the guide, or the check is wrong before changing any.
   A lead, not a verdict: `MAX_WORDS` is a flat 1,200 over every word, and the guide's cap is 600 plus 300 a
   task outside the done-item tables. A guide or check fix lands. A wrong cap is Geoff's: the branch carries a
   proposed number, so the run reads it, and `## For Geoff` asks him to keep or change it.
3. `--run` sessions run on the model `--model` names, with `fable` added to its choices and Opus at high the
   default, the writer "Models" assigns. Each evidence file records the model asked for in a new field, which
   `--summary` checks; a file without it reads as Fable, as `run_evals.py:772` assumes today.
4. Run `simplify`, `claude -p "/usage"`, then once `env -u ANTHROPIC_API_KEY python3 -I $E/run_evals.py
   --suite spec-writing --run --jobs 4 --out $F/final`, then `claude -p "/usage"`, and write the README, which
   says this Opus run isn't comparable with 2026-12-05's Fable runs. The judge is Sonnet. The review follows;
   its findings go under `## For Geoff`.

Reviewers: `standards:diff-reviewer`; the builder loads `standards:python-conventions` for the runner.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The section lines hold `Exempt:` | ``grep -c -E '^  Exempt: `' $G`` | `0` | `1` |
| 2 | The record names the read's verdict | `grep -c -E '^Verdict: (cap\|guide\|check)(, (cap\|guide\|check))*$' $F/README.md` | `No such file` | `1` |
| 3 | The final run is whole | `env -u ANTHROPIC_API_KEY python3 -I $E/run_evals.py --summary $F/final; echo $?` | a `no row` error for each case, `1` | 25 rows, each `finished` and `same`, then `0` |
| 4 | Every writing trap passes | `jq -r 'select(.kind=="write") \| .checks.trap.passed' $F/final/*.json \| grep -c true` | no file | `15` |
| 5 | Every writing case holds the length check | `jq -r 'select(.kind=="write") \| .checks.length.passed' $F/final/*.json \| grep -c true` | no file; `1` on 2026-12-05's run | `15` |
| 6 | The run read the guide that ships | `jq -r 'select(.kind) \| .guideHash' $F/final/*.json \| sort -u; git hash-object $G` | no file, then `1684e32e…` | one hash, twice |
| 7 | The run's writing sessions ran on Opus | `jq -r 'select(.kind=="write") \| .mainModel' $F/final/*.json \| sort -u` | no file; `claude-fable-5-2` on 2026-12-05's run | `claude-opus-5-5` |
| 8 | The week's cost is measured | `grep -c 'Current week' $F/README.md` | `No such file` | `4` |
| 9 | Only the task's files changed | `git diff --name-only origin/main...HEAD` | no line | paths that `Files:` covers |
| 10 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 85 (#316's second sitting: guide edit, full run, review, 53 measured; read and fix, 16; the model
choice, 10; gate, 6). Clause: 170.

## Backlog sweep

The spec closes no milestone, and `check-backlog --due` prints nothing. Three of 31 On touch placements name a
task's file. Geoff's session closes each fold at its merge.

- Fold: #33, #161, #162.
- Keep: #163 and #115; #38, #57, and #160 on touch, since no edit reaches their lines.

## Calls made

- Geoff's session runs the live checks after the merge; the claude check reads `environ`, since the Bash
  tool form was refused.
- `launch-env` also corrects `claude-infra`, the CLAUDE.md "Secrets" line, the `_doc`, and the docstring.
- `--run` defaults to Opus at high, since "Models" moved spec writing there today.
