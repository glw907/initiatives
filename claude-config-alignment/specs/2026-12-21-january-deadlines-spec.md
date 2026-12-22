# Two red gates go green, household-it catches up with shellcheck 0.12.0, and a Fable reader replaces the advisor

Initiative: claude-config-alignment
Status: approved 2026-12-21, Geoff: "Looks right, go ahead"
Next: claude-config-alignment/specs/2026-12-21-chains-streamline-spec.md

## Intent

Geoff said "The advisor function is being depricated, so we need to plan around that." and, offered the
choices, "Keep Opus with a Fable reader". Of the December process review, he said "Treat this is the January
review." (2026-12-21, `research/2026-12-21-process-review/README.md`).

- Goals: the workstation and initiatives gates pass on thinkpad-x1; household-it's gate and CI agree on
  shellcheck 0.12.0 and shfmt 3.15.0; a brainstorm keeps a second read; pavilion skips January's run.
- Non-goals: everything specs 2 and 3 hold, household-it #95's gitleaks and container legs, phonebook.
- It has failed if a brainstorm after 2027-01-05 runs with no second read, on either host, or if pavilion starts
  a January run.

## Deadlines

The advisor turns off on 2027-01-05 UTC, as early as 15:00 on 2027-01-04 in Anchorage.

1. By 2026-12-31: the January branch is on origin, and on that day it is still there ("After approval").
2. First: `show-merge-cloudflare`, since until then no workstation task in the three specs passes the gate.
3. By the end of 2027-01-03: `brainstorm-fable-reader`, then the pull on both hosts ("After merge").
4. By 2027-01-04: `household-it-shell-lint` and `inventory-test-host`. Nothing waits on either.

## Rules this spec reverses

- `SKILL.md` "Models": a brainstorm runs with `--advisor fable` (`2a65dc11`, 2026-12-02, a trial through
  2026-12-09) and "consults the advisor twice" (`91258978`, 2026-12-06). The advisor note in `claude-tooling.md`
  dates from 2026-11-12. Reversed by "Keep Opus with a Fable reader" (2026-12-21).
- "No reader, reviewer, or builder runs on Fable unless a repo record names it" (`91258978`, 2026-12-06, in a
  paragraph citing Geoff, 2026-12-05) gains one exception, the brainstorm's reader, by the same words.

## Mechanisms

The reader is a `general-purpose` subagent dispatched with `model: fable` and `effort: high`. A headless
probe of task 2's line read usage and made that dispatch; its subagent records `"model":"claude-fable-5-2"`. Only its brief makes the reader read-only.
The January skip is the check in `model-review-notify` (lines 67 to 74): a found
`worktree-model-review-<YYYY-MM>` branch ends the run.

## When it goes wrong

- `brainstorm-fable-reader` misses 2027-01-03: Geoff's session merges it first the next day. Until it lands,
  `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` keeps the advisor running.
- household-it's full gate fails in a main checkout on #95's legs; CI's clean checkout is the gate.
- A household-it check needs an older tool: the task reads CI's log, since three sessions were denied for
  downloading old binaries.

## Assumptions

- household-it's runner image keeps installing the pinned tools from GitHub releases.
- No script deletes the January branch; the research file lists the one that deletes remote branches.

## Files and searches

`research/2026-12-21-process-review/january-deadlines.md` holds each search and its hits. Of 85 `advisor` hits in `~/.dotfiles`, 19 in four files change. `docs/model-review/state.json`'s
`"advisor"` entry goes to spec 3. glw907/standards has none, so no task. Of the repos with a shell leg,
dubplate's half of #168 already landed (`472c0655`), and the workstation has no CI pin.

## Before approval

`claude -p "/usage"` reads 42 percent of the week and 9 percent of Fable's.

household-it: one session has its working folder in the checkout. Main is at `dfc616e`; no new commit adds a
shell warning, and pull request 68 changed `README.md`. initiatives: only this review's sessions; no branch
touches the inventory test. `~/.dotfiles`: no session.

One question for Geoff: the January branch also skips the Survey writing review and the cairn docs cycle, which
`model-review-notify` launches after its check. Default: they skip; otherwise Geoff's session runs
`survey-writing-review` and `cairn-docs-cycle` on pavilion in January.

## After approval

Geoff's session, from `~/.dotfiles`:

1. Push one empty commit on top of `origin/main` as the branch, and check it:

   ```bash
   git fetch origin
   c=$(git commit-tree -p origin/main -m "Skip January's monthly review: the 2026-12-21 process review stands as January's." 'origin/main^{tree}')
   git push origin "$c:refs/heads/worktree-model-review-2027-01"
   git ls-remote --exit-code origin refs/heads/worktree-model-review-2027-01
   ```

   `git branch --merged origin/main` never lists the branch, so the cleanup allow rule can't delete it. A scratch
   clone's dry run printed `* [new branch]`. The check exits 2 today, and must exit 0.
2. On 2026-12-31, the same `git ls-remote` check exits 0.
3. Close workstation pull request 334: `a61c7b55` landed its glob, and it touches task 1's file.

## After merge

No task edits `BACKLOG.md`; a backlog line that `dependency-upgrade` or `log-issue` wants goes in the pull
request body. Spec 2's closeout won't have landed, so after each merge Geoff's session hands the records over:
it folds #182 after task 1, folds #168 and rewords household-it #95 after task 3, and files each body's lines.

After task 2 merges, Geoff's session runs `git -C ~/.dotfiles pull --ff-only` on thinkpad-x1 and, over ssh, on
pavilion; then `grep -c -i advisor ~/.local/bin/claude-as` prints `0` on each (`7` on thinkpad-x1 today).
pavilion refused ssh on port 22 on 2026-12-21; until it accepts, the pull and check open Geoff's next session
there.

## Order with specs 2 and 3

Spec 2's tasks that edit `claude-show-merge` hold on `show-merge-cloudflare`. Their tasks that edit `SKILL.md` or
`claude-tooling.md` merge after `brainstorm-fable-reader` and rebase on it.

## Merge terms

Geoff gave every task in this spec his merge approval in advance on 2026-12-21: "You have pre-approval to merge
all." Under the chain's advance word, a pull request merges by `SKILL.md` "Merging" steps 1 to 5 when all four
hold:

1. It is marked ready, not a draft.
2. Its CI passes, by "Merging" step 2.
3. Every done item holds, or the reason given for an unmet item is a failure that `origin/main` shows too.
4. Its review left no open BLOCKING finding. A finding from a reviewer that labels none counts as blocking.

A pull request that fails a term holds itself and its children, and the sitting note says which term failed.

## Tasks

Stops: four Ask merges, `show-merge-cloudflare` first; `brainstorm-fable-reader` holds on it, and nothing waits
on the other two. Each task's file is on its repo's `claude-show-merge --ask-only` list, or the repo has no list.
`household-it-shell-lint` builds on Opus at medium (the mail server's role, the restore tests); the others on
Sonnet at medium. Done items run from the worktree's root on the final commit. `only` prints
each changed file outside its patterns and each pattern no changed file matches:

```bash
only() { local d; d=$(git diff --name-only origin/main...HEAD); for p; do grep -q -x -E "$p" <<<"$d" || echo "untouched $p"; done; grep -v -x -E "$(IFS='|'; echo "$*")" <<<"$d" | grep . | sed 's/^/outside /'; }
```

### Task 1: the cairn-cms Cloudflare config waits for Geoff

Name: show-merge-cloudflare
Repo: glw907/workstation
Tier: ask
Files: `bin/.local/bin/claude-show-merge`
Parent: none

1. Add `"cloudflare.config.ts"` and `"cloudflare.*.config.ts"` to `CAIRN_CMS` (#182), and to no other list.

Reviewers: `standards:diff-reviewer`. Trusted input: none.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The list follows cairn-build | `uv run --with pytest --no-project python -m pytest tests/test_claude_show_merge.py -q -k test_cairn_cms_list_follows_cairn_build -p no:cacheprovider` | `1 failed, 90 deselected` | `1 passed, 90 deselected` |
| 2 | Both globs are listed | `bin/.local/bin/claude-show-merge --ask-only glw907/cairn-cms \| grep -c 'cloudflare\.'` | `0` | `2` |
| 3 | No other repo gains them, so they aren't in `SESSION_FILES` | `bin/.local/bin/claude-show-merge --ask-only glw907/household-it \| grep -c 'cloudflare\.'` | `0` | `0` |
| 4 | Exactly the task's files changed | `only bin/.local/bin/claude-show-merge` | `untouched bin/.local/bin/claude-show-merge` | no line |
| 5 | The gate passes | `bash scripts/gate.sh` | `gate exit: 1` | `gate exit: 0` |

Minutes: 25 (#319's script fix, 11; review, 8; gate, 6). Clause: 50.

### Task 2: a Fable reader replaces the advisor

Name: brainstorm-fable-reader
Repo: glw907/workstation
Tier: ask
Files: `bin/.local/bin/claude-as`, `tests/claude-as.test.sh`, `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/docs/claude-tooling.md`
Parent: none
Hold: `show-merge-cloudflare`

1. First, the test expects the flags and line of step 2, citing Geoff, 2026-12-21. Before step 2, it prints
   `FAIL: brainstorm with no topic`.
2. `claude-as brainstorm` runs `claude --model opus --effort high`, without `--advisor fable`. The line it
   appends reads: "Dispatch the Fable reader exactly twice: before you recommend an approach, and before you
   brief the spec writer. Each time, use the Agent tool with subagent_type general-purpose, model fable, and
   effort high, and a brief that says to edit, create, and commit nothing. building-from-specs "Models" says what
   the brief carries. Run `claude -p "/usage"` once before the first, and if `Current week (Fable)` reads 85
   percent or more, use model opus for both. Make no other reader call." The usage line says "with a Fable
   reader"; the advisor comments go.
3. In `SKILL.md` "Models", the brainstorm paragraph keeps its first sentence, less `--advisor fable`, and its
   last. The rest says: at its two points, a brainstorm dispatches one `general-purpose` subagent with
   `model: fable` and `effort: high`. Its brief carries Geoff's request and rulings so far in his words, the
   options or the settled design, and the evidence paths, and tells it to edit, create, and commit nothing. It
   returns what is wrong or missing, most serious first. When `Current week (Fable)` reads 85 percent or more,
   the reader runs on Opus at high. The no-Fable sentence ends "unless a repo record names it, except the
   brainstorm's reader."
4. `claude-tooling.md`'s advisor paragraph becomes: "The advisor is deprecated and turns off on 2027-01-05, and
   no session sets `--advisor` or `advisorModel`. The brainstorm's Fable reader replaced it (Geoff, 2026-12-21)."

Reviewers: `standards:diff-reviewer`. Trusted input: none.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | No advisor flag outside history | `git grep -l -e '--advisor' -- bin tests claude/.claude/skills claude/.claude/docs claude/.claude/CLAUDE.md ':!*/evals/results/*' \| wc -l` | `4` | `1` (`claude-tooling.md`) |
| 2 | `claude-as` names no advisor | `grep -c -i advisor bin/.local/bin/claude-as` | `7` | `0` |
| 3 | The new test fails on the old script | `git checkout origin/main -- bin/.local/bin/claude-as; bash tests/claude-as.test.sh; git checkout HEAD -- bin/.local/bin/claude-as` | `claude-as: OK` | `FAIL: brainstorm with no topic` |
| 4 | The test passes | `bash tests/claude-as.test.sh` | `claude-as: OK` | `claude-as: OK` |
| 5 | The appended line is whole | `grep -o -F -e 'exactly twice' -e 'subagent_type general-purpose, model fable, and effort high' -e 'edit, create, and commit nothing' -e 'Make no other reader call' -e 'Current week (Fable)' bin/.local/bin/claude-as \| sort -u \| wc -l` | `1` | `5` |
| 6 | The line dispatches a reader that runs on Fable | `T=$(mktemp -d) && printf '#!/bin/sh\nprintf "%%s\\n" "$@"\n' > "$T/claude" && chmod +x "$T/claude" && L=$(PATH="$T:$PATH" bin/.local/bin/claude-as brainstorm \| tail -n 1) && s=$(env -u ANTHROPIC_API_KEY claude -p "Topic: a one-line test. Make only the first dispatch below, with the brief \"Reply ok\", then stop. $L" --model opus --effort low --output-format json < /dev/null \| jq -r .session_id) && grep -l '"model":"claude-fable-5-2"' ~/.claude/projects/*/"$s"/subagents/*.jsonl 2>/dev/null \| wc -l` | `0` | `1` |
| 7 | "Models" names no advisor | `grep -c -i advisor claude/.claude/skills/building-from-specs/SKILL.md` | `3` | `0` |
| 8 | "Models" keeps its frame and names the reader, its fallback, and the exception | ``tr '\n' ' ' < claude/.claude/skills/building-from-specs/SKILL.md \| grep -o -F -e 'launched with `claude-as brainstorm`, which passes `--model opus --effort high`.' -e 'A brainstorm in a session launched without those flags tells Geoff so once and continues.' -e "names it, except the brainstorm's reader." -e 'model: fable' -e 'the reader runs on Opus at high' \| sort -u \| wc -l`` | `1` | `5` |
| 9 | `claude-tooling.md` holds the two sentences, and the advisor proof is gone | `tr '\n' ' ' < claude/.claude/docs/claude-tooling.md \| grep -o -F -e 'The advisor is deprecated and turns off on 2027-01-05' -e 'Fable reader replaced it' -e 'Advisor: Fable 5.2' -e 'appends a two-call limit' \| sort -u` | `Advisor: Fable 5.2`, `appends a two-call limit` | `Fable reader replaced it`, `The advisor is deprecated and turns off on 2027-01-05` |
| 10 | Exactly the task's files changed | `only bin/.local/bin/claude-as tests/claude-as.test.sh claude/.claude/skills/building-from-specs/SKILL.md claude/.claude/docs/claude-tooling.md` | four `untouched` lines | no line |
| 11 | The gate passes | `bash scripts/gate.sh` | `gate exit: 1`, green once task 1 merges | `gate exit: 0` |

Minutes: 45 (#344's `claude-as` change, 24; #314's `SKILL.md` wording, 5; review, 8; gate, 6; docs, 2). Clause: 90.

### Task 3: household-it's shell leg and CI agree with Homebrew

Name: household-it-shell-lint
Repo: glw907/household-it
Tier: ask
Files: the nine sites and five shfmt files, plus any shell file main adds a 0.12.0 warning to; `.github/workflows/check.yml`; `docs/records/<build date>-shell-tools-survey.md`; `README.md`. Item 9 lists all sixteen.
Parent: none

1. Fix the nine warnings the research file lists without changing behavior, and add no `shellcheck disable`
   line: SC2337 by feeding `grep` from `<<<` or `< <(cmd)`, keeping what a failing left command did before;
   SC2336 with `cp -R`; SC2115 with `"${var:?}"`. Run `shfmt -w` on the five files. A file main gives a new
   0.12.0 warning is fixed too and named under Decisions.
2. In `check.yml`, pin shellcheck 0.12.0 and shfmt 3.15.0 with the research file's SHA-256 values, and print
   `shellcheck --version` and `shfmt --version`, the way dubplate's `check.yml` does.
3. Follow `standards:dependency-upgrade` for shfmt v3.14.1 to v3.15.0 and shellcheck 0.11.0, the runner
   image's (research file), to 0.12.0. The survey follows its step 2, "Survey the bumped range", holds the
   ranges and headings item 7 checks, and goes in `docs/records/`, linked from `README.md` beside the others.
4. Use Homebrew's shellcheck and shfmt; download no tool binary.

Reviewers: `standards:diff-reviewer`. Trusted input: none.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The shell leg passes | `bash scripts/check.sh --leg shell < /dev/null` | `FAIL shell` | `ok   shell` |
| 2 | No new disable line | `git diff origin/main...HEAD \| grep -c '^+.*shellcheck disable'` | `0` | `0` |
| 3 | A failing left command is still a miss | `d=$(mktemp -d); for c in swapon stalwart-cli; do printf '#!/bin/sh\nexit 1\n' > "$d/$c"; done; chmod +x "$d"/*; for f in roles/immich/swap.sh roles/stalwart/install.sh; do { grep -m1 -E '^if ! .*(swapon\|stalwart-cli)' "$f"; echo 'echo miss; fi'; } \| PATH="$d:$PATH" swapfile=/swapfile cli_version=1.0 bash -euo pipefail; done` | `miss`, `miss` | `miss`, `miss` |
| 4 | CI pins both tools by digest | `grep -c -e 11b3672390576d2dc9d7172d52d51a90f917100b07e0f840a1a96bcc6bc9294e -e f2492d84c0608cccadabf7b1f94f0b669352f17c5d19ecac5f1418b6835f5e41 .github/workflows/check.yml` | `0` | `2` |
| 5 | CI drops shfmt 3.14.1 | `grep -c 'v3.14.1' .github/workflows/check.yml` | `1` | `0` |
| 6 | CI ran the pinned versions | `gh run view "$(gh run list --branch "$(git branch --show-current)" --workflow check.yml --limit 1 --json databaseId -q '.[0].databaseId')" --log \| grep -E -o 'version: 0\.12\.0$\|v3\.15\.0$' \| sort -u` | no line (main's last run) | `v3.15.0`, `version: 0.12.0` |
| 7 | The survey holds the ranges, the changes read, and the decision | `grep -o -F -e '0.11.0..0.12.0' -e 'v3.14.1..v3.15.0' -e '## Features to leverage' -e '## Practices to change' -e '## Gate risks' -e '## Refactor decision' docs/records/*-shell-tools-survey.md \| sort -u \| wc -l` | `0` | `6` |
| 8 | README links the survey | `grep -c 'shell-tools-survey' README.md` | `0` | `1` |
| 9 | Exactly the task's files changed | `only roles/immich/swap.sh roles/stalwart/install.sh scripts/drill-remote.sh scripts/imap-sweep.sh tests/bulwark-theme.test.sh tests/container/run-fixtures.sh tests/dry-run.test.sh tests/server-restore.test.sh scripts/dry-run.sh scripts/lib/app-password-check.sh scripts/restore-drill.sh scripts/tech-mailbox-setup.sh tests/container/checks.sh .github/workflows/check.yml 'docs/records/[0-9-]+-shell-tools-survey.md' README.md`, plus any file the Decisions name | sixteen `untouched` lines | no line |
| 10 | The gate passes in CI's clean checkout | `gh pr checks` | no pull request | `check` passes |

Minutes: 60 (fixes, 20; survey, 10; review, 10; gate and CI wait, 20, against a 19.4 median wait). Clause: 120.

### Task 4: the inventory test passes on the laptop

Name: inventory-test-host
Repo: glw907/initiatives
Tier: ask
Files: `repo-organization/tools/tests/inventory/inventory.test.sh`
Parent: none

1. The run labeled "missing read row exits nonzero off the thinkpad" passes `--host pavilion`.

Reviewers: `standards:diff-reviewer`. Trusted input: none.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The gate passes on thinkpad-x1 | `bash scripts/gate.sh > /tmp/inventory-gate.log; grep -m1 '^gate exit:' /tmp/inventory-gate.log` | `gate exit: 1`; its log holds `FAIL read row rc=0` | `gate exit: 0` |
| 2 | The off-laptop case runs and passes | `grep -c 'ok   missing read row exits nonzero off the thinkpad' /tmp/inventory-gate.log` | `0` | `1` |
| 3 | Exactly the task's files changed | `only repo-organization/tools/tests/inventory/inventory.test.sh` | `untouched repo-organization/tools/tests/inventory/inventory.test.sh` | no line |

Minutes: 20 (#312's one-line fix, 4; review, 8; gate, 6; CI wait, 2). Clause: 40.

## Backlog sweep

The spec closes no milestone. `check-backlog --due` prints nothing in the workstation or initiatives; in
household-it it prints 57 Unplaced items, none on this spec's files.

- Fold: workstation #182 and #168, by the hand-over in "After merge".
- Reword: household-it #95, whose shell leg this spec fixes; its gitleaks and container legs stay open.
- Keep: workstation #151, on touch `claude-tooling.md` at lines this spec doesn't reach.

## Calls made

- phonebook, in maintenance mode, gets no task; its gate passes on 0.12.0.
- household-it pins shellcheck too, which CI took from the runner image.
- The January branch skips the writing review and the cairn docs cycle, pending Geoff.

The coordinator's, after the fresh read:

- Both hosts pull after task 2; Geoff's session hands the backlog over.
- A new 0.12.0 warning on main joins task 3.
- At 85 percent of Fable's week, both reads run on Opus at high.
- The January branch is an empty commit on top of `origin/main`.
- Task 3's survey follows `dependency-upgrade` step 2; CI's log prints no shellcheck version, so the runner
  image it names gives the old one.
