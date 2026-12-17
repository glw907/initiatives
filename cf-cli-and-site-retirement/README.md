# cf CLI and site retirement

Status: proposed (2026-12-17). Geoff settled the design in a brainstorm. His rulings and Claude's
calls are in `research/2026-12-17-brainstorm-rulings.md`.

## Summary

This initiative makes Cloudflare's `cf` CLI the workstation's default tool for Cloudflare work and
moves the cairn-cms engine onto it. It also retires three sites, ecxc-ski, cairn-pub, and
aksailingclub-org, into encrypted archives, so each rebuild starts from a clean repo, a clean
working space, and an engine that already runs on `cf`. Each of its four projects gets a
spec, written later by a session started from this repo.

## Motivation

Geoff's reason, on 2026-12-17: "Keeping up with modern tooling." Cloudflare's `cf` CLI 1.0 is
generally available, and Cloudflare calls it the recommended default for new and existing
projects ([cf docs](https://developers.cloudflare.com/cf/llms.txt),
[for Wrangler users](https://developers.cloudflare.com/cf/wrangler/)). Account work here goes
through curl with `$CLOUDFLARE_API_TOKEN` today, and `cf` isn't installed.

Every cairn site is slated for a full rebuild. The engine moves first, and no current site
migrates. Each rebuild also needs a clean, correctly named GitHub repo, and the current repos hold
those names today. Freeing them lets the rebuilds exercise cairn's setup from the start. The old
content stays in archives and read-only repos, where a rebuild can still read it.

## Goals

The initiative runs as four projects. Project 1 goes first. Project 2 lands before any site
rebuild. Project 3 runs in any order once project 1 lands. Project 4 doesn't depend on `cf` and
can run at any time. Each rebuild waits on both the engine release and that site's retirement.

1. Workstation setup (`workstation`). Install `cf` in the right tier of
   `~/.claude/docs/bluefin-admin/software-tiers.md`, recorded for both hosts. Replace the
   curl-first sentence in the global `CLAUDE.md` section "Cloudflare and API-first" with
   Cloudflare's suggested line: use `cf` unless the project has a Wrangler configuration file.
   Mirror the R2 permission rules for `cf` and `cloudflare`, each into the same list as its
   wrangler twin, turn telemetry off, and update `~/.claude/docs/cloudflare-estate/`.
2. Engine on `cf` only (`cairn-cms`, `cairn-themes`). No period of dual support, since every
   site gets rebuilt. The move covers the media-seed config reader
   (`packages/cairn-cms-dev/src/media-seed/wrangler-config.ts`), the scaffold that writes a made
   site's first `wrangler.jsonc` (`src/lib/scaffold/wrangler.ts`), `template/waymark`,
   `examples/showcase`, the three cairn-themes themes that carry a Wrangler config, the docs, and CI. Its first task is a
   probe: `cf migrate --dry-run` on `examples/showcase`, under a goal that fails if the SvelteKit
   Cloudflare adapter can't work under `cloudflare.config.ts`.
3. Other Workers (`household-it`, `phonebook`). Migrate household-it's `cloudflare/mta-sts`
   and `cloudflare/monitor`, and phonebook, with `cf migrate`. phonebook carries two configs,
   `wrangler.jsonc` and `wrangler.adapter.jsonc`.
4. Site retirement (`ecxc-ski`, `cairn-pub`, `aksailingclub-org`). Each site retires by the
   `retire-project` skill, with one recorded departure: the GitHub repo is renamed
   `<name>-legacy` and archived, not deleted, as 907-life's was. The encrypted archive and its R2
   copy follow the skill, and the domains stay for the rebuilds. A sole-owner inventory, not a
   name, decides what gets deleted, so anything aksailingclub-legacy reads, such as `asc-ops` and
   `asc-club`, stays. The `ecxc-race-data` D1 database goes with the ecxc retirement. The dry run
   checks the token's write scope for each API family, and the teardown logs and resumes (misses 1
   and 2 in `../907-rebuild/plans/2026-11-08-planning-misses.md`). A domain that carries mail gets
   the apex placeholder that kept 907.life's mail redirects up (`../907-rebuild/plans/2026-11-08-handoff.md`).
   The local folders `~/Projects/907-life`, `ecxc-ski`, `cairn-pub`, `aksailingclub-org`,
   `cairn-scratch`, and `cairn-themes-wt` are cleared once their work is pushed or archived, after
   a check for unpushed work and for other sessions using them. ecxc.ski and cairn.pub stay dark
   from teardown until their rebuilds go live, which waits on `cairn-docs-standard`. Geoff accepted
   that downtime.

The initiative is done when each of these holds:

- `cf --version` works on both hosts, and the install is in its tier's manifest.
- The global `CLAUDE.md` line for Cloudflare work names `cf`.
- A `cf r2` bucket lock set or remove is refused by a deny rule, and a `cf r2` bucket delete
  prompts by an ask rule, for both the `cf` and the `cloudflare` command names.
- No Wrangler config remains in cairn-cms `template/waymark`, `examples/showcase`, or any
  cairn-themes theme.
- household-it's `mta-sts` and `monitor` Workers and phonebook deploy with `cf`.
- The names `glw907/ecxc-ski`, `glw907/cairn-pub`, and `glw907/aksailingclub-org` are free, with
  each old repo renamed `<name>-legacy` and archived.
- Each site's archive has a row with its sha256 in `~/Documents/retired-projects/README.md`.
- The legacy ASC site still serves.

## Non-goals

- Migrating the current sites to `cf`. They're retired, and the rebuilds start on `cf`.
- The rebuilds themselves. Each has a record, except aksailingclub-org, which has none yet.
- aksailingclub-legacy, which stays up and stays on Wrangler until `asc-cutover` archives it.
- 907.life's retirement, which `907-rebuild` finished on 2026-11-08.
- Changes to the retired sites' CI workflows.
- household-it's `scripts/lib/cf.sh`, whose shell function is also named `cf`, and the secrets
  `sync.sh`. Both keep working as they are.
- Scratch and worktree copies of a Wrangler config. They aren't migrated.

## Where the work lives

- `workstation` (`~/.dotfiles`): the install, the global `CLAUDE.md`, the settings, and the
  Cloudflare estate docs.
- `cairn-cms` and `cairn-themes`: the engine move. It overlaps `cairn-setup`, since `cairn new`
  should scaffold a `cf` project.
- `household-it` and `phonebook`: the other Workers.
- `ecxc-ski`, `cairn-pub`, and `aksailingclub-org`: the retirements. Each repo becomes
  `<name>-legacy`, and each rebuild's setup creates a fresh repo under the old name.
- This repo: the record, and each project's spec once a session writes it.

## Records

- Brainstorm rulings, Claude's calls, and what is still unproven:
  `research/2026-12-17-brainstorm-rulings.md`.
- Related records: `907-rebuild`, `ecxc-rebuild`, `cairn-pub-rebuild`, `asc-cutover`, and
  `cairn-setup`, each with a dated line pointing here.
- 2026-12-17: proposed, from the `cf` brainstorm.
