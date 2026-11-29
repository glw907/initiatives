# Outside practice, read after the refinement merged

Geoff asked on 2026-11-28 for a pass on Anthropic guidance and published practice after the refinement's four
tasks merged ("run it now"). Three Sonnet reads at medium effort covered one question each, and an Opus session
checked their claims against this workstation. Each source is marked documented (Anthropic's docs), published (an
outside page that was fetched), or unverified (a search summary only).

## A finished session that reads `blocked`

- Documented (<https://code.claude.com/docs/en/agent-view>): "A session that finished its turn and is waiting
  for your next instruction reads `done`, not `blocked`. `blocked` always means the session needs something from
  you before it can continue."
- Documented (<https://code.claude.com/docs/en/goal>): `/goal` is a prompt-based Stop hook. Its checker "can
  only judge what Claude has already surfaced in the conversation", and it skips evaluation for a turn that ends
  while a subagent or background command is still running.
- Checked here: `ask-only-lists` (`52316942`) ended on one stop-hook record with `preventedContinuation: false`,
  and its three background tasks had reported before its last turn. The checker let it stop, and Claude Code
  still listed it `blocked`.
- Unverified: a reported issue titled "state reads blocked when idle" describes the same thing.

What it means here: the exit sentence works. The `blocked` state is unreliable for a finished session, and
"Chains" step 6 stops a branch on `blocked`. A finished child misread this way would halt its chain. A fix could
read `waitingFor` from `claude agents --json` and the last stop-hook record before stopping a branch.

## Sizing time limits

- Documented (goal page): a turn or time clause in the condition is the way to bound a goal, and the checker
  judges it from the conversation. No hard timer exists; the only hard cap is a Stop hook overridden after eight
  blocks in a row.
- Published (METR, <https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/>): success is
  near 100 percent on tasks under 4 human minutes and under 10 percent past about 4 hours. Its horizons are in
  human time and exclude codebase familiarization, so they don't compare to agent minutes.
- Not found: any published rule for basing estimates on measured run history, or for a limit at twice the
  estimate.

What it means here: nothing outside contradicts the twice-the-plan clause. The 2.5-times overestimate is
local evidence, and `task-report`'s measured median is the better basis for a plan's minutes.

## When a change merges without a person

- Documented (<https://code.claude.com/docs/en/approvals-policy>): Claude Approvals rules combine paths, diff
  size, a review verdict, and a risk class, and the strictest verdict across files wins. It names `.github`,
  `CLAUDE.md`, and `.claude` as files to protect by rule. That is the Show tier's shape.
- Published (<https://dora.dev/capabilities/streamlining-change-approval/>): heavyweight external approval had
  "a negative impact on software delivery performance", and DORA found "no evidence" it lowered change fail rates.
- Published (Intercom, 2026-04-21): its approver won't approve large pull requests, and anyone may ask for a
  person's review.
- Unverified (Augment Code): record the commit the reviewer read, so a stale approval can't ship.

What it means here: the Show tier matches documented practice, with one gap that published practice names.
`claude-show-merge` pins the merge to the head commit, but no field says which commit the review read. The rule
that a later product commit needs a new review is skill text only. Two candidates: a size cap for Show, and a
`reviewedSha` field in `task-score` that the script compares with the head.
