# cairn-cms admin library: over-engineering and duplication read

Clone: `/var/home/glw907/.claude/jobs/392087ce/tmp/cairn-read` at `origin/main`. Read-only. Scope: `src/lib/admin`,
`admin-toolkit`, `reproductions`, `audit`, `guidance`, `design`, `public`, `admin-sources.css`.

Excluded by brief, not re-reported: the admin-toolkit/admin import cycle as a finding in itself, EditPage.svelte size,
the four naming collisions, and the CairnMediaLibrary split (ROADMAP P5). Finding 5 gives the fix for the cycle only.

Every "zero callers" claim covers this repo only: `src/lib`, `src/tests`, `examples/showcase`, `templates/waymark`,
`skills`. The brief bars reading other sites' checkouts, so a removal of a published name still needs the consumer
sites checked.

Ranked by maintainer gain.

---

## 1. One typed admin-context module would replace 15 hand-copied context reads and 7 hand-built CSRF headers

**Evidence**
- 9 copies of `getContext<(() => string) | undefined>(CSRF_CONTEXT_KEY)`: CsrfField.svelte:21, EditPage.svelte:576,
  MediaAltFillDialog.svelte:48, MediaBulkDeleteDialog.svelte:42, MediaHeroField.svelte:102,
  MediaInsertPopover.svelte:82, MediaOrphanTools.svelte:37, MediaReplaceDialog.svelte:76, MediaUploadDialog.svelte
  (import at :36).
- Every `postFormAction` caller writes its own `headers: { 'X-Cairn-CSRF': csrf?.() ?? '' }`: EditPage.svelte:596,
  MediaAltFillDialog.svelte:113, MediaBulkDeleteDialog.svelte:149, MediaOrphanTools.svelte:143 and :207,
  MediaReplaceDialog.svelte:247, and ShareLinkPanel.svelte.
- 6 copies of `getContext<string | undefined>(MEDIA_BASE_CONTEXT_KEY) ?? DEFAULT_MEDIA_BASE` followed by
  `publicPath(e.slug, e.hash, e.ext, mediaBase)`, each with the same "Only the reproductions module provides this key"
  comment: CairnMediaLibrary.svelte:593-599, MarkdownEditor.svelte:214-218, MediaHeroField.svelte:104-107,
  MediaPicker.svelte:68-70, EditPage.svelte:1447.
- Three context styles live side by side: `csrf-context.ts` and `media-base-context.ts` are 2-line raw-key files, and
  `topbar-context.ts` uses provide/use helpers.

**Fix.** Add one `admin-context.ts` with Svelte 5 `createContext` pairs (svelte ^5.57.1 ships it) for CSRF, media base,
and topbar. Add a `postAdminAction(url, body)` in `client-action.ts` that sets the CSRF header. Add a
`useMediaUrl()` that returns `(entry) => publicPath(...)`.

**Maintainer gain.** A change to the CSRF header name or the media URL scheme becomes a one-file edit instead of a
16-site sweep. A new media dialog cannot forget the header.

**Published surface:** no. `CsrfField` keeps its name and props.
**Size:** about 90 minutes.
**Confidence:** verified by grep (counts and sites).

---

## 2. Eight headless-mounted components carry a built-in trigger button that no caller renders

**Evidence**
- Seven components declare `trigger = true` with an `{#if trigger}` button branch: ComponentInsertDialog.svelte:91 and
  :320, DeleteDialog.svelte:42, EntryPicker.svelte:51, FragmentPicker.svelte:32 and :59, LinkPicker.svelte:25 and :41,
  RenameDialog.svelte:39, WebLinkDialog.svelte:24 and :60. MediaInsertPopover.svelte:78 and :331 has the same branch,
  defaulting to false.
- Every engine mount passes `trigger={false}`: EditPage.svelte:2665, 2673, 2674, 2677, 2687, 2737, 2822;
  ConceptList.svelte:522; FragmentPicker.svelte:68; LinkPicker.svelte:46; ReferenceField.svelte:104 and :124.
- Four of them also carry a `disabled` prop whose only job is to disable that dead button (ComponentInsertDialog:85,
  FragmentPicker:26, LinkPicker:19, WebLinkDialog:18). No caller passes `disabled`.
- `reproductions/stories/media.ts:66-76` records that the one story that used `trigger: true` was wrong for that
  reason ("rendered a visible 'Insert image' button that exists nowhere in `/admin`") and was changed.
- Two more optional props have no caller: `onapplied` on MediaAltFillDialog.svelte:42 and MediaReplaceDialog.svelte:70
  (mounted bare at CairnMediaLibrary.svelte:1238 and :1240), and `noMatchText` on EntryPicker. Only the four
  components' own tests use the default `trigger`, for example ComponentInsertDialog.test.ts:65 and later.

**Fix.** Drop `trigger`, `disabled`, `onapplied`, `noMatchText`, and the button branches. Make every one of these
components headless, opened by its exported `open()`. Point the component tests at `open()`.

**Maintainer gain.** One mounting model instead of two. About 10 props and 8 template branches go, along with the
docs that explain the `trigger={false}` dance ("Exported so a `trigger={false}` host can drive...", at
ComponentInsertDialog:206, DeleteDialog:67, and RenameDialog:50).

**Published surface:** no. None of these components is exported from a package subpath.
**Size:** about 75 minutes, most of it test updates.
**Confidence:** verified by grep and a call-site script.

---

## 3. About 15 dialogs hand-roll the same modal shell

**Evidence**
- About 18 `<dialog class="modal">` instances. Each has its own `open()` and `close()`, the same header row (an `h2`
  with `type-heading font-bold font-[family-name:var(--font-display)]` and a ghost "Close" ✕ button), and a backdrop
  form.
- The ✕ header pattern repeats in 15 files: CairnAdminShell, ComponentInsertDialog, ConceptList, DeleteDialog,
  EntryPicker, MarkdownHelpDialog, MediaBulkDeleteDialog, MediaInsertPopover, RenameDialog, ShortcutsDialog,
  TidyReview, WebLinkDialog, EditPage (2), MediaHeroField (2), and MediaOrphanTools (2).
- `resolveDialogOrigin` and `refocusDialogOrigin` are wired by hand in 7 files.
- ShortcutsDialog.svelte (37 lines) and MarkdownHelpDialog.svelte (52 lines) are near-identical shells around
  static content.

**Fix.** Add one internal `AdminDialog.svelte` (props: heading, `role` = dialog or alertdialog, optional backdrop;
exported `open(origin)` and `close()`; refocus built in), with the body as a snippet. `dialog-origin.ts` can stay as
two plain functions, which is its recorded choice. The component would call them.

**Maintainer gain.** A change to the dialog header, close affordance, or focus return lands once instead of 15 times.
This pairs with finding 2, since both reduce the dialogs to one shape.

**Published surface:** no.
**Size:** about 180 to 240 minutes.
**Confidence:** the counts are verified by grep. The gain is judgment, since each dialog's body varies and some have
footers.

---

## 4. ExpandableRow has no caller and survives check:self-use only through a gate loophole

**Evidence**
- `admin-toolkit/ExpandableRow.svelte` (247 lines) has zero callers in `src/lib`, `examples/showcase/src`, or
  `templates/waymark/src`. It appears only in its own test, in `scripts/checks/api-surface.md`, and in the skill docs
  (`skills/cairn-building-admin-screens/references/exemplar-list.md`, `custom-screen.md`, and the template copies).
- It is not in `check-self-use-allowlist.json`. It passes because `scripts/checks/check-self-use.mjs:78-101` blanks
  `/* */` comments and whole-line `//` comments but not HTML `<!-- -->` comments. The prose mention in
  `admin-toolkit/ToolbarDisclosure.svelte:11` (inside its `@component` block) therefore counts as a call site.
- FieldLabel also has zero engine callers, but it is honestly allowlisted (ledger `audit-admin-fieldlabel`).

**Fix.** First, make the gate blank `<!-- -->` spans, which takes about 15 minutes and would surface this and any
siblings. Then either remove ExpandableRow and its skill references, or allowlist it with a ledger line like
FieldLabel's.

**Maintainer gain.** The self-use gate becomes trustworthy, and 247 lines plus a test plus skill prose stop being
maintained for nobody.

**Published surface:** removal is yes, since `ExpandableRow` is exported from `@glw907/cairn-cms/admin-toolkit`. The
gate fix alone is no.
**Size:** about 45 minutes.
**Confidence:** verified by grep and by reading the gate's blanking code.

---

## 5. How to break the three upward toolkit-to-admin imports without moving any published path

The cycle itself is excluded as a finding. This is the fix.

**Evidence**
- `EmptyState` imports `admin/CairnLogo`. CairnLogo.svelte (28 lines) is unexported, and its importers are EmptyState,
  CairnAdminShell, ConfirmPage, LoginPage, `cairn-favicon.ts`, and `sveltekit/static-admin-page.ts`.
- `ListToolbar.svelte:124` imports `CheckIcon` and `SearchIcon` from `admin/admin-icons.ts`. That 34-line barrel says
  of itself that most components import Lucide directly and that it is "not strictly a more-than-one-consumer set".
  About 40 direct `@lucide/svelte/icons/*` imports exist against 9 barrel importers, and `PencilIcon` in the barrel
  has no consumer.
- `admin-toolkit/index.ts:44-53` re-exports `admin/MediaPicker.svelte`. MediaPicker depends on `media/*` and on
  `admin/media-base-context.ts`, and on nothing else under `admin/`.

**Fix.**
1. Move `CairnLogo.svelte` into `admin-toolkit/` (unexported, internal).
2. Delete `admin-icons.ts`, and import Lucide directly everywhere, including ListToolbar.
3. Move `MediaPicker.svelte` into `admin-toolkit/`. The context module from finding 1, or `media-base-context.ts`, goes
   with it.

`@glw907/cairn-cms/admin-toolkit` keeps exporting the same names. No ruling covers MediaPicker's location. The
nearby rulings `admin-toolkit-shell-only`, `mediaherofield-export`, and `mediainsertpopover-export` are all declines
about exports, not file placement.

**Maintainer gain.** The toolkit becomes a true lower layer, so a site-facing primitive can never pull in engine
internals. One icon-import convention instead of two.

**Published surface:** no.
**Size:** about 60 to 90 minutes.
**Confidence:** verified by grep.

---

## 6. `themeOverride` is a reproduction-only seam on a published component

**Evidence**
- `CairnAdminShell.svelte:62-67` declares `themeOverride`. Its only non-test caller is
  `reproductions/ReproContext.svelte:374`. The rest are tests (`admin-shell-theme-override.test.ts`,
  `markdown-editor-theme-polarity.test.ts`).
- The other reproduction seams use a context key that only `/reproductions` provides (MEDIA_BASE_CONTEXT_KEY).
  EditPage's `spellcheckOverride` (EditPage.svelte:124) is the same kind of seam on an internal component.

**Fix.** Provide the override through the admin context module from finding 1, read by the shell. Ruling
`cleanup-live-figures` keeps `/reproductions` itself, and this keeps it too.

**Maintainer gain.** The published shell's props describe only what a site uses, and one seam mechanism replaces two.

**Published surface:** yes, `CairnAdminShell`'s `themeOverride` prop (exported from `./admin`).
**Size:** about 45 minutes.
**Confidence:** verified by grep.

---

## 7. `previewMint` is an option no site sets

**Evidence**
- `CairnAdmin.svelte:52-59` and :98 declare `previewMint` and forward it to EditPage (:117-132), then to
  ShareLinkPanel (:26, `{#if previewMint}` at :174).
- The showcase (`+page.svelte:23`), the template, and the skill examples all mount
  `<CairnAdmin {data} {form} rendering={cairn.rendering} />`. Only the tests pass it
  (`edit-page-preview-share.test.ts:80`, `ShareLinkPanel.test.ts:11`).
- It is documented as an opt-out in `skills/cairn-extending-a-site/references/draft-preview.md:20` and the template
  copy.
- BACKLOG #114 records confusion from sharing a name with the `previewMint` action.
- Ruling `cleanup-unset-options` (retire, 2026-11-01): "Options and field kinds that no site sets are removed."

**Fix.** Remove the prop and its threading, and drop the skill sentence. The panel already depends on whether the
action is wired.

**Maintainer gain.** Three components lose a pass-through prop, and the name collision in BACKLOG #114 ends.

**Published surface:** yes, `CairnAdmin`'s `previewMint`. Check the consumer sites first.
**Size:** about 30 minutes.
**Confidence:** verified in this repo. Whether other sites set it is unchecked, per the brief.

---

## 8. PreviewBanner's `formatExpiry` is the same unset-option case

**Evidence**
- `public/PreviewBanner.svelte:65` and :67 declare `formatExpiry`. Both mounts (the showcase route and its e2e
  fixture) and the skill (`draft-preview.md:50`) pass only `preview`. Only `PreviewBanner.test.ts:130-137` passes it.

**Fix.** Remove it under `cleanup-unset-options`, keeping the fixed UTC default.

**Maintainer gain.** Small. One documented customization path and its test go.

**Published surface:** yes, `PreviewBanner`'s `formatExpiry` (exported from `./public`).
**Size:** about 15 minutes.
**Confidence:** verified in this repo. Other sites are unchecked.

---

## 9. audit is a dev-time linter shipped as a production dependency

**Evidence**
- `src/lib/audit` is 8,066 lines in 40 files with 47 test files. It ships the `cairn-audit` bin, which sites run as
  `check:cairn` (examples/showcase/package.json:22, templates/waymark/package.json:22).
- It is the sole user of the runtime dependency `culori` (`audit/contrast.ts`), which sits in the main package's
  `dependencies`. It also pulls in `svelte/compiler` (`audit/markup.ts`).
- The engine's own gates import `dist/audit`: check-admin-css-classes, check-invisible-craft, check-public-scope,
  check-public-skill, check-skill-budget, check-package-files, check-audit-pack, and update-admin-sheet-inventory.
- `@glw907/cairn-cms-dev` already took the `cairn-media-seed` bin under ruling `cleanup-hide-internals`.

**Fix.** Move the audit and its bin to `@glw907/cairn-cms-dev`. The engine gates would import it from the workspace
package.

**Maintainer gain.** A site's production install stops carrying culori and the linter, and the engine package's job
narrows to runtime.

**Published surface:** yes. The `cairn-audit` bin moves packages, so every site's devDependencies and `check:cairn`
script change.
**Size:** 180 minutes or more.
**Confidence:** the placement is verified. Whether the move is worth it is judgment. Read `audit-rule-advisory-first-tier`
and `cleanup-rendered-audit` first. Neither one decides the package placement.

---

## 10. `design/` is a one-file folder whose only consumer is the audit

**Evidence**
- `src/lib/design/grammar-tokens.ts` (35 lines) is imported only by `audit/rules/static/grammar-boundary.ts:13`,
  `audit/rules/static/type-scale.ts:21`, and `src/tests/unit/grammar-tokens.test.ts`.
- It is also referenced from `scripts/checks/gate-table.json`, a comment in `cairn-admin.css:36`, and
  `.claude/skills/cairn-following-admin-design/references/admin-design-system.md`.

**Fix.** Move it to `audit/grammar-tokens.ts` and update those three references.

**Maintainer gain.** One fewer top-level folder whose purpose a reader has to discover.

**Published surface:** no.
**Size:** about 15 minutes.
**Confidence:** verified by grep.

---

## 11. ShareLinkPanel duplicates `formatTimestamp`, without its zone guarantee

**Evidence**
- `admin/ShareLinkPanel.svelte:46-47` builds its own `Intl.DateTimeFormat('en-US', { dateStyle: 'medium',
  timeStyle: 'short' })` in the runtime's local zone.
- `admin-toolkit/format.ts:115-127` already exports the same shape and documents its "never the runtime's local zone"
  guarantee.
- This is the only other `Intl.DateTimeFormat` in scope.

**Fix.** Call `formatTimestamp(new Date(expiresAt).toISOString())`.

**Maintainer gain.** Small, but it removes the last date-format fork, and the expiry then reads in the same zone as
History.

**Published surface:** no.
**Size:** about 10 minutes.
**Confidence:** verified by grep.

---

## 12. The audit barrel re-exports eight names no outside module imports

**Evidence**
- `audit/index.ts` exports `compositeOver`, `readThemeCascade`, `calloutTints`, `contrastPairs`, `negatedClassNames`,
  `selectorClassNames`, `splitSelectorList`, and `SUPPRESSION_RULE_ID`.
- Each is used inside `audit/`, for example `splitSelectorList` in 8 rule files. None is imported through the barrel
  by `scripts/`, `src/tests`, or the rest of `src/lib`.

**Fix.** Drop the eight re-exports. Keep the functions.

**Maintainer gain.** Small. The barrel then states the audit's real interface to the gates.

**Published surface:** no. `audit` has no exports subpath.
**Size:** about 15 minutes.
**Confidence:** verified by grep.

---

## 13. History-narrating comments: about 60 sites, and no compat shims

**Count.** Marker counts in scope, excluding the dictionary file:

| Marker | Hits |
|---|---|
| "graduat*" | 24 |
| "retired" | 26 |
| "design arc 20xx" | 8 |
| "sweep finding" | 5 |
| "propagated from" | 4 |

A broader pattern gives 104 lines in 44 files, and a 1-in-5 sample is roughly half true narration. The rest are
domain uses, such as an orphan "no longer in storage", or audit rule text naming a retired class.

There are zero `@deprecated` tags, compat shims, or legacy aliases in scope (grep for
`@deprecated|back-compat|shim|legacy alias`).

**Three examples.**
- `admin-toolkit/ExpandableRow.svelte:1-75`: a 75-line `@component` block that recounts how the component "graduated
  from a consumer site's admin toolkit" and that "Two other candidates were refuted first".
- `admin-toolkit/index.ts` header: "merged here from the retired `admin-fields` subpath", and
  "TextInput/SelectInput/FieldRow retired". `list-toolbar.ts:1-7` and `pagination-window.ts:1-6` follow the same
  "graduated from a consumer site... Neither publishes ... any longer" pattern.
- `admin-toolkit/list-toolbar.ts`, `computeFacetLabel` doc: "The applied-pills row this once fed retired with the
  recomposition". `computeAppliedFilters` still returns `AppliedFilterPill[]`, though its only live use is feeding
  labels to `computeCountLine` (ListToolbar.svelte:169-171).

Also `reproductions/index.ts`, which cites "F-1 hybrid ruling, r4-rederivation section 7", and ConceptList.svelte:341
and ManageEditors.svelte:131 ("design arc 2026-07-15, propagated from ConceptList").

**Fix.** A comment sweep that keeps contract and failure-mode text, moves provenance to the rulings or git log, and
renames `AppliedFilterPill` to what it is (a label list).

**Maintainer gain.** It cuts reading cost on the toolkit, which is the surface site developers read most.

**Published surface:** no. `AppliedFilterPill` is not exported from the subpath.
**Size:** about 60 to 90 minutes.
**Confidence:** the counts are verified by grep. The share of true narration is a sampled estimate.

---

## Looked at and found sound

- **`admin/client-action.ts`**: fetch is centralized in `postFormAction` and `createRequestGuard`. The only other
  fetches are `client-ingest.ts:378` and the spellcheck worker. Its documented split from spellcheck's
  `arbitrateChecked` is deliberate.
- **`admin/admin-nav-icons.ts`**: a NavIcon allowlist with a distinct purpose, drift-pinned to `ADMIN_NAV_ICON_NAMES`
  by a test. It is not a second icon barrel.
- **`admin-toolkit/format.ts`**: one home for civil dates, timestamps, and nouns, used by History, Media, and
  ConceptList. Finding 11 is the only fork.
- **The toolkit's core primitives are really reused.** StatusChip has 16 call sites, Tooltip 21, EmptyState 8,
  AdminTable 6, and PageHeader 6. Pagination and ListToolbar have their engine callers. The pure helpers
  (`pagination-window.ts`, `list-toolbar.ts`) are unit-tested seams with live callers. ToolbarDisclosure is used twice
  inside ListToolbar.
- **Tooltip.svelte (488 lines)**: long, but mostly a WCAG 1.4.13 contract. It is one primitive with 21 uses and no
  duplicate elsewhere. Its `id` prop has no non-test caller, which is too small to report.
- **`public/index.ts`**: PreviewBanner plus a CairnHead re-export from `delivery`. CairnHead is not on `/delivery`'s
  surface, so ruling `cleanup-one-import-path` is not violated.
- **`admin-sources.css`**: `@source "."` plus a comment, doing exactly one job.
- **`admin/index.ts`**: three exports and a WATCH note.
- **`guidance/`**: the `cairn-guidance` bin (bin, check, install; about 1,066 lines), accepted by ruling
  `guidance-layer` and used by the templates, CI snippets, and build scripts. A legitimate shipped CLI.
- **`reproductions/`**: published at `/reproductions` and `/reproductions/manifest`, consumed by cairn.pub's editor
  docs, check-visuals, check-leaks, and tests. Kept by ruling `cleanup-live-figures`. Only its seams into published
  components are a finding (finding 6).
- **Field components** (FieldInput, ObjectGroupField, RepeatableField, ReferenceField): the props flagged by a
  call-site script were all passed in practice, through shorthand or snippets.
- **The CairnMediaLibrary split**: already planned in ROADMAP P5, so not re-reported.
