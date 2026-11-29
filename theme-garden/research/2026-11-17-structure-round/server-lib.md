# Server library read: over-engineering and duplication

Clone: `/var/home/glw907/.claude/jobs/392087ce/tmp/cairn-read` at `origin/main` (HEAD `604b4596d`, merge of #257).
Scope: `src/lib/{content,sveltekit,delivery,render,media,auth,auth-crypto,github,nav,log,diagnostics,cloudflare,islands,vite}` and the root files `index.ts`, `internal.ts`, `env.ts`, `email.ts`, `escape.ts`, `dev-flag.ts`, `ambient.ts`.
I left out the items the earlier survey already covered: the import cycles, EditPage.svelte, plain `Error` beside `CairnError`, and the four naming collisions.

I checked "no site sets it" against `examples/showcase/`, `templates/waymark/`, `themes/`, and `packages/` with `git grep`. The sites outside this repo are being rebuilt, so I did not read them.
A size counts the code, the tests, the doc rows, and the regenerated `api-surface.md`.

Findings are ranked by what a maintainer gains.

---

## 1. `cleanup-one-validate-hook` was ruled but never carried out: `refine` and `behavior` are still live

- **Evidence**:
  - `docs/internal/engine-rulings.md:520-524`: the ruling (retire) has no **Executed** line. The three sibling cleanup rulings each name PR #184.
  - `src/lib/content/types.ts:111` (`refine?`) and `:113` (`behavior?: BehaviorTable`).
  - `src/lib/content/concepts.ts:95,206` thread both into `defineFieldset`.
  - `src/lib/content/fieldset.ts:16-57,479-557`: behavior validate at 525-536 logs `content.field_behavior_failed`, and refine runs at 551.
  - `src/lib/render/registry.ts:119-122,311,322` (`BlockDef.behavior`), plus `src/lib/render/component-validate.ts:22` and `src/lib/content/taxonomy-enforce.ts:4`.
  - On the root surface: `src/lib/index.ts:75-76` exports `BehaviorTable` and `FieldBehavior`, which `api-surface.md:11,13,27,44,47` lists.
  - No site, template, theme, or package sets either hook. The only consumer-facing mentions are the skill doc `templates/waymark/.claude/skills/cairn-extending-a-site/references/content-model.md:86,115,219`.
- **Gain**: two hooks with opposite failure modes become one fail-closed hook. The behavior plumbing across fieldset, registry, component-validate, and taxonomy-enforce goes away, along with one log event.
- **Touches the published surface**: yes. It removes `ConceptConfig.refine`, `ConceptConfig.behavior`, `BlockDef.behavior`, `Fieldset.behavior`, `BehaviorTable`, and `FieldBehavior`, and adds `ConceptConfig.validate`.
- **Ruling**: this executes `cleanup-one-validate-hook`; it does not undo it. Add the **Executed** line when it lands.
- **Size**: about 120 min (fieldset rewrite, block validate path, tests, skill doc, reference rows).
- **Confidence**: verified by grep that the ruling is unexecuted and no consumer sets either hook. The shape of the new hook comes from the ruling.

## 2. Three admin factory layers and two hand-kept `Pick` views over one object

- **Evidence**:
  - `src/lib/sveltekit/content-routes.ts:154-189`: `ContentRoutes` is a 25-name `Pick`, and `createContentRoutes` only forwards to `createContentRoutesInternal`. It is in no barrel. Its only callers are about 10 integration tests: access-map-route-enforcement, content-routes-entry-write, fragments-delete, fragments-edit, fragments-rename, preview, reference-delete, reference-rename, reference-save, and revert. `cleanup-custom-recipes` retired the hand-mount factories this view existed for.
  - `src/lib/sveltekit/cairn-admin.ts:97-341`: `createCairnAdminInternal` is exported for two tests, `cairn-admin-actions.test.ts` and `factory-contracts.test.ts`.
  - `src/lib/sveltekit/cairn-admin.ts:348-433` (`CairnAdminRoutes`) narrows `actions` to a hand-listed 23-name `Pick` and carries a 20-line comment on which janitorial actions it hides. The comment itself says the narrowing is "TYPE-LEVEL, not a runtime boundary".
  - Both sites only spread the whole object: `examples/showcase/src/routes/admin/[...path]/+page.server.ts:10` and `templates/waymark/.../+page.server.ts:10` both read `export const actions = admin.actions;`. No site names an action.
  - `ContentRoutesConfig` is on `/sveltekit` (`api-surface.md:259`, `sveltekit/index.ts:34`) only because `CairnAdminConfig` spells three of its fields as `ContentRoutesConfig['tidy' | 'navFilter' | 'attention']` (`cairn-admin.ts:48-60`).
  - Comments that cite the dead layer: `content-routes-context.ts:211,351`, `admin-nav.ts:53,176`, `entry-destructive.ts:8`, `dictionary.ts:3`, `CairnMediaLibrary.svelte:33`, `EditPage.svelte:1891`.
- **Gain**: one factory and one return type. Adding an action stops meaning an edit to two name lists and two comments. About 150 lines of type and doc bookkeeping go.
- **Fix**:
  - Point the tests at `createContentRoutesInternal` or `createCairnAdmin`.
  - Delete `createContentRoutes` and `ContentRoutes`.
  - Type `CairnAdminRoutes.actions` as a plain action record.
  - Inline the three field types into `CairnAdminConfig`.
- **Touches the published surface**: yes, in two ways.
  - It reshapes `CairnAdminRoutes['actions']` (types only; no runtime change).
  - It removes `ContentRoutesConfig` from `/sveltekit`.
- **Ruling**: leave `AuthRoutesConfig` alone. `cleanup-wiring-reshapes` keeps `audit-sveltekit-authroutesconfig`, and `sign-in-rate-limit` names `AuthRoutesConfig.rateLimit`.
- **Size**: about 120 min, mostly retargeting the 10 integration files.
- **Confidence**: verified by grep (callers, barrels, site usage). Whether the 23-name narrowing still helps a custom screen with no cast is a judgment: `mediaLibraryUpload` is the stated reason (`cairn-admin.ts:362-364`), and a plain action record serves it too.

## 3. The spellcheck dictionary is a knob with one value and six homes

- **Evidence**:
  - `content/types.ts:442-450` (`dictionaryPath?`) and `:477-485` (`spellcheckDictionary?`) are both "Optional on the runtime so a hand-built runtime need not set it". `tidy?` at `:486-493` has the same note.
  - Hand-built runtimes ended with `cleanup-custom-recipes`; `composeRuntime` always sets both fields (`content/compose.ts:15,67`).
  - The path default lives twice: `compose.ts:15` and `sveltekit/content-routes-context.ts:427` (`?? 'src/content/.cairn/dictionary.txt'`).
  - The filename default lives at `nav/site-config.ts:266` (`DEFAULT_DICTIONARY_FILE`), at `content-routes-entry-read.ts:500` (`??` fallback), and hard-coded at `admin/MarkdownEditor.svelte:204`, `admin/spellcheck.ts:400,410,575`, and `reproductions/stories/support.ts:196`.
  - `spellcheck.ts:400` `DICTIONARY_URLS` holds exactly one key, and no site config can choose another.
- **Gain**: removes a runtime field, an `EditData` field, a component prop, a lookup map, and two `??` fallbacks. The dictionary path gets one home.
- **Touches the published surface**: yes. It removes `CairnRuntime.spellcheckDictionary` and `EditData.spellcheckDictionary`, and makes `CairnRuntime.dictionaryPath` required or a constant. These are types only; no site sets them, because `composeRuntime` does.
- **Placement**: `DEFAULT_DICTIONARY_FILE` sits in `nav/site-config.ts` but is an editor concern.
- **Size**: about 60 min. Part of it is in `admin/`, outside this read's scope.
- **Confidence**: verified by grep.

## 4. The Worker binding shape has three homes, and the env guards sit at the root for sveltekit-only callers

- **Evidence**:
  - `src/lib/env.ts:18-34` `CairnEnv` is on `.`: all fields optional, published at `index.ts:13` and `api-surface.md:18`.
  - `src/lib/sveltekit/platform-bindings.ts` `CairnPlatformBindings` is on `/sveltekit`, with every field required.
  - `src/lib/sveltekit/workers-env.ts:22` `WorkerEnv` builds on `CairnPlatformBindings`.
  - The field doc lines for `AUTH_DB`, `PUBLIC_ORIGIN`, and `GITHUB_APP_PRIVATE_KEY_B64` are copied word for word between `env.ts` and `platform-bindings.ts`, and the two have already drifted: `CairnEnv` lacks `ANTHROPIC_API_KEY`, and `CairnPlatformBindings` lacks `CAIRN_DEV_BACKEND`.
  - `CairnEnv` is only ever a parameter type, for `BackendProvider.connect` (`github/backend.ts:94`), `SendMagicLink` (`email.ts:51`), and `appCredentials` (`github/credentials.ts:16`). The value passed in is always the `WorkerEnv` from `workers-env.ts` (`content-routes-context.ts:390`).
  - `requireOrigin`, `requireDb`, and `requireBucket` are imported only from `sveltekit/` (auth-routes, content-routes-preview, content-routes-shared, editors-routes, media-route, preview).
- **Gain**: one binding declaration and no copied docs that can drift. The guards then live beside the binding types they check.
- **Fix**:
  - Delete `CairnEnv` and type those parameters as `WorkerEnv`, or as `Partial<CairnPlatformBindings>` where the value must stay structural.
  - Move `env.ts` into `sveltekit/` (merging it into `platform-bindings.ts` or a `bindings.ts`).
- **Touches the published surface**: yes. It removes `CairnEnv` from `.`, and the parameter types of `BackendProvider.connect` and `SendMagicLink` change in their rows.
- **Size**: about 60 min.
- **Confidence**: verified by grep for the uses and the drift. The choice of target type is a judgment.

## 5. The email sender has two injection seams, and the message type carries widenings no caller sets

- **Evidence**:
  - The first seam is `EmailSender` in the `EMAIL` binding, documented as "Cloudflare Email Sending binding, or an injected sender with the same structural shape" (`env.ts:29`, `email.ts:33-43`).
  - The second is `CairnAdminConfig.auth.send` → `AuthRoutesConfig.send?: SendMagicLink` (`cairn-admin.ts:43`, `auth-routes.ts:44`), whose own header says it exists "so tests run the real handlers against a sink" (`auth-routes.ts:3`).
  - No site, template, or package sets `auth.send`. The only callers are tests: `auth-request`, `auth-confirm`, `log-redaction`, `cairn-admin-actions`, and `email.test.ts`. The skill doc `adopt-cairn.md:139` mentions it.
  - `MagicLinkMessage.cc`, `.bcc`, and `.attachments` (`email.ts:27-30`) are set by nothing; `buildMagicLinkMessage` fills only `to`, `from`, `subject`, `html`, `text`, and `replyTo` (`email.ts:84`).
  - `EmailRecipient` and `EmailAttachment` exist only for those three fields (`auth/types.ts:27-40`) and are published on `.` (`index.ts:12`) and re-exported from `email.ts:10`.
- **Gain**: one sender seam (tests inject a fake `EMAIL`, as the binding already allows), so `cloudflareSend` and the `SendMagicLink` indirection go. Two public types also leave.
- **Touches the published surface**: yes. It removes `CairnAdminConfig.auth.send`, `AuthRoutesConfig.send`, `SendMagicLink`, `EmailRecipient`, `EmailAttachment`, and `MagicLinkMessage.cc`, `.bcc`, and `.attachments`.
- **Ruling**: this applies `cleanup-unset-options`. It leaves the `rateLimit` half of `auth` that `sign-in-rate-limit` accepted untouched.
- **Placement**: `email.ts` belongs in `auth/`. Its types already live in `auth/types.ts`, and its one runtime caller is `sveltekit/auth-routes.ts`.
- **Size**: about 75 min, mostly moving the five test files onto a fake binding.
- **Confidence**: verified by grep that nothing outside tests sets these. Folding the test seam onto `env.EMAIL` is a judgment, and the change needs the `auth-data` review.

## 6. Preview and the edit load build the same render resolvers twice

- **Evidence**:
  - The link-target filter `.filter((e) => findConcept(runtime.concepts, e.concept)?.routing.routable ?? true)` appears at `sveltekit/content-routes-entry-read.ts:357-358` and `sveltekit/preview.ts:268-269`.
  - The fragment-body batch read, including its `log.warn('include.read_failed', …)`, appears at `content-routes-entry-read.ts:383-402` and `preview.ts:276-292`.
  - The twin types are `FragmentTarget` (`entry-read.ts:45`) and `FragmentBody` (`preview.ts:240`).
  - `safeParseJson` (`preview.ts:230-235`) duplicates `ctx.parseMediaJson` (`content-routes-context.ts:413-420`).
- **Gain**: one place decides which entries are linkable and how fragment bodies load, so the admin preview and the public preview cannot drift apart.
- **Touches the published surface**: no.
- **Size**: about 45 min.
- **Confidence**: verified by reading both sites.

## 7. The media-manifest read chain is spelled out 14 times

- **Evidence**:
  - `parseMediaManifest(ctx.parseMediaJson(await backend.readFile(runtime.mediaManifestPath, …)))` and close variants appear 14 times under `sveltekit/`.
  - The locations are `content-routes-media-delete.ts:144,279,371,441`, `media-ingest.ts:242`, `media-metadata.ts:201,367,489,569`, `entry-read.ts:454`, `entry-write.ts:254`, and `media-library.ts:93,101`.
- **Gain**: one `ctx.readMediaManifest(backend, ref)` gives one place to change the read or the error handling.
- **Touches the published surface**: no.
- **Size**: about 30 min.
- **Confidence**: verified by grep (count 14).

## 8. The markdown parser is built inline 16 times, with two different plugin sets

- **Evidence**:
  - `unified().use(remarkParse).use(remarkGfm)[.use(remarkDirective)].parse(…)` appears at:
    - `content/body-scan.ts:50`
    - `content/includes.ts:17,67`
    - `content/links.ts:58,80`
    - `content/media-refs.ts:96`
    - `content/media-rewrite.ts:92`
    - `render/resolve-include.ts:101`
    - `render/component-grammar.ts:111`
    - five more in `admin/` (`markdown-format.ts:218,253,308` and `tidy-validate.ts:108,124`)
  - `links.ts` and `media-refs.ts` parse without `remark-directive`, while `body-scan.ts` and `includes.ts` parse with it, so they read directive attributes differently.
  - `buildSiteManifest` (`delivery/manifest.ts:47-48`) parses each body with `scanBody`, and the row builder then parses it again for links, includes, and media references.
- **Gain**: one `parseMdast(doc)` in `content/` fixes the plugin set in one place. It also opens the way to parsing each body once per manifest build.
- **Touches the published surface**: no.
- **Size**: about 45 min for the helper. A parse-once manifest is a separate, larger change.
- **Confidence**: verified by grep for the count. Whether the gfm-only parses are a deliberate choice or drift is a judgment; check the cairn: href-in-directive-attribute case before merging the two sets.

## 9. The log-event vocabulary is written twice and held together by a type assertion

- **Evidence**:
  - `log/events.ts` declares a 78-member `CairnLogEvent` union, and `log/events-list.ts` repeats the same 78 strings as `CAIRN_LOG_EVENTS`.
  - Two guards keep the copies in step: a `satisfies` clause and a hand-written coverage assertion (`events-list.ts:93-100`).
  - `scripts/checks/check-symbols.mjs:559-561` and `src/tests/unit/log-events-table.test.ts:15` parse the union's text with a regex.
- **Gain**: write the array once and derive `type CairnLogEvent = (typeof CAIRN_LOG_EVENTS)[number]`. About 80 lines and the assertion go, and adding an event becomes one edit.
- **Touches the published surface**: no. `CairnLogEvent` and `CAIRN_LOG_EVENTS` keep their names and their types.
- **Size**: about 40 min, including repointing the two text parsers at the array.
- **Confidence**: verified.

## 10. The media naming rules have several homes

- **Evidence**:
  - The 16-hex hash regex `/^[0-9a-f]{16}$/` appears at `media/naming.ts:53` (`HASH_RE`, on `/internal`), `media/reference.ts:18`, `sveltekit/content-routes-media-shared.ts:18` (`MEDIA_HASH_RE`), `sveltekit/media-route.ts:21`, and inline at `media/manifest.ts:85`. It is also embedded in `media/reconcile.ts:16`.
  - The slug regex lives at `media/reference.ts:25` (`SLUG_RE`) and `content-routes-media-shared.ts:16` (`MEDIA_SLUG_RE`).
- **Gain**: the media key grammar is stated once, in `naming.ts`.
- **Touches the published surface**: no. `HASH_RE` stays on `/internal`.
- **Size**: about 20 min.
- **Confidence**: verified.

## 11. The dev-flag rules are copied into the dev package, and there are two local-host rules and two `PUBLIC_ORIGIN` readers

- **Evidence**:
  - `packages/cairn-cms-dev/src/handle.ts:33-55` copies `CAIRN_DEV_BACKEND_MESSAGE`, the `'1' || true` rule, and `isLocalHost` from `src/lib/dev-flag.ts:12,24,34` under a "Change them together" comment. The same package already imports `@glw907/cairn-cms/internal` (`media-seed/assemble.ts:4`).
  - `env.ts:61` `requireOrigin` treats only `localhost` and `127.0.0.1` as local. `dev-flag.ts:34` `isLocalHost` also accepts `0.0.0.0`, `::1`, `[::1]`, and `*.localhost`.
  - `PUBLIC_ORIGIN` is read by both `requireOrigin` (`env.ts:44`) and `readPublicOrigin` (`dev-flag.ts:54`, used by `csrf.ts:66`).
  - `dev-flag.ts` also holds `localNoRuleMessage`, an access-map message.
- **Gain**: the dev package imports the rules instead of copying them, and one local-host rule decides both the https gate and the cookie choice.
- **Touches the published surface**: it adds names to `/internal`, which has no semver. Nothing a site imports changes.
- **Rulings**: `dev-flag-strict-read` (keep `'1'` or `true`) stays as it is. `public-origin-only-origin-source` declined a different question, so this finding does not reopen it.
- **Placement**: every caller of `dev-flag.ts` is in `sveltekit/`, so it can move there with the guards from finding 4.
- **Size**: about 40 min.
- **Confidence**: verified by grep for the copy. Reconciling the two local-host rules is a security judgment and needs the `auth-data` review.

## 12. The four refusal pages are four one-function files next to a generic condition page

- **Evidence**:
  - `sveltekit/https-required-page.ts` (37 lines), `csrf-required-page.ts`, `identity-unresolved-page.ts` (26), and `identity-unknown-page.ts` (28) each build an eyebrow, h1, p, and fix block with their own copy.
  - `sveltekit/condition-response.ts:33-47` `conditionFaultPage` builds the same shape from the condition registry's `title`, `why`, and `remediation`, "so the served copy, cairn doctor's report, and the readiness checklist say the same thing". Only the bindings condition uses it.
- **Gain**: one renderer file. Each page's copy either comes from its registry entry, which removes a second home for that copy, or sits in one table.
- **Touches the published surface**: no.
- **Size**: about 30 min.
- **Confidence**: judgment. I saw the shape duplication; whether each page's copy can come from its registry entry needs a copy read.

## 13. Migration throws for keys no rebuilt site can carry

- **Evidence**:
  - `sveltekit/cairn-admin.ts:441-445` throws on `preview`.
  - `content/adapter.ts:69-71` throws on `rendering.components`.
  - `render/pipeline.ts:125-130` throws on `components` and `defs`.
  - `nav/site-config.ts:291-299` keeps the `content` entry, "the Contract v2 migration guard".
- **Gain**: removes migration code and its tests for a migration no site will make.
- **Touches the published surface**: no. Only error paths go away.
- **Size**: about 20 min.
- **Confidence**: judgment. The pipeline.ts reason ("vite build does not type-check") holds for a JS config, so keeping the throws is defensible. The "Contract v2" message is a history-narrating string either way.

## 14. `BackendProvider` is an abstraction with one implementation

- **Evidence**:
  - `github/backend.ts:88-116` defines `BackendProvider { kind: string; … }`, `GithubAppProvider`, and `isGithubApp`.
  - `createGithubApp` is the only producer (`backend.ts:184`). The dev backend reaches the engine through `locals.cairnBackend`, not through a provider (`content-routes-context.ts:390`).
  - The `not-applicable` health branch (`sveltekit/health.ts:222`) is reached only by tests that fake `backend: { kind: 'other' }` (`health.test.ts:31`, `health-live-check.test.ts:413`).
- **Gain**: one provider type, with no kind check and no type guard.
- **Touches the published surface**: yes. It removes `BackendProvider`; `CairnAdapter.backend` becomes `GithubAppProvider`.
- **Size**: about 45 min.
- **Confidence**: judgment. I found no ruling on backend pluggability. Leave it if a second backend is on the roadmap.

## 15. Smaller items, each about 5-15 min, none published unless noted

- **`validateCsrfToken`** (`sveltekit/csrf.ts:200`) has no production caller; the guard uses `csrfTokenVerdict` (`guard.ts:305`). Only `csrf.test.ts` calls it. Verified.
- **`createAdminAction`** and its exported helpers `authorizeAdminTarget`, `refusalReason`, `ADMIN_DENIAL_DETAIL`, and `DENIED_MESSAGE` (`sveltekit/admin-action.ts:193`) have one caller, `section-action.ts:261`. They could fold in there, keeping the published audit types. Judgment.
- **Forwarders and aliases**:
  - `findByHash` (`media/manifest.ts:138`) is only `manifest[hash]`.
  - `export type { RateLimitLike }` (`section-action.ts:44`) has no importer.
  - `RESERVED_SEGMENTS = RESERVED_VIEW_IDS` (`admin-dispatch.ts:30`) is a pointless alias.
  - All verified.
- **`escapeXml`** (`delivery/xml.ts`) is `escapeHtml` (`escape.ts`) without the `'` step, and `&#39;` is valid XML. One escape module would do. Verified.
- **The `err instanceof Error ? err.message : String(err)` pattern** repeats 18 times in scope, for example `guard.ts:346`, `health.ts:212`, `fieldset.ts:535`, `section-action.ts:323,340`, and `vite/internal.ts:376,391,748`. One `errorMessage(err)` beside `CairnError` would replace them. Verified.
- **`resetKeyHealthForTest`** (`sveltekit/tidy-key-health.ts:70`) is a test-only export over module state. `health.ts` (`createLiveTokenCheck`) and `github/signing.ts` (`createInstallationTokenCache`) already use a cleaner pattern: a factory plus one module instance. Judgment.

---

## Placement and tiny folders

None of these moves changes a published import path. `package.json` maps each subpath to a `dist/` file, not to a folder name.

| Item | Verdict |
|---|---|
| `content/compose.ts` | Runtime assembly, not the content model: it reads `media/config`, `nav/site-config`, and `auth/access`. Move it with the `CairnRuntime` interface into one `src/lib/runtime.ts`. Low gain; judgment. |
| `email.ts` | Move to `auth/email.ts` (finding 5). |
| `env.ts` | Move into `sveltekit/` beside `platform-bindings.ts`, and delete `CairnEnv` (finding 4). |
| `dev-flag.ts` | Move into `sveltekit/` (finding 11). It still imports nothing, so its no-cycle reason holds. |
| `auth-crypto/` (15 lines) | Fold it into `auth/` as `crypto-public.ts` and `crypto-browser.ts`, repointing the `./auth-crypto` export conditions, the same pattern `log/public.ts` uses. Keep the narrow barrel's membership rule. Check that `check:surface` does not key on the folder. Judgment. |
| `design/` (35 lines) | `grammar-tokens.ts` is imported only by `audit/rules/static/{grammar-boundary,type-scale}.ts` and a test. Move it into `audit/`, or into `admin/` beside `cairn-admin.css`. Not published. |
| `islands/` | Keep. It is the published client runtime with real code. |
| `public/` | Keep the subpath. `delivery/CairnHead.svelte` is published only through `/public` (`public/index.ts:8`), and the barrel comment says it lives there "so `/delivery` loads under plain Node", so move the file into `public/`. Verified. |
| `log/` | `emit.ts` (8 lines) could merge into `index.ts`. Minor. |
| `cloudflare/` | Keep. It has a real implementation. |

---

## Looked at and found sound

- **`escape.ts`**: the one HTML escape, used by every edge page and the email.
- **`diagnostics/`**: the condition registry and `CairnError` code typing. The registry is the single identity behind the CLI, the checklist, and the renderer.
- **CSRF verdict layering in `csrf.ts`**: each verdict function returns a discriminated detail, and the guard and the admin action both use the verdicts. `validateCsrfHeader`'s boolean wrapper is justified by its five negating callers. Only `validateCsrfToken` is dead.
- **`github/`**: `makeGithubBackend`'s injected token getter is a reasonable seam, since a test wires a literal and production wires the cache. `repo.ts` URL helpers, `credentials.ts`, and `signing.ts`'s cache factory are each one job.
- **`vite/`**: the `bin.ts`, `assemble.ts`, and `resolve-root.ts` split keeps the bin a shell and the parsers testable. Only `cairnManifest` and `CairnManifestOptions` are public, and the options type has one field (`convention-interop-carve-out`).
- **`sveltekit/workers-env.ts`**: the engine's one `cloudflare:workers` import, held by a reach test.
- **`log/public.ts` versus `log/index.ts`**: the public factory and the engine instance are rightly separate.
- **`delivery/`**: the `seo.ts` and `seo-fields.ts` split (building the head versus reading frontmatter), plus `responses.ts`, `views.ts`, `site-resolver.ts`, and `content-index.ts`.
- **`render/resolve-shared.ts`**: already the shared broken-reference marker for the link and media resolvers.
- **`auth/roles.ts` and `auth/access.ts`**: `defineRoles` and `defineAccess` with their resolvers; each export has callers.
- **`sveltekit/index.ts`**: a server-only barrel with a clear membership rule.
- **`islands/index.ts` and `islands/types.ts`**: a small published client runtime.
- **The export scan**: 87 in-scope exports are used nowhere outside their own file except in tests. Nearly all are exported return or parameter types (`*Failure`, `*Outcome`, `*Config`) or unit-tested pure helpers (`vite/internal.ts`, `rehype-dispatch.ts`, `repo.ts`), which is normal. The only production-dead functions are the ones named above: `createContentRoutes`, `validateCsrfToken`, and `resetKeyHealthForTest` as a test seam.
- **`navFilter` and `attention`** on `CairnAdminConfig`: no site in this repo sets them, but the `cairn-building-admin-screens` skill documents them as the custom-screen seams. They also fall under the excluded "four ways to hide a sidebar link" item, so I did not report them.
