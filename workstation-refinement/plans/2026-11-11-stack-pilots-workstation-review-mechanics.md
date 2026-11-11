# Stack pilots, workstation: the plan review

One `standards:plan-reviewer` read (Opus, medium) of `2026-11-11-stack-pilots-workstation-plan.md`
and its prompt, on 2026-11-11, against `glw907/workstation` at `e9587ff`, the head of #228 before
it merged. The reply is below as the reviewer gave it. Line numbers are the plan's before the fold.
The plan's `Reviewed:` line holds each disposition.

**Verdict: fix**

## Findings

1. **[blocking]** Plan :262-263 and :555-556 (T1's changed set, and the lane measure). The changed
   set includes `git diff --name-only origin/main...HEAD`, and T1 says a change to
   `scripts/check.sh` claims every leg. Once T1 commits, `scripts/check.sh` sits in that diff for
   every later task, and T5 changes it again. So every `--scope-changed` run from T2 through T11
   runs all 42 legs, and the measure "median under 60 s" cannot move. cairn-run-gate runs in place
   on the working tree (its header, :12-14), so the task's uncommitted change is visible to `git
   diff HEAD`. Fix: take the changed set from `git diff --name-only HEAD` plus untracked files,
   falling back to `HEAD~1..HEAD` when that is empty. Drop `origin/main...HEAD`. State that each
   task runs the fast lane before it commits.
2. **[blocking]** T9 :436-437. Both pinned tools block `file://` by default. The @playwright/mcp
   0.0.85 README (:411) and the @playwright/cli 0.1.24 README (:595) both say "navigation to
   file:// URLs is blocked" unless unrestricted file access is turned on. As written, both runs
   fail. Fix: serve the page with `python3 -m http.server <port> --bind 127.0.0.1` from the `pw`
   directory and stop it after. Also close the CLI's headless daemon (`playwright-cli close`),
   which otherwise lives an hour (README :101).
3. **[blocking]** T1 :259-267 and T5 :349-350. The claim rules are underspecified, so a Sonnet
   executor at medium effort would have to invent behavior:
   - The plan never says whether a path matched only by an always-run leg counts as claimed.
   - If it does not count, then `bluefin-admin.md`, `BACKLOG.md`, and `docs/STATUS.md` all count
     as unclaimed and run every leg. T1's own acceptance (a doc change lists fewer legs) then
     fails.
   - T5's claim, "a file whose first line names bash", is a content test. T1 defines only path
     regexes.

   Fix: say that always-run legs' claims count. Give the refs leg `^claude/\.claude/.*\.md$`. Name
   the claim for `BACKLOG.md` and `docs/**`. Define a claim as a regex plus one optional shebang
   test.
4. **[note]** T5 :357-358. The leg lints `git ls-files`, so a scratch copy outside the repo is
   never linted. The check also does not prove that check-drift's other codes stay linted. Fix: in
   a scratch `git clone`, `git add` an SC2140 line in one tracked test script and an SC2164 `cd`
   in check-drift, then run the leg. Expect both files reported and check-drift's SC2140 not
   reported.
5. **[note]** Standing answer 8 (:506-508) says to split at a `###` heading. Neither "API token
   scheme" nor "Authorization" has a `###` heading (grep: none). Fix: name a split point, such as
   the "The scheme:" line (inventory :36) or a top-level bullet.
6. **[note]** Some figures in the plan are wrong:
   - check.sh has 42 `run` calls, not 41.
   - The Email section is 1,152 bytes, not 1,841.
   - The section figures are character counts, not bytes: "Authorization" is 8,447 bytes and
     "/etc drift" is 5,096 bytes.
   - The fork's raw path is 192 (176 + 12 + 4), not 190.
7. **[note]** Anchors :161-171, the reference list. It misses `BACKLOG.md:96`, `:200`, and `:221`,
   plus `docs/model-review/2026-11-01-proposed.diff:4` (a record file). T3's own acceptance grep
   at :336-338 will print these lines. Also, "so the gate now checks it" holds only for backticked
   `~/` spans in `.md` files under `claude/.claude` (check-claude-refs.py:110-143, :216-228). The
   repointed lines in `bootstrap.sh`, `kitty-headless-shot`, `cleanroom`, STATUS, and the adapter
   stay unchecked.
8. **[note]** Hosts :617, the thinkpad-x1 one-liner. If thinkpad has no user-scope `playwright`
   entry, `claude mcp remove -s user playwright` exits non-zero and the `&&` chain stops before
   `apply` and the plugin installs. Fix: write `{ claude mcp remove -s user playwright || true; }`.
9. **[note]** The fork at :58-62 is incomplete. Restoring T4 must also:
   - drop T5's exclusion and its acceptance line;
   - drop T11's backlog item;
   - change the Outcome's "Twenty-nine";
   - change PR body item 4;
   - change prompt line 5 ("you never edit check-drift").
10. **[note]** T8 :421-425. The probe prompt does not say the subagent runs in the foreground; a
    background dispatch ends a `-p` run (anthropics/claude-code#73453). The plan also states no
    measured `claude -p` session length. Fix: add "in the foreground" and give one measured length.
11. **[note]** :196-197 says the `defaultEnabled` default is not stated. The plugins-reference page
    says it "Defaults to `true`". Keeping the key does no harm; correct the sentence.
12. **[note, optional]** T10 is a 5-minute task with one deliverable and an expected no-op. Fold it
    into T7, which also edits `tooling/**`. T1's 35 minutes is tight for writing claims for 42
    legs; standing answer 1 covers an overrun.

The withdrawal of T4 left no live T4 and no `auth-data` or security-read step outside the fork
text. Numbering, "Eleven tasks", the dependencies, the close, the standing answers, and the PR body
list are consistent. No task adds an allow or `autoMode` rule, edits a deny rule or a guard script,
or lists an `auth-data` path. The T2/T3 and T6/T9 pairs are disjoint. The prompt matches the plan.

## Fact checks

1. **Confirmed.** 81 files under the shebang test `^#!.*bash` (82 if "first line names bash" is
   read literally, because `bash/.bashrc` would count). 30 findings in 25 files. 17 are SC2164.
   The 22 files in T2's list hold 27 findings. The only SC2140 is at `check-drift:173:113`. No
   guard script has a finding. No other file with a finding is on the `auth-data` map: the
   `tests/secret-*` files fall under `tests/**`, which is `runner`.
2. **Confirmed.** The `--exclude=SC2140` run prints nothing and exits 0. As written, T5's
   acceptance does not prove the exclusion reaches only one file (finding 4).
3. **bluefin-admin.md, in bytes:** 3,670, 2,420, 831, 1,194, 815, 1,976, 5,096, 2,657, 1,408, 539,
   6,872, 1,345, 2,492, 1,152. **Inventory:** 8,629, 8,447, 2,732, 627. With its `#` title, every
   topic file comes in under 9,000; the largest is about 8,628. The two indexes will be about 3 KB
   and 1.5 KB. The reference list misses the items in finding 7.
4. **Line numbers confirmed, but 42 `run` calls, not 41.** The `case` accepts only `--fresh`, and
   settings.json:56 allows `bash scripts/gate.sh --scope-changed`. T1 is not buildable without
   inventing behavior (findings 1 and 3). Its stub `cairn-run-gate` and `--plan` tests can fail.
5. **Confirmed.** CLAUDE.md is 120 lines, the paragraph is at :60-65, and the sentence at :63-65.
   T8 only removes text. T3 can hold the cap only if repointed lines may run past 100 characters,
   which 10 lines already do.
6. **Confirmed.** The sum is 176, 176 × 0.7 is 123, and the ceiling is 240. The fork's figure is
   192, not 190.
7. **Qualifies.** pass-core :128-133 lands any class with no call, no `auth-data` path, and no
   `## Before merge` step. The thinkpad-x1 step is a post-merge step and fits a digest claim;
   design line 26 puts it "in the report".
8. **Confirmed:** `@skills-dir` loading and `defaultEnabled` (loading page). The marketplace
   entries for `typescript-lsp` and `gopls-lsp` carry `lspServers` (with `strict: false`, not in
   `plugin.json`). **Unconfirmed:** that a stowed symlink under `~/.claude/skills` loads as a
   plugin.
