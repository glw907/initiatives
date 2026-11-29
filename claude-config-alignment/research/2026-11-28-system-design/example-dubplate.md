# How dubplate was planned: a read-only study

Repo: `~/Projects/dubplate`, default branch `master`, about 1,870 commits from 2026-08-30
(`cbfc3c4b`, "Scaffold musicbox: cloud-init, provisioning, ledgers") to 2026-11-28 (`11b26263`, merge of PR
#32). Commits per month: 82 in August, 992 in September, 366 in October, and 430 in November. Also read:
`~/Projects/initiatives/dubplate-server/` and `~/Projects/initiatives/cairn-dubplate-reshape/`. Nothing in
either repo was edited.

Notation: **Evidence** is quoted or cited. **Inference** marks a reading of the evidence that the evidence
does not state.

## 1. Where the requirements live

No single requirements document exists. Requirements are spread across at least eight homes:

| Home | What it holds | Date | Current? |
| --- | --- | --- | --- |
| `docs/specs/2026-09-01-organizer-design.md` (709 lines) | "high-level design, ratified in brainstorm 2026-09-01". The greenfield spec calls it "the governing architecture". | 2026-09-01 | Frozen. Corrected only by errata in later specs. |
| `docs/specs/2026-09-02-greenfield-server-build.md` (rev 2.1, 1,185 lines) | The launch bar (4 parts), the tree shape (lines 469-489), and the 17-rung ladder (lines 671-1047). | 2026-09-02 | Partly. Seven dated errata at the top (09-07 to 10-05). Part 3 of the launch bar (the shadow record) was struck on 10-05. The Process section was marked superseded on 2026-10-11. |
| `docs/specs/2026-08-30-go-rewrite-design.md` | The ease-of-setup goal: "Ease of setup by a stranger is a primary product goal" (Geoff, 2026-08-31). | 2026-08-30 | The goal survives. The design was superseded by greenfield within days. |
| `docs/specs/2026-09-25-group-scale-principles-design.md` (796 lines) | What dubplate is for, and what it refuses. | 2026-09-25 | Yes, through record 0007. |
| `docs/specs/2026-09-07-streamer-2-0-design.md` (1,184 lines) | The 0.8 scope and the forward-hook rule ("a hook is built by its first consumer"). | 2026-09-07 | Revised many times, then frozen. |
| `BACKLOG.md` | Open items with `#milestone:<name>`, the run order under "Milestones to 0.8" (lines 6-66), and later versions such as #94 (0.9 local client) and #95 (1.0 format ladder). | Living | Yes. Swept repeatedly, for example "swept 2026-11-20" and "swept 2026-11-23" tags. |
| `docs/decisions/0003`, `0005`, `0007`, `0008` | Build for 0.8, versions, refused features, and the album as the unit of a verdict. | Extracted 2026-11-23 | Yes, since record 0001 forbids editing them. |
| `IDEAS.md` | Uncommitted features and member requests. | Living | Yes. |
| Initiative specs in `~/Projects/initiatives/dubplate-server/specs/` | Round designs for cleanup (11-15), engine (11-16), structure, intake, and catalog architecture (11-17), and overnight (11-22). | Nov 2026 | Yes, as approved designs. |

**Who wrote them.** Claude drafted every spec. Geoff supplied the rulings, which the specs quote with dates.
For example, the go-rewrite design quotes "Ease of setup by a stranger is a primary product goal" (Geoff,
2026-08-31), and the structure design quotes "We're looking for the straightest line to correct" (Geoff,
2026-11-17).

**Kept current?** Only by errata until 2026-10-11. After that, the alignment spec
(`docs/specs/2026-10-11-dubplate-alignment-design.md`, ruling 5) made specs frozen: "Frozen specs keep their old
numbers; one old-to-new mapping table ... no errata sweep follows." The living homes are BACKLOG, STATUS, the
decision records, and CLAUDE.md. **Inference:** after 10-11, a reader must reconcile a frozen spec with the
living homes by hand. The catalog architecture design (11-17) shows the cost in its first question: "The spec
and the code disagree. The streamer design replaces the tracks. The intake code refuses only identical audio."

## 2. Where the architecture lives, and the 18 records

The architecture lives in three places:

1. **Up front, in prose.** The organizer spec (09-01) and greenfield's tree shape (09-02, lines 469-489):
   `engine/{matcher,musicbrainz,tag,tagio,store,pipeline,shadow}`, `ops`, `auth`, `streamer/navidrome`,
   `intake`, `reject`, `notify`, `serve`, and `web`. "The tree is a shape, not a lockfile."
2. **Cross-cutting conventions, written after the code.** These are the id type, table ownership, a
   `config.go` in each package, the clock, the doctor rows, the verbs, and the wire spellings. Most were
   written down between 2026-11-20 and 2026-11-24.
3. **The decision records**, `docs/decisions/0001` to `0018`, which bind every change (CLAUDE.md lines 6-11).

### The 18 records

All 18 are Accepted, and none is Superseded. Record 0019 is planned to supersede 0003 in the cleanup's task
10, harness-subsonic.

Records 0001 to 0015 were all created in one commit, `b4a66bea` on 2026-11-23, "Move binding rules into
decision records and shorten CLAUDE.md" (lean-pattern, PR #26). The same commit deleted
`docs/standing-rules.md` (149 lines). These 15 are an extraction of rulings that already existed. The ruling
dates below are the ones each record cites.

| # | Subject | Ruled | Record written | Before or after the code |
| --- | --- | --- | --- | --- |
| 0001 | Records are never edited, only superseded | 2026-11-23 | 2026-11-23 | Process rule, written with the folder |
| 0002 | Exemplary Go | 2026-09-02 (`cb3a5df`) | 2026-11-23 | Ruling came before the code; the record came after |
| 0003 | Build for 0.8 | 09-07, refined 09-12, re-keyed 09-25, replanned 10-05 | 2026-11-23 | Ruling came before most code; the record came after |
| 0004 | Current dependencies | 2026-10-04 | 2026-11-23 | After |
| 0005 | Versions | 2026-09-25 (`3b0c138`), replanned 10-05 | 2026-11-23 | After |
| 0006 | Words | 2026-09-08 and 09-24 (`68276d9`) | 2026-11-23 | After |
| 0007 | Refused features | 2026-09-25 (`cfd0962`) | 2026-11-23 | After |
| 0008 | The album is the unit of a verdict | 2026-08-31 (`006f2d4`) | 2026-11-23 | Ruling came before the code |
| 0009 | State under `/var/lib` | 2026-10-05 (`d1e93e9`) | 2026-11-23 | Ruling came with the code |
| 0010 | Configuration homes | 08-31, the 09-11 spec, and per package on 2026-11-20 (`8e92787`) | 2026-11-23 | The per-package rule came after the code, at structure-keys |
| 0011 | Table ownership | 2026-11-20 (`8e92787`) | 2026-11-23 | After: codified as a cleanup |
| 0012 | The id type | 2026-11-20 (structure-base) | 2026-11-23 | After: codified as a cleanup |
| 0013 | Health checks in the package that knows the fact | 2026-11-23 (PR #25, `12bab17`) | 2026-11-23 | After: codified as a cleanup |
| 0014 | The clock as `Now` | 2026-11-20 (`8e92787`) | 2026-11-23 | After |
| 0015 | Reject wording | 2026-08-31 (`006f2d4`) | 2026-11-23 | Ruling came before the code |
| 0016 | Verbs and sentinel text | 2026-11-24 (`288b1f30`, vocabulary) | 2026-11-24 | Same commit as the fix; months after the drift |
| 0017 | snake_case enums and foreign keys | 2026-11-24 (`2edc6a2d`, wire-contract) | 2026-11-24 | Same commit as the fix |
| 0018 | The doctor row contract | 2026-11-24 (`5a406f71`, server-boundaries) | 2026-11-24 | Same commit as the fix. It deleted `cmd/dubplate-server/doctorrows.go` (229 lines) and `doctorrows_store_test.go` (624 lines). |

**Summary.** Product rulings (0002, 0003, 0008, 0015) came before the code. Every structural convention
(0010 per package, and 0011 to 0018) came after the code, as the outcome of a cleanup. No record was written
before the code it governs.

## 3. How the order of work is held

The order has been held in four forms:

1. **2026-09-02 to 10-11: the rung ladder** in the greenfield spec, rungs 1 to 17, "numbered by dependency,
   not by schedule". The parallel-build spec (09-03) put it into lanes with a merge token. Its dependency
   recount found "Exactly half the ladder's sequencing is adjacency from authoring for one executor, not
   dependency" (41 hard, 19 soft, and 60 none, of 120 pairs).
2. **2026-10-11: "Path to 0.8"** in ROADMAP. "It is the only place a number means order, and it is rewritten
   when the order changes" (alignment spec, ruling 5).
3. **2026-11-15: rounds.** The cleanup round design: "The remaining work to 0.8 is regrouped into eight rounds,
   and the 17-rung ladder is retired from every live document." Geoff: "We don't need rungs anymore."
4. **2026-11-22 to now: "Milestones to 0.8"** in BACKLOG (`1531157a`, "Rewrite the Claude files and the backlog
   for building-from-specs"). "Milestones run one at a time in this order, and a later spec may regroup its
   tasks." The order is cleanup, engine, structure, intake, catalog, playback, queue, library, and launch. An
   "Old names" table maps the old rungs to milestones.

### Replans

There were eight, counting each change of order or scope. Changes to process alone are not counted.

| # | Date | What changed | Why (evidence) |
| --- | --- | --- | --- |
| 1 | 08-30 to 09-02 | Go rewrite, then greenfield | The refinement review found "recurring defect classes (`set -e` swallowed in pipelines, fail-open error paths ...)". Greenfield: "built fresh ... not an evolution of the current code." |
| 2 | 09-03 | Ladder split into parallel lanes | Throughput. Superseded 10-11. |
| 3 | 09-03 | Rung 1b inserted (the config registry) | "it changes rung 1's ratified config-core contract" |
| 4 | 09-11 and 09-12 | The configuration-homes spec re-cut how config is held | Recorded in record 0010's history. |
| 5 | 10-05 | Rungs 12 to 16 replanned; Navidrome, the tunnel, and the shadow program deleted | "Geoff retired the incumbent stack ... Every Navidrome-facing surface is now code built to be deleted." |
| 6 | 10-11 | Alignment: names replace numbers; rung 7 (intake) runs after 14a | Process change; ruling 2 moved intake. |
| 7 | 11-15 to 11-17 | Eight rounds; cleanup, engine, and structure inserted ahead of intake | The 2026-11-10 whole-repo review found the gate took "36% of `admin-api-1`'s wall clock" and "three bugs and a long list of cuts". Structure came from Geoff's 11-16 "now is the time to make sure all the code is clean". |
| 8 | 11-23 | Ten-task architecture cleanup inserted before intake-2 | The 49-reader architecture read. Geoff: "Since agents tend to follow code around them, I want to make sure that dubplate's code is squeaky clean." |

## 4. Out-of-order work, redone designs, and cleanup restructurings

| Case | What was built | What changed | Reason | Rework |
| --- | --- | --- | --- | --- |
| A. Go rewrite to greenfield | A shell box layer (08-30), then the Go rewrite's packages (08-30/31) | Greenfield restarted the tree; the pre-pivot `cmd`, `internal`, and `web` moved to `_salvage/`, which structure-base deleted on 2026-11-20 | Defect classes in the shell layer, then a ruling to build fresh | 2 restarts in 4 days |
| B. Shadow and Navidrome | Rung 4 (shadow, 1,854-line spec), rung 12 slices (the Navidrome driver and SSO), and the forward-auth front in `serve` | Deleted on 10-05 by navidrome-removal: FrontExemption, SetFallthrough, the driver header, `internal/engine/shadow`, its config class and keys, and the streamer config rows. Migration 0003 edited in place "by a one-time exception". | A product ruling: the incumbent stack retired. The 10-05 reads found "three such pieces in `internal/serve` with no production caller". | 1 deletion pass plus a document pass over 5 specs, CLAUDE.md, ROADMAP, the runbook, STATUS, and HISTORY |
| C. Rungs 12 to 16 replan | Same as B | Scope cut to the built-in streamer | Same as B | Counted in B |
| D. The process reshapes | Lanes, a registry, a conductor, errata ledgers, and about 58 "conductor ruling" rows (09-03 to 09-25) | Removed 10-11 (alignment); rungs retired 11-15; moved to building-from-specs 11-22 (reshape, PRs #20 to #22) | Overhead: the old Process section held "plan staleness was the review rounds' dominant defect class" | 3 process migrations, one spec each |
| E. structure-base, structure-keys, structure-doctor | Settings declared in `cmd`; health checks in `cmd/dubplate-server/doctorrows.go`; ids parsed several ways; `internal/engine/store` | Settings moved into each owning package (PR #19), 11 health checks moved (PR #25), `internal/id` added, and the store moved (PR #18) | Structure design, 11-17: "Today each of those additions goes into the command folder, because that is where the examples are." | 3 tasks, 1,090 minutes planned |
| F. The doctor-row redesign | Structure (11-17) rejected "a doctor package, a shared row type" as an anti-goal, and structure-doctor moved checks with their per-package shapes | Six days later, the read found "Doctor rows in nine shapes, with no shared contract", and server-boundaries built one `doctor.Row` (record 0018) | The 11-17 design chose not to add the layer; the 11-23 read judged that wrong | 1 redone design, 2 moves of the same code in 7 days |
| G. complexity-cleanup (PR #27) | 12 functions over gocognit 30, from the rungs | 10 split; `commitVerdict` and `walkZIP` deferred to intake-2's first task | The gocognit bar was added by lean-pattern the same day; "Given that new overly complex code can't happen is there any strong reason not to fix all the old instances now?" | 1 task, 200 minutes |
| H. The 10-task architecture cleanup | 633 findings (95 high), 37 repo-wide, and 241 deadcode functions | Ten tasks, 3,059 minutes; four merged (#28, #29, #30, #32), with #31 closed and redone as #32 | See the origin table below | 10 tasks; one already redone (#31) |
| I. intake-2 waiting | intake-1 landed; "A passing album waits in `matching` with no exit until `intake-2`'s match probe lands" (STATUS) | intake-2 waits behind cleanup, engine, structure, the reshape, lean-pattern, complexity, and the 10-task chain | Each cleanup was placed "Cleanup first" | Product work stalled since intake-1; the product has a dead-end state on `master` |

### Which earlier work created the architecture cleanup's problems

This table traces each cleanup problem to the earlier work that created it. The origins come from the read's
sites and the spec history. Each is an **inference** unless a quote is given.

| Problem (read section) | Likely origin |
| --- | --- |
| "Seam" names five types | Rung 5 (auth), rung 6b (ops), and rung 7 (intake). **Evidence of early detection:** the 09-25 6b-i read said "ops.go:140-165 Seam has no consumer" and routed "the remaining nits ... to the architecture cleanup pass". |
| Four "no valid session" sentinels; three Actor types | Rungs 5 (auth), 6b (ops), and 7/intake-1. Each package coined a copy at its boundary. |
| Setting readers in four shapes, homed in auth | Rung 5 put `Setting[T]` in auth. Structure-keys (11-20) moved the settings but not the reader type. |
| Kebab and snake enums | The read names the sources: "the kebab spellings are fixed in docs/specs/2026-09-11-configuration-homes-design.md and the copy-final spec". |
| Doctor rows in nine shapes; store reading other packages' tables | Each rung added a row in a new shape. Structure-doctor (11-23) moved them without a shared shape (case F). |
| "Rung" in operator output | The ladder's vocabulary was compiled into `config.ReservedClass.Rung`. |
| Process citations in comments ("rung 2, pass 2a, Task 5", "spec:1289") | Rung-era plans. The alignment spec (10-11) saw "roughly 40 process citations in shipped Go comments" and left them "a queued chore". |
| P1 test-only seams; P2 exports ahead of a caller (241 deadcode functions) | The forward-hook rule and its anti-rule "a hook is built by its first consumer" were in conflict. **Inference:** plans written for later consumers exported surface early. |
| A flat harness tree; two meanings of "oracle" | Rung 2 (corpus, beets oracle) then rung 12 slices (subsonic oracle): "split by history rather than by job". |

## 5. What would have caught each case earlier

| Case | What would have caught it | Confidence |
| --- | --- | --- |
| A. Go rewrite to greenfield | Little. The refinement charter (08-30) caught the shell defects within a day of the build. Choosing greenfield over the rewrite needed the organizer brainstorm of 09-01. **Inference:** a one-page "what is this for" before 08-30 might have skipped the rewrite step; nothing shows it would have. | Low; mostly learnable only by building |
| B/C. Shadow and Navidrome | A product question asked up front: "Do we keep an external streamer at 0.8?" The 10-05 ruling was a change of mind by Geoff, not a discovery in the code. **Inference:** asking earlier might have only moved the date. | Medium. The code built for deletion (rung 12 slices) was avoidable if the question had come first. |
| D. Process reshapes | Nothing in this repo; these followed workstation-wide process changes. | n/a |
| E. structure-* | A cross-cutting conventions document written with the greenfield tree (09-02): where a setting, table, id, and health check go, with a test. The structure design says the cause directly: examples in `cmd` were copied. | High |
| F. Doctor-row redesign | Running the cross-package read (11-23) before approving structure (11-17), or giving structure's anti-goals a reader that looks across packages. | High |
| G. complexity-cleanup | A complexity linter in the gate from the first rung. It was added on 11-23. | High |
| H. Architecture cleanup | (1) Repo-wide naming and boundary reads at each milestone; per-package reads alone missed the boundaries. The read: "Each package is carefully written on its own ... But the core vocabulary was coined again at each package boundary." (2) Fixing reads' findings in the pass that raised them, not routing them to a later cleanup (see the 09-25 Seam routing). (3) depguard and deadcode in the gate from the start. | High for vocabulary, sentinels, and wire spelling; medium for package splits such as `internal/member`, which only became visible once the roster grew |
| I. intake-2 waiting | Not a defect but a trade-off Geoff chose ("Cleanup first"). **Inference:** cases E to H together cost about 5,000 planned minutes ahead of intake-2, and most of that is in rows with "High" above. | n/a |

Some of this was only learnable by building. The exact package split (for example, auth holding the roster)
and the 9 doctor shapes showed only once several rungs had added code. The rules that would have stopped them
(one Actor type, one sentinel per fact, one row shape, one enum spelling) could have been set before rung 5.
**Inference:** each is a choice a conventions page could make before the second package needs it.

## 6. What works well and should be kept

- Dated, quoted rulings. Every spec quotes Geoff with a date, so a decision can be traced. Records 0002 to
  0015 could be extracted in one commit because the rulings were already dated.
- Decision records with a supersede-only rule (record 0001) and a gate check on each record's status.
- Approaches with rejected options in every spec. For example, complexity-cleanup rejects "One task per
  package. Ten pull requests, each paying CI's 46-minute median wait".
- "Nothing a member or an operator sees changes" as a stated non-goal, with byte-identical output checked
  in done items for structure-doctor, complexity-cleanup, and the reshape.
- Machine-checkable done items (grep counts, a coverage figure, `gate exit: 0`) and a "Failure, even if it
  works" section that tells the reviewer what to read for.
- Backlog sweeps inside each spec, with a verdict per item (fold, keep, reword, duplicate).
- Fresh-context architecture reads graded against a bar ("a system that an experienced developer would be
  proud of") and against the standard library rather than the plans. These found the problems; the gap was
  scope (per package) and routing (deferred).
- The removal rule from the 10-05 replan: "A removal reshapes what remains so it reads as if it had never
  had the removed part."
- A dependency analysis before ordering (09-03). It showed half the ladder's order was authoring habit.
- Minute estimates checked against actuals (complexity-cleanup scales from PR #25's "194 minutes actual").

## Caveats

- Spec authoring dates come from filenames. All 29 specs in `docs/specs` were first added on 2026-10-19 in
  `8c6be49c`, a bulk move, so git dates for them are not authoring dates.
- I did not read every rung spec or all 329 research files. The "origin" column in section 4 rests on the
  architecture read's sites, the 09-25 per-package reads, and spec dates. It does not come from blame on each
  line.
- I did not list `docs/archive/plans` (23 files) beyond counting them.
