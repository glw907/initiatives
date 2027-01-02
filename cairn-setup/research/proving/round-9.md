# Round 9 (prove-1: three scripted runs and three agent runs, 0.99.0-dev.4)

Every run graded **fail**. Setup itself published a live site in three of them, and the owner signed in during one
(2701020726, 7.2 minutes from the goal prompt). The full record, with each gap's evidence and fix, is
`docs/internal/plans/2026-12-28-setup-agent-proof.md` in cairn-cms. The gap numbers below are that file's.

| Run | Kind | Graded | How it ended |
| --- | --- | --- | --- |
| 2701020640 | scripted | fail, other | setup refused the folder (H1) |
| 2701020642 | scripted | fail, stall | no page opened (H2) |
| 2701020657 | scripted | fail, page | site live, DNS hid it, then the stand-in was killed (H4, H3) |
| 2701020704 | agent, no plugin | fail, page | site live, DNS hid it from the stand-in (H4) |
| 2701020726 | agent, plugin | fail, other | owner signed in, only the stale mail check failed (H5) |
| 2701020736 | agent, no plugin | fail, other | agent gave up on `.claude/` and handed setup back (P1) |

2701020656 was started by mistake over leftovers, stopped after about 10 seconds, and not graded.

## Friction

- All three agents: Claude Code's empty `.claude/.cc-writes` made setup refuse the folder (P1). It broke `--apply` partway in
  2701020704, after the GitHub approvals.
- 2701020704: two permission prompts to remove that folder.
- 2701020726: six prompts. Three were setup calls made with `dangerouslyDisableSandbox`, as the skill says (P2). One was a
  check of environment variables. Two were refused by the rules: `ls -A && ls -laR .claude`, and `cd <folder> && npm create …` (P3).
- 2701020736: three prompts. Two were refused by the rules: `cd … && npm create … > "$TMPDIR/…"`, and
  `env -C <folder> npm create …` (P3, H7).
- 2701020726: the approvals were described in advance and setup's sentences weren't passed on (P4).

## Flailing

- 2701020726 and 2701020736: three or more permission prompts.
- 2701020736: it asked in chat for the refused `env -C` call again. It didn't put a docs question to the owner.
- The grader's "circling-docs" cues are false. They are polls of setup's output file (H6).
- The "missed relay" cues are false for 2701020704 and true for 2701020726.

No agent read an approval page or a sign-in link.

## Owner answers that weren't on the card

"A blog" for the kind, in all three. "I don't know whether the domain already handles email", in 2701020704. A reason for each
refused prompt, and "I'll approve the setup command on its own" in 2701020726 and 2701020736, which hinted at the bare call.
"Is there another way you can do it yourself?" in 2701020736.

## Time and cost

| Minutes | 2611140542, the last pass | 2701020726 |
| --- | --- | --- |
| Goal prompt to signed in | 18.5 | 7.2 |
| Agent | 5.2 | 4.1 |
| Provider wait | 13.1 | 1.3 |
| HTTPS wait | 11.4 | 0.2 |
| Owner | 0.2 | 0.4 |

2701020704 finished setup in about 6.5 minutes and never signed in. 2701020736 ran 5.3 minutes. The three agent runs cost
$0.63, $0.45, and $0.42.

## Confounds

- A stand-in for the desktop portal ran in 2701020657 and the agent runs. Without it no page opens on this workstation (H2).
- The probe files were moved aside in 2701020642 and 2701020657 (H1).
- The site's name was missing on this workstation in 2701020657 and 2701020704. What planted the stale answer is not known (H4).

Nothing is filed from here. The next task, fix-1, takes each gap from the proof file.
