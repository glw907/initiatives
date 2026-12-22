# Status

The full record of 2026-11-20 through 2026-11-28 is in git history:
`git show 245cae3:claude-config-alignment/STATUS.md`.

## Current state

- Geoff set the scope on 2026-11-20: align the workstation's Claude configuration with Anthropic's docs and
  well-cited community practice, and decide the rest afterward. His words are in
  `specs/2026-11-20-process-decisions.md`.
- Every task of the alignment spec, the brainstorming spec, the content-check spec, the task-chains spec, and
  the merge-tiers spec has merged. `building-from-specs` is the live process, with chains and the Show tier.
- The Show proof is read: `research/2026-11-23-merge-tiers/step-3.md`.
- The week's process is reviewed in `research/2026-11-28-process-review/README.md`.
- The refinement and system-design plans are done (workstation 286 to 289 and 293). Their records are in
  `specs/` and `research/2026-11-28-*`; backlog items 128 to 130 and the 2026-11-28 sweep (292) came from them.

## Next action

1. The process-cleanup chain (workstation 304 to 308) and the spec-writing round (310 to 316, merged
   2026-12-04 and 05) are built, and their backlog items are closed. The round added one guide rule (a screen
   names its rendered mockup); its six other candidate rules passed their cases without one. #150 to #154
   hold what it found, and #115 and #130 remain in the milestone.
2. The process-bugs round is built (workstation 317 to 319, 2026-12-05): #145 and #147 are closed, and the
   #108 refusal read filed #155 and #156.
3. The process round and the Show size limit are built (workstation 320 to 322, 2026-12-06), closing #130,
   #152 to #154, and #157 to #159. #161 (`Exempt:` in the guide) is in Now; #115, #162, and #89 remain.
4. The secrets-env round is built (workstation 323 and 324, 2026-12-06), closing #33, #161, and #162. No shell
   loads `~/.local/secrets`; pavilion's live checks read 0 names. thinkpad-x1's first session after it pulls runs
   the research file's two checks (with `sleep 1`, and confirm `HOME` is in the read), and Geoff restarts Hylki
   there. Follow-ups: #164 to #166; aksailingclub-org and 907-life hold unpushed backlog commits behind Geoff's own.
5. The next cairn-cms and `dubplate` rounds start after the chain. Each repo's `docs/STATUS.md` holds its step.

6. The 2026-12-21 process review, which stands as January's monthly review, is in
   `research/2026-12-21-process-review/` and wrote three specs. The January deadlines spec is done: workstation
   355 and 356, household-it 71, and initiatives 189 have merged. `specs/2026-12-21-chains-streamline-spec.md`
   builds now, in the same session, and `specs/2026-12-21-light-lane-review-spec.md` follows it.
7. Left from the January spec: pull `~/.dotfiles` on pavilion, then check that
   `grep -c -i advisor ~/.local/bin/claude-as` prints `0`; reword household-it #95 and file the two follow-ups
   in pull request 71's `## Decisions` once that checkout is free.

## Waiting on Geoff

- `claude-tooling-sync apply` on thinkpad-x1: the live settings lack two approved `autoMode.allow` entries.
  The chains spec's `claude-md-moves` waits on it.
- On 2026-12-31, the January skip branch is still on origin (the January spec's "After approval" step 2).
- Geoff pre-approved every merge and both follow-on chains in the chain session (2026-12-21). A new chain
  session asks again.

The Show proof is closed: scratch pull request 26 was closed on 2026-12-21, and stub A's "Revert" is not
needed.

## Open decisions

- The parked questions are in the rulings file, `specs/2026-11-20-process-decisions.md`, under "Parked until
  the workstation is aligned". One more, about cc-desk's scheduled check-ins, waits for that work to start.
- Geoff approved on 2026-11-22 that Fable writes a spec and a fresh Opus session reads it, with a short read on
  the builder's model. It is workstation backlog item 116, and the refinement plan leaves it out.
- The `claude auto-mode critique` of the first settings change said the entry for build sessions doesn't say
  what shows that Geoff approved a spec. He hasn't ruled on it.
- Notes that earlier pull requests left stand unless Geoff objects. They are listed in the full record's
  "Open decisions".

## Launch prompt

```text
Start the chain for claude-config-alignment/specs/2026-12-21-chains-streamline-spec.md by building-from-specs "Chains": run the launch checks and the usage read, then arm `/loop 15m Run one chain tick for claude-config-alignment/specs/2026-12-21-chains-streamline-spec.md, by building-from-specs "Chains".`
```
