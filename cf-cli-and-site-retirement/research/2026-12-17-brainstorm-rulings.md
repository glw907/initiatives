# Brainstorm rulings, 2026-12-17

This note holds the record of the `cf` brainstorm of 2026-12-17: Geoff's rulings, the calls Claude
made, and the facts still unproven, each with the probe that settles it.
The record's README states the design these produced.

## Geoff's rulings

Quoted exactly, typos kept, in the order he gave them on 2026-12-17.

1. Why: "Keeping up with modern tooling."
2. He picked option "2" of three: adopt `cf` for account work and also migrate projects. The other
   two options were account work only, and wait.
3. "We can organize this into seperate projects as needed."
4. "Move the engine first. All sites are slated for a full rebuild. We can actually run a separate
   project to archive the sites. We'll want a clean working space for the rebuilds, and I think we
   should probably restart this effort from initatives."
5. "The only other item is archiving the current sites. We'll want them in a format where we can
   reference the content during the rebuilds. (The legacy ASC site stays up.)"
6. "The read only github repo becomes a problem when we build the new sites. We need a clean and
   correctly named github repo for each site. Ideally we'd just take the repos down, so we have a
   good chance to exercise cairn's setup infastrcuture. Each should effectively be a "clean
   slate" rebuild, but keeping the old content so we can reference it as needed."
7. "Downtime is fine, take them down"
8. "The looks correct." This approved reusing 907-life's pattern: each repo renamed
   `<name>-legacy` and archived, with a dated line on each related record.
9. "Cairn is building a replacement for the Go tool now. The Go tool is depricated."
10. "The cairn beta won't use it." Claude reads "it" as the Go tool.
11. On what `cairn.pub/help` shows while cairn.pub is dark: "That's an issue for the cairn
    brainstorm. You can coordinate with that agent as needed, but I suspect it make sense to have it
    consilidate the cairn work, and you can handle the rest of the project and workstation tooling."

## Claude's calls

Claude proposed each of these. Only the second has Geoff's approval in words, so the rest stand
until he overturns one at review.

- [ ] The engine goes `cf`-only, with no period of dual support. This is Claude's reading of
  "Move the engine first" together with the rebuilds. Geoff raised nothing when it was played back.
- [ ] The repos are renamed and archived, not deleted. Geoff approved this in ruling 8.
- [ ] household-it's `mta-sts` and `monitor` Workers and phonebook are in scope, as project 3.
- [ ] aksailingclub-legacy, scratch copies, and worktree copies are left out of the migration.
- [ ] The `ecxc-race-data` D1 database and its tool config in ecxc-ski `scripts/race-data` go with
  the ecxc retirement.
- [ ] `cf` telemetry is turned off.
- [ ] This session writes the record only. Each project's spec comes later.
- [ ] "`cf` only" means a made site is a `cf` project from its first commit, and a Wrangler
  package that `cf` pulls in as a bundler is allowed.
- [ ] Project 2 ends in a tagged cairn release and owns the scaffold change, and `cairn-setup`
  builds on it.
- [ ] household-it's `deploy.sh` and its tests are in project 3, keep the `ws-servers` token, and
  call the CLI as `cloudflare` where `scripts/lib/cf.sh` is sourced.
- [ ] phonebook waits for project 2's probe, since it is a SvelteKit app too.
- [ ] The engine's records on the cairn.pub zone (the catalogs, demo Workers, and schema URLs)
  stay, by the sole-owner rule.

## Unproven, with probes

- The `cf` command names for R2 bucket lock set, lock remove, and bucket delete, and whether `cf`
  has a raw API passthrough that needs a deny rule of its own. Probe: `cf cli search` after the
  install, which runs locally with no credentials.
- Whether SvelteKit's Cloudflare adapter works under `cloudflare.config.ts`. Probe: project 2's
  first task, a real `cf migrate` on `examples/showcase`, then `cf build`, `cf dev`, and a
  `cf deploy` to workers.dev. A dry run can't settle it, since it only lists files.
- Whether Workers Builds can run `cf deploy`, or a made site deploys only through Actions. Probe:
  project 2's spec, from Cloudflare's docs.
- Whether cairn-cms's test and CI tooling can follow the move. The vitest Workers pool reads
  `wrangler.test.jsonc` at the repo root, and `.github/workflows/e2e.yml` names Wrangler. Probe:
  project 2's spec reads both before its tasks are cut.
- How `cf` installs under mise-managed Node, and how `cf self-update` sits with that. Probe:
  project 1's install task, against `software-tiers.md`.
- Whether the `ws-admin` token resolves to one account, so `CLOUDFLARE_ACCOUNT_ID` can stay unset.
  Probe: a read-only `cf` account command after the install.
- `ws-admin`'s write scope for each API family the teardown touches, Workers Builds included.
  Probe: read `~/.claude/docs/cloudflare-estate/api-tokens.md` and `authorization.md`, statuses
  and names only, never a token value.
- Whether the `retire-project` skill's domain parking applies. Its step 4.4 parks every domain a
  project leaves with a null MX, but these domains stay for the rebuilds and may carry mail. Parking
  them could be a second departure from the skill. Probe: the DNS inventory of each domain in
  project 4's dry run, with the answer put to Geoff in the approval.
