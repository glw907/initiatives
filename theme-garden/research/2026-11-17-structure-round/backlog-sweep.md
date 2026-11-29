# Scoped backlog sweep for the five-round, 19-pass design

Read in the clone at `main` 604b4596d. Items #546 to #557 were read from `origin/foundation-3`. "V" means the mechanism was checked in the code. "I" means it was inferred from the item text. Ids #491 to #502 and #512 are used twice in the backlog (item #529 records this). For those, "a" is the first-run item (lines 9 to 451) and "b" is the second-run item (lines 1651 to 1708).

| # | Title | Mechanism checked | Verdict | Reason | Pass, fix shape, minutes |
|---|---|---|---|---|---|
| 64 | Admin icons hand-drawn with drifting strokes | V: MediaFigureControl has 4 `<svg>` and MediaHeroField has 6 (the item says seven); stroke 1.75 is hand-set at ReferenceField:85 and EditorToolbar:242 | reword | Still true, but the counts changed. The fix belongs to `admin-icons.ts` adoption in layers-2, which moves icons but does not redraw them | Replacement text: "MediaFigureControl (4), MediaHeroField (6), ReferenceField:85, and EditorToolbar:242 hand-draw SVGs with stroke 1.75 and ad hoc sizes; route them through admin-icons.ts." |
| 114 | (closed) | V: Done at BACKLOG.md:1418 | done | Already in `## Done` at line 1418, so not an open item | n/a |
| 211 | Tidy timeout and char cap mismatch | V: content-routes-context.ts:299 `DEFAULT_TIDY_TIMEOUT_MS = 30_000`; content-routes-tidy.ts:52 `MAX_TIDY_CHARS = 24_000` | keep | Behavior tuning. surface-1 renames the `tidy` option, but these constants are not in its rewrite | |
| 249 | (showcase/docs item) | I | keep | Touches docs prose that surface-1 edits only for renames | |
| 290, 294, 295 | Admin visual and copy nits | I | keep | Product polish outside any pass's rewritten lines | |
| 291 | e2e visual specs list two files only | V: e2e.yml:148 and :159 name only the admin-visual and site-visual specs | keep | gates-2 is runner work on workflows, but adding visual coverage is new scope | |
| 292 | Uncompiled class rule covers only Tailwind | V: HelpHome.svelte:411 `.card`, :749 `.kbd`; `audit/rules/static` holds only `no-uncompiled-class.ts` | keep | A new audit rule, not a restructure | |
| 293 | Settings save overwrites a concurrent change | V: content-routes-settings.ts:157 and nav-routes.ts:183 say "Saving again replaces their change"; no head check | keep | A behavior change (a conflict check), not a no-feature refactor | |
| 296 | ListToolbar fade uses base-200 | V: ListToolbar.svelte:514-529 `::after` `flex: 0 0 2rem` gradient | keep | layers-2 moves `admin-toolkit/**` without restyling it | |
| 297 | Admin form feedback gaps | V: FieldInput:252/:413 and EditPage:2083 call `warnLength` on input only; EmptyState.svelte:61 `min-h-[56vh]`; NavTree:102, Vocab:112; Save buttons show `aria-busy` with no text | keep | UX behavior across many components; no pass rewrites these lines | |
| 298 | ConceptList create error not announced | V: the polite region at ConceptList:359 carries only `liveError`; an `error` result after close sets `createNotice`, read only by the dialog (:240, :546-592). Commit 056db89e0 added the banner but no announcement | fold | editor-3 rewrites every `<dialog>` opener into one shell, and close-while-pending is that shell's contract | editor-3: the shared dialog shell routes a failed submit after close into the page live region, 25 |
| 303 | Audit rule ids and scopes duplicated | I: check-admin-css-classes.mjs:33 `RULE_IDS`; check-invisible-craft.mjs has its own scope | keep | Possible gates-1 fold, but only if gates-1 rewrites those two checks | Uncertain |
| 308 | (writer lives in dotfiles) | I | keep | The writer is in `~/.dotfiles`, so the item may belong in that repo's backlog | Uncertain |
| 310 | check-self-use test uses a removed name | V: check-self-use.test.ts:45-58 `removeOwnerIfNotLast` | keep | A test fixture, outside the gates-1 file list (`scripts/checks/**`) | |
| 311 | Surface-leak check reads aliasSymbol | I: check-surface-leaks.mjs:158 | keep | A check correctness bug; fold into gates-1 only if it rewrites that check | |
| 320 | Sign-in rate limiter swallows resolver throws | V: auth-routes.ts:52-53 documents the degrade-open; `signInRateLimited` (~:182-200) catches everything | keep | Inside errors-3's files, but the doc now records the swallow as deliberate, so changing it is a security decision, not error tidying | Uncertain; see below |
| 323 | Event names spelled four ways | V: content-routes-entry-write.ts:175, log/events.ts:55, events-list.ts:49, tool/internal/logs/events.go:45 (the item says :43) | fold | errors-2 already rewrites `log/events.ts` with `events-list.ts` | errors-2: one exported name table that the TS sites read, with the Go side noted, 30. Line cite :43 becomes :45 |
| 325 | Spellcheck worker bounds dictionary chunks itself | V: spellcheck-worker.ts:249 `boundDictionaryChunks`, used at :281 | keep | surface-4 rewrites `spellcheck.ts` and the dictionary option, not the worker | |
| 326 | normalize-signature has no union sort | I | keep | Check behavior; fold to gates-1 only if it rewrites that script | |
| 333 | Node version pin in e2e | V: e2e.yml:29 `node-version: 24` | keep | A decision hold, not mechanical | |
| 370 | close-prebuilt check runs without the env | V: close-prebuilt.mjs:35 runs `npm run check`; `runStep` (~:212) sets only `PATH` | fold | gates-1 owns package.json scripts and the runner steps | gates-1: pass the step env through `runStep`, 15 |
| 406 | Symbol check misses setup-overlay paths | V: check-symbols.mjs:609 `pathExists` never resolves `scripts/build/setup-overlay` | fold | Lives in `scripts/checks/**`, gates-1's runner-class files | gates-1: add the overlay root to the resolver list, 15 |
| 418 | Sanitize runs before slug with an empty clobberPrefix | V: pipeline.ts:150 sanitize, :155 slug, :183 `clobberPrefix: ''` | keep | surface-1 adds only a migration guard in `pipeline.ts`, and the sanitize order is security-relevant render behavior | |
| 429 | Gate table has no plugins bucket | V: gate-table.json has no `plugins`; `test:emit` at :114 | fold | gates-1 rewrites the gate-table and runner layer | gates-1: add the bucket and map the plugin paths, 20 |
| 474 | Two wrap implementations | V: ui/newview/grid.go:63 `Wrap`, :71 `Balance`, against style/width.go:64 `WrapGreedy`, :72 `Wrap` | fold | gates-3 dedupes style, render, and newview | gates-3: newview calls the style wraps, 30 (needs one wrap behavior chosen) |
| 475 | Style and render duplicate helpers | V: partly done; style blocks now have production callers, and `verdictParts`, `fixBlock`, `indented`, `fitted` are gone. Open: layout.go:341 `atColumn` vs blocks.go:219 `atCol`; width.go:13 `widthNarrow=60` vs blocks.go:24 `oneColumnBelow=60`; tier carried twice (`ascii()` at blocks.go:210); detect_linux/darwin differ only in a comment; `LabelRow` has only the specimen as a caller; detect.go:54-59 | reword + fold | Half the item landed. The rest is exactly gates-3's dedupe | Replacement text lists only the open six points. gates-3: dedupe each one, 45 |
| 477 | Test comments cite plan criteria | V: "criterion N" remains in render body_test (41), golden_test (2), sanitize_test (9), status_test (4), width_test (1), and style/detect_test (3) | fold | Inside gates-3's packages | gates-3: rewrite the comments to state the behavior, 30 |
| 479 | Blocks render names unclamped | V: MarkRow (blocks.go:76-87) and the VerdictLine subject (:47-63) are unclamped; ErrorBlock (:195-206) now wraps | reword | The ErrorBlock half is fixed, and since the blocks now have callers, the "no output wrong yet" premise is gone. This is an output bug, so keep it out of the gates-3 refactor | Replacement text: "MarkRow and VerdictLine render the name and subject without clamping to width; both have production callers." |
| 483, 388, 378, 416, 526, 527, 531, 533, 535, 537, 538, 539, 541 | Showcase and template items | I | keep | Theme or content work in `templates/waymark/**` or `examples/showcase/**`; surface-1 touches those only for renames | |
| 485 | test:theme only in CI_CHECKS | V: gate-tier.mjs:122 lists it, gate-table.json extraCommands (:122-131) does not; fallback at gate-tier.mjs:425-428 | fold | gates-1 runner files | gates-1: one source of truth for `test:theme`, 15 |
| 489 | actionlint run through go run; mail built by hand | V: workflow-yaml.test.ts:471-473 `go run …actionlint@v1.7.12`; gate/mail.mjs:105 | keep | Test and tooling choices outside gates-1 and gates-2 lines | |
| 490 | readListItems flattens children to text | V: component-grammar.ts ~:273 `childrenToText` | keep | Render behavior; surface-2 rewrites `registry.ts` and `component-validate.ts`, not the grammar | |
| 491b, 492a, 492b, 493b, 495a, 498b | Theme and render items | I | keep | Outside pass files, or behavior changes | |
| 494a | statusTable indexed unchecked; --width beyond stderr | V: there is no statusTable in internal/render; it is doctor/result.go:95, indexed at :107 and json.go:106. `reportWidth` (report_terminal.go:53) returns `rf.width` unbounded, and errors_terminal.go:28 notes that `errorFlags` reads no `--width` | reword | The item names the wrong package | Replacement text: "doctor/result.go:95 statusTable is indexed by an unchecked Status (:107, json.go:106); reportWidth (cmd/cairn/report_terminal.go:53) passes --width through unbounded." Stays keep (a bug in auth-data Go; not folded into gates-4) |
| 494b | Loose list item `p` nesting | I | keep | Theme render bug | |
| 496a | hasHomePage copied into five routes | I | keep | Route files outside the surface pass lines | |
| 496b | Report pty tests wait on DNS | I | keep | Test-speed work, not in a pass's rewritten lines | |
| 497a | Sitemap lists a noindex home | I | keep | A delivery bug | |
| 497b | doctor exports a one-caller wrangler and origin API | V: `WranglerFacts` and `DoctorSchemaVersion` have no caller outside doctor; `ReadWranglerConfig`, `OriginFromVars`, `OriginFromEnv` are used only by cmd/cairn/doctor.go; `docsBaseAdmin` (doctor/report.go:9) duplicates render/layout.go:21 `docsBase` | fold | gates-4 is exactly unused exports across `tool/internal/**` | gates-4: unexport, derive the docs address from one const, 25 |
| 502a | (theme) | I | keep | Outside pass files | |
| 503 | Help wraps past 80 columns; three wording tells | I | fold | gates-5 rewrites `tool/cmd/cairn/**` | gates-5: wrap help to 80, fix the three wordings, 25 (needs a ruling that a help-text byte change is in scope) |
| 504 | Some errors lack a typed fix | V: `fixError` (messages.go:46) is the only fix carrier (`splitFix`, errors_terminal.go:50-58); `widthInvalidError` (:195) and `themeInvalidError` (:204) exist as typed builders | fold | gates-5's cmd/cairn files | gates-5: move the remaining imperative errors onto `fixed(...)`, 30 |
| 505 | Pass 3 gate and harness gotchas | I | keep | Mixed notes; no single pass owns them | |
| 506 | Colour rung ignores COLORTERM | V: style/detect.go:105 `colorprofile.Env([]string{"TERM=" + env.Term})` | keep | Changes painted output, so a behavior fix, not gates-3 layout | |
| 507 | sites vs auth list credential count | I | keep | Product copy and capture | |
| 508 | Terminal triple rebuilt five times; longDoctor says plain | V: `style.NewTheme(resolveGround(d, rf).dark, term.Profile, term.ASCII)` at errors_terminal.go:30, fang.go:80, lists_terminal.go:44 and :124, report_terminal.go:108; root.go:144 a sixth form | fold | gates-5 rewrites cmd/cairn | gates-5: one `terminalFor(d, rf, stream)` returning term, theme, width; fix `longDoctor`, 40 |
| 509 | Error block wraps before scrubbing; pty with --json | V: errors_terminal.go:20-31 wraps in `errorBlock` with no scrub step, and it gates only on `style.IsTerminal(stderr)`, not `--json` | fold | gates-5 files. Ordering the scrub before the wrap is a correctness point that the dedupe touches anyway | gates-5: scrub, then wrap, and plain under `--json`, 30 |
| 510 | adopt joins owner/name without an empty-owner check | V: adopt/adopt.go:94 `ProviderAccountName + "/" + RepoName` | keep | A bug in `tool/internal/adopt` (gates-4, auth-data); a behavior fix, not dead code | |
| 511 | Pass 3 formatting and coverage nits | V (partly): report_terminal.go lines 84 (118 cols), 102, and 121 exceed 100 | fold | gates-5 files | gates-5: reflow and add the coverage, 20 |
| 512a | (first-run item) | I | keep | Outside pass files | |
| 512b | auth set prints no newline after a piped prompt | I | fold | Lives in cmd/cairn/auth.go, gates-5 | gates-5: newline after the prompt when stdin is not a tty, 10 |
| 513 | Creds check prints a raw reason token | V: health/check_creds.go:144 `string(side.outcome.Reason)`, while `ReasonPhrase` exists at messages.go:287 | keep | An output bug in auth-data `internal/health`; a one-line fix, but behavior | |
| 515 | Three health strings outside Catalogue; invented example | V: messages.go:329 `detailEngineCurrent("<version>")`; health.go:169 panic detail and outcome.go:61 zone detail are literal | keep | Moving strings changes the golden surface, so it needs a ruling before gates-4 can take it | Uncertain |
| 516 | health.Report wire layer no production path marshals | V: report.go:14 `SchemaVersion` field, health.go:91 `reportSchemaVersion`, the Tier `MarshalJSON` at health.go:56; report.go:83 notes no MarshalJSON on Report | fold | gates-4 dead code in `tool/internal/**` | gates-4: drop the unused json layer or record a reader, 25 |
| 517 | health repeats builders and literals | V: identical `outcome(...)` builders at check_deploy.go:121, check_engine.go:69, check_publish.go:48; `DefaultBranch` exported for one caller (cmd/cairn/auth_check.go:168) | fold | gates-4 | gates-4: one shared builder, fix the garbled comments, 25 |
| 518 | logs exports an unset Limit and a fixed level | V: logs.go:31 `Limit` never set (cmd/cairn/logs.go:96); `FetchRecords` called with "error" at check_errors.go:85 only | fold | gates-4 | gates-4: drop `Limit`, fix the level, drop dead tags, 20 |
| 519 | record exports its opaque tail | V: `ExtraField` used outside record only in check_delegation_test.go; `ErrSetupTooNew` only in store/setup_test.go | fold | gates-4 test-only names | gates-4: unexport, spell the key through the const, 15 |
| 520 | adopt repeats setup.slug | V: adopt.go:251 `slugify` vs setup/names.go:37 `slug` | fold | gates-4 dead and duplicate code | gates-4: call one slug, copy zone fields structurally, 25 |
| 521 | Comments cite retired Node names | V: adopt.go:37, :229-230, adopt_test.go:224 and :252 | fold | gates-4 sweeps these files | gates-4: rewrite the comments, 10 |
| 522 | Changelog wording about pipe output | I | keep | A changelog fact, outside pass files | |
| 523 | Light health shots show four findings | I | keep | Visual capture work | |
| 524 | cmd/cairn test comments cite criteria; -update-help fails | V: "criterion N" in ack_test (3), auth_check_test (1), auth_test (3, e.g. :377), health_sweep_test (5), messages_test (8) | fold | gates-5 files | gates-5: rewrite the comments and fix the `-update-help` test, 30 |
| 540 | check-definitions returns early; `?? []` | V: check-definitions.mjs:19 early return; emit-definitions.mjs:28/:102, `?? []` at :53 and :60 | fold | Part (a) lives in `scripts/checks/**` (gates-1) | gates-1: report every problem before exit, 15. The emit half stays keep |
| 542 | NavTree copy says "Navigation" | V: NavTree:43/:146 "Navigation saved.", :174, :205 | keep | Product copy | |
| 543 | Shell crumbs decode inside $derived | V: CairnAdminShell.svelte:509 and :522 `decodeURIComponent` in `$derived.by` | keep | surface-3 rewrites props in that shell, not the crumbs; a throw-on-bad-URI fix is behavior | Uncertain fold to surface-3 |
| 544 | Shell test names drift | V: CairnAdminShell.test.ts:63-112 `navMenuLabel` | keep | Test naming; follows #542 | |
| 545 | NavTree header eyebrow says Settings | V: NavTree.svelte:138 | keep | Product copy | |
| 546 | cairn-site.json check moves into cairnManifest | V on foundation-3: showcase cairn.config.ts:31 imports it; src/lib/vite has no check on main | keep | Branch-only work; lands with foundation-3 | |
| 547 | Patterns for publicOrigin and emailFrom | I (cairnsite exists only on foundation-3) | keep | Branch-only | |
| 548 | Named JSON imports in showcase config | V on foundation-3: cairn.config.ts:31 default import | keep | Branch-only | |
| 549 | Doctor transcript recapture | I | keep | Capture work | |
| 550 | wireFix builds from condition text | V on foundation-3: doctor/json.go:136-143 | keep | Branch-only file; gates-4 runs on main | |
| 551 | Scaffold emits the address unescaped | V on foundation-3: substitute.go:309-321 concatenates `s.Address` into JSON | keep | A security-adjacent bug on the branch | |
| 552, 553, 555, 556 | Branch notes, port, showcase, skills doc | I | keep | Branch-only or docs | |
| 554 | %w wraps and schemaRoot | V on foundation-3: cairnsite.go:68-104 `%w` wraps | keep | Part 2 (`new_e2e_test.go`) would fold into gates-5 only once foundation-3 merges | Uncertain |
| 557 | scaffold and e2e test duplication | I | keep | Same as #554 part 2 | Uncertain |

## Folds by pass

- **errors-2:** #323 (30). Total 30 min.
- **editor-3:** #298 (25). Total 25 min.
- **gates-1:** #370 (15), #406 (15), #429 (20), #485 (15), #540a (15). Total 80 min.
- **gates-3:** #474 (30), #475 remainder (45), #477 (30). Total 105 min.
- **gates-4:** #497b (25), #516 (25), #517 (25), #518 (20), #519 (15), #520 (25), #521 (10). Total 145 min. Every one of these is inside `tool/internal/**`, gates-4's own files.
- **gates-5:** #503 (25), #504 (30), #508 (40), #509 (30), #511 (20), #512b (10), #524 (30). Total 185 min.

## Uncertain verdicts and what would settle them

- **#320:** Is the documented degrade-open in errors-3's remit? A ruling that errors-3 may change refusal behavior would make it a fold. Otherwise it stays keep.
- **#323:** Does errors-2 rename event names? A disclosed wire-vocabulary change needs Geoff's okay. Without one, fold only the TS table, not the Go side.
- **#474:** The two wraps differ (greedy vs balance). Choosing one behavior settles the fold.
- **#503:** Is a help-text byte change in scope for a no-feature pass? If not, keep.
- **#515:** A golden ruling on moving strings into Catalogue.
- **#303, #311, #326, #406:** These fold only if gates-1 rewrites those specific check scripts. The pass's file list (`scripts/checks/**`) says yes for #406; the others depend on the plan's task list.
- **#543:** A fold to surface-3 only if that pass edits the crumb derivation.
- **#554 and #557:** They become gates-5 folds only if foundation-3 merges first.
- **#308:** It may belong in the dotfiles backlog. Check where its writer script lives.
- **gates-3 path:** newview is at `tool/internal/ui/newview`, not `tool/internal/newview/**`. Correct the pass file list.
