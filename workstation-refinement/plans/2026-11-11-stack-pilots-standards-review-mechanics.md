# Stack pilots, standards: the plan review

One `standards:plan-reviewer` read (Opus, medium) of `2026-11-11-stack-pilots-standards-plan.md`
and its prompt, on 2026-11-11, against `glw907/standards` at `e651bf8`. The reply is below as the
reviewer gave it. Line numbers are the plan's before the fold. The plan's `Reviewed:` line holds
each disposition.

**Verdict: fix**

## Findings

1. **[blocking]** Plan :320-322 (T4, the "test can fail" proof). The proof passes without testing
   anything. `git show` writes a file with no execute bit, and the test runs `"$script"` directly
   (`tests/check-skill-lines-test.sh:30`), so it exits non-zero on the clean tree before it
   reaches the new case. The reviewer ran `git show HEAD:scripts/check-skill-lines.sh >
   /tmp/t4sim/old.sh; CHECK_SKILL_LINES=/tmp/t4sim/old.sh tests/check-skill-lines-test.sh`, which
   printed `clean tree: exit 126, want 0` and exit 1. Fix: add `chmod +x` to that step, and
   require stderr to name the new go-conventions case with `exit 0, want 1`.
2. **[note]** Plan :36-45, Permissions checked. The line says every write is in the pass worktree.
   T4 writes `origin/main`'s script to a file outside the worktree, and T3 runs from outside it.
   Fix: name the scratch write.
3. **[note]** Plan :255-257, T1's zero-match tokens. They cover only the whole cuts. The four
   partial cuts (`:66-68`, `:72-74`, `:183-185`, `:186-188`) have no check that fails if the
   restated part stays. Fix: add a token for each partial.
4. **[note]** Plan :284-286, T2. `window size` already appears in the file at
   `tui-visual-verify/SKILL.md:68`, so "within the paragraph" needs an extraction method. Fix:
   name the range, from the `Spot check` line to `## Grading`.
5. **[note]** Plan :147-162, Gate. The steps run as bare Bash calls. The executor reference takes
   gate time from the gate wrapper's records, so the score's gate row has no source. Fix: say that
   row is `null`, or run each step through the wrapper.
6. **[note]** Plan :391-392, the public-repo rule. CI step 4 also fails on workstation tool names
   in tracked files and in every commit's diff (`scripts/scan-patterns.txt`; `scan.sh:17-26`). The
   plan names only hosts and persons. Fix: say T4's header comment and the new references name no
   workstation tool.
7. **[note]** Plan :267-306, T2 and T3. Each is a single-deliverable task, and `running-passes`
   "Plan" says to fold those into a neighbor. Fix: merge them into one 9-minute task.
8. **[note]** Plan :81-96, the conducting session's checks. The list leaves out the post-launch
   `state.json` read that `planner.md` "Launch" requires. Fix: add it.
9. **[note]** Prompt :7 against plan :354-355. The prompt says "A stop goes in the pull request
   body", but the only pull request opens after T1, so a T0 stop has no body to go in. Fix: say a
   stop before the pull request goes to the conductor line only.
10. **[note]** Plan :170, Outcome. It says CI fails if the Go skill "goes missing", but T4 adds no
    missing-file case for that file. Fix: add a case, or drop the claim.
11. **[note]** Anchor 6, plan :139. The header comment runs `:2-9`, not `:2-8`.

The rest checks out. The path is 2+20+5+4+7+10 = 48 minutes, under 50 and under the 100 ceiling.
The plan builds nothing the design did not ask for. `validate.yml` runs exactly the eight gate
steps. Both new references stay under 100 lines, so `check-references.mjs` passes them. All 46
must-keep tokens match on the base tree, and the 7 must-vanish tokens each match once, only in
`SKILL.md`.

## Fact checks

1. **The restatement cuts.** Confirmed. The seven whole cuts are 134 words, which leaves 2,013.
   The four partial passages hold 106 words, and a plausible partial cut removes about 66 of
   them, so about 200 words in total. A scratch rewrite came out at about 1,947 words.
2. **The quoted guide passages.** Twelve of the thirteen quotes match the live pages exactly. The
   Code Review Comments receiver quote differs only in its curly quotation marks, so a byte-exact
   search fails. The Context sentence the executor must quote exists: "Don't add a Context member
   to a struct type; instead add a ctx parameter to each method on that type that needs to pass
   it along."
3. **The moves.** Confirmed, with a tight margin. With the cuts, both moves, one pointer line
   each, and the lint link kept, the file lands at 1,378 words. Testing is 439 words and Build
   System 183. About 22 words of margin remain, so a gentler partial cut pushes T1 into the
   Project Structure fallback.
4. **The cobra description.** Confirmed. The marketplace source is `./plugins/standards` and
   `plugin.json` has no build step. No script or workflow generates `SKILL.md`, and only `baee1fa`
   touched the skill. The `:3` description is 720 characters. The workstation overlay is 484
   characters at `f711e99` and at `e9587ff`, and the sync tool's refetch writes it through
   `folded_description`.
