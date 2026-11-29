# cairn-cms check and gate inventory

Source: read-only clone at `/var/home/glw907/.claude/jobs/392087ce/tmp/cairn-read`, `origin/main` at `604b4596d` (merge of PR #257, foundation-2). Reading and `git grep` only; nothing was built or run. Line counts are `wc -l` (newline counts) over `git ls-files`, so they include fixtures, data files and test files that sit in the folder.

## 0. The survey's claims against the tree

| Survey claim | True value | Verdict |
|---|---|---|
| `scripts/checks` holds 73 files | 73 tracked files | Right |
| `scripts/checks` is 11,627 lines | 12,899 lines (all 73 files). Not determined why the survey is lower: it may have measured another commit or excluded some files; I could not reproduce 11,627 from any obvious subset | Wrong |
| `scripts/gate` holds 14 files | 14 tracked files | Right |
| `scripts/gate` is 4,745 lines | 4,938 lines | Wrong |
| `src/tests/unit` has 28 `check-*` test files | 28 `check-*.test.ts` files (27 distinct scripts: `check-skill-budget` has two, `check-skill-budget.test.ts` and `check-skill-form.test.ts`) | Right on count; see 28 files against 27 scripts |
| 34 check scripts | 34 files named `check-*.mjs`/`.sh` in `scripts/checks/`, after dropping the two fixtures (`fixtures/idioms/check-*-identity.mjs`) and the data module `check-symbols-allowlist.mjs` (37 name matches minus 3). With the helper/runner files (`docs-gate`, `docs-links`, `transcript-blocks`, `close-prebuilt`, `fast-lane`, `gate-tier`, `audit-gate`, `dts-exports`, `normalize-signature`, `tool-check-ids`) the folder holds 45 non-fixture `.mjs`/`.sh` files | Right |
| 7 of 34 have no own test | 7 check scripts have no `check-<name>.test.ts`: `check-admin-css-classes`, `check-audit-pack`, `check-comments.sh`, `check-consumers`, `check-definitions`, `check-tellgrader`, `check-tool-conditions` (see section 7 for indirect coverage) | Consistent with 34 minus 27 |
| `package.json` has 60 scripts | 60 | Right |
| 37 named `check:*` | 37 (includes `check:close`, `check:theme`, `check:template`, `check:definitions`, `check:comments`, `check:docs-gate`) | Right |
| 16 of those start with `npm run package` | 16 of the `check:*` scripts. Across all 60 scripts, 21 start with `npm run package` (adds `prepare`, `update-admin-sheet-inventory`, `test:reskin`, `test:theme-fixture`, `design:mockup-css`) | Right |
| Data files `check-self-use-allowlist.json`, `cm-internals-allowlist.json`, `custom-surface-budget.json`, `consumers-must-baseline.json`, `leak-terms.json`, `shipped-anchors.json` exist | All six exist in `scripts/checks/`. Also there: `check-surface-leaks.json`, `public-scope.config.json`, `dev-fold-markers.txt`, `api-surface.md`, `gate-table.json`, and the code-as-data `check-symbols-allowlist.mjs` | Right, list incomplete |
| `gate-table.json` exists and could grow into a registry | It exists, but at `scripts/checks/gate-table.json` (335 lines), not in `scripts/gate/`. It is already a registry of 41 check labels with bucket lists; see section 4. `scripts/gate/` is a different thing (the release proving harness) and names no check | Existence right; location and "could grow" understate it |

## 1. One row per `check:*` script

Columns: script; full command; package build first; script file (lines); data files read/written (found by reading); own unit test (lines); invoked by. "Chain" = other `package.json` scripts that call it (none of the 37 is called by another `package.json` script, except through `check:close`'s `CLOSE_COMPONENTS` list in `scripts/checks/close-prebuilt.mjs`, which is code, not a script chain). "Fast" = whether `npm run lane:fast` can select it: either through `gate-table.json` `checks` (+ `CLOSE_COMPONENTS` or `extraCommands`), or through the docs gate. `gate/*` = whether anything in `scripts/gate/` names it: no (none of the 37 is named anywhere under `scripts/gate/`).

CLOSE = in `CLOSE_COMPONENTS` (so `check:close` and the fast lane's `check:close -- <labels>` run it with the leading build stripped). DOCSGATE = a component of `scripts/checks/docs-gate.mjs` (`check:docs-gate`). TABLE = has a key in `gate-table.json` `checks`.

| Script | Full command | Builds first | Script file (lines) | Data files read or written | Unit test (lines) | Invoked by |
|---|---|---|---|---|---|---|
| `check:package` | `npm run package && rm -rf template && publint --strict && T=$(mktemp -d) && trap … && node scripts/build/pack-engine-template.mjs && npm pack --ignore-scripts --silent --pack-destination "$T" && attw "$T"/*.tgz --ignore-rules no-resolution cjs-resolves-to-esm internal-resolution-error && node scripts/checks/check-package-files.mjs && node scripts/checks/check-skill-budget.mjs` | `npm run package` (and regenerates `template/` through `pack-engine-template.mjs`) | `check-package-files.mjs` (528) + `check-skill-budget.mjs` (334) + `scripts/build/pack-engine-template.mjs` (56 lines as counted by my grep of the path list; file is in `scripts/build/`) | Reads `package.json` `files`/`exports`, the packed tarball, `scripts/checks/api-surface.md`, skills `SKILL.md` files, `dist` rule registry. Writes only temp dir and `template/` | `check-package-files.test.ts` (404); `check-skill-budget.test.ts` (190); `check-skill-form.test.ts` (88) | CLOSE, TABLE (`exportSurface`). test.yml job `test` step line 88 `npm run check:package`; publish.yml job `build` line 173. Fast: yes via close subset |
| `check:audit-pack` | `npm run package && node scripts/checks/check-audit-pack.mjs` | `npm run package` | `check-audit-pack.mjs` (260) | Reads `node_modules/*/package.json`; writes a temp site dir; needs the npm registry | none | CLOSE, TABLE. test.yml line 91 calls `node scripts/checks/check-audit-pack.mjs` directly (no rebuild). Fast: yes |
| `check:options` | `npm run package && node scripts/checks/check-options.mjs` | `npm run package` | `check-options.mjs` (401) | Reads `dist` `.d.ts` through `dts-exports.mjs`, docs option pages. No data file | `check-options.test.ts` (328) | CLOSE, DOCSGATE, TABLE. No direct workflow step (runs inside `check:docs-gate`, test.yml line 161). Fast: yes |
| `check:tiers` | `npm run package && node scripts/checks/check-tiers.mjs` | `npm run package` | `check-tiers.mjs` (99) | Reads `dist` `.d.ts` tags, `tsdoc.json` (custom tag). No data file | `check-tiers.test.ts` (95) | CLOSE, DOCSGATE, TABLE. Via docs-gate in CI. Fast: yes |
| `check:surface` | `npm run package && node scripts/checks/check-surface-leaks.mjs && node scripts/checks/check-surface.mjs` | `npm run package` | `check-surface-leaks.mjs` (426) + `check-surface.mjs` (385) | `check-surface-leaks.json` (read, hand-kept registry); `api-surface.md` (read; written by `check-surface.mjs --update`); `package.json` `exports` | `check-surface-leaks.test.ts` (304); `check-surface.test.ts` (225) | CLOSE, TABLE. test.yml lines 92 and 93 call the two files directly. Fast: yes |
| `check:self-use` | `npm run package && node scripts/checks/check-self-use.mjs` | `npm run package` | `check-self-use.mjs` (313) | `check-self-use-allowlist.json` (read; by hand) | `check-self-use.test.ts` (239) | CLOSE, TABLE. test.yml line 94 direct. Fast: yes |
| `check:readiness` | `npm run package && node scripts/checks/check-readiness.mjs` | `npm run package` | `check-readiness.mjs` (295) | `shipped-anchors.json` (read); inline `ALLOWLIST` Set in the script; `docs/admin/is-it-working.md`; conditions from `dist` | `check-readiness.test.ts` (291) | CLOSE, DOCSGATE, TABLE. Via docs-gate. Fast: yes |
| `check:tool-conditions` | `npm run package && node scripts/checks/check-tool-conditions.mjs` | `npm run package` | `check-tool-conditions.mjs` (45); imports `scripts/build/emit-tool-conditions.mjs` | Reads committed mirrors `tool/internal/spine/conditions.json` and `tool/internal/doctor/site-config-path.json` (generated by the build script) | none | CLOSE, DOCSGATE, TABLE. tool-conditions.yml job `tool-conditions` line 44 `npm run check:tool-conditions`; also via docs-gate in test.yml. Fast: yes |
| `check:tool-heuristics` | `node scripts/checks/check-tool-heuristics.mjs` | no | `check-tool-heuristics.mjs` (91) | Reads the source files listed in its inline `WATCHES` array. No data file | `check-tool-heuristics.test.ts` (52) | Not CLOSE; TABLE + `extraCommands`. test.yml line 163. Fast: yes (extra command) |
| `check:docs` | `node scripts/checks/docs-links.mjs` | no | `docs-links.mjs` (290) | Reads docs, `CHANGELOG.md`, `MIGRATION-NOTES.md` | `docs-links.test.ts` (226) (not `check-` named) | CLOSE, DOCSGATE, TABLE. Via docs-gate. Fast: yes |
| `check:rulings-format` | `node scripts/checks/check-rulings-format.mjs` | no | `check-rulings-format.mjs` (89) | Reads `docs/internal/engine-rulings.md` | `check-rulings-format.test.ts` (67) | CLOSE, TABLE. test.yml line 101. Fast: yes |
| `check:consumers-must` | `node scripts/checks/check-consumers-must.mjs` | no | `check-consumers-must.mjs` (141) | `consumers-must-baseline.json` (read; rewritten by `--update`); `CHANGELOG.md` | `check-consumers-must.test.ts` (47) | CLOSE, TABLE. test.yml line 102. Fast: yes |
| `check:symbols` | `node scripts/checks/check-symbols.mjs` | no (reads source and docs, not dist) | `check-symbols.mjs` (778) | `check-symbols-allowlist.mjs` (code, by hand); `tool-check-ids.mjs`; `tool/testdata/flags.json` (generated by `make -C tool flags`) | `check-symbols.test.ts` (617) | CLOSE, DOCSGATE, TABLE (incl. `toolTestdata` bucket). Via docs-gate. Fast: yes |
| `check:vale` | `vale --minAlertLevel=error docs README.md examples/showcase/README.md` | no | none (external binary) | `.vale.ini`, `.vale/styles/` | none | CLOSE, DOCSGATE, TABLE. Via docs-gate. Fast: yes |
| `check:editor-quotes` | `node scripts/checks/check-editor-quotes.mjs` | no | `check-editor-quotes.mjs` (291) | Reads `docs/editors/*` | `check-editor-quotes.test.ts` (237) | CLOSE, DOCSGATE, TABLE. Via docs-gate. Fast: yes |
| `check:leaks` | `node scripts/checks/check-leaks.mjs` | no | `check-leaks.mjs` (585) | `leak-terms.json` (read; by hand, holds SHA-256 digests of account ids); skips `api-surface.md` and `guidance-hashes.json` | `check-leaks.test.ts` (499) (also runs `git ls-files`) | CLOSE, DOCSGATE, TABLE. Via docs-gate. Fast: yes |
| `check:docs-gate` | `node scripts/checks/docs-gate.mjs` | Builds itself: runs `npm run package` once unless `--prebuilt` | `docs-gate.mjs` (131) | none | `docs-gate.test.ts` (93) | Not CLOSE, not TABLE. test.yml line 161. Fast: yes, but as the literal `npm run check:docs-gate` that `gate-tier.mjs` adds whenever a path lands in the `docs` bucket, not through the table |
| `check:visuals` | `npm run package && node scripts/checks/check-visuals.mjs` | `npm run package` | `check-visuals.mjs` (381) | Reads `src/lib/reproductions/manifest.js`, docs | `check-visuals.test.ts` (297) | CLOSE, DOCSGATE, TABLE. Via docs-gate. Fast: yes |
| `check:transcripts` | `node scripts/checks/transcript-blocks.mjs` | no | `transcript-blocks.mjs` (525) | Reads `tool/testdata/transcripts/*.txt` and its README "Deliberately unconsumed" list | `transcript-blocks.test.ts` (471) (not `check-` named) | CLOSE, DOCSGATE, TABLE. Via docs-gate. Fast: yes |
| `check:snippets` | `npm run package && node scripts/checks/check-snippets.mjs` | `npm run package` | `check-snippets.mjs` (567) | Reads docs code blocks, built `dist` `.d.ts`, `package.json` | `check-snippets.test.ts` (385) | CLOSE, DOCSGATE, TABLE. Via docs-gate. Fast: yes |
| `check:version` | `node scripts/checks/check-version.mjs` | no | `check-version.mjs` (251) | `package.json`, `CHANGELOG.md`; imports `check-consumers-must.mjs` (and that file imports it back) | `check-version.test.ts` (208) | CLOSE, TABLE. test.yml line 104. Fast: yes |
| `check:prose` | `node scripts/checks/check-admin-prose.mjs` | no | `check-admin-prose.mjs` (302) | Reads author-visible copy under `src/lib/admin` and `src/lib/public`; inline fixed allowlist of `.ts` copy modules | `check-admin-prose.test.ts` (30) | CLOSE, TABLE. test.yml line 103. Fast: yes |
| `check:public-tokens` | `npm run package && node scripts/checks/check-public-scope.mjs` | `npm run package` | `check-public-scope.mjs` (133) | `public-scope.config.json` (read; by hand); copies the showcase through `scripts/lab/theme-fixture-copy.mjs` | `check-public-scope.test.ts` (67) | CLOSE, TABLE. design.yml job `design` line 54. Not in test.yml. Fast: yes |
| `check:public-skill` | `npm run package && node scripts/checks/check-public-skill.mjs` | `npm run package` | `check-public-skill.mjs` (564) | `public-scope.config.json` (read); skill pages; writes a temp showcase copy | `check-public-skill.test.ts` (303) | CLOSE, TABLE. test.yml line 146 direct. Fast: yes |
| `check:custom-surface` | `npm run package && node scripts/checks/check-custom-surface.mjs` | `npm run package` | `check-custom-surface.mjs` (226) | `custom-surface-budget.json` (read; by hand, a ratchet toward zero) | `check-custom-surface.test.ts` (202) | CLOSE, TABLE. test.yml line 95 direct. Fast: yes |
| `check:chassis-boundary` | `node scripts/checks/check-chassis-boundary.mjs` | no | `check-chassis-boundary.mjs` (134) | Reads `examples/` chassis tree and the canonical seams README | `check-chassis-boundary.test.ts` (68) | CLOSE, TABLE. test.yml line 96. Fast: yes |
| `check:cm-internals` | `node scripts/checks/check-cm-internals.mjs` | no | `check-cm-internals.mjs` (76) | `cm-internals-allowlist.json` (read; by hand) | `check-cm-internals.test.ts` (36) | CLOSE, TABLE. test.yml line 97. Fast: yes |
| `check:idioms` | `node scripts/checks/check-idioms.mjs` | no | `check-idioms.mjs` (508) | Reads source trees; test fixtures in `scripts/checks/fixtures/idioms/` | `check-idioms.test.ts` (290) | CLOSE, TABLE. test.yml line 98. Fast: yes |
| `check:invisible-craft` | `npm run package && node scripts/checks/check-invisible-craft.mjs` | `npm run package` | `check-invisible-craft.mjs` (121); imports `audit-gate.mjs` (28) and `dist/audit/index.js` | none (its old budget JSON is gone, per the file's comment) | `check-invisible-craft.test.ts` (46); `audit-gate.test.ts` (124) | CLOSE, TABLE. test.yml line 99 direct. Fast: yes |
| `check:admin-css-classes` | `npm run package && node scripts/checks/check-admin-css-classes.mjs` | `npm run package` | `check-admin-css-classes.mjs` (50); imports `audit-gate.mjs`, `dist/audit/index.js` | none (its allowlist JSON is gone, per the file's comment) | none own; `audit-gate.test.ts` covers the shared helper | CLOSE; NOT in TABLE (gate-tier treats an unlisted package-prefixed check as selected by the `engine` bucket). test.yml line 100 direct. Fast: yes, by that default |
| `check:comments` | `bash scripts/checks/check-comments.sh` | no | `check-comments.sh` (15) | none; ESLint config `eslint.config.js` | none | CLOSE, TABLE. test.yml line 164. Fast: yes |
| `check:dev-package` | `node scripts/checks/check-dev-package.mjs` | no | `check-dev-package.mjs` (180) | `packages/cairn-cms-dev/package.json`, `tsconfig.json`, `packages/create-cairn-site/package.json`, root `package.json` | `check-dev-package.test.ts` (77) | CLOSE, TABLE. test.yml line 105. Fast: yes |
| `check:consumers` | `npm run package && node scripts/checks/check-consumers.mjs` | `npm run package` | `check-consumers.mjs` (70) | Runs commands in `examples/showcase`; no data file | none | CLOSE, TABLE. test.yml line 117 direct (after the showcase install). Fast: yes |
| `check:close` | `node scripts/checks/close-prebuilt.mjs` | Builds itself once, then strips the leading build from each component | `close-prebuilt.mjs` (230) | Reads `package.json` scripts; holds the `CLOSE_COMPONENTS` list (37 entries) in code | `close-prebuilt.test.ts` (256); `close-ci-coverage.test.ts` (57) | Not in TABLE. No workflow runs it (the header says CI runs components as their own steps; `close-ci-coverage.test.ts` pins every entry to a CI step or docs-gate check). Fast: it is the runner the fast lane calls as `check:close -- <labels>` |
| `check:theme` | `node scripts/theme/check.mjs` | no | `scripts/theme/check.mjs` (139) | Reads theme catalog directories | `scripts/theme/check.test.mjs` (node:test, run by `test:theme`) | Not CLOSE, not TABLE. test.yml line 131 as `npm run check:theme -- --catalog`. Fast: no (the fast lane never selects it; its only home is test.yml) |
| `check:template` | `node scripts/build/emit-template-dir.mjs --check` | no | `scripts/build/emit-template-dir.mjs` (242) | Reads `templates/waymark/` and the showcase it is baked from (a `--check` mode of the emitter) | `scripts/build/emit-template-dir.test.mjs` (224, node:test, run by `test:emit`) | CLOSE, TABLE. test.yml line 109. Fast: yes |
| `check:definitions` | `node scripts/checks/check-definitions.mjs` | no | `check-definitions.mjs` (37); imports `scripts/build/emit-definitions.mjs` | Reads `definitions/` and the committed `schema/*.schema.json` copies | none own; `scripts/build/emit-definitions.test.mjs` (103) covers the builder | Not CLOSE; TABLE + `extraCommands`. No workflow step names it (not in test.yml, not in docs-gate). Fast: yes (extra command, runs beside the dist chain) |

Non-`check:*` scripts that run checks: `check` (`svelte-check` + `tsc -p src/tests/types/tsconfig.json`), `lint` (ESLint over `src/lib`, showcase and four scripts), `test:emit`, `test:catalog`, `test:theme`. Checks that exist only in `gate-table.json` and `docs-gate.mjs`, not as `package.json` scripts: `check:tellgrader` (`check-tellgrader.mjs`, 108 lines, runs in docs-gate and skips itself when the `tellgrader` binary is absent), `check:vale-rules` (a `vale test` command), `check:version-rise` (`scripts/catalog/version-rise.mjs`, 80 lines; test.yml runs it at line 142 with `--range`).

## 2. Possible dead files, and shared helpers in `scripts/checks/`

### 2a. Files nothing in `package.json`, a workflow, or another script references

No file in `scripts/checks/` is wholly unreferenced. Ranking by weakest reference, as read from `git grep -F <basename>`:

| File | Lines | Who references it | Note |
|---|---|---|---|
| `check-stable-source.mjs` | 206 | `scripts/release/{bump,preflight,status,verify,wait,withdraw}.mjs`, `.claude/hooks/release-cut-guard.mjs`, `.claude/skills/cairn-releasing/SKILL.md`, 3 unit tests | Not in `package.json` or any workflow; a release-process check, not a CI check. Not dead |
| `check-tellgrader.mjs` | 108 | `docs-gate.mjs`, `docs-gate.test.ts`, `gate-tier.test.ts`, gate-table `extraCommands` | No `package.json` script; reached only through the docs gate. Not dead |
| `check-skill-budget.mjs` | 334 | `check:package` command, `check-visuals.mjs` (comment), 2 tests | Reached only through `check:package`. Not dead |
| `tool-check-ids.mjs` | 44 | only `check-symbols.mjs` | Helper data module, no own test |
| `check-symbols-allowlist.mjs` | 77 | `check-symbols.mjs`, 2 tests | Data module |
| `check-definitions.mjs` | 37 | `package.json`, gate-table, 2 tests | Not dead, but not in any workflow or docs-gate |

Dead-reference findings in comments (not dead files): `scripts/walk-files.mjs` names `check-arm-indexes.mjs` as a user; no such file exists in the tree.

### 2b. Shared helper modules and who imports them

| Helper | Lines | Imported by (checks unless noted) |
|---|---|---|
| `scripts/repo-root.mjs` (`repoRoot`) | 16 | `check-admin-css-classes`, `check-chassis-boundary`, `check-cm-internals`, `check-custom-surface`, `check-editor-quotes`, `check-idioms`, `check-invisible-craft`, `check-leaks`, `check-public-scope`, `check-public-skill`, `check-self-use`, `check-skill-budget`, `check-snippets`, `check-surface-leaks`, `close-prebuilt`, `gate-tier` (16 in `scripts/checks`) |
| `scripts/walk-files.mjs` (`walk`) | 24 | `check-cm-internals`, `check-custom-surface`, `check-editor-quotes`, `check-idioms`, `check-self-use`, `check-snippets`, `check-surface-leaks` (7 checks) plus three build/lab scripts, per its header |
| `scripts/checks/dts-exports.mjs` | 36 | `check-surface`, `check-surface-leaks`, `check-options`, `check-tiers` (and `check-idioms` by name only) |
| `scripts/checks/check-surface.mjs` (exports `surfaceSubpaths`, `buildSurfaceModel`) | 385 | `check-self-use`, `check-surface-leaks`, `check-options`, `check-snippets`, `check-tiers` |
| `scripts/checks/normalize-signature.mjs` | 130 | `check-surface` |
| `scripts/checks/audit-gate.mjs` (`scopeReport`) | 28 | `check-admin-css-classes`, `check-invisible-craft` |
| `scripts/checks/docs-links.mjs` (`headingAnchors`) | 290 | `check-readiness` |
| `scripts/checks/check-version.mjs` (`unreleasedWindow`) | 251 | `check-consumers-must` (circular: `check-version` imports `isActionable` from `check-consumers-must`) |
| `scripts/checks/check-symbols-allowlist.mjs`, `tool-check-ids.mjs` | 77, 44 | `check-symbols` |
| `scripts/build/emit-definitions.mjs`, `scripts/build/emit-tool-conditions.mjs` | n/a | `check-definitions`, `check-tool-conditions` (builders reused as the generator in a drift check) |
| `scripts/lab/theme-fixture-copy.mjs` | 116 | `check-public-scope` |
| `scripts/checks/close-prebuilt.mjs` (`CLOSE_COMPONENTS`, `closeSteps`) | 230 | `gate-tier` (and the tests) |
| `scripts/test/component-rerun-triggers.mjs` | n/a | `gate-tier` |

## 3. Data files (allowlists, baselines, snapshots, budgets, term lists)

Under `scripts/gate/` there is no data file (only `README.md`, 193 lines, prose). All rows below are in `scripts/checks/`.

| Path | Entries / lines | Owning check | How updated |
|---|---|---|---|
| `scripts/checks/check-self-use-allowlist.json` | 72 entries, 77 lines | `check-self-use.mjs` | By hand (no write path in the script) |
| `scripts/checks/cm-internals-allowlist.json` | 8 writing-surface tokens, 1 chrome floor, 4 enumerated files; 14 lines | `check-cm-internals.mjs` | By hand |
| `scripts/checks/custom-surface-budget.json` | 2 trees (admin, showcase) each with budgets; 35 lines | `check-custom-surface.mjs` | By hand; ratchets toward zero |
| `scripts/checks/consumers-must-baseline.json` | 0 entries (`[]`), 1 line | `check-consumers-must.mjs` | `node scripts/checks/check-consumers-must.mjs --update` rewrites it |
| `scripts/checks/leak-terms.json` | 3 hashed ids, 4 email domains, 3 suffixes, 2 local parts; 10 lines | `check-leaks.mjs` | By hand |
| `scripts/checks/shipped-anchors.json` | 21 anchors, 26 lines; "append-only" note in the file | `check-readiness.mjs`; also read by Go test `tool/internal/health/fixes_test.go` and `tool.yml` path filter | By hand (append-only) |
| `scripts/checks/check-surface-leaks.json` | 42 leak entries, 256 lines | `check-surface-leaks.mjs` | By hand; the check also reports STALE entries |
| `scripts/checks/api-surface.md` | 318 lines, banner "GENERATED" | `check-surface.mjs` (snapshot); also read by `check-package-files.mjs`, skipped by `check-leaks.mjs` | Generated: `npm run check:surface -- --update` |
| `scripts/checks/public-scope.config.json` | 1 key, 2 roots; 6 lines | `check-public-scope.mjs`, `check-public-skill.mjs` (also `scripts/theme/check-rules.mjs`) | By hand |
| `scripts/checks/dev-fold-markers.txt` | 11 lines | No check script. Read by e2e.yml (grep steps at lines 76 and 125) and `src/tests/unit/dev-fold-markers.test.ts` | By hand |
| `scripts/checks/check-symbols-allowlist.mjs` | 77 lines, about 42 entries (a JS `Set`) | `check-symbols.mjs` | By hand |
| `scripts/checks/gate-table.json` | 335 lines; 6 section keys (see section 4) | `gate-tier.mjs` | By hand; `gate-tier.test.ts` pins parts of it against `test.yml` |
| Inline in code (not files) | `ALLOWLIST` in `check-readiness.mjs`; `WATCHES` in `check-tool-heuristics.mjs`; `CLOSE_COMPONENTS` in `close-prebuilt.mjs` (37); `CI_CHECKS` in `gate-tier.mjs` | respective checks | By hand |
| Test fixtures (not allowlists): `scripts/checks/fixtures/{consumers-must,idioms,shipped-anchors,stable-source}/` | 17 files, about 242 lines | tests; `consumers-must/cases.json` and `shipped-anchors.json` are also listed in gate-table `toolInputs` | By hand |

## 4. `scripts/gate/`

This folder is the release proving harness (credential smoke, sweep, clean-room runs, a release-body verdict). It has no relation to the static checks, names none of the 37 `check:*` scripts, and does not read `gate-table.json`. `package.json` has no script that runs it; `publish.yml` job `verdict` (line 337) runs `node scripts/gate/verdict.mjs`. `gate-table.json` names `scripts/gate/browser.mjs` once, as an e2e map prefix (it selects `gate-publish.spec.ts`).

| File | Lines | Job |
|---|---|---|
| `scripts/gate/README.md` | 193 | Documents the harness, its single entry `run-gate.sh`, run directory, lock and exit file |
| `scripts/gate/browser.mjs` | 697 | Drives the browser half (Playwright pages a person would click, admin publish), failing on any unrecognised page |
| `scripts/gate/fetch-check.mjs` | 230 | Pass bar: fetches the live address and requires the edit's unique marker |
| `scripts/gate/gate.mjs` | 257 | Entry run under an allowlisted env: the credential smoke and the sweep dispatch |
| `scripts/gate/grade.mjs` | 923 | Reads a finished run directory and writes `run-record.json` and `run-record.md` |
| `scripts/gate/mail.mjs` | 233 | JMAP mailbox reader that finds a sign-in message |
| `scripts/gate/record.mjs` | 390 | Writes and merges the `## Gate` table in the release body (Node built-ins only) |
| `scripts/gate/resolve.mjs` | 82 | Authoritative DNS lookup against the zone's own nameservers |
| `scripts/gate/run-gate.sh` | 395 | The one shell entry: sources secrets, makes a 0700 run dir, starts `gate.mjs` |
| `scripts/gate/scripted.mjs` | 418 | Plays the owner in an interactive `cairn new` through tmux |
| `scripts/gate/stand-in.mjs` | 392 | Plays the person at the browser, tailing `urls.log` |
| `scripts/gate/sweep.mjs` | 534 | Finds and (with `--apply`) deletes leftovers on the test accounts; proves token scopes |
| `scripts/gate/totp.mjs` | 58 | RFC 6238 TOTP over `node:crypto` for the machine-account sign-in |
| `scripts/gate/verdict.mjs` | 136 | Exits 0 only when the release body's `## Gate` table holds one pass row each for `naive`, `scripted`, `owner` |

**How a changed path picks its checks.** `scripts/checks/gate-table.json` has these top-level keys: `buckets` (docs, scripts, harness, toolTestdata, showcase, engine, exportSurface, each a list of path globs), `noCheck`, `unitSelectable`, `toolInputs`, `scriptsTestOnly`, `checks`, `extraCommands`, `e2e`, `protected`. `scripts/checks/gate-tier.mjs` takes `--range <base>..HEAD`, lists the diff's paths (`git diff --name-status`), and for each live (not `noCheck`) path computes its buckets with `pathBuckets` (a path can belong to several; a path in no bucket selects every check, "fail closed"). `selectChecks` then picks every label whose `checks[label]` list shares a bucket with the path; a check missing from `checks` is selected through the `engine` bucket if its command starts with `npm run package`, and otherwise runs on every diff. For a path under `scripts/` it also picks every check whose script closure (the script files named in the check's command plus their relative imports, via `scriptClosure`) contains the path, and selects all checks if no check reads the file and the path is only in the `scripts` bucket. `decideFastGate` (the `--fast` mode `fast-lane.mjs` calls) turns the labels into one chain: `npm run check:close -- <labels>` for labels in `CLOSE_COMPONENTS` (or bare `npm run check:close` if all are selected), then `npm run check` (always), then the `extraCommands` entries for selected labels (`check:definitions`, `check:tellgrader`, `check:vale-rules` run in parallel since they never touch `dist`), then `npm run check:docs-gate` when any path is in the `docs` bucket, then the unit tests (`vitest related` for the changed `src/` files, or the whole `unit` project on a deleted or unselectable path), and `make -C tool check` in parallel when a `tool/` path or a `toolInputs` path changed. A second line runs related component tests. `fast-lane.mjs` runs `npm run theme:lay-in` first, then each printed line through `bash -c`, a red line stopping later lines, and treats empty classifier output as a failure. The full gate (`gate-tier.mjs` default output) differs: `npm run package` unconditionally, the static checks, then whole node projects, component tests, create-cairn-site suite and an e2e subset chosen by `e2e.map`.

One `gate-table.json` entry (the `checks` map is `label -> bucket list`):

```json
"check:options": ["exportSurface", "docs", "engine"],
"check:snippets": ["docs", "engine"],
"check:tool-heuristics": ["engine"]
```

and an `extraCommands` entry (`label -> shell command`):

```json
"check:definitions": "node scripts/checks/check-definitions.mjs"
```

Observations from the code: the table lists 41 check labels (including four non-script ones: `npm --prefix examples/showcase run check`, `run check:cairn`, `run format:check`, `showcase:test:unit`); `check:docs-gate`, `check:close`, `check:theme` and `check:admin-css-classes` have no key; a docs-bucket change selects the docs checks twice (once as `check:close -- check:docs …` labels, once as the whole `check:docs-gate`).

## 5. How CI runs the checks

Workflows under `.github/workflows/` (10): `test.yml`, `e2e.yml`, `design.yml`, `tool-conditions.yml`, `publish.yml`, `setup-matrix.yml`, `catalog.yml`, `catalog-check.yml`, `tool.yml`, `tsgo.yml`. `.github/ci-green.json` lists `design`, `e2e`, `test` as expected on a pull request. Only `test.yml` runs most checks.

`test.yml` (name `test`; push to `main`/`rebuild` and pull requests, both ignoring `tool/**`) has one job, `test` (45-minute limit). Steps in order, with the package builds counted:

1. checkout, setup-node (24), setup-go.
2. `bounded-install` `npm ci`. Runs the `prepare` script, which is `npm run package && npm run theme:lay-in`. Build 1.
3. `npm run check`.
4. Playwright Chromium install.
5. `npm run package`. Build 2 (explicit, per the workflow comment).
6. `test:node-projects`, `test:component`, retry report, `test:emit`, `npm test -w packages/create-cairn-site`.
7. `npm run check:package`. Starts with `npm run package`. Build 3.
8. Direct `node` calls, no rebuild: `check-audit-pack`, `check-surface-leaks`, `check-surface`, `check-self-use`, `check-custom-surface`, `check-invisible-craft`, `check-admin-css-classes`; `npm run` calls without a build: `check:chassis-boundary`, `check:cm-internals`, `check:idioms`, `check:rulings-format`, `check:consumers-must`, `check:prose`, `check:version`, `check:dev-package`, `check:template`.
9. `bounded-install` `npm ci --prefix examples/showcase` (no root `prepare`, so no build), then `check-consumers`, the showcase `check`, `check:cairn`, `test:unit`, `format:check`.
10. `test:theme`, `check:theme -- --catalog`, `test:catalog`, `version-rise` (conditional), `check-public-skill`.
11. Vale install, then `npm run check:docs-gate`. It runs `npm run package` once unless `--prebuilt`; the workflow does not pass it. Build 4.
12. `check:tool-heuristics`, `check:comments`, diagnostics on failure.

**`npm run package` in one `test.yml` run: 4** (the `prepare` hook in `npm ci`, the explicit step, `check:package`, `check:docs-gate`). I searched `scripts/`, `src/tests`, `packages/`, the showcase `package.json` and the workflows for other `run package` or `svelte-package` callers and found none that `test.yml` reaches (the showcase `pretest:e2e` script runs a build, but `test.yml` runs no `test:e2e`).

Other workflows that run any check or build:

| Workflow | Jobs in order | Checks or builds it runs | `npm run package` runs |
|---|---|---|---|
| `design.yml` | `design` | `npm ci` (prepare), `npm run package`, `npm ci --prefix examples/showcase`, `check:public-tokens`, `test:reskin`, `test:theme-fixture`, styleguide e2e via `test:e2e` | 5 (prepare, explicit, `check:public-tokens`, `test:reskin` both start with the build, and `pretest:e2e` of the showcase) |
| `e2e.yml` | `e2e` | `npm ci` (prepare), showcase `build`, grep assertions using `dev-fold-markers.txt`, `test:e2e` | 2 on a normal run (prepare, `pretest:e2e`); 3 on a manual `update_snapshots` dispatch |
| `tool-conditions.yml` | `tool-conditions` | `npm ci`, `npm run check:tool-conditions` | 2 (prepare, the script's own build) |
| `publish.yml` | `release`, `ci-green`, `build` (needs `ci-green`), `publish`, `publish-dev`, `verdict`, `promote` | `build`: `npm ci`, `npm run check:package`; `verdict` runs `scripts/gate/verdict.mjs`; `ci-green` waits for check runs `test` and `e2e` | 2 in `build` |
| `setup-matrix.yml` | `matrix` (4 cases) | `npm ci`, `npm run package`, pack, `npm run check` and `npm run build` in a generated site | 2 per matrix case (8 if all 4 cases run) |
| `catalog.yml` | `publish` | `npm ci`, `npm run package`, catalog publish scripts | 2 |
| `tool.yml` | `run`, `check`, `release`, `publish-npm`, `publish-npm-dry-run` | `make -C tool check`, `npm test -w packages/create-cairn-site`, Vale; no `package` step found | not determined for `release` (not read in full) |
| `tsgo.yml` | `check-tsgo` | `npm ci`, svelte-check with TS 6 and TS 7 | 1 (prepare only) |
| `catalog-check.yml` | `reference-check` | `node scripts/catalog/reference-check.mjs` | 0 |

If `test.yml`, `e2e.yml` and `design.yml` all fire on one push (separate runners, no sharing of `dist`): 4 + 2 + 5 = 11 builds.

## 6. Repeated code across the check scripts

| Pattern | Defined separately in | Shared version that exists |
|---|---|---|
| Repo root from `import.meta.url` (`resolve(dirname(fileURLToPath(import.meta.url)), '../..')`) | 20 files: `check-admin-prose`, `check-audit-pack`, `check-stable-source`, `check-visuals`, `docs-gate`, `check-consumers-must`, `check-package-files`, `check-definitions`, `check-version`, `check-dev-package`, `check-readiness`, `check-tellgrader`, `check-rulings-format`, `check-tool-heuristics`, `check-tool-conditions`, `check-symbols`, `transcript-blocks`, `check-consumers`, `check-surface`, `docs-links` | `scripts/repo-root.mjs` `repoRoot`, used by 16 other files; its header says it is the "target for that convergence" |
| Run-as-main guard `process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)` | 37 files, each spelled inline (two variants: with and without `?? ''`) | none |
| Markdown walk `walkMarkdown(dir)` | `check-symbols.mjs:103`, `check-visuals.mjs:302`, `transcript-blocks.mjs:69`, `docs-links.mjs:34` (4-arg form) | `scripts/walk-files.mjs` `walk(dir, keep)` |
| Other recursive directory walks | `walk` in `check-audit-pack.mjs:98`, `walkExts` in `check-chassis-boundary.mjs:70`, `walkFiles` in `check-public-skill.mjs:379`, `walkFixtures` in `transcript-blocks.mjs:88`, `walkIfPresent` in `docs-links.mjs:49`; inline `readdirSync` recursion in `check-leaks.mjs:513`, `check-tellgrader.mjs:40`, `check-admin-prose.mjs:235`, `check-skill-budget.mjs:163` | `scripts/walk-files.mjs` (7 checks import it) |
| Read root `package.json` (`JSON.parse(readFileSync(resolve(ROOT, 'package.json'), 'utf8'))`) | `check-surface.mjs:29`, `check-package-files.mjs:506`, `check-dev-package.mjs:139`, `check-snippets.mjs:73`, `check-version.mjs:238`, `check-audit-pack.mjs` (dependency versions), `close-prebuilt.mjs:218`, `gate-tier.mjs:302` | none; `check-surface.mjs` exports `surfaceSubpaths` for the exports map and four checks import that |
| Read `package.json` `exports` | `surfaceSubpaths` in `check-surface.mjs`; `walkModuleGraph` in `check-package-files.mjs:270`; the `paths` map in `check-snippets.mjs:455` | `surfaceSubpaths` only |
| Load an allowlist or registry file with a missing-or-bad-JSON diagnostic | `loadAllowlist` `check-self-use.mjs`; `loadRegistry` `check-surface-leaks.mjs`; `readBaseline` `check-consumers-must.mjs`; `loadRegistry`/`readSkillPages` `check-public-skill.mjs`; inline `JSON.parse(readFileSync(...))` in `check-cm-internals.mjs:54` and `check-leaks.mjs:52`; shipped-anchors parse in `check-readiness.mjs` | none |
| Spawn a subprocess with inherited stdio and map status | `run` `check-consumers.mjs:44`, `run` `check-dev-package.mjs:156`, `runLeg` `fast-lane.mjs`, `runStep`/`buildDist` `close-prebuilt.mjs`, `spawnSync` loop in `docs-gate.mjs`, `spawnSync` in `check-stable-source.mjs:191`, `check-tellgrader.mjs`, `check-audit-pack.mjs` | none |
| TypeScript compiler API | `ts.createProgram` in `dts-exports.mjs:10` (shared by 4 checks); separate `ts.createSourceFile`/`ts.createProgram` in `check-snippets.mjs:250,334,512,516` | `dts-exports.mjs` |
| "Missing `dist`, run `npm run package` first" guard | `check-surface.mjs:196`, `check-readiness.mjs:266`, `scripts/build/emit-tool-conditions.mjs:55,75`; `check-skill-budget.mjs:315` skips with a notice instead of failing | none |
| Pass/fail line printing | each `main()` prints its own `check-<name>: OK (...)` and error list | none |
| Heading-slug/anchor computation | `headingAnchors` in `docs-links.mjs`, imported by `check-readiness.mjs`; whether `check-snippets`/`transcript-blocks` keep their own copy: not determined | `docs-links.mjs` |

### Conventions for exit codes and output

| Convention | Example file | Detail |
|---|---|---|
| A: `process.exitCode = 1` on failure, stdout `check-<name>: OK (<counts>)`, errors on stderr, labels written with a hyphen (`check-rulings-format: OK (N entries)`) | `scripts/checks/check-rulings-format.mjs` | The majority. `check-idioms.mjs` enforces it: `process.exit` is banned in `scripts/checks/*.mjs`, so a failing check sets `exitCode` and returns. Fixture `scripts/checks/fixtures/idioms/process-exit.mjs` pins the rule |
| B: a label with a colon, `check:<name> OK` / `check:<name> FAILED`, or `PASS`/`FAILED` | `scripts/checks/check-consumers.mjs` (`check:consumers OK`/`FAILED`); also `check-dev-package.mjs`, `check-comments.sh` (`exit 1`, `check:comments OK`), `check-chassis-boundary.mjs` (`chassis-boundary: PASS`) | Some others use the colon with a count, `check:options: OK (N option paths)`, `check:leaks: OK (...)`, `check:snippets: OK (...)`, `check:tiers: OK (...)` |
| C: audit-engine wrappers, exit code from the audit report (0, 1, and 2 for a crash) | `scripts/checks/check-invisible-craft.mjs` (`exitCodeFor(report)`, `process.exitCode = 2` on a thrown error); also `check-admin-css-classes.mjs`, `check-public-scope.mjs` (`publicScopeExitCode`) | Output from `formatReport` |
| D (runners, not checks): stdout is data, exit 2 for a bad flag | `scripts/checks/gate-tier.mjs` | Only the gate string on stdout; reasons to stderr; empty range or git failure prints nothing and exits non-zero |
| Runner aggregation | `scripts/checks/close-prebuilt.mjs`, `scripts/checks/docs-gate.mjs` | `close-prebuilt` runs every component after a failure, prints seconds per check and `check:close: OK (N check(s))`; `docs-gate` prints `check:docs-gate: OK (N check(s))` |

## 7. `src/tests/unit/check-*` files

All 28 import named functions from the script (`../../../scripts/checks/...`) and test them in process. None runs a `check-*` script as a subprocess. Two use `git` as a subprocess for their own reasons (`check-leaks.test.ts` runs `git ls-files`; `check-stable-source.test.ts` runs `git ls-files`). Of the non-`check-` named tests, only `gate-tier.test.ts` runs a script (the classifier, `gate-tier.mjs`) as a subprocess (`spawnSync(process.execPath, [SCRIPT, ...])`, line 802).

| Test file (lines) | Check it tests | Mode |
|---|---|---|
| `check-admin-prose.test.ts` (30) | `check-admin-prose.mjs` | imports `extractTsCopy`, `scan` |
| `check-chassis-boundary.test.ts` (68) | `check-chassis-boundary.mjs` | imports |
| `check-cm-internals.test.ts` (36) | `check-cm-internals.mjs` | imports `collectCmTokens`, `evaluate` |
| `check-consumers-must.test.ts` (47) | `check-consumers-must.mjs` | imports |
| `check-custom-surface.test.ts` (202) | `check-custom-surface.mjs` | imports |
| `check-dev-package.test.ts` (77) | `check-dev-package.mjs` | imports `checkVersionMatch`, `checkDistOnly`, `checkRepository` |
| `check-editor-quotes.test.ts` (237) | `check-editor-quotes.mjs` | imports |
| `check-idioms.test.ts` (290) | `check-idioms.mjs` | imports; reads fixtures in `scripts/checks/fixtures/idioms/` |
| `check-invisible-craft.test.ts` (46) | `check-invisible-craft.mjs` | imports `CSS_FILES`, `SCAN_SCOPE` |
| `check-leaks.test.ts` (499) | `check-leaks.mjs` | imports; `execFileSync('git', ['ls-files', ...])` |
| `check-options.test.ts` (328) | `check-options.mjs` | imports |
| `check-package-files.test.ts` (404) | `check-package-files.mjs` | imports |
| `check-public-scope.test.ts` (67) | `check-public-scope.mjs` | imports |
| `check-public-skill.test.ts` (303) | `check-public-skill.mjs` | imports |
| `check-readiness.test.ts` (291) | `check-readiness.mjs` | imports |
| `check-rulings-format.test.ts` (67) | `check-rulings-format.mjs` | imports |
| `check-self-use.test.ts` (239) | `check-self-use.mjs` | imports |
| `check-skill-budget.test.ts` (190) | `check-skill-budget.mjs` | imports; one test skipped without `dist` |
| `check-skill-form.test.ts` (88) | `check-skill-budget.mjs` (`SKILL_TREES`, `checkSkillForm`) | imports |
| `check-snippets.test.ts` (385) | `check-snippets.mjs` | imports |
| `check-stable-source.test.ts` (272) | `check-stable-source.mjs` | imports; `git ls-files` subprocess |
| `check-surface-leaks.test.ts` (304) | `check-surface-leaks.mjs` | imports (also `dts-exports.mjs`) |
| `check-surface.test.ts` (225) | `check-surface.mjs` | imports (also `dts-exports.mjs`) |
| `check-symbols.test.ts` (617) | `check-symbols.mjs` | imports (also `ALLOWLIST`) |
| `check-tiers.test.ts` (95) | `check-tiers.mjs` | imports `exportTiers` |
| `check-tool-heuristics.test.ts` (52) | `check-tool-heuristics.mjs` | imports `WATCHES`, `findBrokenWatches`; runs against the real repo |
| `check-version.test.ts` (208) | `check-version.mjs` | imports |
| `check-visuals.test.ts` (297) | `check-visuals.mjs` | imports |

Other unit tests that cover check-folder files: `docs-links.test.ts` (226), `transcript-blocks.test.ts` (471), `normalize-signature.test.ts` (66), `audit-gate.test.ts` (124), `docs-gate.test.ts` (93, only pins the step list), `fast-lane.test.ts` (54, imports; injects `classify` and `run` seams), `close-prebuilt.test.ts` (256), `close-ci-coverage.test.ts` (57, pins every `CLOSE_COMPONENTS` entry to a CI step or docs-gate check), `gate-tier.test.ts` (1,179). The eight checks not covered by their own named test, from the 34: `check-admin-css-classes` (shared helper tested via `audit-gate.test.ts`), `check-audit-pack`, `check-comments.sh`, `check-consumers`, `check-definitions` (builder tested in `scripts/build/emit-definitions.test.mjs`), `check-tellgrader` (only its argument list in `docs-gate.test.ts`), `check-tool-conditions` (no test found), and the new runners are covered. Count of check scripts with no own `check-<name>.test.ts`: 7.

## 8. Checks in practice outside `scripts/checks` and `scripts/gate`

Top-level folders of `scripts/` (tracked files / lines, including tests and fixtures; two loose files `repo-root.mjs` 16 and `walk-files.mjs` 24 lines):

| Folder | Files | Lines |
|---|---|---|
| `scripts/build` | 47 | 3,791 |
| `scripts/catalog` | 40 | 5,359 |
| `scripts/checks` | 73 | 12,899 |
| `scripts/ci` | 3 | 297 |
| `scripts/gate` | 14 | 4,938 |
| `scripts/lab` | 7 | 1,435 |
| `scripts/release` | 8 | 1,010 |
| `scripts/test` | 2 | 118 |
| `scripts/theme` | 121 | 8,053 |
| `scripts/` (loose) | 2 | 40 |

Scripts outside those two folders that exit nonzero to fail a build or gate:

| Path | Lines | How it gates |
|---|---|---|
| `scripts/theme/check.mjs` | 139 | `check:theme`; test.yml line 131; also `check-rules.mjs`, `check-render.mjs` under `scripts/theme/` |
| `scripts/build/emit-template-dir.mjs` | 242 | `check:template` (`--check` mode), test.yml line 109 |
| `scripts/build/build-guidance-hashes.mjs` | 90 | `--check` mode; called by `check-stable-source.mjs` |
| `scripts/build/emit-tool-conditions.mjs` | 92 | builder reused by `check-tool-conditions` |
| `scripts/build/bake-template.mjs` | 399 | throws if `dist/guidance/install.js` is missing; five exit-code sites; run by the template emitter |
| `scripts/catalog/version-rise.mjs` | 80 | test.yml line 142; in gate-table as `check:version-rise` extra command |
| `scripts/catalog/reference-check.mjs` | 497 | catalog-check.yml (scheduled), catalog.yml |
| `scripts/ci/assert-scaffold-origin.mjs` | 125 | CI assertion script (caller workflow not determined) |
| `scripts/ci/retries-notice.mjs`, `vitest-retry-reporter.mjs` | 297 for the folder | annotate retried tests; not a pass/fail gate |
| `scripts/lab/reskin-fixture.mjs` | 208 | `test:reskin`, design.yml |
| `scripts/lab/theme-fixture.mjs` | 423 | `test:theme-fixture`, design.yml |
| `scripts/release/preflight.mjs` (87), `verify.mjs` (253), `status.mjs` (121), `wait.mjs` (73), `bump.mjs` (129), `withdraw.mjs` (118), `notes.mjs` (58) | 839 | Release process; `preflight` and `bump` call `check-stable-source`/`check-version` |
| `scripts/test/contained.mjs` | 73 | wrapper for `test:component` |

## 9. `origin/foundation-3` against `origin/main`

`git diff --stat origin/main...origin/foundation-3 -- scripts package.json .github` (merge base is `604b4596d`, the same commit as `origin/main`, so the branch is a straight line of 11 commits ahead):

```
 scripts/build/bake-template.mjs                    |  3 +-
 scripts/build/bake-template.test.mjs               | 19 ++----
 scripts/build/emit-definitions.mjs                 | 25 +++++--
 scripts/build/emit-definitions.test.mjs            | 43 +++++++++++-
 scripts/build/setup-overlay/src/site/record.test.ts| 51 ++++++++++++++
 scripts/catalog/demo.mjs                           | 16 ++---
 scripts/catalog/demo.test.mjs                      | 13 ++--
 scripts/checks/check-definitions.mjs               |  6 +-
 scripts/checks/check-site-record-page.mjs          | 77 ++++++++++++++++++++++
 scripts/checks/docs-gate.mjs                       |  1 +
 scripts/checks/gate-table.json                     |  5 +-
 scripts/checks/tool-check-ids.mjs                  |  3 +-
 12 files changed, 221 insertions(+), 41 deletions(-)
```

| Change | Detail |
|---|---|
| New check script | `scripts/checks/check-site-record-page.mjs` (77 lines). Walks `schema/cairn-site-1.schema.json` properties as dotted paths and compares them with the field table in `docs/admin/site-record.md`. Exit convention A (`process.exitCode = 1`). It is added to `docs-gate.mjs` as component `check:site-record-page`. |
| `package.json` | Unchanged. There is no `check:site-record-page` script and no `gate-table.json` `checks` key for it, so the new check is reachable only through `check:docs-gate`. |
| `.github/` | Unchanged. |
| Changed check script | `check-definitions.mjs`: now fails when a generated file is absent (`existsSync`), and its OK line reads "4 schemas and 2 Go copies match definitions/" (was 3 schemas). |
| Changed helper | `tool-check-ids.mjs`: adds the id `config.site-record` (thirteen ids, was twelve). |
| Changed `docs-gate.mjs` | One new component line, `check:site-record-page`, between `check:tool-conditions` and `check:options`. |
| Changed `gate-table.json` | `toolInputs` gains `definitions/`, `templates/`, `scripts/build/setup-overlay/` (so a change there also runs the Go tool gate). |
| Changed build scripts | `emit-definitions.mjs` (+25), `bake-template.mjs`, `scripts/catalog/demo.mjs`, and their tests; new `scripts/build/setup-overlay/src/site/record.test.ts`. |
