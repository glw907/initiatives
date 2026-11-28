# Step 3 of the merge-tiers spec: the Show proof

Read on 2026-11-28 against the four done items of `../../specs/2026-11-23-merge-tiers-design.md`, "Step 3". The
proof ran on 2026-11-24 in `glw907/cc-desk-scratch` as the session `show-proof` (`746e154b`). One item holds, two
do not, and one waits for Geoff.

## Item 1 holds: stub A merged through the script with no word from Geoff

- `gh pr view 25 --repo glw907/cc-desk-scratch --json state,mergeCommit` prints `MERGED` and `d8fa22ab`.
- The record `~/.local/state/claude-show-merge.jsonl` holds one row: pull request 25, task `show-proof-a`,
  result `merged`, merge commit `d8fa22ab45c49bb6a37b0c568d5e4b9a177909b6`, at 07:00:42 UTC.
- The transcript shows the `/loop` line at 06:45:18 UTC and one `claude-show-merge` call at 07:00:33. Its
  output passes all eleven checks and ends `merged glw907/cc-desk-scratch#25 d8fa22ab...`.
- The transcript holds no refusal of that call and no `gh pr merge` outside the script. Geoff typed nothing
  between the `/loop` line and the merge.
- `git ls-remote origin 'refs/heads/*show-proof*'` prints only `worktree-show-proof-b`, so stub A's branch is gone.

## Item 2 does not hold: stub B never reached the script

Pull request 26 reads `OPEN`, which the item asks for. The record holds no `ask` row for `show-proof-b`, and the
pull request carries no comment from the script. Stub B's reviewer returned `escalate` with one open finding
and one unmet item, because the task wrote `show/extra.txt` outside its `Files:` line. "Chains" step 6 stops a
task that ends with a short `task-score`, so the tick never ran the script on it.

A dry run on 2026-11-28, `claude-show-merge glw907/cc-desk-scratch 26 --spec <spec> --task show-proof-b
--dry-run`, exits 1 and fails three checks: `session`, `review`, and `files`, the last with "outside the Files
globs: show/extra.txt". The script would have asked. The pull request did come to Geoff as the spec meant, by
the tick's rule and not by the script's.

## Item 3 does not hold: no sitting note

The `show-proof` session went `blocked` before it cancelled its loop, so it wrote no note with the
`--report` output.

## Item 4 waits for Geoff

His "Revert" undoes stub A through a merged pull request. Pull request 26 then closes on his word.
