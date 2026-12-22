# Evidence for the light work and monthly review spec

This file holds the probes, searches, and counts behind
`../../specs/2026-12-21-light-lane-review-spec.md`. Every command ran on 2026-12-21 on thinkpad-x1, Claude Code
2.1.353.

## Probes

### Plain `/doctor`, unattended

Two runs, each `env -u ANTHROPIC_API_KEY claude -p "/doctor" --model haiku < /dev/null`. Both exited 0 and changed
nothing, and `git status --short` in `~/.dotfiles` printed nothing afterward.

| Run | Where | Lines | What it proposed |
| --- | --- | --- | --- |
| 1 | the scratchpad | 59 | Turn off 6 skills and 2 plugins, update to 2.1.354, and look at `poplar`, which pins `bypassPermissions` |
| 2 | `~/.dotfiles` root | 74 | Turn off 9 skills (`cairn-pass` and `site-pass` among them) and 2 plugins. No permission rules. Install healthy, version current |

Both runs end with a numbered question ("Clean up everything?") and wait. Its "remove" verdicts rest on use
counters, and run 2 itself says the two pass skills may only be unused because no cairn or site build ran: the
output is input to a review, never a list to apply.

### `/fewer-permission-prompts`, unattended

Run in plan mode with Edit and Write disallowed. It exited 0, the tree stayed clean, and it proposed six rules for a
project file that doesn't exist (`~/.dotfiles/.claude/settings.json`):

| Rule | Calls in the scan |
| --- | --- |
| `Bash(claude-sessions *)` | about 110 |
| `Bash(claude-worktree-busy *)` | about 34 |
| `Bash(check-backlog *)` | about 17 |
| `Bash(claude-waiting *)` | about 8 |
| `Bash(flatpak list *)` | about 8 |
| `Bash(flatpak remotes)` | 4 |

Checked for writes: `claude-sessions` writes only a log of the stale rows it corrected, `claude-waiting` writes
nothing (its docstring), `claude-worktree-busy` only reads, and `check-backlog`'s two options (`--next-id`,
`--due`) only report. The tracked `claude/.claude/settings.json` holds 143 allow rules and none of these six.

The permissions page (<https://code.claude.com/docs/en/permissions>) says "A `*` at the end, with a space before
it, also matches the bare command. `Bash(ls *)` matches `ls`." It also lists `permissions.denyInsteadOfPrompting`
and says that from 2.1.345 auto mode ignores an "allow" from hooks in a skill, command, or subagent.

### Usage

`claude -p "/usage"`: "Current week (all models): 40% used · day 3 of 7" and "Current week (Fable): 8% used".

### Feeds

| Source | Probe | Result |
| --- | --- | --- |
| Claude Code releases atom | fetch | Current: v2.1.354 at 2026-12-21T19:35:06Z |
| "What's new" | WebFetch | Stale: newest entry "Week 37, September 7–11, 2026" |
| Changelog `https://code.claude.com/docs/en/changelog.md` | WebFetch | Current at 2.1.354 |
| Official plugins, awesome-claude-code, superpowers | `curl` of `/commits/main.atom` | 200 for all three |
| Simon Willison | the README's `feeds.simonwillison.net` URL failed; `https://simonwillison.net/tags/claude-code.atom` | 200, newest entry 7 Dec |
| Anthropic engineering | WebFetch | Newest post Nov 25 |
| r/ClaudeCode | WebFetch, `.rss?t=month`, old.reddit, `top.rss` | Blocked, 404, blocked, 429 |

### Plugins

`claude plugin list --json` on thinkpad-x1 lists `frontend-design`, `gopls-lsp`, `standards`, `tui-design`,
`typescript-lsp`, and the built-in plugins. `hookify` isn't installed. Its JSON keys are
`enabled,id,installPath,installedAt,lastUpdated,projectEnabled,scope,version`.

`claude-tooling-sync verify` reports a plugin that is enabled but not installed. It doesn't install one, and
`workstation-update` updates only installed plugins, so each host needs `claude plugin install` once. That command
hasn't run in Claude Code for `hookify`.

## The `hookify` plugin

The marketplace cache holds it at
`~/.claude/plugins/marketplaces/claude-plugins-official/plugins/hookify`, version 0.1.1, Apache-2.0. It has four
python3 hooks (PreToolUse, PostToolUse, Stop, UserPromptSubmit), each with a 10-second timeout. The hooks read
`.claude/hookify.*.local.md` from the session's working folder and the transcript, and write nothing. The
PreToolUse hook with no rule files took 43, 26, and 26 ms, exited 0, and printed `{}`.

## A measure for "needed"

Blame age failed: lines older than 90 days by `git blame` were 0 of 310 in `building-from-specs/SKILL.md`, 0 of 142
in `writing-a-spec.md`, and 29 of 120 in the global `CLAUDE.md`, because rewording resets blame.

Section citations work. A section is each `##` or `###` heading of a process file. It's cited when its quoted name
appears, within 90 days, in a merged pull request's `## Planning misses`, `## Decisions`, or `## Review` section, or
in a denials-log row. Over 1,000 merged pull requests since 2026-09-22 (the search's limit), `SKILL.md` had 11
sections, 2 of them never cited ("A session at work", "After Geoff approves a spec"). `writing-a-spec.md` had 5,
each cited.

A section's age is the date its heading first appears, by `git log -S"<heading>" --format=%as --reverse` on the
file. "## A session at work" dates from 2026-11-21 and "## After Geoff approves a spec" from 2026-12-13, so
neither is old enough to be a cut today. "## Direct changes" also dates from 2026-11-21. The process files are
the `building-from-specs` skill and its references, the three pass skills, `claude-infra`, and the global
`CLAUDE.md`.

The denials log is per host. The review reads only the log on the host where it runs, so a refusal on the other
host never counts as a citation. That's a known gap in the measure.

## The gate in `household-it`

`scripts/check.sh` already has `--changed`, `--plan`, and `--leg`. Today's plans, each exit 0:

| Changed files | Legs planned |
| --- | --- |
| `roles/stalwart/accounts.json` | `json`, `gitleaks`, `protection`, `docs`, `container`, `tests` |
| `roles/mail-filters/data/kinds.tsv` | `gitleaks`, `protection`, `docs`, `container`, `sieve`, `tests` |
| `roles/stalwart/accounts.json` and `scripts/check.sh` | `shell`, `json`, `gitleaks`, `protection`, `docs`, `container`, `tests` |
| `roles/newrole/data/x.txt` | `gitleaks`, `protection`, `docs`, `container`, `tests` |

The workers leg that failed in #96 is already skipped under `--changed`. What still runs is the container leg and
the whole harness. `SERVERS_CHANGED_FILES=roles/stalwart/accounts.json bash scripts/check.sh --changed --leg tests`
exited 0 and printed `harness: 50 test file(s), ok` and `gate: ok`. The container fixtures name neither
`stalwart` nor `mail-filters`, so a data edit loses nothing when that leg is skipped. The docs leg's `check-docs.py` counts
`roles/<folder>/` names against the README's Systems rows, so a path in a new role keeps the docs leg.

Picking tests by name fails. There are 24 files under `roles/*/data/`, and many, such as `newsletters.txt`, are
named by no test. `tests/mail-filters-preview.test.sh` reads all of `roles/mail-filters/data/` through
`scripts/mail-filters.sh` without naming a data file, and `tests/bulwark.test.sh:59` greps `roles/*/*.json`. So
the data lane runs the whole tests leg and skips only the container and docs legs. The harness prints
`== <file>` before each test, which the done items count.

`SERVERS_CHANGED_FILES=<file> bash scripts/check.sh --changed --leg tests` ran for `kinds.tsv` and for
`accounts.json`. Each exited 0, printed `harness: 50 test file(s), ok`, and printed both
`== mail-filters-preview.test.sh` and `== bulwark.test.sh`. With no `origin/main` (a clone with that ref deleted), the
`accounts.json` plan is `json gitleaks protection docs container tests`, the full plan.

`bash tests/check.test.sh` prints 19 `ok` lines and exits 0.

#96 asks for the privacy check too. `scripts/privacy-check.sh` is for "public-repo files, commit messages, PR
bodies". It exits 1 on `accounts.json`, which holds the technical login by design (`tests/stalwart.test.sh:145`),
and 0 on `kinds.tsv`. `gh repo view` reports household-it as private, so the data lane leaves the check out.

## Rulings already in memory

`feedback-small-config-ceremony.md`, in the `~/.dotfiles` project memory on thinkpad-x1, records Geoff (the
`/home` project folder is a symlink to the `/var/home` one, so `find` counts one file and one `MEMORY.md` line):
"this seems like quite a bit of ceremony for a small config change." (2026-11-26); a guard on the unattended
`workstation-*` scripts "seems small enough that you could just make the change directly without the full
ceremony." (2026-12-02); and "just a few changes in a script, so we don't need a bunch of ceremony."
(2026-12-17). Its rule: a pull request only when a change touches secrets or a sign-in path, or changes what an
unattended run does. household-it's `small-config-capture-lands-directly.md` records "This should be easier than
that." (2026-11-16): the config record of a live fix lands from a worktree, through the gate, as a push of `HEAD:main`.

The skills guide (<https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>): "`SKILL.md`
serves as an overview that points Claude to detailed materials as needed, like a table of contents in an
onboarding guide." It also says "Keep references one level deep from `SKILL.md`."

## Searches

| Search | Hits | Disposition |
| --- | --- | --- |
| `git grep -l '"Direct changes"'` in `~/.dotfiles`, outside `docs/`, the backlog, `bluefin/DAKOTA-MOVE.md`, and `**/evals/results/**` | 5 files | All change: `SKILL.md:8`, `CLAUDE.md:12` and `:114`, `dotfiles-pass:46`, `claude-infra:42`, `mail-tend:104` |
| The same, inside the excluded paths | 7 | Records, left alone |
| `grep -rn '"Direct changes"'` in `~/Projects` | 0 | None |
| "light lane" across the repos | 5 | Means `CAIRN_GATE_LANE=light`: household-it `scripts/check.sh:2` and `docs/contributing.md:126`, `dotfiles-pass:21`, `unattended-work-guards.md:193`, `site-pass:30` |
| "quick lane" in household-it | 2 | The mail system's data lane (`docs/systems/mail.md:169`, `decisions.md:152`, Geoff 2026-10-24) |

The global `CLAUDE.md` is 120 lines. `claude-context-budget` caps it at 120 and exits 0 on it today.

## Ask-only matches

`claude-show-merge --ask-only glw907/workstation` matches `claude/.claude/settings.json`,
`claude/.claude/skills/building-from-specs/**`, `claude/.claude/CLAUDE.md`, and `.claude/skills/dotfiles-pass/**`.
It matches none of `docs/model-review/**`, `bin/.local/bin/model-review-notify`, `tests/model-review-notify.test.sh`,
`claude/.claude/docs/claude-tooling.md`, `claude/.claude/skills/claude-infra/**`, or
`claude/.claude/skills/mail-tend/**`. household-it's list includes `scripts/**`.

## Denials, 2026-11-21 to 2026-12-22

12 rows. The ones that bear on the spec: 2026-11-24, an Edit of `~/.claude/settings.json` (Undermining Oversight);
2026-12-11, `git add claude/.claude/CLAUDE.md … && git commit` in the main `~/.dotfiles` checkout (Unsanctioned
Communication). The rest are a `claude rm`, a polling loop, `tech-mail` and `wardq` calls, curl downloads of
`shellcheck` and `shfmt`, and a mail-expire compound command. None names `check.sh`, `model-review-notify`,
`claude plugin`, or `gate.sh`.

## Minutes

`task-report`: household-it planned median 65 and actual median 30 (p90 108, n 11), CI wait median 19.4;
workstation planned median 45 and actual median 19.5 (p90 84, n 52), local gate median 12.9. Like tasks:
workstation 313 (`claude-infra` skill, 8 actual), 310 (docs, 9), 314 (5), 350 (84); household-it 52 (backlog gate
leg, 30), 60 (20), 65 (25).

## Sessions

`claude-worktree-busy`: `~/.dotfiles` 0, initiatives 0, household-it 1 (a `restore-drill.test.sh` run). Live:
`mail-kinds-chain` (interactive, household-it, idle), `mail-corrections` (background, household-it worktree,
working), and this coordinator. `~/.dotfiles/docs/STATUS.md` names no work on the review files. household-it has no
STATUS file.

## Handed over from spec 1

`docs/model-review/state.json` holds a `pages.advisor` entry (`jq '.pages | has("advisor")'` prints `true`). Spec
1 retires the advisor and leaves the entry to this spec. Sessions edited the tracked `claude/.claude/settings.json`
on 2026-12-18 (`6209212a`) and 2026-12-19 (`8dd66291`) without a refusal.
