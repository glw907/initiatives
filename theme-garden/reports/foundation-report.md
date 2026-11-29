---
kind: report
---

# Round foundation is holding after pass 3, and one document waits for Geoff

Passes 1 and 2 of six are merged (#256, #257). Pass 3 `record` is ready as PR #258 with its review accepted and CI green, and it waits for the round's close packet because it is `auth-data` and carries one call. Geoff ruled on 2026-11-17 that pass 4 holds until the brainstorm on updating a site is complete (queue document `20261117-073728-22e0c0`), so no pass 4 planner or executor launches and passes 5 and 6 wait behind it. Nothing a visitor sees has changed. The hold ends when the desk sends the id of a second answered document holding the brainstorm's outcome.

## What waits for Geoff

- Pass 3's call, in PR #258 under `## Calls for Geoff`: whether the design's "writes it once" means one writer owning `cairn-site.json` (setup writes the whole record first, later steps change only `deploy`), or a single write. It reaches him in the round's `merge` packet, which goes after pass 6.
- The merge packet's held paths (below) and the site-side validation decision (below).
- The brainstorm's outcome document, which the desk sends. It is the only thing that restarts the round.

## What behaves differently now

Themes can claim up to five kinds and may carry optional `menus` and `features`, and `npm run check:definitions` fails when a schema differs from the data (pass 1). A site declares `editor.nav` as a list, one sidebar entry and one admin screen per menu at `/admin/nav/<name>` (pass 2); the `Consumers must:` line in `CHANGELOG.md` and `MIGRATION-NOTES.md` give the one-line change. Pass 3 is not merged: it moves the site's settings into `cairn-site.json`, and the showcase and both demos built identical to the base at five widths (60 pairs same, 0 differ).

## What went wrong

The machine restarted at 23:26Z on 2026-11-16 and ended the conductor and the pass 2 executor. The desk relaunched the conductor (standing answer 10) and no pass session. I relaunched `cairn-cms-foundation-2` once (standing answer 11) and it finished the pass. No other relaunch.

Planning misses:
- Pass 1: the hash normalizer missed the SvelteKit build timestamp `[mechanism]`.
- Pass 2: `[stale-fact]` on `defineCairn` and a skill file; `[file-list]` for tests, e2e specs, YAML comments, two check files and `ROADMAP.md`; `[design-gap]` on the runtime field's rename, the `actions` label and the nav screen's copy; `[mechanism]` on the recorder, the owner-only dev session, the admin baseline regen, and an unplanned `{#key}` on `NavTree`; `[estimate]` of 185 minutes against 120.
- Pass 3: the class rose from `ordinary` to `auth-data` because two Go runner test files and two files under `tool/internal/secrets/**` change, a path-map conflict recorded in its planning misses; the plan came out at 220 minutes against 110 (`[estimate]`). Its first whole-branch review returned `fix` with two blockers, folded and re-read as `accept`.

Held paths for the `merge` document: pass 1 needs `definitions/**` in `.github/workflows/catalog.yml` and the `PATHS` list in `workflow-yaml.test.ts`. Pass 3 needs a CI step running `npm run check:definitions`, `definitions/**`, `templates/**` and `scripts/build/setup-overlay/**` added to `tool.yml`'s path triggers, and proposes `npm run test:unit` in the written site's setup-overlay `check.yml`. Decision for the packet: pass 3's build-time record validation lives site-side (an ajv check in the template's `vite.config.ts`, never in the Worker bundle) because its engine home is outside the pass's file row; it is recorded against the no-debt-engine rule.

Leftovers from pass 3's executor, not cleaned: git stash `foundation3-task3-wip` (sha `dd924fff09ae`), refused by the classifier when the executor tried to drop it, and nine implementer worktrees on `worktree-agent-*` branches under `.claude/worktrees/` (two locked).

## Rulings and desk lines

- Queue `20261117-055811-900560` (Geoff, "get as close as we can to 100% before the reset"): the 85 percent usage stop is off until the reset on 2026-11-20, changing standing answer 4 only. Usage is still read and written down before each launch.
- `[desk]` queue `20261117-062058-a38126` (approved): pass 4's test feature carries one `wrangler.jsonc` variable, one binding matched by name and one concept with a content folder, and pass 6 proves `cairn add` writes them. Pass 4 design minutes go from 200 to 240 and pass 6 from 90 to 120. The ruling is at `~/.local/state/desk/reviews/2026-11-17-round-two-review-ruling.md`. Pass 4's planner gets it as a message when the hold ends.
- `[desk]` queue `20261117-073728-22e0c0` (approved): the hold on pass 4. The desk reads the hold as stopping the round's clock, as a wait on Geoff does.
- `[desk]` the conductor was relaunched by the desk after the 23:26Z restart.

## What it cost

Pass 1 planned 135 path minutes (design 80), took 136. Pass 2 planned 185 (design 120), actual not recorded across the restart. Pass 3 planned 220 (design 110), took 222, with 3 fix rounds and 2 reds. Weekly usage read 56 percent before pass 1, 59 after it, 64 after pass 2, and 53 before the hold (the figure moved down; I did not investigate why).

## What is left for later

Backlog #540 (pass 1's low findings), #541 to #545 (pass 2), and #546 to #557 (pass 3, including the security reviewer's three Lows, #547, #548 and #551, and the fold reread's notes, #557).

Resume from: /var/home/glw907/Projects/initiatives/theme-garden/plans/2026-11-15-foundation-conductor-prompt.txt
