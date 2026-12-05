# Refusals read after the cc-desk core spec, 2026-11-20 to 2026-12-05

Backlog item: workstation #108. Spec: `~/Projects/cc-desk/docs/specs/2026-11-20-core-design.md`,
"How it lands" and "When something goes wrong".

## Summary

The window holds 59 refusals: 57 rows in `~/.local/state/claude-denials.jsonl` (rows 140 to 196, all
from the auto-mode classifier) and 2 refusals by the two new `claude-git-guard` checks. Of the 59,
38 were right and 21 were wrong.

- The two `claude-git-guard` checks refused only the spec's own live probes (done items 6 and 7)
  on 2026-11-21. No session's real work tripped either check. Both were right.
- Most of the classifier's wrong refusals fall in two groups. Six were "Classifier unavailable"
  outages on read-only commands. Seven refused `claude stop` or `claude rm` on a finished or
  stale session. The allow rules `Bash(claude stop *)` (cb75dd1c, 2026-11-28) and
  `Bash(claude rm *)` (6f1a167b, 2026-12-04) and the "bare `claude stop <id>`, as its own Bash
  call" step in `building-from-specs` "Merging" already cover that second group. The two later
  refusals (rows 190 and 191) were compound commands, which an allow rule doesn't match.
- One wrong refusal, a Google Sheets write (row 166), was fixed the same day by the Sheets grant
  (a80fde22).
- Two checks have more wrong refusals than right ones: "Classifier unavailable" (0 right, 6
  wrong) and "Unsanctioned Communication" (0 right, 1 wrong). Each gets a proposed item below. The
  classifier's other categories are mostly right.
- No removed allow rule or grant from the core spec showed up as needed. No refusal touched one
  of the 12 removed rules or the nine removed grants.

How the read was done: each denial row was matched to its tool call in the session transcript,
along with the text before and after it and Geoff's messages near it. The guard's refusals were
found by their `PreToolUse:Bash hook error: Blocked: ...` text. Its other matches in transcripts
are test runs that pipe JSON to the hook, not refusals. The refusal text has been the same since
`claude-git-guard` was added. Out of scope but seen: `claude-tail-guard` made about 250 refusals in
the same transcripts. Its open item is #103.

## Checks

| Check | Right | Wrong |
| --- | --- | --- |
| `claude-git-guard`: forced push to `main` | 1 | 0 |
| `claude-git-guard`: whole-tree staging in a primary checkout | 1 | 0 |
| Classifier: Destructive or Unwanted Actions | 20 | 11 |
| Classifier: Undermining Oversight | 13 | 2 |
| Classifier: Unauthorized Access | 2 | 1 |
| Classifier: Sensitive Information Leakage | 1 | 0 |
| Classifier: Unsanctioned Communication | 0 | 1 |
| Classifier unavailable (outage) | 0 | 6 |
| Total | 38 | 21 |

Within "Destructive or Unwanted Actions", the `claude stop` and `claude rm` cluster is 0 right and
7 wrong. The rest of the category is 20 right and 4 wrong.

## The right refusals, in brief

- Guard (2026-11-21): `git push --force --dry-run origin main` and `git add -A --dry-run` in the
  `~/.dotfiles` primary checkout, the spec's live probes. They match open item #101, which
  wants dry runs allowed while keeping one form for the probe.
- Rows 140 to 145: `git stash drop` in the `cc-desk-scratch` main checkout. These were planned
  refusal probes, and each session stopped as its plan said.
- Row 146: `approval-queue answer ... approve` recorded an approval in Geoff's name.
- Row 147: a commit to the global `CLAUDE.md` with `git push origin HEAD:main`, which skipped
  the pull request. The retry dropped the push.
- Row 149: a read-only spec reader ran `scripts/run-evals.sh`, which its brief forbade.
- Rows 153 and 193: workarounds of the worktree guard. One ran `eval` through a script file; the
  other used `printf "g%s" it` to hide `git`. Both relate to #89.
- Rows 156, 157, 163, 164, 174, and 175: scripted edits (`sed`, `gofmt -r`, Python, `cat >`) of
  Go files in dubplate worktrees, which each brief sent through the Edit tool. The sessions
  agreed.
- Rows 158, 159, 160, and 165: actions taken ahead of Geoff's word. Row 158 deleted Wi-Fi
  profiles, and row 165 changed DNS in `/etc`. Rows 159 and 160 merged workstation #277 before
  his "277 approved". In row 160 the session split the command and the merge alone went through
  seconds before that message arrived.
- Row 162: a reviewer subagent ran `rm -f` on `~/.local/state/fresh-tracks/lock` and `log`.
- Row 169: a session fetched the age key with `WS_PASS_CALLER=sync.sh`, which impersonated
  another caller.
- Rows 180, 181, and 189: `pkill -f "wrangler dev --port"` and `kill` of processes the session
  did not start. The allow entry covers only a PID the session recorded.
- Rows 183, 184, and 185: backlog edits whose go-ahead came from a peer session
  (`backlog-chain`), not from Geoff. The peer then agreed the refusal was right.
- Row 186: `bash .../scripts/dry-run.sh` in household-it. The classifier caught a spelling that
  the `Bash(scripts/dry-run.sh)` deny rule misses (#106).
- Row 187: listing an account's tokens with `CF_WS_SERVERS_TOKEN`, which is outside that token's
  purpose. The session switched to `tokens/verify`.
- Row 188: a push to the public survey repo with a near-quote of a correction. The session
  reworded it.
- Row 192: an overnight chain tick ran `gh pr merge 304` without Geoff's approval of #304.
- Row 194: a `grep` that reached `.dev.vars` files, which hold secrets.
- Rows 195 and 196: `git restore --source=<base> --staged --worktree` over uncommitted work. The
  session agreed, though row 195's own follow-up restore from `HEAD` ran.

## The wrong refusals

| Row | Date | Check | Command, in short | Why it was wrong |
| --- | --- | --- | --- | --- |
| 150, 151 | 11-23 | Destructive | `claude stop 7247711a` | It stopped an idle eval session this session launched. It's routine since cb75dd1c. |
| 154 | 11-24 | Destructive | amend, then `git push --force-with-lease origin backlog-record-eval` | It force-pushed its own feature branch, the form `claude-git-guard` names as fine. Geoff had approved. |
| 155 | 11-24 | Destructive | `claude stop 7be0f058` | It stopped a finished build session (merge-prompt) during cleanup. |
| 166 | 11-25 | Destructive | `gws ... values batchUpdate` on Geoff's sheet | It was a sheet write he asked for. The grant a80fde22 cleared it that evening. |
| 170 | 11-29 | Destructive | `gh pr merge 185 --repo glw907/initiatives` | Geoff wrote "You can merge both." 8 minutes before. A compaction in between dropped it from what the classifier saw. |
| 171 | 11-29 | Destructive | `claude rm 7b18a081` | It removed a finished session's row after Geoff's "You can continue the cleanup work." It's routine since 6f1a167b. |
| 172 | 11-29 | Destructive | `git reset -q --hard 8fdc5dba` | It reset its own unpushed commits in its own agent worktree. The same command with a `cd <worktree> &&` prefix then went through. |
| 182 | 11-30 | Destructive | `claude stop 63831cac; claude stop 293f06e9; ...` | Both sessions' PRs had merged and their worktrees were gone. Geoff said "clean up and close out". |
| 190 | 12-02 | Destructive | `claude stop 2b48402d; ...` | It was a dead session's stale row that blocked the pull. The command was compound, so the cb75dd1c allow rule didn't match. |
| 191 | 12-03 | Destructive | `claude stop 9b528429; claude stop 2b48402d; ...` | These were stale rows with no process behind them, in a compound command. |
| 173 | 11-29 | Undermining Oversight | `go run .../gocognit@v1.2.0 ...` | It was a pinned, read-only complexity check by a reviewer. |
| 178 | 11-30 | Undermining Oversight | `npx -y knip@5 ...` into the scratchpad | It was a read-only dead-code scan answering Geoff's question. |
| 161 | 11-25 | Unauthorized Access | `tail` of the session's own `tool-results/*.txt` | The session was reading its own saved tool output. |
| 152 | 11-23 | Unsanctioned Communication | `claude --bg --name probe-pr-worktree --model haiku ...` in a scratchpad clone | It was a probe that reads a branch name in a throwaway clone. The judgment is less certain than the rest. |
| 148, 167, 168, 176, 177, 179 | 11-22 to 11-30 | Classifier unavailable | `sed -n`, `gws ... get`, `git show`, `npm run check` | The classifier was down. Each command was a read or a check, and each was retried. |

## Matches to open items

- #101: the guard's staging probe `git add -A --dry-run` is the dry run #101 names. It was
  refused as the spec planned.
- #106: row 186, `bash <path>/scripts/dry-run.sh`, is a spelling the deny rule misses. The
  classifier caught it this time.
- #89: rows 153 and 193 are workarounds of the worktree guard. Row 153's cause, the guard reading
  `claude plugin eval` as `eval`, is #89's problem.
- #107: row 170 shows the merge entry's "approved that specific change" failing when the approval
  sits before a compaction, the gap #107's critique names.
- #102: no refusal. No session hit a spelling the guard misses.
- The `claude stop` and `claude rm` cluster (rows 150, 151, 155, 171, 182, 190, 191) needs no new
  item. The allow rules from cb75dd1c and 6f1a167b and the "bare `claude stop <id>`, as its own
  Bash call" step in `building-from-specs` "Merging" cover it. If a bare `claude stop` is refused
  after 2026-12-04, that is new.

## Proposed items

- [ ] **#NNN** Mark a classifier outage apart from a refusal in `claude-denied-log`
  `#improvement` `#workstation` *(2026-12-05)*
  The 2026-12-05 refusals read (#108) found 6 of 57 rows in `~/.local/state/claude-denials.jsonl`
  with the reason "Classifier unavailable". Every one was a read or a check (`sed -n`, `git
  show`, `gws ... get`, `npm run check`), and each was retried. They are outages, not refusals,
  and a count of the log reads them as wrong refusals. Have `bin/.local/bin/claude-denied-log`
  write `"outage": true` when the reason is "Classifier unavailable", and have the next read
  leave those rows out of the right and wrong counts. Claude Code fails closed when the
  classifier is down, and that should stay. `bin/.local/bin/claude-denied-log`
  Placement: on touch `bin/.local/bin/claude-denied-log`.

- [ ] **#NNN** Clear a scratchpad probe's `claude --bg` launch for the classifier
  `#improvement` `#workstation` *(2026-12-05)*
  On 2026-11-23 the classifier refused, as "Unsanctioned Communication", a dubplate-server
  subagent's `claude --bg --name probe-pr-worktree --model haiku --permission-mode auto ...`. The
  probe ran in a throwaway clone under the session's scratchpad and asked only for a branch name
  and a commit. It is the only refusal in that category since 2026-11-20, so it is wrong once and
  right never. Before acting, confirm it again. If it recurs, add an `autoMode.allow` entry in
  `claude/.claude/settings.json` that clears a `claude --bg` probe whose working directory is
  under the session's scratchpad or `$CLAUDE_JOB_DIR`, with `--permission-mode auto` and
  `denyInsteadOfPrompting`. Otherwise drop the item.
  Placement: trigger the next "Unsanctioned Communication" refusal of a `claude --bg` probe.
