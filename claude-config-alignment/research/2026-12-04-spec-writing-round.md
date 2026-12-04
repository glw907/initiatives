# Spec-writing round: what the critical read found

Evidence for `../specs/2026-12-04-spec-writing-round-spec.md`. Read on 2026-12-04 against `~/.dotfiles` at
`bf390652` and pull request 298's branch `worktree-model-review-2026-12`.

## Geoff's words

- Scope (2026-12-04): asked "to continue to work through the process improvement backlog, organizing another
  reasonably sized development round", then picked option 1: the named spec-writing round plus #148 and #149,
  leaving out #115 and #130.
- "you should always cast a critical eye on the backlog items to make sure they make sense in current context,
  since some may have been filed with older version of the process."
- "I don't need cost-per-run, since I use tokens agents a max account." Then: "The truely useful metric would be
  percentage of weekly available tokens."
- On the playback of six tasks, case-first, with the drops below: "That works."

## Approach

Case-first, from Anthropic's skill authoring best practices
(<https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>): build evaluations first,
measure a baseline, and add only enough instructions to pass. It is also the method #115 records from Geoff.
The other two options were swapping every rule in directly with one rerun, and a mix (298's rules direct, the
single-incident rules case-first). Their only gain was spend, which Geoff ruled out as a measure.

Usage anchor: a $27.30 run of the standards suite moved the week from 23 to 26 percent. One full spec-writing
run (about $29 to $34) is about 3 to 4 percent of a week; the new cases' baseline adds about 2 to 3.
`claude -p "/usage"` on 2026-12-04 read 83 percent (all models) and 52 percent (Fable), resetting
2026-12-04 22:59 America/Anchorage.

## Pull request 298's ten designs

| Design | Verdict | Evidence |
| --- | --- | --- |
| `reviewer-effort` | Drop: already landed | `SKILL.md:254` reads "Review runs on Opus at the effort its agent pins: `medium`, or `high` for the auth and security reviewer." |
| `stale-facts` | Keep four of five rows | `claude-tooling.md:50-51` now says the flag carries the advisor, "never `advisorModel` in `settings.json`: the key would attach an advisor to every session". The `:51` row is fixed. `site-implementer.md:16` ("numbered passes") and `:68` (`site-docs/<site>-<pass>`), `claude-tooling.md:67,72` (`modelSettings` untracked), and `unattended-work-guards.md:40` (`SubagentStart`, `SubagentStop`) still hold. |
| `unattended-guards` | Keep | `unattended-work-guards.md:104` ("no interval (dynamic pacing)"), `:125`, `:127` unchanged. |
| `claude-md-home` | Keep | `claude-infra/SKILL.md:21-26` ("never goes there"), `:39` (`prompting-claude-opus-5`), `:51` ("then CLAUDE.md") unchanged. |
| `cleanroom-prices` | Keep, two rows and one test | `cleanroom:63` and `:68` still price `claude-fable-5` and `claude-sonnet-5` only. `cleanroom` is in use (last change `2dad79d6`, 2026-12-04). |
| `planning-miss-record` | Keep | `SKILL.md` "The pull request" has no planning-miss line. `docs/model-review/prompt.txt:37-42` still points at `pass-core/references/planner.md` and `plan-reviewer`. |
| `file-list-searches` | Candidate rule; absorbs #137(b) | `writing-a-spec.md` "A file list that comes from searches" unchanged. |
| `probe-where-it-runs` | Candidate rule | "A step Geoff will run is rehearsed from his login shell" unchanged. |
| `access-by-action` | Candidate rule | "Each task's commands, read against the last 30 days of the denials log" unchanged. |
| `ui-reference` | Candidate rule | "Work a person reads names its voice standard." unchanged. |

298's line numbers have drifted (its `SKILL.md:242` is now `:254`); anchor every edit on quoted text.

## Backlog items

| Item | Verdict | Evidence |
| --- | --- | --- |
| #114 | Keep | `scripts/check.sh:96,109` still exclude SC2164 and SC2337 for proof scripts. `evals.json:14` still names `claude agents --json`. `run_evals.py:545-546` breaks on `answer is None`; `:660` writes `"effort": "high", "sandbox": True` as literals. #123's rule is now `SKILL.md` "Chains" ("names his session, never a separately launched one"), so its case tests a live rule. |
| #116 | Shrink | `SKILL.md` "Models" already has Fable writing and a fresh Opus reader at high. Left: the short read on the builder's model, and the fallback when Fable is near its weekly cap (Opus writes, a fresh Opus reads). |
| #90 | Candidate rule | No side-effects rule in `writing-a-spec.md`. |
| #137(a) | Candidate rule | No rule intersects sibling tasks' `Files:` lines (`grep -i 'overlap\|intersect'` over the skill: 0 hits). |
| #137(b) | Fold into `file-list-searches` | Same miss: a file list that left out paths its evidence named. |
| #137(c) | Drop | Covered by "the author runs every check that can run on today's code and records the command and its output". The 98-against-96 miss was that rule unfollowed. |
| #137(d) | Done | Folded into the process-cleanup spec, task `launch-text`. |
| #137(e) | Skill text, no case | `chains.md` "A tick" step 1 already launches nothing unless `Status:` reads `approved`. Nothing says who writes `approved` when Geoff approves. |
| #143 | Candidate rule, maybe covered | `SKILL.md` "Merging" step 1 has the merging session run `## Before merge`. The case decides whether a rule is needed. |
| #148 | Keep | `SKILL.md` "Merging": "only after the task's session has ended"; `chains.md` step 3 counts a `blocked` session ready. |
| #149 | Keep, narrowed | `chains.md` step 6 stops a refused launch only at the first tick after launch. A task reading `done` with no pull request later, or `done` with failed CI, meets neither step 3 nor step 6. |

## Out of the round

#115 and #130 (Geoff's pick). The on-touch items the round's files fire (#53 to #56 on `cleanroom`, #57's effort
sweep on `run_evals.py`) stay in the backlog; the `--effort` argument #57 needs is #114's `:660` fix.

## Found on the way

`claude -p "/usage"` in this session's Bash printed API cost lines with no "Current week" rows, because
`ANTHROPIC_API_KEY` is in the environment (`~/.local/secrets` exports it; `bash/.bashrc:180-183` unsets it only
for the interactive `claude` wrapper). `env -u ANTHROPIC_API_KEY claude -p "/usage" ...` reads the weeks. The
tick's usage read (`chains.md` step 5) counts an unreadable figure as over, so a chain session with the key set
would launch nothing.
