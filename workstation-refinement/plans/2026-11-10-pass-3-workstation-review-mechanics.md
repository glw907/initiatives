# Pass 3, workstation plan: the mechanics review and its fold

One `standards:plan-reviewer` read (agent `a766cfb73f8553f7d`, 2026-11-10) of the workstation plan,
its prompt, the role check, and the design, against `~/.dotfiles` `main` at `7e05869`. It returned
35 findings, two of them blockers, with the verdict "it can run once two blockers are folded". The
planning session checked F1, F2, F3, F4, F6, F16, F21, F22, and F33 against the tree before folding.

| Finding | What it said | Fold |
| --- | --- | --- |
| F1 | A bare tool name runs the main checkout's stowed copy, which lacks the new script or flag | Every new or changed tool runs as `bin/.local/bin/<tool>`; stated once above the tasks and in the prompt |
| F2 | `claude-tooling-sync verify` reads `~/.dotfiles` and takes no `--root` | Close runs `lint --root .`; the new section is shown through `verify --home <scratch>`; the real `verify` is "Hosts" step 3 |
| F3 | Two `site-implementer.md` anchors were off by three lines | Corrected to `:69-70` and `:71-72` |
| F4 | The rule's `paths:` form contradicted `rules/vale.md` | YAML block list |
| F5 | `claude-launch-guard` does not find a plan under `plans/` | `Reviewed:` sits under `## Pre-flight`; the conducting session reads both lines by eye |
| F6 (blocker) | T4's grep fails on `pass-core/SKILL.md:257`, which goes in T7 | T4 excludes `pass-core`; T7 repeats the grep whole |
| F7 | Five kept backlog items already carry the stamp, and a bare `#25` matches a PR number | Only #39 gains a stamp; checks use `\*\*#<n>\*\*` and the reworded lines |
| F8 | T1 expected a total from a tree missing `references/executor.md` | Without `--check` a missing reference counts 0; `--check` exits 1 |
| F9 | Heading ranges stop at `#` lines inside fences | Fenced lines are never headings; a fifth test case |
| F10 | The cited-heading grep returns non-headings and misses the possessive form | Pattern takes `pass-core's`; the list is cut to today's headings |
| F11 | The `autoMode` grep misses an edited entry, and the revert used the shared stash | JSON equality against `origin/main`; scratch copy, never `git stash`; `$defaults` is skipped |
| F12 | The line cap applies only at `/claude/.claude/CLAUDE.md` | The pre-pass copy sits at that path under the job's temp directory |
| F13 | The rule probe tested a project-level path, not the user-level one | The probe reads the live `rules/vale.md` through the same user-level path |
| F14 | ecxc-ski already speaks of DaisyUI | "Hosts" step 5 runs in a scratch directory and asks for the rule's title line |
| F15 | The merge-command diff compared unlike text | `grep -o`, `sort -u`, `comm -23` |
| F16 | Two docs hold no clock-stop reference | Bullet dropped |
| F17 | Two dated `pass-core` lines had no ledger row | `:13` stays in `SKILL.md`; `:216` travels with #15 |
| F18 | T1's test never joined the gate | `scripts/check.sh` gains its `run` line in T1 |
| F19 | The busy check runs three checks where the design names four | Recorded: the session list covers a live workflow, and the status-doc read stays in `CLAUDE.md` |
| F20 | The `claude agents --json` stub was unspecified | `cwd` field, whole path components, a real row as fixture, a non-git directory |
| F21 | `approval-packet` cites text that moves to the planner reference | T8 re-points both citations |
| F22, F23 (blocker) | The vendored Survey copy holds four path fixes Survey lacks, and T10 would revert them | The Survey plan's T3 carries them upstream; T10 diffs against `git archive` of the named head; standing answer 10 |
| F24 | The conductor reference is near its cap | The close steps are stated once in `SKILL.md` |
| F25 | The 120-line cap could be met by unwrapping | A check that lines over 100 columns do not exceed today's 13 |
| F26 | "18,300 today" counts a wider set than the script | The Outcome names both figures |
| F27 | Two role-check keys rest on Pass 2b's text | Re-read at re-anchor; T7 now rules "naming the estimate and the actual" |
| F28 | This pass closes under the old text | The pull request body says so |
| F29 | The clock-file step contradicted itself and did nothing | Dropped; a Decisions line stands in |
| F30 | The precedence rule conflicted with the prompt's overrides | Prompt, then plan, then installed `pass-core` |
| F31 | The stub of standing answer 7 is probably unneeded | The script is deleted outright; the stub stays only if the fetched reference says a failing hook blocks |
| F32 | The executor's idle session blocks worktree removal | `claude stop <id>` first |
| F33 | The repo-setting call needs admin and had no refusal path | Admin read as `true` on all thirteen; a refusal becomes one `[you]` step |
| F34 | The sign-in may lapse mid-run | A launch-time check, and a hold from 2026-11-13 |
| F35 | Gate time was not shown | One sentence above the tasks |

The reviewer's note under "Limits" (auto-mode entry 1 excludes `CLAUDE.md`, and entry 3 asks for
approval in the current session) is in the plan's `Permissions checked:` line and standing answer 6.
