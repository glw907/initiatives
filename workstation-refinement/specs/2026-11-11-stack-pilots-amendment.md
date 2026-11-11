# Stack pilots: three amendments to the approved design

Initiative: workstation-refinement

## Brief

This page amends the stack pilots design you approved on 2026-11-11
(`specs/2026-11-10-stack-pilots-design.md`). Planning wrote one plan for each repo, and each plan
found one place where two sentences of the design cannot both hold. Approving this page with your
two choices settles both, and the session then launches the two pilot passes. Nothing merges on
this approval. The page adds no permission rule and changes no guard.

A third amendment is already decided: a fresh session conducts the two passes. You can reverse it
in the packet.

### Decide: how the Go conventions skill reaches 1,400 words

The design says only advice that restates Effective Go or Go Code Review Comments goes, and every
rule of yours stays (design line 52). Its measure for the skill is 2,147 words before and 1,400 or
fewer after (line 93). The plan review counted the restated advice at about 200 words, so those
cuts alone leave about 1,947
(`plans/2026-11-11-stack-pilots-standards-review-mechanics.md:54-56`).

- **Move whole sections into references, unchanged (recommended).** The restatement cuts go as the
  design says. The Testing and Build System sections then move word for word into two reference
  files, and one line in the skill says when to read each. The reviewer's scratch copy came to
  1,378 words. The design's sentence becomes: "Advice that restates the two guides goes, and two
  sections move unchanged into references. Every rule of yours keeps its text."
- **Cut the restatements only.** Every rule stays in the one load. The skill lands near 1,950
  words, the CI cap is set to that count, and the measure in line 93 is reported as missed.

### Decide: what happens to the one lint finding in `check-drift`

The design says the thirty `shellcheck` findings are fixed in the pass (line 13), and it sets the
workstation pass at the `runner` class (line 144). One finding is in `check-drift`. The workstation
repo lists that script as `auth-data`, and a pass takes the class of its highest task
(`.claude/skills/dotfiles-pass/SKILL.md:44` in the workstation repo).

- **Leave it and file the fix (recommended).** The pass stays `runner`. The new check skips that
  one code for that one file, a backlog item records the fix, and twenty-nine findings are fixed.
  Line 13 becomes: "Twenty-nine of the thirty findings are fixed in the pass, and the one in
  `check-drift` is filed."
- **Fix it in this pass.** The pass becomes `auth-data`. It gains one task and one security read,
  16 more path minutes, for 192 against a ceiling of 240. The pull request reaches you as a packet.
  Line 144's class becomes `auth-data`.

## Decided: a fresh session conducts the two passes

The design names the planning session, `start-claude-session`, as the conductor (line 148). That
session has run since Pass 2 and carries a long context. A fresh session,
`conductor-workstation-refinement` (`sonnet`, `medium`), conducts both passes from a committed
prompt and reports to `start-claude-session`, which stays the initiative's owner and reports to
you. The conductor's duties are the ones line 148 lists.

## Everything else

Every other line of the design stands: the files, the measures, the standing answers, the
estimates, and what is out of scope.
