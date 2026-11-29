# cairn-cms error-raising inventory

Source: read-only clone at `/var/home/glw907/.claude/jobs/392087ce/tmp/cairn-read` (`origin/main`). Counts are non-test code under `src/lib/` unless stated. Nothing was run except `git grep`, `sed`, `wc`, and small counting scripts.

## 0. Survey claims, corrected

| claim | true value | verdict |
|---|---|---|
| `CairnError` registry of 24 conditions | 24 (`src/lib/diagnostics/conditions.ts`, REGISTRY 24 keys) | right |
| `new CairnError(` constructed in ten places | 10, at exactly the listed lines (`auth/store.ts` 28, 53; `email.ts` 89, 121; `env.ts` 47, 53, 62, 78, 102; `github/credentials.ts` 20) | right on the count, incomplete on reach: three subclasses (`NavValidationError`, `TidyConventionsError`, `SiteConfigError`, all in `nav/site-config.ts`) extend `CairnError` and are thrown 23 more times (8 + 3 + 12), so 33 throw sites carry a condition id |
| plain `new Error(`: content 52, sveltekit 25, auth 21, github 17, delivery 8 | content 52, sveltekit 25, auth 21, github 17, delivery 8 | right for those five; the survey omitted the other ten folders. Total is 171 (not just 123): audit 20, reproductions 7, guidance 5, media 3, vite 3, render 6, admin 1, auth-crypto 1, cloudflare 1, diagnostics 1 (that one is the registry's own unknown-id guard) |
| seven one-off error classes (five named + two more) | 7 non-`CairnError` classes, but the "two more" are `IngestError` (`admin/client-ingest.ts:278`, file-local) and `TidySdkMissingError` (`sveltekit/content-routes-context.ts:122`). Counting `CairnError` and its three subclasses, 11 classes extend `Error` | right on seven |
| SvelteKit `error(status, ...)` called 46 times in `src/lib/sveltekit` | 41 call sites (10x400, 5x403, 24x404, 1x500, 1x503) | wrong, 41 not 46 |
| `{ ok: false }` returned 11 times there | 11 lines contain `ok: false`, but only 9 are returns (settings 183; csrf 136, 137, 138, 168, 173; health 78, 102, 223); the other two are type declarations (`content-routes-settings.ts:148`, `guard.ts:111`) | 11 is right as a line count, 9 as return sites |

Related counts not in the claims: `fail(` calls in `src/lib/sveltekit` = 105 (comments excluded).

## 1. `src/lib/diagnostics/`

Files: `conditions.ts` (registry), `error.ts` (class), `index.ts` (internal barrel, "not re-exported from any public package subpath", `index.ts:1`; confirmed absent from `scripts/checks/api-surface.md`).

`CairnError` in ten lines (`error.ts:5-19`):
- `class CairnError extends Error`; fields `conditionId: string`, `condition: CairnCondition`.
- Constructor `(conditionId, { cause?, message? })`. It looks the id up with `condition()` (`conditions.ts:246`), which throws a plain `Error('unknown cairn condition: <id>')` on a miss (`conditions.ts:248`).
- Thrown message = `(options.message ?? condition.title)` minus a trailing period, then `. ` + `condition.remediation`. So the id maps to a title (default message) and a remediation (the fix) that is always appended.
- `name = 'CairnError'`; `cause` passes through.
- Registry shape (`conditions.ts:11-31`): `CairnCondition { id, severity: 'blocker'|'warning', title, why, remediation, docsAnchor?, logEvent? }`. `REGISTRY` is a `Record<string, CairnCondition>`, frozen (`:228-231`). `docsAnchor` is `is-it-working.md#<slug>`; `logEvent` is a `CairnLogEvent`. Helpers: `condition(id)`, `allConditions()`.
- Subclasses (`nav/site-config.ts:34, 215, 272`) all pass `'config.site-config-invalid'` and then overwrite `this.message = message`, so the registry remediation text is dropped from their messages (the id and `condition` field remain).
- `nav/site-config.ts` uses it only as a base class for the three validation errors above; `email.ts`, `env.ts`, `auth/store.ts`, `github/credentials.ts` construct it directly.

Condition ids (24):

| id | five-word gloss |
|---|---|
| edge.https-not-forced | Always Use HTTPS is off |
| auth.csrf-token-invalid | Admin CSRF token check failed |
| email.sender-not-onboarded | Sending domain not onboarded |
| email.send-failed | Magic-link send failed otherwise |
| config.bindings-missing | EMAIL or AUTH_DB binding missing |
| config.media-bucket-missing | R2 media bucket binding missing |
| config.migrations-missing | Package migrations not copied |
| config.observability-off | Workers Logs has no sink |
| config.csrf-trusted-origins-wildcard | Trusted origins bypass origin check |
| config.public-origin-invalid | PUBLIC_ORIGIN missing or invalid |
| config.site-config-invalid | site.config.yaml fails validation |
| config.dependency-floors-unmet | Framework dependency below floor |
| ai.posture-not-effective | Stated AI posture not served |
| auth.store-unreachable | AUTH_DB missing, unseeded, or unreachable |
| auth.store-unmigrated | Missing login nonce migration |
| auth.store-roles-unmigrated | Roles still owner/editor only |
| auth.unknown-role | Editor row has undeclared role |
| auth.role-wiring-missing | Guard lacks role runtime |
| config.no-referrer-blanket | Site-wide no-referrer breaks forms |
| auth.email-not-normalized | Editor email not lowercase trimmed |
| github.app-unreachable | GitHub App cannot commit |
| admin.mount-incomplete | Custom /admin mount incomplete |
| auth.identity-unresolved | Sign-in gate refused identity |
| auth.identity-unknown | Not on editor roster |

Consumers of a `CairnError` or a condition id (all in `src/lib` unless marked):
| consumer | kind | file:line |
|---|---|---|
| Guard answers with a branded 500/fault page built from the registry entry | rendered page | `sveltekit/condition-response.ts:50-66` (`renderConditionResponse`), called at `sveltekit/guard.ts:260, 273, 320, 335, 370` |
| Admin action catch logs `conditionId` on `admin.action.failed` | log event | `sveltekit/cairn-admin.ts:229-231` (reads `conditionId` duck-typed, then `log.error` at 243) |
| Magic-link send failure logs `conditionId` on `auth.link.send_failed` | log event | `sveltekit/auth-routes.ts:307-311` (`emailSendFailure` in `email.ts:118-121`) |
| Settings, nav routes log `conditionId: 'config.site-config-invalid'` | log event | `sveltekit/content-routes-settings.ts:180, 260, 364`; `sveltekit/nav-routes.ts:118`; guard `guard.ts:270, 331` |
| `instanceof CairnError && conditionId === 'config.bindings-missing'` degrades gracefully | catch | `sveltekit/content-routes-shared.ts:114`, `sveltekit/media-route.ts:142`, `sveltekit/preview.ts:415` |
| Doctor command (Go) reads a JSON mirror of the registry | CLI | mirror `tool/internal/spine/conditions.json`, loaded by `tool/internal/spine/conditions.go:9-24`, used at `tool/internal/doctor/check.go:117`; mirror emitted by `scripts/build/emit-tool-conditions.mjs:57`, checked by `check:tool-conditions` |
| Readiness checklist doc gate | build gate | `scripts/checks/check-readiness.mjs:270` (not under `src/lib`) |
| Dev overlay | none found | no reference to `CairnError` or `conditionId` in `src/lib/admin` or any overlay code; "not determined" beyond a grep |
| Formatted console message | none found | `CairnError` is not formatted to a console anywhere in `src/lib`; the thrown `message` is the formatted text |

## 2. `new Error(` sites, by folder and kind

Total 171 (`git grep -n "new Error(" -- src/lib`; none in `.test.`/`.spec.` files; includes one in `.svelte`: `reproductions/ReproContext.svelte:314`). Total is under 180, so every site is listed. Kind assigned by reading context; judgment calls below the table. No `throw new TypeError/RangeError` in `src/lib`.

| folder | config | environment | content | upstream | invariant | other | total |
|---|---|---|---|---|---|---|---|
| admin | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| audit | 7 | 5 | 0 | 0 | 0 | 8 | 20 |
| auth | 21 | 0 | 0 | 0 | 0 | 0 | 21 |
| auth-crypto | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| cloudflare | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| content | 36 | 0 | 6 | 0 | 1 | 9 | 52 |
| delivery | 2 | 0 | 6 | 0 | 0 | 0 | 8 |
| diagnostics | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| github | 0 | 2 | 0 | 14 | 1 | 0 | 17 |
| guidance | 0 | 0 | 0 | 0 | 0 | 5 | 5 |
| media | 1 | 0 | 0 | 0 | 2 | 0 | 3 |
| render | 5 | 0 | 1 | 0 | 0 | 0 | 6 |
| reproductions | 0 | 0 | 0 | 0 | 7 | 0 | 7 |
| sveltekit | 23 | 0 | 0 | 0 | 2 | 0 | 25 |
| vite | 2 | 0 | 0 | 0 | 0 | 1 | 3 |
| **total** | 99 | 7 | 13 | 15 | 14 | 23 | 171 |

Judgment calls on kinds:
- `other` in `content` (9): `content/manifest.ts` malformed generated-manifest-file parse errors (a corrupted committed artifact, neither author content nor adapter config). `other` in `audit`/`guidance`/`vite` (14): CLI usage errors (bad flag, missing flag value), plus `audit/contrast.ts:198` and `audit/markup.ts:795` (audit input that fails to parse).
- `environment` in `github` (2): `signing.ts:151,160` reject a malformed private-key DER; classified by the secret they parse. In `audit` (5): peer dependency absent or malformed (`peers.ts:46,89,93,113`), and the built admin stylesheet missing (`run.ts:168`).
- `config` for the two `*/browser.ts` "server-only" throws (a site importing a server module in a browser bundle).
- Delivery and content: dangling references, dangling links, invalid entries, stale manifest, unresolved include, missing frontmatter fields, and permalink collisions are `content`; the build is what raises them.
- `invariant` in `reproductions` (7): dev/test harness only. `content/unreachable.ts:18` is the exhaustiveness guard; `media/naming.ts:115,118` validate engine-generated args; `github/repo.ts:292` and `sveltekit/guard.ts:434` ("unreachable from any well-typed caller") and the registry guard `diagnostics/conditions.ts:248`, plus `sveltekit/condition-response.ts:72`.
- Upstream is only GitHub (14) plus the spellcheck asset fetch (`admin/spellcheck-worker.ts:279`); Cloudflare and network failures are mostly handled outside plain `Error` (see section 5).

### Every site

| site | kind | message (first 80 chars) |
|---|---|---|
| src/lib/admin/spellcheck-worker.ts:279 | upstream | `spellcheck asset ${response.url} failed: ${response.status}`);` |
| src/lib/audit/config.ts:159 | config | `${CONFIG_FILE}: ${message}`);` |
| src/lib/audit/config.ts:284 | config | `${path}: ${err instanceof Error ? err.message : String(err)}`);` |
| src/lib/audit/config.ts:287 | config | `${path}: no such config file`);` |
| src/lib/audit/config.ts:357 | other | `--config needs a value\n${USAGE}`);` |
| src/lib/audit/config.ts:366 | other | `--rule needs a value\n${USAGE}`);` |
| src/lib/audit/config.ts:375 | other | `--fail-on needs a value\n${USAGE}`);` |
| src/lib/audit/config.ts:378 | other | `--fail-on takes error or advisory, not ${value}\n${USAGE}`);` |
| src/lib/audit/config.ts:389 | other | `unknown argument ${flag}\n${USAGE}`);` |
| src/lib/audit/contrast.ts:198 | other | `cannot parse colour ${value}`);` |
| src/lib/audit/markup.ts:795 | other | `${file}: ${err instanceof Error ? err.message : String(err)}`);` |
| src/lib/audit/peers.ts:46 | environment | `${peer} is not installed, and the theme rules ${why}. Install it with "npm insta` |
| src/lib/audit/peers.ts:89 | environment | `the daisyUI theme key list read from ${path} is empty; the theme rules cannot ju` |
| src/lib/audit/peers.ts:93 | environment | `the daisyUI theme key list read from ${path} lacks ${required}; the theme rules ` |
| src/lib/audit/peers.ts:113 | environment | `${path} declares no theme variable; the theme rules cannot resolve a var() again` |
| src/lib/audit/run.ts:57 | config | `missingScope(dir));` |
| src/lib/audit/run.ts:121 | config | `the public scan matched no files under ${config.publicScope.join(', ')}. Name th` |
| src/lib/audit/run.ts:144 | config | `${entry}: the configured public stylesheet does not exist (${CONFIG_FILE}, publi` |
| src/lib/audit/run.ts:168 | environment | `${sheetPath}: the built admin stylesheet is missing. Build the package, or name ` |
| src/lib/audit/run.ts:188 | other | `unknown --rule id${unknown.length > 1 ? 's' : ''} ${unknown.join(', ')}. Known r` |
| src/lib/audit/run.ts:212 | config | `the static scan matched no files under ${config.staticScope.join(', ')}. Name th` |
| src/lib/auth-crypto/browser.ts:4 | config | `@glw907/cairn-cms/auth-crypto is server-only');` |
| src/lib/auth/access.ts:36 | config | `defineAccess: key '${key}' must be an /admin-prefixed path`);` |
| src/lib/auth/access.ts:39 | config | `defineAccess: key '/admin' may not name the admin root itself");` |
| src/lib/auth/access.ts:42 | config | `defineAccess: key '${key}' may not carry a query or hash`);` |
| src/lib/auth/access.ts:45 | config | `defineAccess: key '${key}' may not carry a trailing slash`);` |
| src/lib/auth/access.ts:50 | config | `defineAccess: a screen-id key must be non-empty');` |
| src/lib/auth/access.ts:53 | config | `defineAccess: key '${key}' is neither a screen id nor an /admin-prefixed path`);` |
| src/lib/auth/access.ts:59 | config | `defineAccess: key '${key}' may not contain '(' or ')'`);` |
| src/lib/auth/access.ts:79 | config | `defineAccess: the map must declare at least one entry');` |
| src/lib/auth/access.ts:86 | config | `defineAccess: '${key}' must list at least one role (owner-only: ['owner'])`);` |
| src/lib/auth/access.ts:90 | config | `defineAccess: '${key}' names role '${role}', outside the given vocabulary`);` |
| src/lib/auth/access.ts:278 | config | `access: "${key}" names role "${role}", which the role vocabulary does not declar` |
| src/lib/auth/crypto.ts:55 | config | `buildCookieName: base "${base}" already carries a __Host- or __Secure- prefix; p` |
| src/lib/auth/crypto.ts:60 | config | `buildCookieName: base "${base}" contains a character outside the RFC 6265 cookie` |
| src/lib/auth/roles.ts:49 | config | `defineRoles: role '${name}' maps to unknown capability '${decl}'; a role may map` |
| src/lib/auth/roles.ts:54 | config | `defineRoles: role '${name}' has a malformed declaration; declare it as a capabil` |
| src/lib/auth/roles.ts:57 | config | `defineRoles: role '${name}' has an unknown or missing capability; set capability` |
| src/lib/auth/roles.ts:60 | config | `defineRoles: role '${name}' home must be an absolute /admin-prefixed path; start` |
| src/lib/auth/roles.ts:79 | config | `defineRoles: the vocabulary must declare at least one role; add an owner role su` |
| src/lib/auth/roles.ts:83 | config | `defineRoles: role names must be non-empty; use a non-empty string key for each r` |
| src/lib/auth/roles.ts:88 | config | `defineRoles: the reserved 'owner' role must be declared; add owner: 'owner' to t` |
| src/lib/auth/roles.ts:91 | config | `defineRoles: 'owner' must map to owner capability; change it to 'owner'");` |
| src/lib/cloudflare/browser.ts:4 | config | `@glw907/cairn-cms/cloudflare is server-only');` |
| src/lib/content/adapter.ts:17 | config | `cairn: block '${name}' declares hydrate but rendering.islands has no entry for i` |
| src/lib/content/adapter.ts:22 | config | `cairn: rendering.islands has '${name}' but no component declares hydrate for it.` |
| src/lib/content/adapter.ts:34 | config | `cairn: `editor.nav` is now a list of menus. Wrap the object in brackets: `nav: [` |
| src/lib/content/adapter.ts:39 | config | `cairn: \`editor.nav\` declares the menu "${menu.menuName}" twice. Give each menu` |
| src/lib/content/adapter.ts:44 | config | `cairn: \`editor.nav\` declares ${nav.length} menus, and the limit is ${MAX_NAV_M` |
| src/lib/content/adapter.ts:70 | config | `cairn: the `components` key under `rendering` is gone. Pass your block definitio` |
| src/lib/content/compose.ts:45 | config | `cairn: composeRuntime needs a site config for the site name and editor settings'` |
| src/lib/content/concepts.ts:61 | config | `cairn: concept "${id}" routing "${routing}" must be one of dated, page, embedded` |
| src/lib/content/concepts.ts:133 | config | `cairn: concept "${id}" permalink "${pattern}" uses a date token, so it must decl` |
| src/lib/content/concepts.ts:146 | config | `cairn: concept "${id}" dir "${dir}" must have no leading or trailing slash`);` |
| src/lib/content/concepts.ts:160 | config | `cairn: concept "${id}" permalink "${pattern}" must start with "/"`);` |
| src/lib/content/concepts.ts:166 | config | `cairn: concept "${id}" permalink "${pattern}" uses unknown token ":${token}"; us` |
| src/lib/content/concepts.ts:169 | config | `cairn: concept "${id}" is not dated, so permalink "${pattern}" cannot use the da` |
| src/lib/content/concepts.ts:179 | config | `cairn: concept "${id}" datePrefix "${policy.datePrefix}" must be one of year, mo` |
| src/lib/content/concepts.ts:202 | config | `cairn: concept id "${id}" names an engine view under /admin; choose another id (` |
| src/lib/content/concepts.ts:211 | config | `cairn: concept "${id}" summaryFields key "${undeclared}" is not a declared field` |
| src/lib/content/concepts.ts:227 | config | `cairn: concept "${id}" reference field "${name}" names concept "${targetConcept}` |
| src/lib/content/concepts.ts:233 | config | `cairn: concept "${FRAGMENTS_CONCEPT_ID}" requires routing: 'embedded' (the inclu` |
| src/lib/content/field-rules.ts:10 | config | `cairn: field "${label}" has an invalid pattern: ${source}`, { cause });` |
| src/lib/content/fieldset.ts:344 | config | `cairn: the image "${key}.${leafKey}" sets seo: true, but a nested seo image is n` |
| src/lib/content/fieldset.ts:352 | config | `cairn: the array field "${key}" declares an seo image, but an array would mean o` |
| src/lib/content/fieldset.ts:357 | config | `cairn: a concept declares at most one SEO image field, but found ${seo.length} (` |
| src/lib/content/fieldset.ts:374 | config | `cairn: the field "${key}.${leafKey}" sets taxonomy: true, but the taxonomy marke` |
| src/lib/content/fieldset.ts:382 | config | `cairn: the array field "${key}" declares a taxonomy marker, but the taxonomy mar` |
| src/lib/content/fieldset.ts:387 | config | `cairn: a concept declares at most one taxonomy field, but found ${marked.length}` |
| src/lib/content/fieldset.ts:397 | config | `cairn: ${where} sets min ${min} above max ${max}.`);` |
| src/lib/content/fieldset.ts:399 | config | `cairn: ${where} sets length ${length}, which conflicts with its min or max.`);` |
| src/lib/content/fieldset.ts:403 | config | `cairn: ${where} sets min ${field.min} above max ${field.max}.`);` |
| src/lib/content/fieldset.ts:409 | config | `cairn: ${where} sets ${bound} "${value}", which is not a calendar date in YYYY-M` |
| src/lib/content/fieldset.ts:413 | config | `cairn: ${where} sets min ${field.min} after max ${field.max}.`);` |
| src/lib/content/fieldset.ts:444 | config | `cairn: ${where} "${k}" must not contain a dot; field keys address the nested for` |
| src/lib/content/fieldset.ts:450 | config | `cairn: ${where} "${k}" must be a leaf field; containers nest one level only.`);` |
| src/lib/content/fieldset.ts:453 | config | `cairn: ${where} "${k}" is a reference; a reference inside an object is not suppo` |
| src/lib/content/fieldset.ts:466 | config | `cairn: the array field "${key}" item must be a leaf or a flat object; an array o` |
| src/lib/content/fieldset.ts:497 | config | `cairn: behavior names "${key}", which is not a declared field; declared fields: ` |
| src/lib/content/ids.ts:74 | content | `cairn: date "${date}" is malformed, expected YYYY-MM-DD`);` |
| src/lib/content/manifest.ts:206 | other | `cairn: content manifest file is malformed, expected { version, entries: [] }.${R` |
| src/lib/content/manifest.ts:210 | other | `cairn: content manifest version ${String(obj.version)} is unsupported, expected ` |
| src/lib/content/manifest.ts:213 | other | `cairn: content manifest file is malformed, expected { version, entries: [] }.${R` |
| src/lib/content/manifest.ts:233 | other | `cairn: content manifest entry ${JSON.stringify(e)} is malformed.${REGEN}`);` |
| src/lib/content/manifest.ts:241 | other | `cairn: content manifest mediaRefs element ${JSON.stringify(hash)} in entry ${JSO` |
| src/lib/content/manifest.ts:253 | other | `cairn: content manifest reference ${JSON.stringify(edge)} in entry ${JSON.string` |
| src/lib/content/manifest.ts:263 | other | `cairn: content manifest tags element ${JSON.stringify(tag)} in entry ${JSON.stri` |
| src/lib/content/manifest.ts:273 | other | `cairn: content manifest includes element ${JSON.stringify(id)} in entry ${JSON.s` |
| src/lib/content/manifest.ts:283 | other | `cairn: content manifest link ${JSON.stringify(link)} in entry ${JSON.stringify(e` |
| src/lib/content/manifest.ts:437 | content | `content manifest is stale: the committed file does not match the corpus.\n' +` |
| src/lib/content/manifest.ts:455 | content | `cairn: ${live.length} invalid entries:\n${lines.join('\n')}`);` |
| src/lib/content/manifest.ts:474 | content | `content reference is dangling: ${entry.concept}/${entry.id} field "${edge.field}` |
| src/lib/content/manifest.ts:483 | content | `content link is dangling: ${entry.concept}/${entry.id} links to ${target}, which` |
| src/lib/content/unreachable.ts:18 | invariant | `cairn: unreachable arm in ${context}: field type "${String(type)}"`);` |
| src/lib/content/url-policy.ts:44 | content | `cairn: concept "${descriptor.id}" permalink pattern uses :${token}, but entry "$` |
| src/lib/content/url-policy.ts:52 | config | `cairn: permalink pattern "${descriptor.permalink}" uses unknown token :${token};` |
| src/lib/delivery/site-descriptors.ts:36 | config | `cairn: concept "${id}" dir "${dir}" is outside ${CONTENT_ROOT}`);` |
| src/lib/delivery/site-descriptors.ts:45 | content | `cairn: content file "${path}" sits under no concept's dir. Declared dirs: ${dirs` |
| src/lib/delivery/site-resolver.ts:101 | content | `cairn: ${problems.length} invalid frontmatter field(s):\n  ${problems.join('\n  ` |
| src/lib/delivery/site-resolver.ts:116 | content | `cairn: permalink "${summary.permalink}" resolves to both "${existing.id}" and "$` |
| src/lib/delivery/site-resolver.ts:232 | content | `cairn: link target "cairn:${ref.concept}/${ref.id}" not found. Fix or remove the` |
| src/lib/delivery/site-resolver.ts:254 | content | `cairn: ::include "${id}" needs a "${FRAGMENTS_CONCEPT_ID}" concept, and this sit` |
| src/lib/delivery/site-resolver.ts:259 | content | `cairn: fragment "${id}" not found. Fix the ::include name, or add the fragment.`` |
| src/lib/delivery/sitemap.ts:23 | config | `cairn: the sitemap has ${urls.length} URLs, and a sitemap file may list 50,000. ` |
| src/lib/diagnostics/conditions.ts:248 | invariant | `unknown cairn condition: ${id}`);` |
| src/lib/github/branches.ts:40 | upstream | `GitHub ref ${branch} failed: ${res.status}. ${GITHUB_NEXT_STEP} ${await res.text` |
| src/lib/github/branches.ts:61 | upstream | `GitHub branch create ${branch} failed: 422. GitHub rejected the request, so chec` |
| src/lib/github/branches.ts:63 | upstream | `GitHub branch create ${branch} failed: ${res.status}. ${GITHUB_NEXT_STEP} ${awai` |
| src/lib/github/branches.ts:74 | upstream | `GitHub branch delete ${branch} failed: ${res.status}. ${GITHUB_NEXT_STEP} ${awai` |
| src/lib/github/branches.ts:99 | upstream | `GitHub matching-refs ${prefix} failed: ${res.status}. ${GITHUB_NEXT_STEP} ${awai` |
| src/lib/github/repo.ts:66 | upstream | `GitHub tree ${repo.branch} failed: ${res.status}. ${GITHUB_NEXT_STEP}`);` |
| src/lib/github/repo.ts:68 | upstream | `GitHub tree ${repo.branch} is truncated; ${dir} exceeds the listing cap`);` |
| src/lib/github/repo.ts:86 | upstream | `GitHub read ${path} failed: ${res.status}. ${GITHUB_NEXT_STEP}`);` |
| src/lib/github/repo.ts:139 | upstream | `GitHub commits ${path} failed: ${res.status}. ${GITHUB_NEXT_STEP} ${await res.te` |
| src/lib/github/repo.ts:176 | upstream | `GitHub ref ${repo.branch} failed: ${res.status}. ${GITHUB_NEXT_STEP}`);` |
| src/lib/github/repo.ts:185 | upstream | `GitHub commit ${commitSha} failed: ${res.status}. ${GITHUB_NEXT_STEP}`);` |
| src/lib/github/repo.ts:227 | upstream | `GitHub tree create failed: ${treeRes.status}. ${GITHUB_NEXT_STEP} ${await treeRe` |
| src/lib/github/repo.ts:236 | upstream | `GitHub commit create failed: ${commitRes.status}. ${GITHUB_NEXT_STEP} ${await co` |
| src/lib/github/repo.ts:247 | upstream | `GitHub ref update failed: ${refRes.status}. ${GITHUB_NEXT_STEP} ${await refRes.t` |
| src/lib/github/repo.ts:292 | invariant | `commitFiles: no changes to commit');` |
| src/lib/github/signing.ts:151 | environment | `unexpected DER tag');` |
| src/lib/github/signing.ts:160 | environment | `truncated DER value');` |
| src/lib/guidance/bin.ts:49 | other | `cairn-guidance: unknown command '${command ?? ''}'\n\n${USAGE}`);` |
| src/lib/guidance/bin.ts:55 | other | `cairn-guidance: unknown flag '${unknown[0]}'\n\n${USAGE}`);` |
| src/lib/guidance/bin.ts:58 | other | `cairn-guidance: --strict applies only to check\n\n${USAGE}`);` |
| src/lib/guidance/bin.ts:61 | other | `cairn-guidance: --dry-run applies only to install\n\n${USAGE}`);` |
| src/lib/guidance/bin.ts:89 | other | `cairn-guidance: refusing to read outside the project directory: ${relPath}`);` |
| src/lib/media/config.ts:32 | config | `cairn: media needs bucketBinding, the R2 binding's name from wrangler.jsonc, suc` |
| src/lib/media/naming.ts:115 | invariant | `cairn: hash must be 16 lowercase hex chars, got "${shortHash}"`);` |
| src/lib/media/naming.ts:118 | invariant | `cairn: ext must be 1 to 5 lowercase alphanumerics, got "${ext}"`);` |
| src/lib/render/pipeline.ts:126 | config | `cairn: createRenderer has no `components` key. Pass your block definitions as `b` |
| src/lib/render/pipeline.ts:129 | config | `cairn: createRenderer takes an options object, not a registry. Pass your block d` |
| src/lib/render/registry.ts:219 | config | `cairn: block "${c.name}" uses "${c.name}", a reserved directive name handled by ` |
| src/lib/render/registry.ts:224 | config | `cairn: block "${c.name}" sets defaultIconByRole but declares no type:'icon' attr` |
| src/lib/render/registry.ts:297 | config | `cairn: block "${name}" attribute "${key}" is type "${field.type}"; a directive a` |
| src/lib/render/resolve-media.ts:84 | content | `cairn: media asset "${ref.hash}" not found in the manifest`);` |
| src/lib/reproductions/ReproContext.svelte:314 | invariant | `ReproContext mounted story "${mountedStoryId}", but its story prop changed to ` ` |
| src/lib/reproductions/index.ts:128 | invariant | `No reproduction story registered for id "${id}"`);` |
| src/lib/reproductions/stories/media.ts:36 | invariant | `cairn reproductions: fixtureMediaLibrary carries no asset with slug "${slug}"`);` |
| src/lib/reproductions/stories/media.ts:102 | invariant | `cairn reproductions: media/insert-panel poses through MediaInsertPopover\'s expo` |
| src/lib/reproductions/stories/publish.ts:51 | invariant | `cairn reproductions: fixtureEntries carries no entry with a history fixture');` |
| src/lib/reproductions/stories/support.ts:43 | invariant | `cairn reproductions: ${what} ("${selector}") never appeared, and the mounted roo` |
| src/lib/reproductions/stories/support.ts:49 | invariant | `cairn reproductions: ${what} ("${selector}") never appeared under the mounted st` |
| src/lib/sveltekit/admin-nav.ts:99 | config | `navLayout: icon "${entry.icon}" is not one of ${ADMIN_NAV_ICON_NAMES.join(', ')}` |
| src/lib/sveltekit/admin-nav.ts:107 | config | `navLayout: href "${entry.href}" collides with cairn's built-in "${parsed.view}" ` |
| src/lib/sveltekit/admin-nav.ts:263 | config | `navLayout: href "${href}" is used by more than one entry (${where} duplicates an` |
| src/lib/sveltekit/admin-nav.ts:272 | config | `navLayout: ${where} names role "${name}", outside the declared vocabulary (${ctx` |
| src/lib/sveltekit/admin-nav.ts:281 | config | `navLayout: unknown screen "${ref.screen}"; use one of ${[...knownScreens].join("` |
| src/lib/sveltekit/admin-nav.ts:284 | config | `navLayout: screen "nav" is referenced but editor.nav declares no menu; add a men` |
| src/lib/sveltekit/admin-nav.ts:287 | config | `navLayout: screen "nav" places 2 or more menus, so it takes no label; set each m` |
| src/lib/sveltekit/admin-nav.ts:290 | config | `navLayout: screen "${ref.screen}" is referenced more than once`);` |
| src/lib/sveltekit/admin-nav.ts:294 | config | `navLayout: screen "${ref.screen}" has an empty relabel`);` |
| src/lib/sveltekit/admin-nav.ts:297 | config | `navLayout: screen "${ref.screen}" has icon "${ref.icon}", not one of ${ADMIN_NAV` |
| src/lib/sveltekit/admin-nav.ts:306 | config | `navLayout: a section label cannot be blank');` |
| src/lib/sveltekit/admin-nav.ts:309 | config | `navLayout: two sections share the label "${node.label}"; give each section a uni` |
| src/lib/sveltekit/admin-nav.ts:313 | config | `navLayout: section "${node.label}" has no children`);` |
| src/lib/sveltekit/admin-nav.ts:318 | config | `navLayout: section "${node.label}" cannot contain a nested section`);` |
| src/lib/sveltekit/admin-nav.ts:381 | config | `access: href "${key}" collides with cairn's built-in "${parsed.view}" view; map ` |
| src/lib/sveltekit/admin-nav.ts:388 | config | `access: "${key}" is neither a declared concept nor one of the fixed engine scree` |
| src/lib/sveltekit/cairn-admin.ts:443 | config | `cairn: createCairnAdmin has no `preview` key. A preview link has a fixed lifetim` |
| src/lib/sveltekit/condition-response.ts:72 | invariant | `no runtime renderer for condition: ${id}`);` |
| src/lib/sveltekit/guard.ts:143 | config | `cairn: identity.logoutUrl is not a safe redirect target: ${JSON.stringify(logout` |
| src/lib/sveltekit/guard.ts:434 | invariant | `cairn: no cookie jar on this event');` |
| src/lib/sveltekit/preview.ts:402 | config | `cairn: loadPreview ran during the build. A preview link is a bearer credential; ` |
| src/lib/sveltekit/publish-actions.ts:53 | config | `publishActions entry is missing a label');` |
| src/lib/sveltekit/publish-actions.ts:55 | config | `publishActions entry label "${entry.label}" is declared twice; each label must b` |
| src/lib/sveltekit/publish-actions.ts:58 | config | `publishActions entry "${entry.label}" is missing an href`);` |
| src/lib/sveltekit/publish-actions.ts:61 | config | `publishActions entry "${entry.label}" names an unknown concept "${id}"; this sit` |
| src/lib/vite/assemble.ts:30 | other | `unknown argument ${flag}\n${USAGE}`);` |
| src/lib/vite/internal.ts:408 | config | `cairn-manifest: no Vite config found in ${cwd}. Run it from the project root.`);` |
| src/lib/vite/internal.ts:412 | config | `cairn-manifest: the Vite config has no cairnManifest() plugin. Add it so the bin` |
### Message prefix conventions (item 6)

Counted over the 171 `new Error(` sites, on the first characters of the message:
- Start with `cairn:` : 70. Do not: 101.
- Other prefixes among the 101: `navLayout:` 14, `defineAccess:` 10, `defineRoles:` 8, `cairn-guidance:` 5, `cairn reproductions:` 5, `access:` 3, `buildCookieName:` 2, `cairn-manifest:` 2, `commitFiles:` 1 (50 module-name prefixes in all); 44 have no `word:` prefix, including 11 `GitHub <verb> ... failed:` messages in `github/` (audit CLI messages, `content manifest is stale`, `content reference is dangling`, `content link is dangling`, `unknown cairn condition`, DER errors, spellcheck, `No reproduction story...`).
- `CairnError` messages never start with `cairn:`; they are `<title or message>. <remediation>`. The three subclasses throw bare short messages (`Navigation must be a list of items`, `Site config needs a siteName`) with no prefix (the 3 `ADAPTER_MISPLACEMENTS` strings in `nav/site-config.ts` do start `cairn:`).
- The house rule E1 (`.claude/skills/cairn-writing-engine-code/references/code-idioms.md:28`) says config errors start `cairn: ` and says module prefixes "converge to this"; 50 of the 101 non-`cairn:` sites carry module-name prefixes that E1 calls convergence targets.

## 3. Classes that extend `Error`

| class | file:line | extends | fields | thrown (count, files) | caught or `instanceof` (src/lib) | tests | published? |
|---|---|---|---|---|---|---|---|
| `CairnError` | `diagnostics/error.ts:5` | Error | `conditionId`, `condition`, `cause` | 10 direct (`auth/store.ts` 28, 53; `email.ts` 89, 121 (returned, not thrown here); `env.ts` 47, 53, 62, 78, 102; `github/credentials.ts` 20) | `instanceof`: `sveltekit/content-routes-shared.ts:114`, `sveltekit/media-route.ts:142`, `sveltekit/preview.ts:415`; duck-typed `conditionId` at `sveltekit/cairn-admin.ts:230` | `unit/cairn-error.test.ts:13`, `unit/env.test.ts:44`, `unit/email.test.ts:143`, `integration/auth-store.test.ts:477`, others | No: internal barrel only; `api-surface.md` has 0 matches |
| `NavValidationError` | `nav/site-config.ts:34` | CairnError | none beyond base | 8 (`nav/site-config.ts` 51, 52, 54, 57, 58, 59, 63, 64) | none in `src/lib` | `unit/nav-site-config.test.ts:35, 46, 175` | No: not in `index.ts` exports, 0 in surface |
| `TidyConventionsError` | `nav/site-config.ts:215` | CairnError | none | 3 (`nav/site-config.ts` 232, 239, 246) | `instanceof`: `sveltekit/content-routes-settings.ts:299` | none by name | No |
| `SiteConfigError` | `nav/site-config.ts:272` | CairnError | none | 12 (`nav/site-config.ts` 319, 323, 331, 332, 358, 376, 395, 398, 401, 404, 406, 428) | `instanceof`: `sveltekit/content-routes-settings.ts:177` | `toThrow(SiteConfigError)` 8x in `src/tests` | Yes: `src/lib/index.ts:116`; `api-surface.md:92` under `.` (tagged `@public`) |
| `CommitConflictError` | `github/types.ts:65` | Error | `path` | 8 throws (`github/backend.ts:159`; `github/repo.ts:226, 260, 296, 306`; `sveltekit/content-routes-dictionary.ts:63`; `content-routes-entry-write.ts:428, 556`) plus 5 constructed and handed to `commitFailure` (`content-routes-media-delete.ts:134, 273`; `content-routes-media-metadata.ts:195, 357, 563`) | via `isConflict()` (class or name match, `github/types.ts:73`): `sveltekit/commit-log.ts:38, 60`; `content-routes-dictionary.ts:144, 153`; `content-routes-entry-revert.ts:162`; `content-routes-entry-write.ts:572`; `content-routes-media-ingest.ts:257` | `unit/github-atomic-commit.test.ts:173, 252`; `unit/github-types.test.ts:8`; `unit/content-routes-save.test.ts:401` | Yes: `src/lib/index.ts:109`; `api-surface.md:24` under `.` |
| `BranchExistsError` | `github/types.ts:84` | Error | `branch` | 1 (`github/branches.ts:60`) | via `isBranchExists()` (`github/types.ts:92`): `sveltekit/content-routes-entry-revert.ts:136` | `unit/github-backend.test.ts:116`; `unit/github-branches.test.ts:31` | Yes: `src/lib/index.ts:109`; `api-surface.md:16` under `.` |
| `InstallationTokenError` | `github/signing.ts:70` | Error | `status` | 1 (`github/signing.ts:102`) | `instanceof`: `sveltekit/health.ts:82` | `unit/github-signing.test.ts:111` | No: 0 in surface |
| `UnauditedActionError` | `sveltekit/admin-action.ts:83` | Error | `status` (public) | 1 (`admin-action.ts:282`, dev builds only) | none | `unit/admin-action.test.ts:67` | Yes: `sveltekit/index.ts:57`; `api-surface.md:310` under `/sveltekit` |
| `TidySdkMissingError` | `sveltekit/content-routes-context.ts:122` | Error | `cause` | 1 (`:160`) | `instanceof`: `sveltekit/content-routes-tidy.ts:198` | none by name | No: doc says "Engine-internal"; 0 in surface |
| `TidyTruncatedError` | `sveltekit/content-routes-context.ts:137` | Error | none | 1 (`:184`) | `instanceof`: `sveltekit/content-routes-tidy.ts:208` | none by name | No |
| `IngestError` | `admin/client-ingest.ts:278` | Error | `kind` (IngestFailureKind) | 8 (`client-ingest.ts` 307, 322, 327, 340, 346, 355, 361, 380) | `instanceof`: `admin/client-ingest.ts:367` | none by name | No: file-local, not exported |

"Published" test: `package.json` `exports` lists `.`, `./sveltekit`, `./admin`, `./public`, `./admin-toolkit`, `./islands`, `./delivery`, `./internal`, `./media`, `./reproductions`, `./reproductions/manifest`, `./auth-crypto`, `./cloudflare`, `./vite`, `./ambient`, `./log`, plus CSS and `package.json`. `src/lib/internal.ts` contains no occurrence of "Error", so none of these classes is re-exported through `./internal`. Everything marked "No" has zero hits in `scripts/checks/api-surface.md`, which does not list `./internal`.

## 4. SvelteKit `error(` and `fail(` in `src/lib/sveltekit/` (non-test, comments excluded)

`error(` total 41; `fail(` total 105.

Per file:
| file | error( | fail( |
|---|---|---|
| admin-action.ts | 1 | 0 |
| auth-routes.ts | 3 | 0 |
| cairn-admin.ts | 4 | 1 |
| commit-log.ts | 0 | 1 |
| content-routes-dictionary.ts | 1 | 4 |
| content-routes-entry-destructive.ts | 2 | 16 |
| content-routes-entry-read.ts | 4 | 5 |
| content-routes-entry-revert.ts | 0 | 4 |
| content-routes-entry-write.ts | 2 | 9 |
| content-routes-media-delete.ts | 1 | 11 |
| content-routes-media-ingest.ts | 0 | 2 |
| content-routes-media-metadata.ts | 3 | 19 |
| content-routes-preview.ts | 4 | 2 |
| content-routes-settings.ts | 3 | 5 |
| content-routes-shared.ts | 2 | 0 |
| content-routes-shell.ts | 1 | 0 |
| content-routes-tidy.ts | 1 | 13 |
| editors-routes.ts | 0 | 8 |
| guard.ts | 4 | 0 |
| nav-routes.ts | 2 | 2 |
| preview.ts | 3 | 0 |
| section-action.ts | 0 | 3 |

Status codes:
| call | status | count |
|---|---|---|
| error | 400 | 10 |
| error | 403 | 5 |
| error | 404 | 24 |
| error | 500 | 1 |
| error | 503 | 1 |
| fail | 400 | 38 |
| fail | 403 | 5 |
| fail | 404 | 7 |
| fail | 409 | 20 (19 single-line plus the multi-line call at `content-routes-entry-write.ts:416`) |
| fail | 413 | 2 |
| fail | 422 | 1 |
| fail | 429 | 1 |
| fail | 500 | 4 |
| fail | 502 | 2 |
| fail | 503 | 24 |
| fail | variable `status` | 1 (`content-routes-media-ingest.ts:92`) |

(fail total: 38+5+7+20+2+1+1+4+2+24+1 = 105. error total: 41.)

`{ ok: false` shapes in `src/lib/sveltekit/` (11 lines; 9 return sites):
| shape | files |
|---|---|
| `{ ok: false, detail: string }` (CSRF verdict: `'no-cookie'`, `'no-witness'`, `'mismatch'`, `'unparseable-body'`) | `csrf.ts:136, 137, 138, 168, 173` |
| `{ ok: false, detail: string }` (health token check: `'unreachable'`, a reason, or a missing-secret text) | `health.ts:78, 102, 223` |
| `{ ok: false; failure: ActionFailure<{ error: string }> }` | `content-routes-settings.ts:148` (type), `:183` (return) |
| `IdentityFailure { ok: false; reason: string }` (type only; the site's gate returns it) | `guard.ts:111` |

Other `ok: false` shapes elsewhere in `src/lib` (for sizing, outside `sveltekit/`): `{ ok: false, errors, issues? }` (`content/fieldset.ts:549, 553`; `content/types.ts:61`), `{ ok: false, errors }` (`render/component-validate.ts:40`, `render/component-insert.ts:22`), `{ ok: false, reason, message }` (`admin/tidy-validate.ts:178-212`), `{ ok: false, reason }` (`audit/contrast.ts:111`), `{ ok: false, detail }` (`github/signing.ts:225, 227`), `{ ok: false, sessionExpired?, data? }` (`admin/client-action.ts:34, 38, 43`).

## 5. How errors reach a person today (chokepoints)

No `handleError` hook exists in `src/lib` (only doc comments mention it: `sveltekit/admin-action.ts:79, 191`; `section-action.ts:174`); the site's own `hooks.server.ts` owns that. The structured logger is `src/lib/log/emit.ts:8` (`log = createLogger<CairnLogEvent>()`), 15 `log.error(` and about 82 `log.error|warn` calls in `src/lib`.

| # | chokepoint | file:line |
|---|---|---|
| 1 | Guard turns a refusal condition into a branded HTML page from the registry (title, why, remediation) | `sveltekit/condition-response.ts:50-66`; callers `sveltekit/guard.ts:260, 273, 320, 335, 370` |
| 2 | Admin action wrapper: catches any throw, logs `admin.action.failed` with `error` and `conditionId`, answers `fail(500, UNEXPECTED_ACTION_ERROR)` (the editor-facing generic text) | `sveltekit/cairn-admin.ts:189-190, 217-244` |
| 3 | Shared commit catch: logs `commit.failed`/`publish.failed`, answers a conflict in place with `fail(409)`, rethrows anything else | `sveltekit/commit-log.ts:33-43`; `sveltekit/content-routes-context.ts:341` |
| 4 | Magic-link send failure: maps to a `CairnError`, logs `auth.link.send_failed`, shows the editor only a generic `send-error` outcome | `sveltekit/auth-routes.ts:307-313`; `email.ts:118-121` |
| 5 | Site config invalid: logs with `conditionId`, answers `fail(500, CONFIG_INVALID_MESSAGE)` | `sveltekit/content-routes-settings.ts:169-183` |
| 6 | Missing-binding degrade: `CairnError` with `config.bindings-missing` is swallowed or answered 503 | `sveltekit/content-routes-shared.ts:114`; `sveltekit/media-route.ts:142`; `sveltekit/preview.ts:415-417` |
| 7 | Dev-only unaudited-action throw and 403 CSRF `error(403)` rendered by the site's nearest `+error.svelte` | `sveltekit/admin-action.ts:229, 282` |
| 8 | Tidy action maps `TidySdkMissingError` and `TidyTruncatedError` to refusals | `sveltekit/content-routes-tidy.ts:198, 208` |
| 9 | GitHub token failure classified into health reasons (`InstallationTokenError`) | `sveltekit/health.ts:80-87` |
| 10 | Build-time content problems become `log.warn` records (`content.entry_invalid`, `content.field_undeclared`, `content.directive_unknown`) rather than throws | `delivery/manifest.ts:50, 64, 79` |
| 11 | Build-time throws (config, manifest, resolver) are not caught in `src/lib`; they reach the developer as the raw Vite/SvelteKit build failure | `content/concepts.ts`, `content/manifest.ts:437-455`, `delivery/site-resolver.ts:101-259` |
| 12 | Admin error UI: fail data's `error` string is rendered by the admin Svelte screens (for example `admin/CairnHistory.svelte`, `CairnMediaLibrary.svelte`, `CairnTidySettings.svelte`); no component reads `page.error`. Client ingest uses a typed `IngestFailureKind` card (`admin/client-ingest.ts:278, 367`) | `src/lib/admin/*.svelte` (listing by grep for `form?.error`; exact lines not enumerated) |

`console.` appears on 33 non-comment lines in `src/lib` (rule E7 says none in library code; the lines were not classified, so "not determined" whether they are all in bins and scripts).

## 7. Tests that assert on error messages

`git grep -n "toThrow(" -- src/tests | wc -l` = 465 (448 unit, 12 integration, 5 component). Classified by the argument (multi-line calls read from the next line):

| test folder | total | message string or regex | class | bare `toThrow()` | variable |
|---|---|---|---|---|---|
| unit | 448 | 306 | 15 | 121 | 6 |
| integration | 12 | 7 | 0 | 5 | 0 |
| component | 5 | 3 | 0 | 2 | 0 |
| **all** | **465** | **316** | **15** | **128** | **6** |

The 6 variable arguments: `fix`, `row.error`, `message`, `emptyRoot`, `answerText` (strings, so message matches in effect; total up to 321) and `err` (an instance, in `unit/commit-log.test.ts:24`). Other sites: 9 files use `toThrowError(`; 227 further lines use `.message).toBe|toContain|toMatch|toEqual` (218 unit, 6 integration, 3 component), not all of them on errors thrown from engine code; 19 `toThrow(` lines name `cairn:` literally on the same line and 25 mention `cairn` at all. 

## 8. Existing statements of an error rule

| path:line | statement |
|---|---|
| `.claude/skills/cairn-writing-engine-code/references/code-idioms.md:28-31` | "E1. Config and declaration-time errors ... throw a plain `Error` whose message starts `cairn: ` and reads `<subject> <verdict>`, naming the offending value." |
| `.claude/skills/cairn-writing-engine-code/references/code-idioms.md:33-36` | "E2. Errors that map to a doctor condition are `CairnError(conditionId, ...)` ... A config-error subclass that wants its own name (`SiteConfigError`) extends `CairnError`." |
| `.claude/skills/cairn-writing-engine-code/references/code-idioms.md:37-39` | "E3. Save-time user-input validation returns, never throws ... a developer's mistake throws at declaration; an author's input comes back as data." |
| `.claude/skills/cairn-writing-engine-code/references/code-idioms.md:40-47` | "E4. ... a form-action failure is `fail(status, {...} satisfies XFailure)` ... A hard end-of-request is `error(status, message)`." |
| `.claude/skills/cairn-writing-engine-code/references/code-idioms.md:48-49` | "E5. GitHub transport failures stay plain `Error` carrying the HTTP status AND the request path ... the head-moved race stays `CommitConflictError`." |
| `.claude/skills/cairn-writing-engine-code/references/code-idioms.md:55-58` | "E7. No bare `console.*` in `src/lib` ... server code speaks through the `src/lib/log` chokepoint." |
| `.claude/skills/cairn-writing-engine-code/references/durable-gotchas.md:515-526` | "Adding a diagnostic condition or a log event ... Throw it as `CairnError(id, { cause, message })`; the custom `message` should name the fix." |
| `src/lib/diagnostics/conditions.ts:1-6` | Registry is "the shared identity the readiness checklist, the cairn CLI, and the runtime renderer all draw from ... Internal". |
| `docs/internal/engine-rulings.md:163` | `convention-failure-suffix`: "`Failure` is the family suffix; `Refusal` and `Skip` retire as TYPE-NAME suffixes" (the only error-related ruling; no ruling on `CairnError` or thrown errors). |
| `skills/cairn-extending-a-site/references/admin-access.md:106-107` | "`defineAccess` throws `defineAccess:` on an empty map ... `composeRuntime` and the admin build throw `access:` on a role or screen id they cannot resolve." |
| `docs/admin/is-it-working.md:64` | "...the id is how the rest of cairn's diagnostics refer to the same problem." |

Searches of `docs/` (outside `docs/internal/plans`), root `skills/`, and `docs/internal/engine-rulings.md` found no statement of a general "error rule" or "typed error" beyond the above. `docs/internal/plans/2026-11-14-tui-language-3-commands-plan.md:136, 238` discuss typed errors for the Go `tool/` CLI, not `src/lib`. The E1-E7 rules live in `.claude/skills/`, not in the root `skills/` directory.
