## Both repos
| | dotfiles (/var/home/glw907/.dotfiles) | servers (/var/home/glw907/Projects/servers) |
|---|---|---|
| branch | main | main |
| `git status --porcelain \| wc -l` | 0 | 1 (`?? scripts/__pycache__/`) |
| `git worktree list` | 21 entries: main, plus 20 others (nested `.claude/worktrees/*`, 2 under `~/Projects/workstation-wt/`, 1 under `~/.claude/jobs/4837d614/tmp/dotfiles-wt`; 2 locked: agent-ac7e66b9832e21bd7, refinement-1) | about 56 entries: main plus nested `.claude/worktrees/*` (agent-*, bookmarks, mail, photos, etc.; credential-hygiene-b locked) |
| open BACKLOG items (`^- [ ]`) | 47 | 38 |

Open items whose body mentions a keyword (dotfiles BACKLOG.md):
- Keyword in the title or leading line, so likely relevant:
  - #10 Give cairn-run-gate per-leg timing in its run records (line 141).
  - #8 PR test CI for dotfiles (line 86).
  - #63 Add a no-argument `gate.sh` wrapper to the cairn-cms and site adapters (line 112; note dotfiles already has `scripts/gate.sh`).
- Keyword only in the body, so incidental (I did not read each body):
  - #12 Infra-sweep 2 leftovers
  - #13 Move the UI leftovers to the approval-queue backlog
  - #1 Fix the 22 pytest failures that read Homebrew Python 3.15 paths on pavilion
  - #23 Vale lints no file of `docs/voice/`
  - #29 tellgrader posthook tests fail in a worktree under /tmp
  - #53 Tighten `cleanroom`'s trust edges
  - #55 Unit-test `cleanroom`'s `verdict()` directly
  - #68 Close the Low findings from the workstation refinement pass 1 review
- No open item carries `shellcheck`, `shfmt`, `bluefin-admin`, `cloudflare-estate-inventory`, or `mx-switch` (my awk pass was lowercase-matched). Done items: `bluefin-admin` appears in #39-era done text at lines 190 and 211, and #40 (done, line 183) is about the gate.sh allow rules.

servers BACKLOG.md:
- #61 Keep the gate's gitleaks leg out of nested worktrees (line 71).
- #56 Make ward-book-check.py end on a network error with one line, and keep the gate's `__pycache__` out of the tree (line 76; this is the untracked `scripts/__pycache__/`).
- Body-only mentions (not read): #44 Tidy the webmail driver and theme build after the Bulwark pass, #54 Run the stalwart and mail-filters tests under ward's jq, #59 Bring Stalwart and Bulwark under maintenance mode.
- None names `mx-switch`, `shellcheck`, `shfmt`, `bluefin-admin`, or `cloudflare-estate-inventory`.

## Row 1. Gate lanes (dotfiles)

`check.sh` (99 lines) and `gate.sh` (21 lines) read in full. `check.sh` sets `set -uo pipefail`, `PYTHONDONTWRITEBYTECODE=1`, `cd` to the repo root, and runs every leg unconditionally.

The `run` helper (check.sh:15-23):
```
run() {
    echo ""
    echo "== $1 =="
    shift
    if ! "$@"; then
        echo "FAILED: $*" >&2
        fail=1
    fi
}
```
It collects failures and keeps going; the exit is `$fail`. It does no timing.

Legs in order (file `scripts/check.sh`):

| line | leg | checks |
|---|---|---|
| 37 | bash -n over tracked shell scripts | `bash -n` on every tracked file whose first line matches `^#!.*bash` (function at 25-35) |
| 38 | tellgrader go check | `make -C claude/.claude/skills/writing-voice/evals/tellgrader check` |
| 39 | ruff docstring rules | `scripts/check-py-comments.sh` |
| 56 | retired names absent | `git grep` for the old app and hook names, plus no tracked file under the old planning folder (function at 40-54) |
| 57 | non-cairn ROADMAP references absent | `scripts/check-roadmap-refs.sh` |
| 58 | roadmap-refs check test | `tests/check-roadmap-refs.test.sh` |
| 59 | claude-memory-write-check hook | `tests/claude-memory-write-check.test.sh` |
| 60 | vale-hook test suite | `uv run --with pytest --no-project python -m pytest tests/ -q` (the whole `tests/` directory) |
| 61 | vale style fixtures | `tests/vale/run-fixtures.sh` |
| 62 | check-drift initiatives leg | `tests/check-drift-initiatives.test.sh` |
| 63 | gather-dotfiles initiatives leg | `tests/gather-dotfiles-initiatives.test.sh` |
| 64 | secret-set.sh path overrides | `tests/secret-set-overrides.test.sh` |
| 65 | secret-set.sh value quoting | `tests/secret-set-quoting.test.sh` |
| 66 | secret store flags, lock, drop check | `tests/secret-store-flags.test.sh` |
| 67 | ws-pass-key agent-token read | `tests/ws-pass-key.test.sh` |
| 68 | claude-pass agent run | `tests/claude-pass.test.sh` |
| 69 | secret-receive --pass and the sudo dialog | `tests/secret-receive-pass.test.sh` |
| 70 | pass-count counts and hashes | `tests/pass-count.test.sh` |
| 71 | pass-access rows | `tests/pass-access.test.sh` |
| 72 | pass-sitting against the fake pass-cli | `tests/pass-sitting.test.sh` |
| 73 | check-drift Proton Pass leg | `tests/check-drift-proton.test.sh` |
| 74 | workstation-sync, workstation-syncthing, check-drift work leg | `tests/workstation-sync.test.sh` |
| 75 | check-moves draft check | `tests/check-moves.test.sh` |
| 76 | ci-green test | `node tests/ci-green.test.mjs` |
| 77 | cairn-run-gate vanish handling | `tests/cairn-run-gate.test.sh` |
| 78 | claude-clock-stop hook | `tests/claude-clock-stop.test.sh` |
| 79 | claude-denied-log hook | `tests/claude-denied-log.test.sh` |
| 80 | cairn-docs-cycle argument guard | `tests/cairn-docs-cycle.test.sh` |
| 81 | model-review-notify gates | `tests/model-review-notify.test.sh` |
| 82 | monitor-subscribe service | `tests/monitor-subscribe.test.sh` |
| 83 | phonebook units verify | `tests/phonebook-units.test.sh` |
| 84 | maintain-projects cases | `tests/maintain-projects.test.sh` |
| 85 | guidance citation (warning only) | `scripts/check-guidance-cite.sh` |
| 86 | guidance citation test | `tests/check-guidance-cite.test.sh` |
| 87 | claude-context-budget line cap | `tests/claude-context-budget.test.sh` |
| 88 | CLAUDE.md context budget | `bin/.local/bin/claude-context-budget claude/.claude/CLAUDE.md` |
| 89 | claude refs and retired phrases | `python3 scripts/check-claude-refs.py check --root .` |
| 90 | claude-tooling-sync lint | `bin/.local/bin/claude-tooling-sync lint --root .` |
| 91 | gitleaks working-tree scan | `gitleaks dir . --no-banner --redact` |

That is 38 `run` calls (the 3 function definitions are at 25, 40, and 44-54).

**Arguments or flags:**
- `check.sh` takes none. It never reads `$1`, and extra arguments are ignored.
- `gate.sh` takes only `--fresh`, passed through to `cairn-run-gate`; any other argument exits 2 with `usage: scripts/gate.sh [--fresh]` (gate.sh:11-15).
- Mismatch: `claude/.claude/settings.json:56` allows `Bash(bash scripts/gate.sh --scope-changed)`, and line 34 allows `bash scripts/gate/run-gate.sh *`. Neither exists in dotfiles (`scripts/gate/` is not found); `gate.sh` would reject `--scope-changed` with exit 2. These look like allow rules written for other repos or for a future lane.
- Servers' `scripts/check.sh` already has lanes: `--changed`, `--plan`, `--leg NAME` (check.sh:3-6, 19-33), and its CI at `.github/workflows/check.yml` runs it.

**Timing records:**
- The scripts themselves record nothing. There is no timing in `check.sh` or `gate.sh`, and `run` does not time legs.
- `cairn-run-gate` (bin/.local/bin/cairn-run-gate, 483 lines) appends one JSON line per run to `~/.local/state/cairn-run-gate/runs.jsonl` (`CAIRN_GATE_RECORDS_DIR` overrides; header lines 77-92; write at 191-199). The file is 4039 lines, 1,899,296 bytes. Of those, 460 lines are for `bash scripts/check.sh`. Receipts are in `~/.local/state/cairn-run-gate/receipts/`.
- One record's shape (a dotfiles `check.sh` run):
```
{"kind":"gate","gate":"bash scripts/check.sh","tree":"23e3…","toplevel":"/var/home/glw907/.dotfiles","branch":"main","head":"e3ad6ea…","lane":"light","start":"2026-11-10T19:12:46Z","end":"2026-11-10T19:36:59Z","lockWaitSeconds":1292,"exit":0,"outcome":"exit"}
```
- The granularity is whole gate (start, end, lock wait); there is no per-leg field. `cairn-run-gate --records <toplevel> <branch>` sums them (lines 114-145). Open item #10 in the dotfiles BACKLOG is "per-leg timing in its run records". `.claude/skills/dotfiles-pass/SKILL.md:20` says the gate "takes about 76 seconds, so no narrower lane exists."

**Legs that depend on a subset of the tree** (each is a test of one script, so a `--changed` lane could skip it when its script and test are untouched):
- Lines 58-59, 62-75, 77-84, 86-87: a `tests/<name>.test.sh` for one `bin/.local/bin` script or `scripts/` file.
- Line 76: `ci-green.test.mjs`.
- Line 38: tellgrader's Go check depends only on `claude/.claude/skills/writing-voice/evals/tellgrader/`.
- Line 61: Vale fixtures, depending on the Vale config and `tests/vale/`.
- Always-global legs: 37, 56, 57, 85, 89, 90, 91, and 88 (it checks only `CLAUDE.md`).
- Complication: line 60 is one pytest run over all of `tests/`, so it cannot be skipped per script without a mapping from changed file to test file. There is no such mapping in the repo today.
- Complication: dotfiles has no `origin/main` diff convention yet. Servers' `--changed` diffs against `origin/main` plus the working tree and is the existing pattern to copy.

**Callers of `check.sh`:**
- `.github/workflows` is not found in dotfiles, so there is no CI. BACKLOG #8 "PR test CI for dotfiles" is open.
- `scripts/gate.sh:17` calls it through `cairn-run-gate`.
- `.claude/skills/dotfiles-pass/SKILL.md:16-17, 51` names it.
- `claude/.claude/CLAUDE.md:71` names `gate.sh` as wrapping `check.sh`.
- `claude/.claude/skills/mail-tend/SKILL.md:113` says to run it as `bash scripts/check.sh </dev/null`.
- `claude/.claude/docs/claude-tooling.md` and `unattended-work-guards.md` also mention it (not read line by line).
- `scripts/githooks/pre-commit` does not call it; it only blocks secret-shaped staged content.

**Smallest change for row 1 (dotfiles):**
- `scripts/check.sh`: add flag parsing (it has none), `--changed` using `git diff origin/main` plus the working tree, and a per-leg predicate before each `run`. Time legs in `run()` with `date +%s`.
- `scripts/gate.sh`: widen the argument `case` (lines 11-15) to pass `--changed`, and remove the "unknown argument" exit-2 for it.
- Optionally `claude/.claude/settings.json:54-56` for allow rules, and `.claude/skills/dotfiles-pass/SKILL.md:16-23`.
- Blocker: `gate.sh` hands `cairn-run-gate` a fixed string `'bash scripts/check.sh'`, and the receipt and state are keyed by gate string. A `--changed` run would need a different string (for example `'bash scripts/check.sh --changed'`) so it does not share a receipt with the full run.

## Row 2. Bash lint (dotfiles)

- **Today:** `check.sh` lints bash only with `bash -n`, via `check_bash_syntax` (lines 25-35, called at 37):
```
if head -1 "$f" 2>/dev/null | grep -q '^#!.*bash'; then
    bash -n "$f" || ok=1
```
  It runs over `git ls-files` and selects by bash shebang.
- **No shellcheck or shfmt leg:** `grep` for `shellcheck` or `shfmt` in `scripts/`, `bin/`, and `tests/` finds only inline `# shellcheck disable=` or `source=` directives. These are in `bin/.local/bin/cairn-tripwire:12`, `workstation-install:42`, `check-drift:408`, and `tests/cairn-docs-cycle.test.sh:17,26`. A test fixture string at `tests/test_claude_block_pass.py:282,296` is not a run.
- **Installed:**
  - `command -v shellcheck` gives `/home/linuxbrew/.linuxbrew/bin/shellcheck`, and `brew list --versions shellcheck` gives `shellcheck 0.11.0`.
  - `command -v shfmt` gives `/home/linuxbrew/.linuxbrew/bin/shfmt`, and `brew list --versions shfmt` gives `shfmt 3.14.1`.
- **Servers' CI** (`.github/workflows/check.yml`) downloads shfmt v3.14.1. Servers' `leg_shell` (check.sh:~86 onward) is the existing model for a shell leg.
- **Bash script count:**
  - 82 tracked regular files have a bash shebang, matching check.sh's own rule.
  - 83 files match a bash or sh shebang or a `.sh` suffix. 39 tracked files end `.sh`.
  - Three largest: `bluefin/bootstrap.sh` 889 lines, `tests/cairn-run-gate.test.sh` 507 lines, `bin/.local/bin/cairn-run-gate` 483 lines.
- **Config:** no `.shellcheckrc` and no `.editorconfig` (checked with `ls -a` and `git ls-files`).
- **Manifest for a Homebrew package:** `bluefin/Brewfile` (86 lines). The tier policy is at `claude/.claude/docs/bluefin-admin.md:50`, and `check-drift` runs `brew bundle check --file` against it (check-drift:284-285). Both tools are already recorded:
```
brew "shfmt"
brew "shellcheck"   # bash lint; adopted 2026-08-30 after check-drift flagged it installed-unmanifested
```
  Two other example lines: `brew "gitleaks"     # staged-secret scan in the pre-commit hook and scripts/check.sh` (line 71) and `brew "jq"` (line 16). Nothing needs installing or recording.
- **Smallest change:**
  - `scripts/check.sh`: add a shellcheck leg over the same bash-shebang file list. Optionally add `shfmt -d`.
  - Optionally add a new `.shellcheckrc`.
- **Complications:**
  - The first run over 82 scripts will probably surface findings, and I did not run it (read-only). The leg should start as warning-only, like line 85's guidance-cite, or carry a recorded baseline.
  - shfmt would flag formatting across scripts that were never formatted. With no `.editorconfig`, indent style is undefined (servers uses 2-space).
  - `check_bash_syntax` loops over `git ls-files`; the new leg can reuse that file list.

## Row 3. Doc splits (dotfiles `claude/.claude/docs/`)

| file | bytes | lines |
|---|---|---|
| bluefin-admin.md | 33,342 | 493 |
| cloudflare-estate-inventory.md | 21,124 | 245 |

**bluefin-admin.md** (preamble, lines 1-17, sits before the first `##`). Each row is the section start line, the section's line count, and its bytes:

| section | lines | bytes |
|---|---|---|
| 18 Software-tier policy | 67 | 3,650 |
| 85 Command map | 36 | 2,408 |
| 121 /tmp is a quota'd tmpfs | 12 | 831 |
| 133 Calm desktop (Geoff, 2026-09-29) | 23 | 1,194 |
| 156 gsettings: always /usr/bin/gsettings | 13 | 815 |
| 169 Update cadence and rollback | 32 | 1,974 |
| 201 /etc drift discipline | 62 | 5,066 |
| 263 Browsers | 40 | 2,653 |
| 303 Headless real-terminal capture | 22 | 1,408 |
| 325 SELinux for restored data | 15 | 539 |
| 340 Secrets: installing, receiving, and Proton Pass | 83 | 6,870 |
| 423 Phone checks without a phone (Geoff, 2026-10-29) | 19 | 1,345 |
| 442 Google Workspace (gws, clasp) | 34 | 2,492 |
| 476 Email | 18 | 1,151 |

**cloudflare-estate-inventory.md** (preamble, lines 1-10):

| section | lines | bytes |
|---|---|---|
| 11 API token scheme (Geoff, 2026-10-18) | 86 | 8,629 |
| 97 Authorization: how each thing is reached non-interactively | 103 | 8,411 |
| 200 What's installed (snapshot 2026-07-07; verify live before acting) | 36 | 2,724 |
| 236 Regenerate the live inventory | 10 | 626 |

**References** in dotfiles `claude/` and `.claude/` (excluding `claude/.claude/docs/record/` dated snapshots, and worktrees). Grouped by section named:

*bluefin-admin.md, whole file, no section named:*
- `claude/.claude/CLAUDE.md:45` ("read before browser work"; the content is the Browsers section)
- `claude/.claude/CLAUDE.md:51` ("GID gotcha in `bluefin-admin.md`"; most likely in the `/etc` drift or Secrets section, unverified)
- `claude/.claude/CLAUDE.md:53` (software tiers; the content is Software-tier policy)
- `claude/.claude/CLAUDE.md:70` (manifests; Software-tier policy)
- `.claude/skills/dotfiles-pass/SKILL.md:47` (manifest; Software-tier policy)
- `claude/.claude/docs/oom-defense.md:6` ("/etc install"; /etc drift discipline)
- `claude/.claude/skills/google-sheets/SKILL.md:30` ("the command in `bluefin-admin.md`"; Google Workspace)

*"Calm desktop":*
- `claude/.claude/CLAUDE.md:65`

*"Secrets":*
- `claude/.claude/CLAUDE.md:116`
- `claude/.claude/skills/proton-pass/SKILL.md:10`

*"Google Workspace (gws, clasp)":*
- `claude/.claude/CLAUDE.md:121`
- `claude/.claude/skills/google-sheets/SKILL.md:13`

*"Email":*
- `claude/.claude/instructions/fastmail-api.md:5`

*cloudflare-estate-inventory.md, whole file, no section named (token scheme or authorization by content):*
- `claude/.claude/CLAUDE.md:99` ("Account id, token scopes, D1/R2/workers/Access, and how each secret is reached")
- `claude/.claude/docs/claude-md-archive.md:38`
- `claude/.claude/docs/test-accounts.md:68` ("Scopes and the ownership exception")
- `claude/.claude/docs/test-accounts.md:88` ("the production exposure")
- `claude/.claude/instructions/ai-operational-rules.md:17` ("Token scopes are recorded centrally")

*Cross-references between the two files:*
- `cloudflare-estate-inventory.md:198` cites `bluefin-admin.md` "Secrets".
- `bluefin-admin.md:415` cites `cloudflare-estate-inventory.md`.

*Outside the trees you named (found on the way, so a split would touch them too):*
- `bin/.local/bin/check-drift:173` ("Secrets")
- `bin/.local/bin/kitty-headless-shot:97,123` ("tier 5")
- `bin/.local/bin/cleanroom:142`
- `tests/test_claude_block_pass.py:287` (a string fixture that greps the file)
- `bluefin/bootstrap.sh:449` ("Secrets")
- `bluefin/SECOND-WORKSTATION.md:25`
- `docs/STATUS.md:64` ("Update cadence and ...")
- `BACKLOG.md:128, 190, 211`

I did not search other repos (cairn, servers, and others carry copies of this doc set in their own CLAUDE.md files; not checked).

**Checker:** `scripts/check-claude-refs.py` (docstring read):
- It scans `claude/.claude/` agents, authored skills, workflows, `docs/` (excluding `docs/record`), output-styles, instructions, and `CLAUDE.md`, for `.md` and `.js`. Dated-prefix paths and `evals/research` are excluded.
- It runs three checks:
  - `dead-reference`: a single-backtick span that starts with `~` or `/` must resolve to a real path.
  - `relative-link`: a relative markdown link target must resolve, with the `#anchor` stripped.
  - `retired-phrase`: phrases from `claude/.claude/tooling/retired-phrases.txt` must not appear.
- Consequence for a split: the checker validates file paths only. It does not check section names, so the quoted references like `"Secrets"` and `"Calm desktop"` are unchecked. A split that deletes or renames `bluefin-admin.md` would fail `dead-reference`; a split that keeps the file but moves a section breaks the quoted names silently.
- `.claude/skills/dotfiles-pass/SKILL.md` is outside its scan set (it scans `claude/.claude/` only).
- It runs as check.sh:89.

**Smallest change for row 3:**
- Move one or two large sections into a new file under `claude/.claude/docs/`, for example Secrets (83 lines) out of `bluefin-admin.md`, or API token scheme (86 lines) out of `cloudflare-estate-inventory.md`.
- Re-point the section-named references: `CLAUDE.md:116`, `proton-pass/SKILL.md:10`, `cloudflare-estate-inventory.md:198`, `check-drift:173`, `bootstrap.sh:449`.
- Leave a one-line pointer in the source file for the whole-file references.

## Row 4. `mx-switch.sh` (servers)

- **Size:** `scripts/mx-switch.sh` is 2,114 bytes and 54 lines. `tests/mx-switch.test.sh` is 1,594 bytes. The script is tracked on main; it also exists in every worktree.
- **Usage text** (mx-switch.sh:2-6; the same string `usage: mx-switch.sh prepare|ward|fastmail` is used at 27, 42, 47, 51):
```
# Point 907.life's apex MX declaration at ward or back at Fastmail, for the mail cutover (Pass 6 C1).
# Usage: mx-switch.sh prepare    move the apex MX lines from cloudflare/dns/ward into cloudflare/dns/mx
#                                unchanged, and copy them to cloudflare/rollback/mx
#        mx-switch.sh ward       declare the single apex MX `@ MX ward.907.life prio=10`
#        mx-switch.sh fastmail   declare the apex MX from cloudflare/rollback/mx again
```
- **`fastmail` code path** (lines 46-50, then the common tail at 53-54):
```
fastmail)
  [ "$#" = 1 ] || die "usage: mx-switch.sh prepare|ward|fastmail"
  [ -s "$rollback" ] || die "no $rollback to restore"
  cp "$rollback" "$dns/mx"
  ;;
```
  It edits `cloudflare/dns/mx` only. `rollback=$dir/rollback/mx` (line 16), and `CLOUDFLARE_DIR` overrides the `cloudflare/` directory for tests (line 14). Publishing stays with `cloudflare/dns.sh --apply`.
- **Live state today:**
  - `cloudflare/dns/mx` is `@ MX ward.907.life prio=10`.
  - `cloudflare/rollback/mx` holds `@ MX in1-smtp.messagingengine.com prio=10` and `@ MX in2-smtp.messagingengine.com prio=10`, the two Fastmail lines.
- **References to the script (main checkout, excluding worktrees):**

| file:line | what |
|---|---|
| `tests/mx-switch.test.sh:2,7` | the test, which runs the script in a scratch dir |
| `docs/runbook.md:307` | "Switch the apex MX and roll it back" section; names `mx-switch.sh ward` and `mx-switch.sh fastmail` |
| `docs/runbook.md:309` | cutover order, `mx-switch.sh prepare` then `ward`; says to run `mx-switch.sh fastmail` on rollback |
| `docs/cutover-log.md:82,83` | records the `prepare` and `ward` runs on 2026-10-22 |
| `cloudflare/dns/ward:12` | comment that the apex MX moved to `cloudflare/dns/mx` (names the script) |

  - The reference to the rollback path `cloudflare/rollback/mx` also appears in the script and in `runbook.md:307`.
  - `check.sh` does not name it. The tests leg runs `tests/harness/run.sh`, which presumably globs `tests/*.test.sh`; I did not open the harness to confirm.
  - CI (`.github/workflows/check.yml`) runs `scripts/check.sh`, so the test runs there.
  - No other script references it. `imap-sweep.sh` has its own `rollback` mode, gated on `apex_mx_is_ward`, which reads the MX but does not call `mx-switch.sh`.
- **Does `docs/decisions.md` record Fastmail as retired?** Not found. `grep -i` for `retire`, `cancel`, `decommission`, `lapse`, and `T+30` in that file matches nothing about Fastmail. It has 10 Fastmail lines, which record the migration:
  - Line 9: "Mail moves from Fastmail to Stalwart".
  - Line 19: "All four Fastmail users move to Stalwart".
  - Line 21: "Fastmail's Trash and Junk stay behind".
  - Line 44: the migration reuses the Fastmail app password and API token.
  - Line 88: Geoff's 2026-10-20 mail-scope ruling, which names the two unused Fastmail logins.
  - Lines 93, 95, 105, 107, 115: more migration and scope rulings.
- **Retirement is implied elsewhere:** `docs/runbook.md:309` says "Fastmail's SPF and DKIM stay valid until T+30", so Fastmail is not yet formally retired there either. The retirement fact lives in the user's global CLAUDE.md ("Fastmail is retired; facts in `~/Projects/servers` (`docs/decisions.md`)"), but `decisions.md` itself has no entry saying so.
- **Smallest change:**
  - Remove or archive the `fastmail` branch (lines 46-50) and update the usage text (lines 6, 27, 42, 47, 51).
  - Edit `tests/mx-switch.test.sh`.
  - Edit `docs/runbook.md:307,309`.
  - Optionally add a `decisions.md` entry recording the retirement.
- **Complications:**
  - The `fastmail` mode is the documented rollback (`runbook.md:309`), so removing it removes the only scripted way back, and `cloudflare/rollback/mx` stays committed.
  - Dropping the mode requires deciding what `prepare` does with the rollback copy.
  - `docs/cutover-log.md` is a historical record and should keep its references.
  - The date Fastmail actually ends (T+30 from the 2026-10-22 cutover, which is about 2026-11-21) is a fact only the user can confirm; I found no recorded end date.