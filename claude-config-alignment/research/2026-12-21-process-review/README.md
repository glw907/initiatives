# Process review, 2026-12-21

This record holds the evidence behind the December 2026 process review, which is also the January 2027 monthly
review. Geoff asked for it on 2026-12-21, during Anthropic's double-credit window that ends 2027-01-03. Three
specs build from it, in this order:

1. The January deadlines: the red gates, the advisor's replacement, and skipping pavilion's January run.
2. Chains and streamlining.
3. The light lane and the monthly review.

Each reader's report is summarized below. A reader's line numbers are leads: the session checked three of the
process-cut claims against the scripts, and a spec writer checks the rest against the live files.

## Geoff's rulings

Every ruling here is Geoff's, on 2026-12-21, in the brainstorm session.

| Topic | His words | What it settles |
| --- | --- | --- |
| Scope | "review the current development process, reviewing backlog and current research. The goal it to refine the existing system." | The review refines the system rather than replacing it. |
| Advisor | "The advisor function is being depricated, so we need to plan around that." | The advisor is replaced before it turns off. |
| Advisor | "Keep Opus with a Fable reader" | A brainstorm stays on Opus at high and dispatches a read-only Fable subagent at its two points. |
| Light lane | "Not everything I do needs a full PR ceremony, and not all work fits a software development process." | A lane without a spec or pull request exists, for software and other work. |
| Light lane | "Claude names the lane, I can overrule it" | The lane is named when work starts, from a written test. |
| Light lane | "Looks right, go ahead" | Approves the three-part test and the back-test table below. |
| Chains | "One issue is that overnight chains are challenging, because they frequently stop for my input." | Overnight stops are the main chain problem. |
| Chains | "2" | Fix the false stops, and let a task whose only open item is a product call merge on its provisional choice. |
| Chain end | "Also when chains end, the clouseout, cleanup, and backlog filing should be automatic." | Closeout runs with no word from Geoff. |
| `Stops:` line | "No." (asked whether he reads it when he approves a spec) | The hand-written `Stops:` line goes. |
| Streamlining | "It's probably also worth looking at any ways we can simply or streamline existing process without losing anything." and "So that we won't accumulate cruft over time." | One-time cuts, plus a standing check against cruft. |
| Drift | "is there anything we need to to to make sure we stay aligned with Anthropic and community best practices? I want to avoid drift over time." | The monthly review reads community sources and lands its fixes. |
| Tools | "Include all five in the spec, but hookify doesn't need to be a trial. I can already remove it if it's a problem." | The feed list, Show-tiered review fixes, one `/fewer-permission-prompts` run, a desktop notification on a chain stop, and hookify installed outright. |
| Monthly review | "And we'll go your recomendations for montly review improvement process." | The review changes in spec 3, closing #115. |
| Monthly review | "Treat this is the January review." | January's run on pavilion is skipped. |
| Design | "Looks right, go ahead" | Approves the five-part design and the three-spec split. |

## Chain stops

An Opus reader read the transcripts of the five chains run on thinkpad-x1 since 2026-11-29: Dakota laptop, Proton
Pass, Quiet inbox, Dubplate sender, and Mail kinds. Of their 20 merged pull requests, one merged with no word from
Geoff (household-it #59). Stops that waited on him sum to about 63 hours, and some overlapped.

| Cause | Share of hours | Protected something |
| --- | --- | --- |
| Show check failed on a spec or tick defect (workstation #352: an absolute spec path, no `Files:` globs, a 404-line diff) | 22% | No |
| A short score from Low findings or lint errors already on main (household-it #63 and #64) | 22% | Mostly no |
| A sign-in or secret path (household-it #58, workstation #350) | 22% | Yes |
| No `Tier:` line, so the task defaulted to Ask with 0 findings | 15% | No |
| A step the spec marked attended | 9% | Mostly yes |
| `## For Geoff`, which also holds decision records the rules send there | 8% | Mixed |

Three overnight stops hold 59% of the hours: workstation #352 (13.7 hours), household-it #58 (13.5), and
household-it #64 (10). Only #58 guarded a real sign-in path.

The rules behind the stops, as the reader cited them:

- `SKILL.md` "Merging": a task with no `Tier:` line is Ask, and a Show diff over 400 lines asks.
- `chains.md` "A tick" step 3: a ready pull request needs 0 open findings and 0 unmet items, so a failure that
  predates the task counts against it.
- `SKILL.md` "In place of a question" and "The pull request": any `## For Geoff` heading blocks a Show merge.
- `chains.md` "An advance word": the word counts only in the chain's own tab and is lost on a restart.
- `chains.md` step 7: a restart needs Geoff's yes.
- `chains.md` step 1: an unreadable usage figure counts as over the ceiling.
- One `ask` row makes every later Show check on that pull request an ask, and a folder move resets workspace trust.

No stop came from a session asking a question or from a refused command. The 11-28 refinement "Show is the tier
wherever the files allow it" landed only as guide text (`SKILL.md` "Merging", `writing-a-spec.md`), and the
Dakota and dubplate-sender specs carry no `Tier:` lines.

On pavilion, GitHub shows dubplate merged 89 pull requests, 64 with `## For Geoff`, and cairn-cms about 145,
clustered in Geoff's morning. That part is inferred from merge times. The reader's raw list is in the session
scratchpad and wasn't kept.

## Backlog

- Chains: workstation #179, start an approved follow-on chain when the one before it closes. It happened on
  2026-12-16 and 12-18; the item holds the proposed shape and its open question.
- Light lane: household-it #96 (a fast check for data-only edits) and workstation #127 (small desktop config
  changes land directly).
- Red gates: workstation #182 (cairn-cms's Cloudflare config missing from `claude-show-merge`'s list; fails
  every full workstation gate) and #168 (shellcheck 0.12.0 and shfmt 3.15.0; household-it and dubplate gates red).
- Monthly review: #115, the review's rework.
- Guards: #89, #63, #101 to #105, and #155 are guard gaps, outside this review.

## Outside practice

An Opus reader surveyed Anthropic's docs and community writing since 2026-11-28. Its ranked findings:

1. Turn overnight questions into recorded provisional decisions. Auto mode still asks when "a skill explicitly
   relies on it". Callstack's "Decision taken" pattern fits. Whether `denyInsteadOfPrompting` suppresses the
   prompts after a block that Claude Code 2.1.347 and 2.1.349 added is unconfirmed: a probe, not an assumption.
2. A documented light lane: a specific prompt, a pass or fail check, and plan mode as the review point.
3. Replace the advisor before 2027-01-05 with a read-only reviewer subagent with its model set (paddo.dev).

Also from it:

- Best practices says a reviewer "will always find something", so a reviewer brief skips style.
- Built-in `/code-review` on Opus 5.5 hides minor findings.
- Auto mode's server-side classifier is required from 2027-02-16 (Claude Code 2.1.345 or later).
- `/goal`'s condition limit is 8,000 characters from 2.1.354.

## Anthropic's tools

A docs reader (Sonnet) answered from code.claude.com:

- **The advisor** is deprecated and turns off 2027-01-05 UTC. `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` is a
  stopgap. The docs recommend one strong model through `/model`, or a subagent with `model` set.
- **`/doctor`** checks the version, unused skills and servers against their context cost, slow hooks, duplicate
  `CLAUDE.md` content, and permissions (<https://code.claude.com/docs/en/troubleshooting>).
  **`/doctor prompt-audit`** flags instructions written for older models, missing files, and contradictions
  (<https://code.claude.com/docs/en/memory>); the monthly review already runs it.
- **`/skill-doctor`** reports each skill's context cost and use (<https://code.claude.com/docs/en/skills>).
- **`/fewer-permission-prompts`** proposes allow rules from past sessions
  (<https://code.claude.com/docs/en/best-practices>). Nothing in the dotfiles names it.
- **`claude plugin eval`** has no docs page; its flags come from the reader's built-in reference.
- **PushNotification** sends a desktop notification from a local session
  (<https://code.claude.com/docs/en/tools-reference>). Geoff has no phone app, so only the desktop form applies.
  The workstation's `claude-notify` and `calm-desktop.md` govern notices.
- **Claude Approvals and Claude Ship** are for Team and Enterprise plans only, with personal-account repos
  unconfirmed. They are out of scope.
- **`memory.md`** says to review instruction files "periodically to remove outdated or conflicting instructions".
  No built-in notice reports drift.

## Community sources and tools

An Opus reader picked sources worth reading each month (fetched 2026-12-21):

| Source | Feed | Why |
| --- | --- | --- |
| Claude Code releases | <https://github.com/anthropics/claude-code/releases.atom> | Every behavior change; 10 releases from Dec 10 to 21 |
| Anthropic's "What's new" | <https://code.claude.com/docs/en/whats-new> | Weekly digest. Search showed entries only through week 37, so check that it's current |
| Official plugins repo | <https://github.com/anthropics/claude-plugins-official> commits | New and changed official plugins |
| Simon Willison, claude-code tag | <https://feeds.simonwillison.net/tags/claude-code/> | Best single practitioner signal |
| awesome-claude-code | <https://github.com/hesreallyhim/awesome-claude-code> commits | Curated list, collaborator-only PRs |
| superpowers | <https://github.com/obra/superpowers> commits | The public process closest to this one; `standards:brainstorming` began there |
| r/ClaudeCode, top of month | <https://www.reddit.com/r/ClaudeCode/top/.rss?t=month> | Unverified signal; sample one month first |
| Anthropic engineering | <https://www.anthropic.com/engineering> | No official feed, so read the page |

Tools: hookify (official plugin, about 60k installs) turns corrections into hook rules, and isn't installed.
Ralph Loop overlaps `/goal` and `/loop`. The no-ask-human hook and evidence-gated review patterns have no adoption
evidence. The reader found no community tool for drift.

## Process cuts

An Opus reader read 13,201 words of process files and found about 1,850 words to cut, about 14%. The session
confirmed three claims: `claude-show-merge` enforces the 400-line cap and the `## For Geoff` and `## Before merge`
headings (lines 38 and 523), nothing reads the `Reviewed <sha>` line, and no script parses `Stops:`.

- **Two scripts in place of prose (about 900 words):** a task launch script (`SKILL.md` 32 to 61,
  `launching.md` checks 1 to 6, `watcher.md`) and a stop-and-cleanup script. Recorded failures: a goal of 5,529
  characters refused (`research/2026-12-03-process-cleanup.md` 77 to 81) and 11 of 12 `claude stop` calls written
  as compound lines the allow rule misses (same file, line 199). The stop script must not use the `claude rm`
  flags auto mode denies.
- **Rules stated twice (about 630 words):** `CLAUDE.md` 12 to 16 and 112 to 114 against `SKILL.md`; the
  `watcher.md` and `tidying.md` repeats; the tier rules in three files; the fresh spec reader in three files;
  the pass skills restating the process; site-pass's identical gate columns. One conflict: site-pass line 77
  sends decisions to the architecture doc, `repo-files.md` to `docs/decisions/`.
- **Records nothing reads (about 150 words):** `reds` in the score comment, the `Reviewed <sha>` line, the
  "no branch-history scan owed" lines, and the `Stops:` line.
- **Prose a script enforces (about 120 words):** `claude-as chain` sets the model, effort, and mode, and
  `claude-show-merge` checks the tier, size, Ask-only paths, headings, and spec edits.
- **Global `CLAUDE.md`:** 120 lines against `claude-context-budget`'s cap of 120. Secrets detail (lines 74 to 90)
  can move to `proton-pass`, Sysadmin detail (42 to 54) to `bluefin-admin`, and tool languages (61 to 63) to
  `claude-infra`.
- **Kept:** the subagent that writes a spec, and the 90-minute task split. The reader couldn't confirm either is
  safe to drop.

## Mechanisms the session checked

- **Skipping January.** `model-review-notify` stops when `worktree-model-review-<YYYY-MM>` is on origin
  (lines 67 to 74), and `model-review.timer` runs `OnCalendar=monthly`. Pushing
  `worktree-model-review-2027-01` to glw907/workstation skips January with no merge.
- **Closeouts.** cairn-cms closes a round with a last task, a pull request (cairn-cms #409: changelog,
  migration notes, backlog edits, skill lines). The tick does no cleanup.
- **Backlog filing today.** A task session files work beyond its goal through `standards:log-issue`
  (`SKILL.md` "A session at work"). `## Findings outside the task` holds review findings outside the task's files
  and findings the spec barred from the backlog (`SKILL.md` "The pull request" item 6), so a closeout files the
  first kind and never the second.
- **Severity.** `standards:diff-reviewer` splits findings into `BLOCKING:` and `NON-BLOCKING:` blocks, so a
  score can count blocking findings alone.
- **Ask-only lists.** `claude-show-merge --ask-only` prints a list for workstation, household-it, dubplate,
  cairn-cms, standards, and ecxc-ski. glw907/initiatives has none, so its tasks stay Ask.

## Probes the specs carry

- Whether `denyInsteadOfPrompting` suppresses auto mode's prompts after a block.
- Whether `/doctor` and `/fewer-permission-prompts` run unattended with `claude -p`.
- Whether Anthropic's "What's new" page is still updated.
- hookify's install and what it writes.
