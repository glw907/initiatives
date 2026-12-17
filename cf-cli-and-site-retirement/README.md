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
2. Engine on `cf` only (`cairn-cms`, `cairn-themes`). A cairn-cms brainstorm opened on
   2026-12-17 designs this project and owns all of cairn's part of this initiative, and its spec
   supersedes this paragraph (Geoff, 2026-12-17). No period of dual support, since every
   site gets rebuilt. "`cf` only" means a made site is a `cf` project from its first commit: it
   carries `cloudflare.config.ts`, and it builds, deploys, and runs its dev loop through `cf`. A
   Wrangler package that `cf` itself pulls in as a bundler is allowed. The move covers every place
   cairn-cms writes, reads, or runs Wrangler. Project 2's spec rebuilds the list with a search
   before its tasks are cut. A builder check on 2026-12-17 found these:
   - the scaffold that writes a made site's first `wrangler.jsonc` (`src/lib/scaffold/wrangler.ts`)
   - the generated deploy workflow's `npx wrangler deploy` (`src/lib/scaffold/generated.ts`)
   - the media-seed config reader (`packages/cairn-cms-dev/src/media-seed/wrangler-config.ts`),
     `src/lib/sveltekit/dev-gate.ts`, and `src/lib/media/config.ts`
   - the catalog publish and its demo Workers (`scripts/catalog/publish.mjs`, `demo.mjs`)
   - the vitest Workers pool's `wrangler.test.jsonc`, `.github/workflows/e2e.yml`, the lab scripts,
     the docs-skill evals, and the release gate's Workers Builds token
   - `examples/showcase`, the three cairn-themes themes that carry a Wrangler config, and the
     docs, including the manual move to Workers Builds
   - the replacement `cairn` command that cairn-cms is building inside the package, which targets
     `cf` from the start. The Go tool is deprecated and the cairn beta won't use it (Geoff,
     2026-12-17), so it's out of scope.
   Its first task is a probe on `examples/showcase`: a real `cf migrate`, then `cf build`,
   `cf dev`, and a `cf deploy` to workers.dev. Its goal fails if any of the four fails under the
   SvelteKit Cloudflare adapter. A dry run alone can't settle this, since it lists files and runs
   nothing. Project 2 ends in a tagged cairn release. It owns the scaffold change, and `cairn-setup`
   builds `cairn new` on top of it.
3. Other Workers (`household-it`, `phonebook`). Migrate household-it's `cloudflare/mta-sts`
   and `cloudflare/monitor`, and phonebook, with `cf migrate`. household-it's
   `cloudflare/deploy.sh` and its tests move to the CLI too, keeping the `ws-servers` token they
   deploy with. Inside a script that sources `scripts/lib/cf.sh`, the name `cf` is the curl
   function, so those scripts call the CLI as `cloudflare`. phonebook carries two configs,
   `wrangler.jsonc` and `wrangler.adapter.jsonc`, and its `bundle` script and CI move with them.
   phonebook is a SvelteKit app, so it starts only after project 2's probe passes.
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
   a check for unpushed work and for other sessions using them. The cairn.pub zone also serves the
   engine: `catalog.cairn.pub` and `catalog-proving.cairn.pub`, the `demo-{id}.cairn.pub` Workers,
   and the schema `$id` URLs. None of these is the site's sole-owner item, so all of them stay.
   What `cairn.pub/help`, the default support contact in every made site, shows while the site is
   dark is the cairn brainstorm's call.
   For aksailingclub-org, the inventory also proves what the legacy site's Workspace sync, forms,
   and club mail rely on, and that stays too. ecxc.ski and cairn.pub stay dark
   from teardown until their rebuilds go live, which waits on `cairn-docs-standard`. Geoff accepted
   that downtime.

The initiative is done when each of these holds:

- On both hosts, `bash -c 'command -v cf && cf --version'` run from `$HOME` in a non-interactive
  shell prints a path outside any project's `node_modules` and a version. It still does after a
  Node version bump under mise. The install is in its tier's manifest.
- `cf` sends no telemetry in a non-interactive shell or a hook, and the estate docs under
  `~/.claude/docs/cloudflare-estate/` name `cf` commands where they named curl.
- The global `CLAUDE.md` no longer carries the curl-first sentence. Its new line names `cf`, with
  Cloudflare's exception that Wrangler stays where a project has a Wrangler configuration file.
- The R2 rules match the real command paths that `cf cli search` returns, whether the command is
  called as `cf`, as `cloudflare`, or through `npx`. A test runs each exact path and shows lock
  set and lock remove refused, and bucket delete prompting. Any generated API command that reaches
  the same endpoint is covered too.
- A fresh `cairn new` site from the tagged release carries `cloudflare.config.ts` and no Wrangler
  config. It builds, deploys to workers.dev, and runs its dev loop through `cf`, and so do
  `examples/showcase` and each cairn-themes theme. `grep -rn wrangler` over cairn-cms source,
  scripts, and workflows finds only a `cf`-pulled bundler or a dated note.
- household-it's `deploy.sh` deploys `mta-sts` and `monitor` through the CLI with the
  `ws-servers` token, outside `SERVERS_TEST`. Its D1 migrations and secrets go through, and both
  Workers answer: the MTA-STS policy is served and the monitor's next run reports. phonebook's
  `bundle` script and CI use `cf`, and its deployed app answers.
- For each of ecxc-ski, cairn-pub, and aksailingclub-org, the rerun inventory after teardown lists
  no sole-owner item: no Worker, D1 database (`ecxc-race-data` included), R2 bucket, Builds
  trigger, Actions secret, or `~/.config/cairn/sites/` record left. The shared GitHub App's
  installation no longer lists the old repo. The rebuild's setup can create each name fresh.
- Each site's archive passed the skill's restore test and an `rclone check` against its R2 copy.
  Its row in `~/Documents/retired-projects/README.md` gives a sha256 that matches the file, and
  the row records the teardown as done.
- Each kept domain that carries mail still delivers and sends after its teardown.
- The local folders named in project 4 are gone.
- After the aksailingclub-org teardown, the legacy ASC site serves uncached pages. Its next daily
  Workspace sync succeeds, a form submits, and club mail on aksailingclub.org delivers.

## Non-goals

- Migrating the current sites to `cf`. They're retired, and the rebuilds start on `cf`.
- The rebuilds themselves. Each has a record, except aksailingclub-org, which has none yet.
- aksailingclub-legacy, which stays up and stays on Wrangler until `asc-cutover` archives it.
- 907.life's retirement, which `907-rebuild` finished on 2026-11-08.
- Changes to the retired sites' CI workflows.
- household-it's `scripts/lib/cf.sh` curl wrapper, whose shell function is also named `cf`, and
  the secrets `sync.sh`. Both keep working as they are. household-it's `deploy.sh` is in project 3.
- Scratch and worktree copies of a Wrangler config. They aren't migrated.
- cairn's deprecated Go tool, which the cairn beta won't use.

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
