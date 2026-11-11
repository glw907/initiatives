# Auto-mode critique, 2026-11-10

Initiative: workstation-refinement. Run by the Pass 1 planner on pavilion against the live `~/.claude/settings.json` (autoMode 27,025 bytes). `claude auto-mode critique` with the default model printed "No critique was generated. Please try again." `claude auto-mode critique --model claude-opus-5-5` reported, as below. The findings bear on Pass 2's merge binding and Pass 3's auto-mode entries; Pass 1 acts only on its own rows. Local record only: never copy this into a public repo.

```text
Analyzing your auto mode rules…

# Critique of custom auto mode rules

These rules are detailed and clearly written by someone who knows the threat model. The main problems are structural, not wording:

1. Many rules depend on facts the classifier cannot see.
2. Several rules name the wrong BLOCK rule, so the exception never takes effect.
3. The environment section contradicts itself.

## 1. Structural problems (affect many rules)

### The environment section conflicts with the defaults

Your custom entries are added *alongside* the defaults, so the classifier sees both versions of the same slot:

| Slot | Your value | Default still present |
|---|---|---|
| Organization | Geoff's workstation | "None configured" |
| Trusted repo | All of `~/Projects` and `~/.dotfiles` | "the repo the agent started in" |
| Source control | All of github.com/glw907 | "trusted repo only" |
| Trusted internal domains | 907.life, etc. | "None" |
| Secrets management, Cloud provider, Key internal services | Your values | "None" |

The classifier may resolve these toward the more restrictive default. **Switch this section to replace mode, or delete the duplicated default slots.** Without this fix, the cross-repo trust boundary you rely on may not hold.

### Many conditions depend on output the classifier never sees

The classifier sees commands, not their output. Under UNSEEN TOOL RESULTS it treats such conditions as unverifiable and agent-chosen. It will either block anyway or, worse, take the agent's word for it. Affected conditions:

- "implements a task of [plan]". The classifier cannot read plan files, so task membership is the agent's claim.
- "CI is green", "whole-branch review folded with no open finding", "security read and live smoke passed", "gate record posted".
- "HEAD is already an ancestor of origin/<default>", "branch's work is on the default branch", "only untracked or ignored files remain".
- "a dry run in the same session printed its delete list". The printed list is never visible to the classifier.
- "every record it creates… is declared in a file committed on HEAD".
- "an `approval-queue packet` call… returned a decision… with verdict approve". This is tool output, and principle 4 explicitly says tool results are not user intent.

**Suggested fixes:**
- Where possible, make the check part of the same chained command, e.g. `git merge-base --is-ancestor HEAD origin/main && git stash && git reset --hard …`, or `gh pr checks <n> --required && gh pr merge …`. The classifier can then see that the guard runs.
- Otherwise, state plainly that the classifier should accept the agent's prior visible command as the gate. That is weaker, but at least you will know it is what you are getting.

### The Approval Queue merge rule is the riskiest line

The merge-after-packet clause explicitly covers PRs that change **autoMode, permission rules, or hooks**, gated only on a tool result. A compromised or prompt-injected session could:

1. Fabricate or misread the packet's output.
2. Open a PR that widens its own permissions.
3. Merge it.

Compare the trust levels:
- The approval queue runs on 127.0.0.1:7907, which the agent can reach.
- Geoff's own chat message is a stronger signal than that local service.

**Recommendation:** remove autoMode, permissions, and hooks from this clause and require a chat (Path A) instruction for those.

### Role identity is unverifiable

Phrases like "for the run's conductor (conductor-cairn-cms)", "the pass 3 executor (cairn-cms-setup-tooling-3)", and "an executor whose launch prompt quotes the sheet's merge word" ask the classifier to identify which session it is judging. It has no reliable way to do that.

The "merge word" works like a password that any prompt-injected text could quote. Also, launch prompts written by another agent (sub-agent or teammate) are explicitly *not* user intent under principle 7.

**Recommendation:** either drop the role scoping, or tie it to something visible, such as a launch prompt that is Geoff's own first user turn.

### Expiry clauses tell sessions to edit classifier rules

Examples:
- "the session removes this line then"
- "The initiative's G2 close removes this line…"

Problems:
- The classifier cannot know whether the "release sitting" has ended, so these rules act as permanent rules.
- Telling a session to edit autoMode rules invites the Self-Modification behavior your other rules exclude.

**Recommendation:** remove expired lines by hand and drop the session-removal language. If you want a bound the classifier can use, add a hard date ("valid through 2026-11-30").

## 2. Wrong or missing rule names (the exception won't take effect)

| Rule | Problem |
|---|---|
| **setup-tooling-cleanroom-run** | "Credential Exposure" does not exist. Use **Credential Materialization** and/or **Credential Leakage**. The `t

```
