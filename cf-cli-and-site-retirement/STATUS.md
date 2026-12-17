# Status

Geoff approved the record as pull request 187 on 2026-12-17 ("Approved, merge it"). It still reads
`proposed`. The pull request that carries project 1's spec also switches it to `active`.

## Current state

- No project has a spec yet. Project 1, the workstation setup, comes next, because projects 3 and 4
  wait on it.
- Project 2, the engine on `cf`, belongs to the cairn-cms session "Cairn beta wrangler-to-cf
  migration" (Geoff, 2026-12-17). It is running a throwaway spike of `cf migrate` on a scratch copy
  of `examples/showcase`, with no Cloudflare account touched. It reports pass or fail to this
  initiative's session. phonebook (project 3) waits on that result.
- That session found that `@sveltejs/adapter-cloudflare` 10.0 (2026-12-08) targets `cf`
  and `cloudflare.config.ts`, so the record's SvelteKit fallback question no longer applies. It has
  not run a test build yet.

## Carry into the specs

- Project 4 (retirement), cairn-pub. Geoff ruled on 2026-12-17, relayed by the cairn session, that
  `cairn.pub/help` redirects to `https://github.com/glw907/cairn-cms/tree/main/docs/editors` while
  cairn.pub is dark. The redirect covers that one path and stays until the cairn.pub rebuild
  returns. It is a zone-level redirect rule, live before the cairn-pub Worker's custom domain is
  detached. It needs a proxied apex placeholder record, as 907.life used. The engine default in
  `src/lib/site/compose.ts:24` stays `https://cairn.pub/help`. Add this ruling to
  `research/2026-12-17-brainstorm-rulings.md` as ruling 12 in the spec's pull request.
- The cairn session has no teardown-order needs on the cairn.pub zone yet. It sends any that its
  spec adds.
- The `cairn-setup` record still calls `cairn new` a Go command. The Go tool is deprecated, and that
  record is cairn's to update.

## Launch prompt

```
Write project 1's spec for the cf-cli-and-site-retirement initiative. Work from
~/Projects/initiatives. Read cf-cli-and-site-retirement/README.md, its STATUS.md, and
research/2026-12-17-brainstorm-rulings.md first. Then follow building-from-specs and its
references/writing-a-spec.md. Project 1 is the workstation setup in ~/.dotfiles (dotfiles-pass):
install cf in the right software tier on both hosts; replace the curl-first sentence in the global
CLAUDE.md "Cloudflare and API-first" section; add R2 rules for cf and cloudflare using the real
paths from `cf cli search`; turn telemetry off; update ~/.claude/docs/cloudflare-estate/. Settle
the record's unproven items that project 1 owns, by probe. Put the spec in
cf-cli-and-site-retirement/specs/, switch the record to active and add ruling 12 from STATUS.md in
the same pull request, and bring it to Geoff for approval. For anything about cairn, message the
session "Cairn beta wrangler-to-cf migration".
```
