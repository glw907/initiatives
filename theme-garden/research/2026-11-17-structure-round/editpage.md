# EditPage.svelte state read

Clone: `/var/home/glw907/.claude/jobs/392087ce/tmp/cairn-read`, `origin/main` at `604b4596d`. All paths below are relative to that clone. All line numbers refer to `src/lib/admin/EditPage.svelte` unless another file is named.

Each section separates **Verified** (read in source or counted) from **Estimate** (my judgment). Line estimates for the modules are guesses.

## 1. Counts: verified, and where the survey is wrong

| Item | Survey | Verified | Note |
|---|---|---|---|
| Total lines | 2924 | 2924 | `wc -l` |
| Script block | (n/a) | 32 to 1608 (1577 lines) | `@component` doc comment 1 to 31; markup 1609 to 2860 (about 1250 lines, `{#key entryKey}` 1880 to 2860); `<style>` 2862 to 2924 |
| Import statements | (n/a) | 60 (33 to 98) | three come from extracted `.svelte.ts` modules: 93, 94, 95 |
| `$state` | 56 | **50 declarations** (49 `$state`, 1 `$state.raw`: `editor` 697) | A raw grep finds 57 because it also matches comment mentions at 572, 696, 748, 1224, 1225, 1272. The survey's 56 matches neither the grep nor the real count. |
| of which `bind:this` refs | (n/a) | 23 | listed below |
| of which real state | (n/a) | 27 | listed below |
| `$derived` / `$derived.by` | (n/a) | 65 | 5 are `.by`: status 1041, referenceBody 1320, flash 1332, politeMessage 1347, assertiveMessage 1353 |
| Effects | (n/a) | 14 (13 `$effect`, 1 `$effect.pre` at 1218) | |
| Functions | 38 | **39**: 38 named `function` declarations plus the `onEditSubmit` arrow SubmitFunction at 212 | inner arrows: onBeforeUnload 426, onWindowKeydown 431, onPageShow 512, onChange 1076, otherDescriptions 389 |
| Props | (n/a) | 7: `data, registry, render, icons, form, previewMint = true, spellcheckOverride` (132) | contexts: `useTopbar` 149, `CSRF_CONTEXT_KEY` 576, `MEDIA_BASE_CONTEXT_KEY` 1450 |

**The 23 `bind:this` refs:** editForm 336, publishButton 341 (bound twice, 1833 and 2609), errorBanner 364, discardDialog 529, tidyWorkingDialog 770, tidyNoopDialog 771, tidyMessageDialog 772, mediaPopover 824, detailsPanel 837, webLinkDialog 847, linkPicker 848, fragmentPicker 849, insertDialog 852, deleteDialog 854, actionsTrigger 857, renameDialog 858, helpDialog 860, shortcutsDialog 862, figureDialog 908, actionsMenu 1060, detailsTrigger 1088, detailsClose 1089, editorCard 1493.

**The 27 real state names:** body 173, saving 177, publishing 181, failedInPlace 186, failureNotice 190, signInHref 193, leaving 283, discarding 285, fieldsDirty 294, mode 537, previewHtml 538, previewFailed 540, device 546, chipMounted 645, editor 697 (raw), heroNeedsAlt 835, uploadedRecords 841, caretComponent 899, mediaAtCaret 904, editable 934, editReason 938, actionsOpen 1061, narrow 1071, detailsOpen 1087, removedLinks 1118, assertiveNonce 1377, diagnosticsCounts 1426.

**Non-reactive lets and consts that belong to clusters:** discardOrigin 531, pendingAdditions (Set) 574, csrf 576, seededKey 1217, lastAssertiveSubmit 1385, mediaBase 1450, editableArbiter 948, previewArbiter 1550, noopPlaceholders 807; constants SESSION_ENDED_NOTICE 194, ERROR_BANNER_ID 365, DICTIONARY_COMMIT_TIMEOUT_MS 579, CHIP_EXIT_WAIT_MS 644, deviceStorageKey 545, eyebrowClass 1594.

**The 14 effects:** 155 topbar portal registration; 425 window beforeunload, pageshow, and keydown (425 to 527, about 100 lines); 547 device localStorage read; 646 chipMounted exit timer; 773, 776, 779 the three tidy dialog `showModal` effects; 949 editable round-trip check (async, arbiter); 1072 narrow matchMedia; 1218 `$effect.pre` entry-key reset (RESET_BLOCK 1223 to 1268, RESET_EXEMPT 1292 to 1297); 1386 assertive nonce bump; 1494 editorCard keydown listener; 1551 debounced preview render (150 ms, arbiter).

## 2. Clusters

The "lines" column is an estimate of the script lines that would move, including their doc comments. "Reads" means state owned by another cluster. "Needs" means what the module would take from the component as a getter or callback.

| # | Proposed module | Owns (line) | Est. lines | Reads from other clusters | Needs from component | Cut |
|---|---|---|---|---|---|---|
| A | `edit-submit.svelte.ts` (submit lifecycle) | saving 177, publishing 181, failedInPlace 186, failureNotice 190, signInHref 193, SESSION_ENDED_NOTICE 194, resolveRedirect 199, onEditSubmit 212 to 269, onPublishClick 274, busy 279, leaving 283, discarding 285, onFormInvalid 349, pointAtRefusedField 373 to 404, ERROR_BANNER_ID 365 | 140 to 160 | B dirty, F commitPendingDictionary, K assertiveNonce (writes it), E mode, L detailsOpen | `applyAction`, `tick`, `flushSync`, refs editForm, errorBanner, editorCard, detailsPanel; editor grant | **Tangled** |
| B | stays with A, or `edit-draft.svelte.ts` | body 173, bodyBaseline 292, bodyDirty 293, fieldsDirty 294, dirty 295, saveState 296, publishActionable 301, saveFormAction 310, publishFormAction 311, publishGuardReason 317, publishGuardName 318, onFormInput 319, markFieldsDirty 331 | 40 | A failedInPlace | data, form | **Clean** as pure derivations; `body` has four writers (seed, `bind:value` 2279, removeBrokenLink 1124, reset 1226) |
| C | stays with A (leave guard) | beforeNavigate 410 to 421, the beforeunload and pageshow branches of effect 425 | 25 | B dirty, A busy, leaving, discarding | `beforeNavigate` must be registered synchronously during component init | Clean if the factory is called at init; the 425 effect must be split first |
| D | stays in shell (keyboard) | onWindowKeydown branch of 425, effect 1494, onEditorKeydown 1500, formatForKeydown 1527 | 140 | nearly every cluster: details, zen, shortcutsDialog, publish, mode, focus mode, save, webLinkDialog, format | refs | **Tangled hub** |
| E | `edit-preview.svelte.ts` | mode 537, previewHtml 538, previewFailed 540, deviceStorageKey 545, device 546, effect 547, setDevice 551, activeDevice 687, previewDoc 690, resolveLink 1434, resolveMediaTargets 1441, mediaBase 1450, resolveMedia 1451, resolveFragment 1464, setMode 1485, previewArbiter 1550, effect 1551 to 1587 | 80 to 100 | B body, M uploadedRecords | `render` prop, data, entryKey, mediaBase context, previewMint | **Mostly clean.** `mode` is also read by insertDisabled 763, onFormInvalid, pointAtRefusedField, and shortcuts; the module would expose it as a getter plus setMode |
| F | `dictionary-commit.ts` (plain TS) | pendingAdditions 574, csrf 576, DICTIONARY_COMMIT_TIMEOUT_MS 579, commitPendingDictionary 588 to 610 | 35 | none | csrf getter, conceptId and id | **Clean.** No runes; a plain `.ts` closure works |
| G | delete, not move (editor seams) | editor 697, bindEditorGrant 709, insert 721, replaceRange 726, selectRange 731, insertLink 734, getSelection 738, format 742, caretCoords 794, focus 797, insertImageFn 801, placeholders 800, noopPlaceholders 807, editorApi 816 to 821 | 70 now, about 25 after | none | `editor` must stay shell state, because three modules read it via `getEditor` | The forwarders are over-engineering (section 8) |
| H | `block-edit.svelte.ts` | caretComponent 899, editable 934, editReason 938, editableArbiter 948, effect 949, editableDef 923, editBlockReason 988, editBlockUnavailable 1003, editBlock 1008, hasComponents 866 | 90 | G editor, E insertDisabled | registry prop, insertDialog ref (the host calls `showModal`) | **Clean.** Same shape as figure-editor. caretComponent is shell-owned on purpose for figure-editor (`figure-editor.svelte.ts:9-13`); in this module it would be owned here |
| I | already `figure-editor.svelte.ts` | mediaAtCaret 904, figureDialog 908, factory 913, openFigure 1018, applyFigure 1024, unwrapFigureAction 1029 | 20 glue | | | Done; the rest is dialog glue |
| J | already `tidy-controller.svelte.ts` | factory 749, three dialog refs 770 to 772, three effects 773 to 781, tidyEnabled 786 | 25 glue | | | Done; the three effects could become one |
| K | `edit-notices.svelte.ts` | brokenLinks 1115, removedLinks 1118, visibleBrokenLinks 1119, removeBrokenLink 1120, needsAlt 1132, imageFields 1138, heroRows 1144, needsAltCount 1145, renderNotices 1151 to 1186, singularNoun 1193, deleteRefusedLinks 1197, deleteRefusedByInclusion 1201, formError 1206, redirectFlagList 1304, draftWarning 1311, referenceWarning 1316, referenceBody 1320, referenceNotice 1324, draftBody 1326, flash 1332, politeMessage 1347, assertiveMessage 1353, assertiveNonce 1377, assertiveNonceMark 1378, lastAssertiveSubmit 1385, effect 1386, assertiveAnnouncement 1393, fragmentIncludeCount 884, fragmentBlastRadiusLine 887; types 140 to 142 | 180 to 200 | B body, A failedInPlace | form, data, `page` and `building`; callbacks for the needs-alt row actions (selectRange, reveal details, `detailsPanel.focusHeroAlt`) | **Mostly clean.** The derivations are pure; the needs-alt row callbacks (1151 to 1186) reach into G and L and should be injected |
| L | stays in shell (layout and chrome) | detailsOpen 1087, openDetails 1090, closeDetails 1096, toggleDetails 1100, narrow 1071 and effect 1072, actionsOpen 1061, pickAction 1108, setZen 611 to 629, chipMounted 645 and effect 646, topbar effect 155, themeToggleFold 153, currentTheme 154, status 1041, pillAriaLabel 1052, segButtonClass 679, ftrToggleClass 684, prefs, spellcheck 561, offersSpellcheckToggle 566, eyebrowClass 1594, str 1589 | 120 | everything | refs; CM DOM reads | DOM-bound; stays |
| M | stays in shell (media session) | uploadedRecords 841, mediaLibrary 1470, mediaPopover 824, heroNeedsAlt 835 | 30 | | | Small. `uploadedRecords` feeds both preview (E) and the save payload |
| N | stays in shell, or tiny pure helpers | countedBody 1413, proseOnly 1399, wordCount 1420, wordLabel 1421 (word count; about 30 lines, a pure `word-count.ts` candidate); diagnosticsCounts 1426, issueCount 1427, issueLabel 1428; fragmentTitles 1478, completionSources 1483, fragmentPickerAvailable 872; titleField 1600, titleBounds 1603, draftField 1606, detailFields 1607 | 70 | B body | | Clean but small |

## 3. Couplings

**Verified couplings:**

1. **The window keydown effect (425 to 527)** reads or writes detailsOpen, prefs.zen, closeDetails, setZen, shortcutsDialog, busy, publishActionable, editForm, publishButton, mode and setMode, prefs.setFocusMode, toggleDetails, dirty, and data.isNew. The same effect also carries beforeunload (426) and pageshow (512), which reset saving, publishing, leaving, and discarding. To move the leave guard (C) or the submit flags (A), the effect must first be split into a keyboard effect and a lifecycle effect.
2. **The reveal-then-focus idiom.** `if (!detailsOpen) flushSync(() => (detailsOpen = true))` appears at 356 (onFormInvalid), 385 (pointAtRefusedField), and 1178 (needs-alt rows), and the unconditional form appears at 1093 (openDetails). The submit and notice clusters both depend on layout state. Inject one `revealDetails()` callback, with `openDetails` as its implementation.
3. **`mode`** is read by preview, insertDisabled 763 (and so by figure, tidy, and block edit), onFormInvalid, pointAtRefusedField, and shortcuts.
4. **`body`** has four writers (the seed, MarkdownEditor `bind:value` 2279, removeBrokenLink 1124, and the reset 1226). Three modules already read it through `getBody`.
5. **The reset block (1223 to 1268)** resets state from clusters A, B, E, G, H, K, L, and M. The reset-coverage gate (`src/tests/unit/edit-page-state-reset-coverage.test.ts:27-37`) parses fences per file. Every new module that owns `$state` needs its own `$effect.pre` reset with RESET_BLOCK and RESET_EXEMPT fences, and a COVERED_FILES entry. Both existing modules follow this shape (`tidy-controller.svelte.ts:61-96`, `figure-editor.svelte.ts:52-75`).
6. **The submit path writes the announcement nonce**: onEditSubmit bumps `assertiveNonce`, and the effect at 1386 bumps it again per `form` identity. If K owns the nonce, A needs a `bumpAnnouncement()` callback.
7. **`editor` (`$state.raw`)** must stay a shell variable, because tidy, figure, and the forwarders all read it through getters. Per `tidy-controller.svelte.ts:15-19`, passing it by value loses reactivity.
8. **Gates that pin source to this file:**
   - `scripts/checks/cm-internals-allowlist.json` enumerates `EditPage.svelte` for `.cm-` reads, and setZen (611 to 629) does those reads. Moving setZen into a module breaks `check:cm-internals`. `editor-preferences.svelte.ts:9-12` already records why the DOM half stayed in the shell.
   - Tailwind's `@source "../../src/lib/admin/**/*.{svelte,ts,js}"` (`scripts/build/admin-css.input.css:14`) also scans `.ts`, so class strings that move into an admin `.ts` module are still picked up.
   - `editor-boundary.test.ts` bars static value imports of `@codemirror` or `@lezer` in any admin `.ts` outside `DYNAMIC_ONLY`. New modules must import `EditorApi` as `import type` only, as the existing two do.
9. **`bind:this` refs cannot cross the getter seam** (`figure-editor.svelte.ts:34-36`), so `showModal`, `close`, and focus calls stay in the shell.

**Clean cuts:** F (dictionary), E (preview), H (block edit), and K's pure derivations. **Tangled:** A, which needs the 425 split plus callbacks into K and L, and D (keyboard), which should stay.

## 4. What stays in the component

**Verified:** the markup is about 1250 lines and the style about 63 lines. A script-only refactor cannot bring the file below roughly 1300 plus whatever script remains.

**Estimate:** the script keeps clusters D, L, M, N, the editor grant (G, trimmed), the I and J glue, the module wiring, the props, and a smaller reset block. That comes to about 650 to 800 script lines after A, E, F, H, and K move out and the G forwarders are deleted. The total file would then be about 2000 to 2100 lines. Going further means markup-side cuts: snippets or child components for the desk band (1615 to 1855, about 240 lines), the notices region (1881 to 2033, about 150), the bottom action bar plus zen chip (2593 to 2657, about 65), and the headless dialog stack (2663 to 2859, about 200). Those cuts touch the admin-visual baselines and the `_EditPageDesk.svelte` harness.

## 5. Already-extracted modules and the `.svelte.ts` pattern

**Verified:** the repo has three `.svelte.ts` files (`git ls-files 'src/lib/**/*.svelte.ts'`), and all three were extracted from EditPage: `editor-preferences.svelte.ts` (87 lines, five localStorage-backed toggles), `figure-editor.svelte.ts` (191), and `tidy-controller.svelte.ts` (311). The pattern is `createX(params)`, where every input is a getter. The getters exist because `data` is replaced on an entry hop and `$state.raw` loses reactivity by value. Each module owns its `$state` behind a getter-object return, carries its own entry-key `$effect.pre` reset with gate fences (`seededKey` starts undefined, so the first run only adopts the key), never touches a DOM ref, and exports `type X = ReturnType<typeof createX>`. The server side uses a different factory shape: `src/lib/sveltekit/content-routes.ts:62-77` builds a shared context once and merges per-domain sibling factories. That is a composition-root pattern for load and action functions, not for runes.

## 6. Tests

**Component and unit (Vitest), verified case counts.** These are `it(` and `test(` lines; `.each` rows expand further.

| File | Cases | Covers |
|---|---|---|
| `src/tests/component/EditPage.test.ts` (4030 lines) | 228 | preview 176 to 556, 636 to 713, 2875 to 2894; save and dirty 1364 to 1415; shortcuts and leave guard 1317 to 1686; beforeunload 1486; beforeNavigate 1515, 1548; notices 305 to 377, 786 to 1000, 2157 to 2200, 2287; details 1878 to 1960; overflow menu 1822 to 2030; entry-hop resets 2515 to 2777; discard and pageshow 2815, 2833; word count 2301 to 2340; issue count 2354; help and shortcuts 2368 to 2424; zen 2962; Edit block 3192; tidy host 3402; desk band 3676; phone desk 3760; first paint 3915; figure 3966 |
| `edit-page-save-failure.test.ts` | 23 | failure in place, session ended, focus return, pageshow, re-announce, refused field, dictionary (2 mentions) |
| `edit-page-preview-share.test.ts` | 11 | mostly ShareLinkPanel |
| `edit-page-publish-visibility.test.ts` | 10 | |
| `edit-page-v2-fields.test.ts` | 7 | |
| `edit-page-spellcheck-override.test.ts` | 5 | |
| `edit-page-field-hint.test.ts` | 4 | |
| `edit-page-advisories.test.ts` | 2 | |
| `editor-pref-isolation.test.ts` | 2 | |
| `EditPage-insert.test.ts` | 1 | |
| `src/tests/unit/edit-page-state-reset-coverage.test.ts` | 10 | source-parsing reset gate over 3 files |
| `src/tests/unit/editor-boundary.test.ts` | 7 | static CodeMirror import boundary |

Other files mount EditPage incidentally: CairnAdminShell.test.ts (100), ConceptList (57), MarkdownEditor (89), CairnAdmin (12), reproductions-stories (54), reproductions-containment (20), and reference-field (6). The harnesses are `_EditPageDesk.svelte`, `_CairnAdminShellDeskHarness.svelte`, and `_DeskChild.svelte`.

**Playwright e2e (`examples/showcase/e2e/`), verified `test(` counts, edit-screen specs only:** golden-path 13, refused-forms 11, preview 10, edit-save-failure 8 (dictionary commit at 207 and 256), media-library 8, csrf-origin 6, container-fields 5, fragments 4, keyboard-walk 3 (two are edit: 126, 169), media-hero 2, public-preview-tokens 2, and one each for gate-publish, publish-pending-word, spellcheck, tidy, media-figure, media-insert, media-slice, and cards-admin.

**admin-visual (`examples/showcase/e2e/admin-visual.spec.ts`), verified:** 4 plain edit-page shots (light 121, dark 132, 1440 at 150, 768 at 163); the zen light and dark pair looped over `WIDTH_BAR` (267, 281; about 10 shots if the bar has 5 widths, an estimate); 2 zen-toggle motion tests (496, 549); and an `edit-page` entry in the per-screen table at 607. In total that is about 17 edit-screen cases.

**Coverage gaps.** These are my reading of test names and greps, not runs:

- The `narrow` matchMedia effect (1072) is reached only through the phone-desk composition block (3817). No test flips the media query live.
- The `chipMounted` exit timer (646) is reached only through the zen cascade test near 3005.
- Topbar portal unregister on teardown (the 155 effect cleanup) has no named EditPage test. CairnAdminShell tests may cover it; I did not confirm.
- The dictionary commit is **not** a gap: `edit-save-failure.test.ts` and e2e `edit-save-failure.spec.ts:207,256` both cover it.
- Over the extraction, the strongest guards are the 228 component cases, which drive behavior through the DOM rather than through internals, plus the reset gate. New module files will have no unit tests of their own unless the round adds them. The existing two modules have none either (an inference: no `*tidy-controller*` or `*figure-editor*` test file turned up in the listings I read).

## 7. Size check of three other components (verified)

| File | Lines | Script end | `$state` | `$derived` | effects | functions | `bind:this` | Shape |
|---|---|---|---|---|---|---|---|---|
| `CairnMediaLibrary.svelte` | 1273 | 613 | 26 | 22 | 5 | 28 | 10 | grid, triage filters, selection, detail panel, delete and bulk dialogs; about 14 of the 26 are refs |
| `CairnAdminShell.svelte` | 1220 | 689 | 15 | 17 | 9 | 23 | 5 | nav, drawer, theme, command palette, publish-all, zen frame |
| `MarkdownEditor.svelte` | 1234 | 1227 | 2 | 0 | 6 | 14 | 1 | almost all script: the CodeMirror wrapper and the `EditorApi` grant; already split into the dynamic `editor-*.ts` modules |

`ROADMAP.md:167-168`: "**After the release:** P5, the `CairnMediaLibrary` split. It changes no page, and it needs its own designed pass against the `admin-visual` baseline and the e2e media suite."

## 8. Recommendation

**Smallest useful set: four new modules plus deletions.** Least tangled first:

1. **Delete before extracting** (no new file):
   - the G forwarders 721 to 803. Each wraps `editor?.x()`, and caretCoords, focus, and insertImageFn exist only to feed `editorApi` 816. Build `editorApi` inline from `editor`, or pass `editor` directly.
   - the three tidy `showModal` effects 773 to 781, merged into one;
   - the repeated `busy || (!dirty && !data.isNew)` at 1698, 1849, and 2623 (plus the guard at 505), as one `saveDisabled` derived;
   - the duplicated `onuploaded` lambda at 2516 and 2692, as one named function;
   - the reveal idiom at 356, 385, and 1178, routed through `openDetails`;
   - setMode 1485, a one-line forwarder.
2. **`dictionary-commit.ts`** (F, plain TS, about 35 lines). It has no state, so it needs no reset fence.
3. **`edit-preview.svelte.ts`** (E, about 90 lines). It owns mode, previewHtml, previewFailed, and device, carries its own reset fence, and joins COVERED_FILES.
4. **`block-edit.svelte.ts`** (H, about 90 lines). It mirrors figure-editor and owns caretComponent, editable, and editReason with a fence.
5. **`edit-notices.svelte.ts`** (K, about 190 lines). It owns removedLinks and assertiveNonce, plus the pure notice derivations. The needs-alt actions and a `revealDetails` callback are injected.
6. **Last, and optional: `edit-submit.svelte.ts`** (A with B and C, about 200 lines). Do it only after splitting the 425 effect into a keyboard part and a lifecycle part. It owns the submit flags, dirty tracking, and the leave guard, and it must be constructed synchronously at init so `beforeNavigate` registers. It is the most tangled cut. If the round wants low risk, stopping after step 5 is defensible.

**Leave in the shell:** keyboard (D), layout, chrome, zen, and details (L, pinned by the cm-internals allowlist), the refs, the media session (M), and the small feeds (N).

**Over-engineering and duplication flags:**

- the G forwarders 721 to 803;
- referenceNotice 1324, a one-line wrapper over referenceBody;
- the triple tidy effect 773 to 781;
- the duplicated Save and Publish buttons in the band (1831 to 1851) and the bottom bar (2607 to 2625);
- the check SVG inlined at 2408, 2417, 2432, 2441, 2454, and 2466 although a `moreCheck` snippet exists at 1996;
- the zen chip save text at 2643, which re-derives what `saveState` 296 already holds;
- the assertive-nonce idiom, which the comment at 1373 to 1376 says is hand-rolled on seven screens. A shared helper would be one home for it, but it reaches six other files, so it is a scope call for the round.

Do not split further than this: a module per cluster in L, M, or N would add getter plumbing larger than the code it moves.
