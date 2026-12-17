# Showcase spike notes, 2026-12-17

The cairn-cms session "Cairn beta wrangler-to-cf migration" ran a throwaway spike of `cf` on a
scratch copy of `examples/showcase`, with no Cloudflare account touched. It passed with caveats. A
SvelteKit site runs on `cf` with no Wrangler CLI and no `wrangler.jsonc`, but only after a hand
conversion. These notes are that session's report, kept for phonebook's move (project 3). The
spike folder was `/tmp/claude-1000/s/952803366859/scratchpad/cf-spike/`, a scratchpad that may be
gone.

## Converting a SvelteKit project

`cf migrate` (cf 1.1.0) refuses SvelteKit: "cf does not support SvelteKit projects yet". Its
framework table knows kit only through major version 2. The workaround:

1. Run `cf migrate` on a copy of the Wrangler config, in a sandbox whose `package.json` has
   `@cloudflare/vite-plugin`. That takes the generic Vite path and writes a correct
   `cloudflare.config.ts` body.
2. Copy only that file into the project and resolve its TODOs by hand.

`cf migrate`'s "Updated N files" count and its dry-run preview didn't match what it wrote.

## What passed

On `@sveltejs/adapter-cloudflare` 10.0.1 and `@cloudflare/vite-plugin` 2.1.1:

- `vite build`, `cf build`, `vite dev`, `cf dev`, and `vite preview`
- `cf workers types`, which infers types from the config and has no `--check`
- `cf deploy --dry-run` and `cf deploy --prebuilt --dry-run`, with no credentials
- `cf d1 migrations apply <id> --local --dir …`, non-interactive
- `cf r2 objects put <key> --bucket-name <b> --file <f> --local`
- `@cloudflare/vitest-pool-workers` 1.12.1 with `config: './cloudflare.config.ts'`

Workers Builds supports `cf` projects
(<https://developers.cloudflare.com/workers/platform/deploy-buttons/#repositories-that-use-cf>).

## Gotchas

1. Adapter 10 still depends on `wrangler` and uses `getPlatformProxy` in dev, so `wrangler` stays in
   the lockfile.
2. Dev ignores the root `.dev.vars` and `.env`. It reads `.svelte-kit/cloudflare/.dev.vars` or the
   shell environment. Preview reads the root file.
3. A variable the config doesn't declare never reaches the Worker. Declare secrets with
   `bindings.secret()`.
4. `text` bindings are fixed at build time.
5. A D1 database needs a v4-shaped UUID id. The all-zero id is rejected,
   `00000000-0000-4000-8000-000000000000` works, and migrations apply refuses names.
6. `cf build` and the Workers Builds defaults (`npx cf build`, `npx cf deploy --prebuilt`) skip the
   npm `prebuild` script.
7. `@cloudflare/config`'s `loadAndParseConfig` reads a config from Node 24 or 26, but the package is
   marked prerelease.
