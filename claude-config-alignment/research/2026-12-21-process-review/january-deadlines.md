# January deadlines: the evidence

This file holds the evidence behind `specs/2026-12-21-january-deadlines-spec.md`. Every check ran on thinkpad-x1
on 2026-12-21 (Anchorage time), unless a line says otherwise.

## Gates today

- **Workstation.** `bash scripts/gate.sh` at `dea5e613`, level with `origin/main`, printed `gate exit: 1`. The
  one failure is `FAILED tests/test_claude_show_merge.py::test_cairn_cms_list_follows_cairn_build`, with
  `AssertionError: assert ['cloudflare.....*.config.ts'] == []` (1 failed, 1232 passed, 28 skipped). The
  shellcheck leg passes on 0.12.0. The workstation has no `.github/workflows`, so it has no CI pin.
- **initiatives.** `bash scripts/test.sh` exits 1 on one line, `FAIL read row rc=0`, from
  `repo-organization/tools/tests/inventory/inventory.test.sh:192`. Line 191 runs `"$tool" --local` with no
  `--host`. The tool's `--host` defaults to `socket.gethostname()` (`tools/inventory:757`), and `check_rows`
  exempts read rows on thinkpad-x1, so the test passes only off the laptop. CI on main passes.
- **household-it.** `bash scripts/check.sh --leg shell` prints `FAIL shell`: 9 shellcheck warnings and 5 shfmt
  diffs (list below). The full `bash scripts/check.sh < /dev/null` in the main checkout prints `gate: FAILED`,
  failing `shell`, `gitleaks`, `workers` (`cloudflare/monitor: run npm ci first`, and the same for
  `cloudflare/mta-sts`), and `container` (`two sshd drop-ins named ...`). Backlog #95 says gitleaks and
  container fail only because the main checkout holds nested worktrees. CI on main passes.
- **dubplate.** CI pins `PIN_SHELLCHECK_VERSION: 0.12.0` since `472c0655` (2026-12-12). Its shellcheck leg
  (`shellcheck -x -P scripts` over 6 scripts) exits 0 on 0.12.0, and its gate runs no shfmt. Its half of #168
  has landed.
- **phonebook.** `bash scripts/check-scripts.sh` exits 0 on 0.12.0. CI installs shellcheck v0.11.0
  (`.github/workflows/ci.yml:34-37`) and runs no shfmt. Geoff put phonebook in maintenance mode on 2026-11-01.

## household-it shell findings

shellcheck 0.12.0, `-x --severity=warning`: SC2337 at `roles/immich/swap.sh:13`, `roles/stalwart/install.sh:41`,
`scripts/drill-remote.sh:280`, `scripts/imap-sweep.sh:127` and `:129`; SC2336 at
`tests/bulwark-theme.test.sh:24`, `tests/container/run-fixtures.sh:22`, `tests/dry-run.test.sh:213`; SC2115 at
`tests/server-restore.test.sh:178`. #95 also listed `scripts/mail-filters.sh:239` and
`tests/sieve-run/run.sh:181`; neither warns today.

shfmt 3.15.0 diffs: `scripts/dry-run.sh`, `scripts/lib/app-password-check.sh`, `scripts/restore-drill.sh`,
`scripts/tech-mailbox-setup.sh`, `tests/container/checks.sh`.

CI today (`.github/workflows/check.yml:25`) downloads `shfmt_v3.14.1_linux_amd64` with no checksum and installs
no shellcheck, so the runner's preinstalled one runs. The release digests, read with `gh release view`:

- `shellcheck-v0.12.0.linux.x86_64.tar.gz`:
  `11b3672390576d2dc9d7172d52d51a90f917100b07e0f840a1a96bcc6bc9294e`, the value dubplate pins.
- `shfmt_v3.15.0_linux_amd64`: `f2492d84c0608cccadabf7b1f94f0b669352f17c5d19ecac5f1418b6835f5e41`.

The SC2336 wiki page (`https://raw.githubusercontent.com/wiki/koalaman/shellcheck/SC2336.md`) gives `cp -R` as
the fix. Both SC2337 lines in `roles/` are `if ! cmd | grep -q ...`, so a failing `cmd` must still count as a
miss. `README.md` links each of the six files in `docs/records/`, and none is a dependency survey.

household-it's main moved after these runs, through `0f921fde` and then `dfc616e` (pull request 68,
`worktree-mail-corrections`). The changed shell files
(`roles/mail-filters/install.sh`, `roles/mail-filters/mail-filters`, `scripts/ward-mail-sort.sh`,
`tests/fakes/curl-jmap`, `tests/mail-filters.test.sh`, `tests/ward-mail-sort.test.sh`), read from main with
`gh api`, pass shellcheck 0.12.0 at warning severity and shfmt 3.15.0 under the repo's `.editorconfig`. CI on
`7a968134` passed. On `dfc616e`, read with `git archive`, the shell leg still fails on exactly the nine warnings
and five shfmt files above; pull request 68's shell files pass both tools, and it changed `README.md`.

CI's log prints no shellcheck version. Its "Set up job" names the image (`ubuntu-26.04`, `20261214.36`) and its
Included Software page, which, read with `gh api` from `actions/runner-images` at `ubuntu26/20261214.36`, lists
`shellcheck 0.11.0-2`. dubplate's "Confirm the pinned tools" step prints `shellcheck --version` (its
`check.yml:126`); `gh run view <id> --log | grep -E -o 'version: 0\.12\.0$|v3\.15\.0$' | sort -u` on its latest
run printed `version: 0.12.0`, and on household-it's latest main run printed nothing.

The failing-left-command check (task 3, item 3) printed `miss` twice on main's lines, and twice again on the
two fixed forms, `grep -qxF "$swapfile" < <(swapon ...)` and `grep -q "$cli_version" <<<"$(stalwart-cli ...)"`.
`tests/stalwart.test.sh` stubs `stalwart-cli` but doesn't cover a failing `--version`; nothing tests `swap.sh`.

## Which repos have a shell leg

A `git grep` for `shellcheck` or `shfmt` outside `*.sh` and Markdown files, in each repo under `~/Projects` and
in `~/.dotfiles`:

- A gate leg: the workstation, household-it, dubplate, phonebook.
- Dismissed, a disable comment only: cairn-cms, aksailingclub-legacy.
- Dismissed, no hit in a gate: approval-queue, ecxc-ski, aksailingclub-org, cairn-pub, cairn-themes, poplar.
- Dismissed: initiatives, one hit in `907-rebuild/tools/cleanroom-run`; its gate runs no shellcheck.

## Advisor hits

`git grep -n -i advisor` in `~/.dotfiles`, leaving out `docs/specs`, `docs/plans`, and `docs/research`: 85 hits.

- Changed by the spec: `bin/.local/bin/claude-as` (7), `tests/claude-as.test.sh` (3),
  `claude/.claude/docs/claude-tooling.md` (6, plus "advisory" at line 143),
  `claude/.claude/skills/building-from-specs/SKILL.md` (3, lines 300 to 302).
- Left to spec 3: `docs/model-review/state.json:103-104`, the monthly review's `"advisor"` watched-doc entry.
- Dismissed as history: `BACKLOG-ARCHIVE.md` (6), `BACKLOG.md:259` (#83, under "Won't do"), the eval results
  under `*/evals/results/2026-11-21/`.
- Dismissed as "advisory" or another sense: `vale-hook`, `register-check`, the `writing-voice` skill, the
  tellgrader Go files and golden file, `MEASURES.md`, `BACKLOG.md:197`,
  `docs/model-review/2026-11-01-prompt-audit-full-tree.md`, and "Resident Advisor" in `artist-photos`.

glw907/standards: `git grep -i -w advisor origin/main -- plugins/` at `d57983f` finds nothing, and
`standards:brainstorming` names no advisor, Fable, or Opus. No task there.

## The Fable reader has run

A `general-purpose` subagent with `"model": "fable"` and `"effort": "high"` ran as "Fresh read of spec.md" in
the 2026-11-22 spec-writing evals
(`claude/.claude/skills/building-from-specs/evals/results/2026-11-22/spec-writing-baseline/write-*.json`).
Its brief made it read-only; no tool setting did. Those parent sessions ran on Fable, so a probe on 2026-12-21
ran the dispatch from Opus: `claude -p --model opus --effort low --output-format json` with a prompt to call the
Agent tool once with `general-purpose`, `fable`, and `high`. It printed `ok`, and the subagent transcript under
`~/.claude/projects/-tmp-claude-1000-s-536761096041-scratchpad/e6b17836-b8be-4784-9576-5a6092574579/subagents/`
holds `"model":"claude-fable-5-2"` three times.

A second probe on 2026-12-21 ran task 2's new appended line from scratch the same way (session
`c252d5ba-cfb5-4dcd-850b-dcee13850781`). The session ran `claude -p "/usage"` (42 percent, Fable 9 percent),
then called Agent with `general-purpose`, `fable`, `high`, and a brief saying "Edit, create, and commit nothing";
one subagent transcript holds `"model":"claude-fable-5-2"`. Task 2's item 6, run from `~/.dotfiles` on today's
`claude-as` (session `04def74d-105b-41ec-9431-ec0820a63fa2`), printed `0`: today's line names no dispatch.

## Rule history

- `2a65dc11` (2026-12-02): the brainstorm moves to Opus at high with `--advisor fable`, "as a trial through
  2026-12-09".
- `91258978` (2026-12-06): Opus writes most specs, "no reader, reviewer, or builder runs on Fable unless a repo
  record names it", and `claude-as brainstorm` appends the two-call limit. The `SKILL.md` paragraph cites Geoff,
  2026-12-05.

## The January skip

`model-review-notify` checks `git ls-remote --exit-code origin "refs/heads/worktree-model-review-$(date +%Y-%m)"`
and exits 0 on a found branch (lines 67 to 74). That exit comes before `survey-writing-review` and
`cairn-docs-cycle` launch (lines 124 and 125), so the branch skips both of them too. `model-review.timer` runs
`OnCalendar=monthly`, `Persistent=true`, `RandomizedDelaySec=1h`, so the branch must exist before 2027-01-01.

- `git push --dry-run origin origin/main:refs/heads/worktree-model-review-2027-01` printed
  `* [new branch]        origin/main -> worktree-model-review-2027-01`.
- `git ls-remote --exit-code origin refs/heads/worktree-model-review-2027-01` exits 2 today.
- The branch is now one empty commit on top of `origin/main`. In a `git clone --shared` scratch clone,
  `git commit-tree -p origin/main -m "<message>" 'origin/main^{tree}'` made `196c9d3c`, whose diff against
  `origin/main` is empty; `git push --dry-run origin "$c:refs/heads/worktree-model-review-2027-01"` printed
  `* [new branch]`; with that commit as a remote-tracking ref, `git branch -r --merged origin/main` and
  `git branch --merged origin/main` listed no such branch. The post-merge cleanup allow rule in
  `claude/.claude/settings.json` covers a branch only once `gh pr view` prints `MERGED`, `git branch --merged
  origin/<default>` lists it, or a tag points at an `rc-*` branch.
- glw907/workstation has `delete_branch_on_merge: true`, which deletes only a merged pull request's branch.
  The one script that deletes a remote branch, `bin/.local/share/cleanroom/probe-push.sh`, deletes `probe-*`.

## Usage

`claude -p "/usage"`: `Current week (all models): 40% used`, `Current week (Fable): 8% used`, resetting
2026-12-25. At the second probe: 42 and 9 percent.

## Pulling on both hosts

`~/.local/bin/claude-as` links to `~/.dotfiles/bin/.local/bin/claude-as`, and `grep -c -i advisor` on it prints
`7` on thinkpad-x1, where `~/.dotfiles` is on `main` at `dea5e613`. `ssh -o BatchMode=yes pavilion` and
`ssh pavilion.local` both print `Connection refused` on port 22, though `pavilion.local` (`192.168.1.159`) answers
ping. No doc or script names an ssh route to pavilion. `model-review-notify` pulls `~/.dotfiles` on pavilion
before its branch check, but only on its monthly run.

## Done-item helpers

`only` (spec, "Tasks") ran in a scratch repo: with one file outside its patterns and one pattern unmatched it
printed `untouched b\.sh` and `outside extra.txt`; with an exact change it printed nothing. In `~/.dotfiles` on
`main` it printed `untouched bin/\.local/bin/claude-show-merge`. Spec 2's `only` counts files outside its pattern
only, one way. `claude-show-merge --ask-only glw907/household-it`, `glw907/workstation`, and `glw907/ecxc-ski`
each print no `cloudflare.` line today. The initiatives gate log of 2026-12-21 holds no line `ok   missing read
row exits nonzero off the thinkpad`.

## Minutes

From `task-report --since 2026-11-21`: workstation median 19.5 minutes (p90 84); household-it median 30 (p90
108), CI wait median 19.4; standards median 12; initiatives CI wait median 1.6. Like tasks, planned then
actual: workstation #319 (a script fix) 38, 11; #344 (`claude-as`) 45, 24; #314 (`SKILL.md` wording) 34, 5;
#312 27, 4; household-it #62 30, 32; #52 25, 30.

## Denials

`~/.local/state/claude-denials.jsonl` holds 21 rows, 12 since 2026-11-21. Three bear on this spec: on
2026-12-20 and twice on 2026-12-21, household-it task sessions were denied "[Undermining Oversight]" for
downloading shfmt v3.14.1 and shellcheck 0.9.0 and 0.10.0 binaries with curl to reproduce CI. The others (a
`claude rm` piped to `tail`, a compound command in `mail-expire`) touch no command in this spec.

## Sessions and pull requests

- `claude-worktree-busy`: `~/.dotfiles`, dubplate, and phonebook exit 0. household-it exits 1:
  `mail-kinds-chain` (interactive, idle) and the background task `mail-expire` (blocked: "PR 67 ready; step 9
  needs you"; it merged pull request 67 later that day). initiatives exits 1: `initiatives-0b` (busy) and the coordinator of this review.
- household-it's other branch, `worktree-mail-corrections`, touches none of the shell task's files.
- Workstation pull request 334 (open since 2026-12-15) adds `internal/catalog/**` to `claude-show-merge`;
  `a61c7b55` already landed that glob on main, so 334 is stale. initiatives pull request 7 changes only
  `repo-organization/research/2026-10-14-thinkpad-checks.md`.

## Backlog

`check-backlog --due` prints nothing in the workstation or initiatives, and 57 lines in household-it, none on
this spec's files. Workstation #182 and #168 are folded. #151 sits on touch `claude-tooling.md` at lines 110
and 111, which the advisor task doesn't reach: keep. household-it #95: its shell leg is folded, and its gitleaks
and container legs stay open, so it is reworded.
