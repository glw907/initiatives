# cairn technical beautification

## Summary

The goal is a clean, consistent, idiomatic, and beautifully minimal version of the cairn engine
(Geoff, 2026-12-14). The id stays `theme-garden`, after the theme catalog the work began with,
because backlog tags and file paths use it.

The theme part of the work gives cairn one standard shape for a public theme and a catalog of house themes that
`cairn new` installs from. A theme is look-only, with its metadata in a manifest and its values in
W3C Design Tokens files. A viewer renders any theme on the standard content, and a check proves a
theme fits the contract. Success is Geoff building a test site with Waymark, taking it down, and
building another with Survey.

## Motivation

Setup assumes the starter theme, and no published path takes another theme into a site (BACKLOG
#361). In the 907.life rebuild, a naive builder was handed Survey to turn into a theme, and the
result failed (907-rebuild planning miss 16). Each future rebuild needs its theme finished before
the site is built.

## Goals

- A theme has one documented, versioned contract, and a check proves a theme meets it.
- `cairn new` installs any catalog theme by id and applies the owner's options.
- Every catalog theme renders the starter and conformance sets unchanged.
- A theme's metadata ships inside the theme, on published standards, with JSON Schemas.
- Theme work is easy for agents: headless viewer screenshots and a JSON check report.

## Non-goals

- The cairn.pub theme browsing page, which comes later and reads this catalog.
- Switching a live site's theme, updating a site's theme copy, or changing options after setup.
- Themes from outside the house, and an admin screen for theme options.
- The starter content set, which the cairn-setup initiative owns.

## Where the work lives

- `cairn-cms`: the contract, `themes/`, the catalog, the viewer, the check, and the conformance set.
  Its `BACKLOG.md` holds #361.
- `survey`: the design system and `tokens.json` that Survey's cairn theme is built from.
- `cairn-pub`: publishes the theme schemas at a stable URL, and later the theme browsing page.

## Records

- Design: `specs/2026-11-08-theme-garden-design.md`. Its "Alignment with cairn-setup" section is
  the record the cairn-setup conductor reads.
- Hosted catalog design (approved 2026-11-14): `specs/2026-11-14-theme-catalog-design.md`. It
  replaces the first design's "Catalog and hosting" section and adds content sets by kind of site.
  Its first pass merged on 2026-11-14 as glw907/cairn-cms#246 (merge `ef9e37206`), run beside the
  `tui-language` round on Geoff's ruling. Plan: `plans/2026-11-14-theme-catalog-1-plan.md`, with
  its launch prompt and review beside it. The `catalog` run on `main` (run 43668346547) published
  Waymark 1.1.0, and the reference check passed against the live catalog. Live addresses:
  `https://catalog.cairn.pub/index.json`, `https://catalog.cairn.pub/themes/waymark/1.1.0.tgz`,
  and the demo `https://demo-waymark.cairn.pub/`. The proving pair is
  `https://catalog-proving.cairn.pub/index.json` and `https://demo-proving.cairn.pub/`. Nothing
  reads the catalog yet: `cairn new` reading it is the design's step 2. Before a second theme,
  cairn-cms backlog #486 (every proving demo shares one Worker) needs its fix.
  The buckets, the demo Workers, the four CI tokens, and the two GitHub environments were
  provisioned on 2026-11-14 (the plan's pre-flight items 2 to 5).
- Research: `research/prior-art-theme-packaging.md`, `research/prior-art-theme-switching.md`,
  `research/site-kinds.md`, `research/docs-page-trees.md`.
- Planner launch prompt: `plans/2026-11-08-theme-garden-planner-prompt.txt`.
- Plan: `plans/2026-11-08-theme-garden-plan.md`, two engine passes (G1 the contract and Waymark's
  port, G2 the conformance set, viewer, check, and CI), reviewed in three lenses and folded
  (`plans/2026-11-08-theme-garden-review-*.md`, `-review-fold.md`, `-fold-verification.md`).
  Launch files beside it: the conductor prompt, the G1 and G2 executor prompts, and
  `add-theme-garden-grant.py`.
- Owed erratum on the design, which is not edited: the generated daisyUI blocks and `@theme` scale
  live in an imported `tokens/tokens.css`, and `theme.css` keeps the hand-written rules (fold record,
  "Owed erratum"). The design's status line still reads "proposed"; Geoff approved it in PR #174.
- Later, outside cairn-cms: the cairn.pub rebuild publishes the theme schemas at their `$schema` URLs.
- 2026-11-08: proposed, from the theme-garden brainstorm.
- Status: plan approved with Decide G-1 ruled yes (Geoff, 2026-11-09, Approval Queue item
  `20261109T022112-3127080`). `conductor-cairn-cms` orchestrates this initiative and cairn-setup
  together (Geoff, 2026-11-08). G1 merged 2026-11-09 (cairn-cms #207, `64cbe711d`);
  G2 merged 2026-11-09 (cairn-cms #208, `412900111`). G3's design was approved 2026-11-09
  (item `20261109T194535-695594`, `specs/2026-11-09-theme-garden-3-survey-design.md`, reference in
  `reference/g3/`); its plan (`plans/2026-11-09-theme-garden-3-plan.md`, 940 path minutes) is handed
  to `conductor-cairn-cms`, which launches it after setup-tooling pass 3's T3.5 sweep. Geoff's one
  read comes in the end packet. glw907/survey#10 is closed.
  Round `pennant` merged 2026-11-16 (cairn-cms #251, #253, #254, #255): Waymark 1.2.0 and Pennant 1.0.0
  are in the catalog, and demo-pennant.cairn.pub is live. Survey (G3) is next.
  Round `tool-delete`, one pass, is planned (2026-11-17): it removes the Go tool from cairn-cms in
  one PR, per `specs/2026-11-17-tool-deletion-design.md` (queue id `20261117-185742-aee396`, review
  beside it). The plan, its review, and the executor prompt are on cairn-cms branch `tool-delete`
  (`docs/internal/plans/2026-11-17-tool-delete-*`); the executor is `cairn-cms-tool-delete`.
  The route to cairn's target version is approved (Geoff, 2026-11-17, queue id
  `20261117-210356-a03b21`): `specs/2026-11-17-route-target.md` describes the repo it ends at, and
  `specs/2026-11-17-route-rounds.md` gives its 16 rounds and 45 passes. It replaces the stopped
  foundation passes 4 to 7 and the structure, `site-events`, and `site-basics` rounds, whose designs
  each say so under their titles. The prompts are
  `plans/2026-11-17-route-<round>-conductor-prompt.txt` and
  `plans/2026-11-17-route-<pass>-planner-prompt.txt`, and `plans/2026-11-17-route-start-lines.md`
  holds every round's start line and launch command. Rounds run one at a time and wait for the
  revised desk (`20261117-210640-4135d8`). Round 1, `checks`, closed on 2026-11-21: `checks-1` (#261) and `checks-2` (#262) landed, `checks-3` was dropped on Geoff's answer, and its report is `reports/checks-report.md`. Round 2, `surface`, waits for the desk.
- Status: active (2026-12-14, Geoff), with the route underway.
- Status: active (2026-12-23). Round `survey` landed (cairn-cms #462 to #471): Survey is cairn's third house
  theme, in the catalog with its demo at demo-survey.cairn.pub. `cairn new` doesn't offer it yet.
- 2026-12-23: route round 10, `site-cmds`, landed in cairn-cms (10 tasks: #445, #446, #455 to #461, and #472): a site can
  list its pages, take one over, see what changed, give it back, and run `cairn update`.
