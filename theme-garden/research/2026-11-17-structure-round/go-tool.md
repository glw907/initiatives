# Go tool read: `tool/` at origin/main 604b4596d

Clone: `/var/home/glw907/.claude/jobs/392087ce/tmp/cairn-read` (read-only, `git status` clean throughout).
Scratch: `/var/home/glw907/.claude/jobs/392087ce/tmp/go-scratch/`.

Legend: **[ran]** means a tool produced the result (command named). **[read]** means a judgment from reading the code.

## 0. Gates I ran

- [ran] `go build ./...`: passes. `go vet ./...`: passes. (Go 1.27.4 via Homebrew; module says go 1.26.7.)
- [ran] `GOFLAGS=-mod=mod go run golang.org/x/tools/cmd/deadcode@latest ./...` > `go-scratch/deadcode.txt` (69 lines), the same with `-test` > `deadcode-test.txt` (2 lines), and `./cmd/cairn` only > `deadcode-cairn.txt` (28 lines).
- `staticcheck` is not installed, so it was skipped. I ran neither `make -C tool check` nor the test suite.
- [ran] `go-scratch/exports/main.go` (built on `golang.org/x/tools/go/packages`) wrote `exports.tsv` and `pkglevel.tsv`, covering 673 package-level exported identifiers and the packages that select each one.

## 1. Package map

[ran] Counts come from `wc -l` over each package's `*.go` files, split into non-test files and `_test.go` files. Importers come from the `go list` and packages loader.

| Package | Non-test | Test | Job (one sentence) | Imported by |
|---|---|---|---|---|
| cmd/cairn | 5922 | 10704 | The cobra CLI: wiring, flags, printing. | (main) |
| cmd/copylist | 187 | 169 | Dev tool that writes `testdata/copy.golden.md` from every Catalogue. | (main) |
| cmd/mangen | 400 | 171 | Dev tool that generates man pages. | (main) |
| cmd/reference | 192 | 53 | Dev tool that generates the reference page. | (main) |
| cmd/specimen | 142 | 74 | Dev tool that paints every `style` block. | (main) |
| adopt | 266 | 514 | Discovers existing Workers to adopt as sites. | cmd/cairn |
| doctor | 3043 | 3887 | Offline checks of a site's checked-in config. | cmd/cairn, copylist, render |
| exe | 34 | 0 | Shared helper for the dev mains. | mangen, reference |
| health | 2550 | 4348 | Pure health checks over a record and clients. | cmd/cairn, copylist, render, render/fixtures |
| hygiene | 0 | 340 | Repo-wide source-rule tests only. | (tests) |
| logs | 442 | 634 | Workers Logs queries. | cmd/cairn, health, render |
| logx | 134 | 279 | Structured diagnostic log of the tool itself. | cmd/cairn |
| providers | 3101 | 3775 | Cloudflare and GitHub HTTP clients and transport. | 9 packages |
| record | 762 | 570 | Site record type and order-preserving JSON. | cmd/cairn, adopt, health, setup, agentview, store |
| render | 2994 | 4847 | Pure `Render(RenderInput) Frame` and the JSON payloads. | cmd/cairn |
| render/fixtures | 349 | 114 | Golden-sweep fixtures. | (tests only) |
| secrets | 568 | 1041 | Env-then-keyring credential seam. | cmd/cairn, setup, testharness/probe |
| setup | 4227 | 5240 | The `cairn new` runner (steps, approvals, watch). | cmd/cairn, copylist, reference, agentview, newview |
| setup/agentview | 470 | 380 | The agent lane's `setup.View`. | cmd/cairn |
| setup/childenv | 153 | 183 | Scrubbed env for git and npm children. | cmd/cairn, setup, loopback, scaffold |
| setup/loopback | 977 | 1533 | Local OAuth callback server. | cmd/cairn, setup, agentview, probe, newview |
| setup/scaffold | 1157 | 1298 | Template fetch, file substitution, commits. | cmd/cairn, setup, agentview, newview |
| spine | 837 | 1184 | Verdicts, states, conditions, codes, steps. | 8 packages |
| store | 721 | 1064 | The registry on disk. | cmd/cairn, adopt, newview |
| style | 806 | 1397 | Palette, width, marks, layout blocks, TTY detection. | cmd/cairn, specimen, render, newview |
| testharness (+browser, probe, reporte2e) | 951 | 1923 | End-to-end harness. | (tests and e2e mains) |
| ui/newview | 2484 | 2016 | The Bubble Tea installer view. | cmd/cairn, copylist |
| version | 44 | 42 | Build version. | cmd/cairn, providers |

- [ran] Packages imported by exactly one other package: `adopt`, `logx`, `render`, and `setup/agentview`, each imported only by cmd/cairn.
- [ran] The survey says `internal/cairnsite` is on main. It is not: `grep -rn cairnsite` on main returns nothing. It exists only on `origin/foundation-3` (`tool/internal/cairnsite/cairnsite.go`, +188 lines).
- [ran] Nothing outside `tool/` imports the module. A grep for `glw907/cairn-cms/tool` over the repo, excluding `tool/`, finds no Go importer, and everything sits under `internal/` anyway.
- [read] Cycle risk:
  - The `scaffold_test` external package (`internal/setup/scaffold/harness_test.go`) imports `setup`, which imports `scaffold`. This is legal, but scaffold's tests depend on its consumer.
  - newview imports `setup`, `loopback`, `scaffold`, `store`, and `providers`. [ran] It selects only data types from them: `scaffold.Theme` x7, `store.Entry` x2, `providers.Account` x2, `providers.Zone` x2, and `loopback.OpenTimeout`. That is benign.

## 2. Terminal layout duplication (`style`, `render`, `ui/newview`, `cmd/cairn`)

[ran] Production callers of the `style` blocks (`grep 'style\.(Table|ErrorBlock|...)'` outside tests):

- render calls `Title`, `MarkRow`, `ContinuationLine`, `FixLine`, `VerdictLine`, and `ContentWidth` (body_single.go, body_doctor.go, body_many.go, body_logs.go, status.go, layout.go:275).
- cmd/cairn calls `Table`, `ErrorBlock`, `ProgressLine`, `Title`, `MarkRow`, `ContinuationLine`, `FixLine`, and `VerdictLine` (auth_check_terminal.go:40-86, errors_terminal.go:74-78, lists_terminal.go:52-184, report_terminal.go:111).
- Only `LabelRow` is specimen-only (deadcode-cairn.txt:27).

So #475's opening claim is stale: the blocks now have real callers. The duplicates below remain. [read] Each row gives both sides.

| Job | `style` | Duplicate(s) |
|---|---|---|
| Lines at a column, each styled | `atCol` blocks.go:219 | `render.atColumn` layout.go:341 (same loop) |
| Wrap and place at a column | `Theme.column` blocks.go:214; `ContinuationLine` blocks.go:108 | `render.theme.indented` layout.go:317 (same body) |
| Hanging first line | inside `MarkRow` blocks.go:76 and `FixLine` blocks.go:116 | `render.hangingAt`/`hangingLines` layout.go:292/303 |
| Truncate with ellipsis | `Theme.truncate` blocks.go:229 (via `cutAt`) | `render.theme.fitted` body_many.go:278 plus `clamp` width.go:23 (loops over `ansi.Truncate`) |
| Glyph tier | `Theme.marks()` blocks.go:29; tier encoded as `widths == tableWide` blocks.go:210, palette.go:86-89 | `render.theme{style.Theme; marks}` palette.go:11-21 via `MarksFor(ascii)`; `newview.Glyphs`/`GlyphsFor` theme.go:91-106 (a renamed subset of `style.Marks`); cmd/cairn `view{t, style.MarksFor(...)}` lists_terminal.go:45 |
| Margin 2 | `margin=2` blocks.go:13 | `render.colIndent=2` body_single.go:15; `newview.ColMargin=2` grid.go:15; literal `2` at lists_terminal.go:133 |
| Name column 4 | `nameCol=4` blocks.go:15 | `colIndent+2` (body_single.go:182, body_doctor.go:123/125/173/174); `siteLead=4` body_many.go:28; `newview.ColList=4` grid.go:16; `errorTextCol=4` errors_terminal.go:15; `authCheckTextCol=4` auth_check_terminal.go:95; literal `4` lists_terminal.go:184 |
| Value column 20 | `valueCol=20` blocks.go:17 | `newview.ColValue = ColMargin+LabelWidth = 20` grid.go:17-18 |
| One-column threshold 60 | `oneColumnBelow=60` blocks.go:24 | `render.widthNarrow=60` width.go:13 |
| Label row | `LabelRow` blocks.go:92 (specimen only) | `newview.Grid.Cell` grid.go:139 |
| Mark row | `MarkRow` blocks.go:76 | `newview.Mark` grid.go:135 |
| Word wrap | `Theme.WrapGreedy`/`Wrap`/`wrap` width.go:64/72/96 (space-only break) | `newview.Wrap` grid.go:63 (`ansi.Wordwrap`+`Hardwrap`, hyphens swapped to U+2011); `newview.Balance` grid.go:71 has no `style` twin. #474 records the behavior gap. |
| Role table | `style.Role*` palette.go:15-36 | `newview.Role*` theme.go:15-26 are pure aliases; `installerInk` theme.go:84 plus `style.RoleInstallerText` (a WATCH at palette.go says to remove it) |
| Tally | | `render.sections.tally` layout.go:84 and `doctorSections.tally` body_doctor.go:73 (two in render) |
| Mark for a state | | `theme.mark` body_single.go:79, `siteMark` body_many.go:221, the switch in `fixEntry` body_many.go:749-759, and renderDoctor's choice in body_doctor.go:90-135 |
| Two tables | `style.Table` blocks.go:136 (cmd/cairn lists) | `render.tableBlock` body_many.go:400 (lipgloss/table) |

Measures differ on purpose, so I do not call them duplicates. `style.ContentWidth` caps at 120 (width.go:15-21), and `newview.Grid.ContentWidth` uses the window width minus 4, capped at 76 with a floor of 20 (grid.go:40-43).

**One home (proposal, [read]).** `internal/style` owns the grid and every primitive:

- Export the columns as `style.ColMargin`, `ColName`, and `ColValue`.
- Export `Theme.Marks()` in place of the separate `MarksFor(ascii)` carried beside it.
- Export `Theme.AtColumn`, `Theme.Column`, `Theme.Hanging`, `Theme.Truncate`, and `Theme.Balance`.
- Give the measure a named constant for the installer's 76.

render then drops `atColumn`, `indented`, `clamp`, `fitted`'s cut, the `marks` field, `colIndent`, `siteLead`, and `widthNarrow`. newview drops the Role aliases, `Glyphs` (keeping `Arrows` locally), the duplicate column constants, `Mark`, and `Wrap` once #474's behavior is chosen. cmd/cairn drops `errorTextCol` and `authCheckTextCol`. `Balance` moves to style on top of `WrapGreedy`.

Estimate: about 120 to 160 non-test lines removed (render ~45, newview ~35, cmd/cairn ~35, style detect files ~15), plus a similar amount of duplicate tests. The real gain is one place to change a column, a wrap, or a cut. Size: 90 to 120 minutes (Opus, since goldens must stay byte-identical).

Risk [read]: `fitted` sanitizes and then cuts with `ansi.Truncate`. `truncate` cuts with `cutAt` under the theme's width table. They can differ on an Ambiguous-width rune in the ASCII tier, so the merge has to prove the goldens unchanged.

## 3. Dead code

**[ran] deadcode `./...` without `-test`** (69 lines, all mains):

- Dead even with tests (`-test`, 2 lines): `internal/record/record.go:166` `Record.keyOrder` and `:167` `Record.extra`. Record satisfies `ordered` (record/fields.go:11), but its own marshal (marshal.go:16) reads `r.order` and `r.Extra` directly.
- Test-only, unreachable from any main. By package:
  - providers: `NameTaken` cloudflare_write.go:44; `RepoRoot`, `repoRootFrom`, `packageJSONName`, and `Corpus` corpus.go:23/33/49/68; `Probe.lookupA` probe.go:136; `SetDialRetryWait` transport.go:395 (swaps a package var at :354, used by health/check_creds_test.go:283)
  - setup: `sweepOnResume` approvals.go:536 (runner_test.go:706)
  - scaffold: `Scaffold` scaffold.go:64 (harness_test.go)
  - spine: `Codes` code.go:61 (cmd/reference also uses it), `Conditions` condition.go:75, `FromKind` kind.go:20, and `parseStep`, `terminalSteps`, `chapter3TerminalSteps`, and `chapter3ResumableSteps` step.go:73/80/86/92
  - The whole of `render/fixtures` (25 funcs) and `testharness`.
- Reached only from dev mains (copylist, reference, specimen), not from `cairn`. **Keep these**, because they feed `copy.golden.md` and the reference:
  - `doctor.Catalogue` check.go:32
  - `health.FixLines`/`appendFixLines` fixes.go:220/231
  - `health.Catalogue` messages.go:302
  - `setup.Catalogue` messages.go:301
  - `setup.Steps` recorded.go:37
  - `spine.Catalogue` catalogue.go:11
  - `spine.ReasonCodes` outcome.go:99
  - `newview.Catalogue` catalogue.go:212
  - `style.LabelRow` blocks.go:92

**[ran] Exported identifiers no other package uses** (package level, `pkglevel.tsv`). Method rows are excluded because interface calls are not counted.

- Of 673 identifiers:
  - 471 are used by another package
  - 70 are used outside their package only by tests
  - **129 are used only inside their own package**
  - 3 are used only by their own package's tests: `providers.NameTaken`, `scaffold.Scaffold`, and `spine.FromKind`
- The 129 by package: setup 42, newview 24, spine 16, providers 13, secrets 6, store 5, testharness 4, scaffold 4, doctor 3, loopback 3, health 2, agentview 2, fixtures 2, logs 1, exe 1, render 1.
- Worst ten:
  1. setup `Reason*` consts (failure.go:10-41)
  2. setup `Page*` consts and `Tab` (tab.go)
  3. setup `Tool`/`Owner`/`NPM`/`Provider` (steps.go)
  4. newview `Grid`, `Frame`, `Wrap`, `Mark`, `Balance` (grid.go)
  5. newview `Col*`/`LabelWidth`/`MaxMeasure` (grid.go:15-21)
  6. newview `Role*` aliases (theme.go:15-26)
  7. newview `MinWidth`/`MinRows`/`Fits` (toosmall.go)
  8. spine `Kind*` and `ParkCode`
  9. spine's ten `Condition*` consts
  10. `render.Frame` (render.go:165)
- Caveat: a type returned by an exported function (such as `render.Frame` or `newview.Grid`) is used implicitly, so unexporting it gives an exported func an unexported result. Judge those by hand.

## 4. Backlog items

| # | One sentence | Status | Evidence | Minutes |
|---|---|---|---|---|
| #474 | newview's `Wrap` breaks differently from `style.WrapGreedy` below a text's longest token. | Still true. | [read] grid.go:63 vs width.go:64-96. [read] At `MinWidth` 50, `ValueWidth` is 28, so the 1-27 band is reachable only on the TooSmall screen. | 30, after a ruling on which behavior wins |
| #475 | The `style` blocks have one caller and restate render's layout. | Partly done. Render and cmd/cairn now call the blocks; the duplicates in section 2 remain. | [ran] `detect_linux.go` and `detect_darwin.go` differ by one comment word (`diff`: "Linux" vs "macOS"). [read] The `stdout == nil` branch at detect.go:54-59 is still there. | 45 (folds into section 2) |
| #508 | cmd/cairn rebuilds the terminal/theme/width triple and carries three pre-parsers and false comments. | Partly done. | Theme rebuilds now number six, [ran]: errors_terminal.go:28-30, lists_terminal.go:44-45, :124-125, report_terminal.go:107-108, fang.go:80, root.go:143-144. [read] `errorFlags` errors_terminal.go:37 and `preParseFlags` ground.go:102 are the same function. The `rootFlagsOf` lists_terminal.go:18 claim is still true, `keyring*` deps.go:162-165 are filled with one `k`, `os.Environ()` is read at new_wire.go:63, new_agent.go:223, new_terminal.go:65, and permissions.go:100 calls `time.Now()`. [ran] The `probe-token` comments at env.go are gone, and root.go:38-41 is fixed. `longDoctor` messages.go:357-358 still says "--color, --theme, and --width are validated and then ignored". The main.go:141-145 comment still names auth check as the only `codedExit` caller, while grep finds five callers (auth_check.go:157, new_terminal.go:80/233/240, new_agent.go:253). | 120-180 |
| #516 | `health.Report` carries JSON tags, a schema version, and `Tier.MarshalJSON` that no production path marshals. | Still true. | [ran] The only production `json.Marshal` calls in health are inside `Tier.MarshalJSON` health.go:57 itself. `reportSchemaVersion` health.go:91 is set at :117. render/json.go:226-290 builds `sitePayload` with its own `siteSchemaVersion` json.go:22. | 20 |
| #518 | `logs` exports a `Query.Limit` nobody sets, a `FetchRecords` level that is always "error", and unread json tags. | Still true. | [ran] logs.go:29-30 and :336. The one caller passes `"error"` at health/check_errors.go:85. No production `Limit:`. | 20 |
| #519 | `record` exports `ExtraField`/`Extra` with no outside caller and hand-spells keys. | Still true. | [ran] No non-test use outside record. `ErrSetupTooNew` is matched only in store/setup_test.go:172,177. [read] record.go:118 uses `json.Marshal`, and marshal.go:15-23 repeats `marshalObject`. | 30 |
| #521 | Comments cite the retired Node CLI, and one cites a removed method. | Still true. | [ran] record.go:1,33,133,139; validate.go:10,20; adopt.go:37,229-230. There are 21 test-file hits. fixtures_test.go:14 still says `Options.Validate`. | 15 |

#524 (test-comment provenance in cmd/cairn) is placed with #508 by its own text.

## 5. `internal/setup` and `cmd/cairn` split: top five ([read] unless marked)

1. **The summary is rebuilt in the view.**
   - Evidence: `summaryOf` (cmd/cairn/new_agent.go:265) and `recordSummary` (new_terminal.go:177) rebuild `setup.Summary` from an Outline. They copy `(r *run) summaryOf` (setup/summary.go:77) and drop `ThemeDescription`, `SuffixReason`, and `ZoneChosen`.
   - Fix: a `setup.SummaryOf(Result)` gives one source, per ADR-0001's rule that "a view never re-derives".
   - Gain: a fourth field is added once.
   - Size: 20 minutes.
2. **Exit codes are cast into a verdict.**
   - Evidence: `newExitFor` (new_agent.go:257) maps `setup.Failure` to 1 or 2, then `codedExit(spine.Verdict(...))` casts an exit int to a `spine.Verdict` at four sites. The main.go:141-145 comment is false.
   - Fix: a `Failure.ExitCode()` in setup plus a `codedExit` that takes an int.
   - Size: 20 minutes.
3. **Environment reads bypass the injected env.**
   - Evidence: [ran] `os.Environ()` is read at new_wire.go:63, new_agent.go:223, and new_terminal.go:65, past `d.env`.
   - Fix: route all three through `d`.
   - Size: 15 minutes (part of #508).
4. **setup's surface is wider than its consumers.**
   - Evidence: [ran] 42 exports are used only inside setup, and `sweepOnResume` (approvals.go:536) is a test-only wrapper around `resumeSweep`.
   - Fix: unexport them. This is mechanical (Sonnet).
   - Size: 30 minutes.
5. **scaffold's tests couple to setup.**
   - Evidence: [ran] `scaffold_test` (harness_test.go) imports `setup`, and `scaffold.Scaffold` (scaffold.go:64) is exported only for that test.
   - Fix: move the harness test to `setup`, or test `Write` directly, and drop `Scaffold`.
   - Size: 15 minutes.

The split itself is sound. setup prints and prompts nothing, which runner.go:178-180's `Config` doc states. Its seven client interfaces (runner.go:28-114) are fakes' seams with real implementations behind them, and `View` has two implementations (newview's `terminalView`, new_terminal.go:255-288, and `agentview.View`).

## 6. Over-engineering (eight)

1. **`record.ordered` boilerplate.** [read] The interface (fields.go:11) has five types, each spelling out 4 methods (record.go:130-131, setup.go:104-106). [ran] `Record.keyOrder` and `Record.extra` are dead. Fix: drop Record from the interface. 15 minutes.
2. **Two seams for one glyph tier.** [read] render's `theme` wrapper carries `marks` beside a `style.Theme`, which already knows its tier. palette.go:11-21 and style palette.go:86-89 encode ASCII as `widths == tableWide`. Fix: one `Theme.Marks()`. Inside the section 2 work.
3. **Forwarding shims in newview.** [read] The `Role*` aliases (theme.go:15-26) and `Glyphs`/`GlyphsFor` (theme.go:91-106) only re-export `style`. Inside the section 2 work.
4. **Forwarding one-liners in render.** [read] `verdictLines` layout.go:274, `cell` :280, and `row` :285. 10 minutes.
5. **Test-only seams in providers and setup.**
   - [ran] `providers.SetDialRetryWait` transport.go:395 swaps a package var.
   - [ran] `providers.NameTaken`, plus the `Corpus` helpers in corpus.go.
   - [read] `newProgram` opts (new_terminal.go:111) and the four keyring fields filled with one `k` (deps.go:162-165).
   - 30 minutes.
6. **Unread wire layer in `health.Report`.** #516: the JSON layer exists, but no production marshal reads it. 20 minutes.
7. **Unset options in `logs`.** #518: `Query.Limit` is never set, and `FetchRecords` takes a `level` that is always "error". 20 minutes.
8. **Two pre-parsers that are one.** [read] `errorFlags` and `preParseFlags` are the same, and `rootFlagsOf` exists for one constructor (#508). Inside #508.

## 7. Collisions with work in flight

[ran] `git diff --stat origin/main...origin/foundation-3 -- tool` shows 33 files changed, +1081/-136. The merge base equals main HEAD 604b4596d. The changes:

- the new `internal/cairnsite` (+ definitions/features.json, kinds.json)
- doctor: check.go, check_origin.go, the new check_siterecord.go, report.go, result.go, and five goldens
- `render/body_doctor.go` (doctorFailRows, +7/-2 near :150) and render/testdata/json/doctor.json
- `cmd/cairn/messages.go` (longDoctor's check list, :345-349)
- `secrets/keyring_e2e.go`
- setup's runner_fakes_test.go and runner_test.go
- scaffold's scaffold.go, substitute.go (+159 churn), targets.go (`CairnConfig` becomes `SiteRecord: "cairn-site.json"`), and scaffold_test.go
- `testharness/case.go`
- `testdata/copy.golden.md`

**What depends on `substitute.go`** [ran]:

- `substitute()` is called from `scaffold.go:210` (`write`, first pass, behind the exported `Write` and `Scaffold`) and `:236` (`secondCommit`, behind `Finalize`).
- `editInstallation` is called from `scaffold.go:145` (`UpdateInstallation`).
- `githubApp` is used at `scaffold.go:120` (`NamesApp`). foundation-3 replaces it with `siteDeploy` and `cairnsite.Decode`.
- `Site.validate` is called by `Finalize` and `UpdateInstallation`.
- Outside scaffold, the `Site` type is built at `setup/watch.go:66-69`, and `Decline`/`Invite` are used by setup's tests and harness_test.go.
- Outside `tool/`, cmd/cairn reaches it through `scaffold.Finalize`, `NamesApp`, `InstallationMessage`, and `SettingsFile` (two to three sites each).
- doctor's `siteFacts` is a separate type, not a dependent.

| Proposal | Collides with foundation-3? | With `cairn add`? | With the substitute.go removal? |
|---|---|---|---|
| Section 2 layout home | Yes, lightly: body_doctor.go:150 sits beside the `colIndent+2` lines | No | No |
| #508 cmd/cairn split | Yes: messages.go longDoctor :345-358 | **Yes**: both add or move files in cmd/cairn; land one first | No |
| #474 wrap | No | No | No |
| #516, #518 | No | No | No |
| #519, #521 record | No (foundation-3 adds `cairnsite`, not record) | Maybe, if `add` writes record extras | No |
| setup unexports and summary/exit move | Test files only (runner_fakes_test.go) | **Yes**: `add` in setup may need exactly those exports | No |
| Dead code: `scaffold.Scaffold` and the scaffold harness | **Yes**: scaffold.go and scaffold_test.go change | No | **Yes**: the same file and harness |
| `doctor.Catalogue` | Keep it; foundation-3 edits check.go | No | No |

## 8. What a user of the binary sees

- **Visible:**
  - Fixing `longDoctor` changes `cairn doctor --help` and `copy.golden.md`, and it needs the byte-identity ruling.
  - Honoring `--width` in error blocks (errors_terminal.go:28) changes terminal output only.
  - Honoring `CAIRN_THEME` and `COLORFGBG` in the installer (new_terminal.go:86, #508) changes colors.
  - Section 5's item 1 (summary fields) could change a resumed run's summary in the agent lane. Whether it does depends on whether agentview prints those fields, which I have not verified.
  - The #474 wrap ruling changes the installer's line breaks, in practice only on TooSmall.
- **Invisible if the goldens stay byte-identical:**
  - section 2's dedup (the risk is the truncate merge)
  - every unexport
  - the dead-code removals
  - #516 (`--json` is built by `render/json.go`, untouched)
  - #518
  - #521
  - #519 (record.go:118 switching to `rawOf` changes on-disk bytes only for nameservers containing `<>&`, which do not occur)
- No proposal touches `cairn health --json` (render/json.go), any flag name, any command name, or any exit-code value.
