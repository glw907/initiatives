# How cairn-cms holds requirements, architecture, and order of work

A read-only study of `~/Projects/cairn-cms` (about 8,765 commits, `main` as of
2026-11-28) and its initiative folders under `~/Projects/initiatives/`. Every claim cites a file and
line, a commit, or a date. Lines marked **Inference** are my reading, not something a file states.

Cairn's requirements have no single home. The closest thing to a charter is the Scope section of
`CLAUDE.md`. Product requirements sit in evaluator prose (`docs/why-cairn.md`), in initiative READMEs,
in a 2,321-line `ROADMAP.md` that stopped tracking the work on 2026-11-16, and in Geoff's rulings
spread over queue pages outside any repo.

The architecture of today's code is in `docs/architecture.md`, written for evaluators and untouched
since 2026-11-02. The target architecture is in an initiative spec
(`theme-garden/specs/2026-11-17-route-target.md`). The one durable decision record is
`docs/internal/engine-rulings.md`, and it lags rulings Geoff has already approved.

The order of work has exactly one ordered list, the 16-round table in
`theme-garden/specs/2026-11-17-route-rounds.md`. Nothing in the repo points at it any more except one
BACKLOG item's link to a prompt file. The order changed four times in the three weeks before that
table was written.

The rework is large and has one main cause. Setup was built three times: a JavaScript wizard, a Go
tool of about 82,000 lines, and now TypeScript in the package. Most of the other cases (stopped
designs, a held round, a catalog nothing reads) follow from that one decision or from designs approved
before the structure under them was settled.

## 1. Requirements: where they are held, and whether they are current

| Where | What it holds | Current? |
| --- | --- | --- |
| `CLAUDE.md` lines 8 to 20, "Scope" | The scope charter: "cairn owns its core job, managing markdown content and the editor and admin frame, and little else"; "Leanness is the point. 'Out of scope' is often the correct answer." Points to `cairn-judging-scope` and the rulings ledger. | Yes. This is a standing rule, not a feature list, so it ages well. |
| `docs/why-cairn.md` (84 lines) | Audience, the bargain, stack reasons, trade-offs, cost. Product requirements written for an evaluator. | Mostly. Line 3 admits "the commands on this page don't run until it ships"; line 43 still says "the site `cairn new` creates". |
| `ROADMAP.md` (2,321 lines) | "Toward 1.0" (line 15), the beta gate (172), Now (205), Next (549), Later (1683), Considering (2200). Embedded rulings: beta waits for ASC and ecxc (2026-08-26), churn is free until beta (2026-07-30), the beta gate DECIDED (2026-07-02). | No. Last edit `323d50aea` on 2026-11-16. It never mentions the route, round `surface`, or round `events`. Lines 74 to 81 say "The Go tool's `cairn new` replaces the retired JavaScript wizard", and the Go tool was deleted on 2026-11-20. Line 10, "This file is a pass dimension", is flagged stale in BACKLOG #576. Entries cite retired things: `cairn doctor` (924), "Go tool 1.1 items" (949), "Go tool architecture, round 2" (984). |
| `BACKLOG.md` (1,811 lines, 182 open items) | Defects and asks, each with a `Placement` line; `## Won't do` holds dated rulings. | Partly. #571 records that "32 cite `tool/` paths deleted in `a96deb40b`" and "47 open items carry no `swept` stamp from the last 90 days". 38 open-item lines contain `tool/`. |
| Initiative READMEs (`theme-garden/README.md`, `cairn-setup/README.md`) | Goals and non-goals per effort. theme-garden: "Success is Geoff building a test site with Waymark, taking it down, and building another with Survey." | Mixed. `cairn-setup/README.md`'s summary still says it replaces the wizard "with `cairn new`, a command in cairn's Go tool", which is deleted. |
| Approval-queue pages, `~/.local/state/approval-queue/store/<id>/` | Geoff's rulings on each design, quoted by id in specs (for example `20261117-173947-69f637`, the TypeScript command). | Current, but outside every repo and every backup the repo has. A fresh session in cairn-cms has no path to them except through a spec that quotes the id. |

**Inference.** Requirements are current where they are stated as standing rules (the scope
charter, the ledger) and stale where they are stated as a list of features or steps (ROADMAP,
Placement lines). The lists decay because each rebuild invalidates their nouns.

## 2. Architecture: where it is held, whether it is current, and how a session finds what binds it

- **`docs/architecture.md`** (76 lines). Created `3c55d665d` on 2026-11-01 ("Build the evaluator
  set: README, why-cairn, and architecture"); 11 commits; last edit `64eb4f34b` on 2026-11-02. It
  covers how cairn runs (one Worker, GitHub, D1, R2), the write path, the seams, stability tiers,
  the security model, and Claude Code guidance. It does not cover module layering. Lines 62 and 64
  name the `cairn-guidance`, `cairn-manifest`, and `cairn-audit` bins. **Inference:** it is current
  against today's code for what it covers, and silent on the target.
- **The target** lives in `theme-garden/specs/2026-11-17-route-target.md`, an initiative file. Its
  opening table lists Geoff's rulings with queue ids, for example "The `cairn` command is TypeScript
  inside the engine package. A site has one package and one version" (`20261117-173947-69f637`) and
  "Build straight to the target. No pass builds what a later pass replaces"
  (`20261117-182509-a29435`). It plans `src/lib/site`, `src/lib/mail`, a `cli` layer that "is
  last", and `check:layers`. None of that is in the repo's docs.
- **Decision records.** `docs/internal/engine-rulings.md` (567 lines) is the ADR equivalent. Format:
  `## <slug>: <item> (verdict, date, source)` with `Verdict:` and `Reopens on:` lines, held by
  `check:rulings-format`, indexed by `grep '^## '`. Its stated purpose: it "records a ruling a session
  could otherwise re-argue." Executed rulings were dropped and kept at the `pre-agent-first` tag.
  Two faults:
  - `scope-verdict-setup-token` (2026-11-09) binds the Go `cairn new`, which no longer exists, and
    is still listed.
  - route-rounds lines 1262 to 1272, "Rulings to record", overturn parts of `scope-verdict-361`,
    `page-home`, and `d82261`. They are deferred to round `release` and are not in the ledger, so
    the ledger currently disagrees with approved decisions.
- **The Go tool had real ADRs** (`tool/docs/adr/0001` to `0005`, readable at `79d326bed`). ADR-0001
  (accepted 2026-09-14) records "the tool's API is the product" and that `cairn` "must run on Linux,
  macOS, and Windows as a first-class target". None of the five records why the tool was Go rather
  than TypeScript in the package, the question that later deleted it (see case A).
- **That choice was written down a month earlier, outside the ADRs.** The pre-design
  `docs/superpowers/specs/2026-08-13-go-successor-tool-design.md` (`7d51e7432`, 2026-08-13) holds a
  "Decision record (2026-08-13 sitting)". It says a "Node TUI" was "considered and declined on
  taste, not capability", and that the sitting "first recommended a protocol frontend" before it
  chose a "Successor engine". It leaves open "the retirement criteria and window for the Node CLI".
  [`back-test.md`](back-test.md) reads it.
- **How a fresh session finds what binds it.** `CLAUDE.md` line 17 to 19 sends it to the ledger,
  and line 24 to `STATUS.md`, `BACKLOG.md`, and `ROADMAP.md`. From there, a session reaches the
  target architecture only by following BACKLOG #572 to
  `theme-garden/plans/2026-11-17-route-surface-conductor-prompt.txt`, and from that prompt to the
  route specs. `docs/internal/README.md` says "Plans, specs, and research no longer live in the
  repository." **Inference:** the binding architecture for the next year of work is two hops outside
  the repo, behind a process-era prompt file.

## 3. Order of work: how it is held, whether there is one list, and how often it changed

**The one ordered list** is the table at `route-rounds.md` lines 82 to 100: 0 tool-delete, 1 checks,
2 surface, 3 layers, 4 errors, 5 stock, 6 editor, 7 themes, 8 made-site, 9 command, 10 site-cmds,
11 features, 12 basics, 13 access, 14 setup, 15 survey, 16 release. It is sized at "13,672 design
minutes, about 21,900 as planned" and "from six weeks to four months". Its "Why this order" section
(lines 116 to 153) gives reasons: "each file is written once", "The check runner comes first",
"The least-proven idea runs first in its round", "Setup comes last among the code." Ruling 7: rounds
run one at a time. Standing answer 17 admits "Rounds 9 to 16 are designed against code that earlier
rounds write", so the first planner of each re-prices.

**Where it is not held.**
- STATUS carried the route until the reshape. At `87869e61f` (2026-11-21) it had the route block
  and "Next launch: ...route-surface-conductor-prompt.txt". Hand-over 1 of the reshape,
  `b48f6149a` (2026-11-22), removed it. Today `docs/STATUS.md` lines 14 to 16 name only the next
  three specs (#572, #573, #574).
- ROADMAP holds an older order: the site rebuild order (907.life, cairn.pub, ecxc.ski,
  aksailingclub.org) recorded 2026-11-08 in `78c2d6e6b`, lines 136 to 139, and the "Toward 1.0"
  list, which still names the Go `cairn new`.
- BACKLOG Placement lines: "After the release" 37 times, "`#milestone:installer`, after theme-garden
  G3" 5 times, and many "the next task that touches X", some naming deleted Go paths ("the next task
  that edits `internal/render`"). The reshape spec reworded 66 placements that named a pass or round.

**How often the order changed, and why** (from STATUS commits and the specs):

| Date | Order | Why it changed |
| --- | --- | --- |
| to 2026-11-07 | Release 0.99.0 from rc.1 to rc.4 (11-02 to 11-07) | rc.4's real install of 907.life "went badly: five setup defects the gate never exercised, and a wizard he called 'way too manual, user-hostile, and apparently quite fragile'" (STATUS at `aef94939e`). Ruled: no stable from rc.4. |
| 2026-11-08 to 11-14 | `cairn new` in Go (cairn-new 1 to 6), then setup-tooling passes 1 to 3 (r1 to r22), then G3 Survey "after setup-tooling pass 3's T3.5 sweep" (theme-garden README line 76) | The rc.4 failure produced the cairn-setup initiative. |
| 2026-11-13 to 11-16 | tui-language 1 to 4, theme-catalog-1, events-1, pennant 1 to 4 interleaved | Each round approved separately; theme-catalog-1 "run beside the `tui-language` round on Geoff's ruling" (theme-garden README line 47). |
| 2026-11-15 | Foundation round (7 passes), then round two (`site-events` 2 passes, `site-basics` 5) | Events and site-basics designs "placed feature code where the foundation design says it must not go"; Geoff called that "a little ugly" and asked for the system "built as if it were designed from scratch this way" (round-two design, "Why"). Events passes 2 and 3 held (events design line 458). |
| 2026-11-17 | Structure round approved, then replaced the same day | Superseded by the route. |
| 2026-11-17 | The 16-round route; "Everything unmerged stopped" (`20261117-182825-8b4207`) | The TypeScript-command ruling and "build straight to the target". |
| 2026-11-22 | Route rounds become specs written one at a time (#572 to #574) | The process reshape to `building-from-specs`; "the paused theme-garden rounds restart only as specs" (reshape spec line 49). |

**Inference.** The order changed about every three to four days between 11-07 and 11-17, and each
change came from a new design ruling, not from new facts about the code. It has held since 11-17.

## 4. Out-of-order work, redone design, and deleted or rebuilt work

### A. Setup built three times

- **What happened.** A JavaScript wizard (`npm create cairn-site`, passes T1 to T5 and Pass D) was
  retired for a Go tool (ROADMAP lines 74 to 81). The Go tool's first commit is `22842269b` on
  2026-09-14 ("Add the tool/ Go module"); 637 commits touch `tool/`; it shipped `tool/v1.0.0`,
  `v1.0.1` (2026-09-21) and `v1.1.0` (09-22). Its setup work ran 11-08 to 11-15: cairn-new 1 to 6,
  setup-tooling r1 to r22 (about 25 PRs), and tui-language 1 to 4 (#245, #247, #249, #252, merged
  11-14 to 11-15). It was deleted in `a96deb40b` (committed 2026-11-17), PR #260, merged 2026-11-20 (`42d855a1e`).
  An earlier TypeScript `doctor` (2,835 non-test lines) had been removed 2026-09-22 (`8d042158f`)
  for the Go one.
- **Size.** 943 files, 113,339 deleted lines. The deletion design states `tool/` was "877 files,
  34,303 lines of code and 48,313 lines of tests". The target re-writes it as "about 11,500 lines of
  TypeScript" (route-target, reuse table).
- **Stated reason.** "It couldn't share code with the engine" (route-target reuse table); "The Go
  tool couldn't import the engine, so the repo kept a second copy of each shared fact and a check to
  hold the copies together" (route-target, "The seam"). Geoff, in the deletion design: "Remember
  that nothing is currently using cairn"; "we're trying to get cairn to it's new state in as
  straight a line as possible"; "We don't need to 'evolve' it ... all sites will be rebuilt".
- **Out of order.** tui-language polished the Go tool's terminal output for four PRs, and the tool
  was ruled out three days after the last one merged (11-15 to 11-17).

### B. Release candidates with no release

0.99.0-rc.1 to rc.4 cut 11-02 to 11-07. Ruling 11-07: "`0.99.0` takes no stable from it: the setup
rebuild (`cairn new`) forms the next release, and nothing ships until then" (STATUS lines 9 to 10).
`next` still serves rc.4 three weeks later. Reason given: rc.4's real install exposed "five setup
defects the gate never exercised". Rework: the four candidates' release work, and a release that
now waits on route round 16.

### C. Designs approved and replaced within days

- Foundation design (2026-11-15): "Passes 1 to 3 of this round landed. Passes 4 to 7 are stopped."
- Site-basics and round-two designs (both approved 2026-11-15) are "Replaced on 2026-11-17".
- The structure-round design was approved 2026-11-17 and replaced the same day.
- The route's "What happens to the stopped work" table (route-rounds lines 1176 to 1207) gives a
  verdict per stopped pass. Foundation 4 `composer` is dropped because "the update model ends
  copying". site-events-1 becomes features-1 and -2; site-basics 1 to 5 become basics, setup, and
  release.
- Leftovers: 106 `agent-*` worktrees and a stash; the reshape later removed 116 worktrees (70 merged,
  46 patch-merged) and 52 branches. 45 planner prompts and 16 conductor prompts were written ahead
  in `theme-garden/plans` (96 files), of which only the checks round's were used.
- Size: mostly design and planning effort; the code loss is foundation 4 to 7 (unmerged) and the
  stopped branches.

### D. Round `events` held mid-round

Pass 1 (`feed`, #250) merged 2026-11-15. Passes 2 and 3 held the same day: "the redesign of where
themes, kinds, options, and starter kits live in the engine ... may move the events code out of the
organization set" (events design line 458). They now fold into route rounds `features`. Size: two
planned passes re-designed; one merged pass stands.

### E. G3 Survey: approved, planned, never launched

Design approved 2026-11-09; plan of 940 path minutes "handed to `conductor-cairn-cms`, which
launches it after setup-tooling pass 3's T3.5 sweep" (theme-garden README lines 73 to 76). It never
launched. The route's reuse table: "Survey's approved design | Reuse the look, rewrite the plan | It
was drawn for `themes/survey/` as a copied folder." BACKLOG #574 now asks to re-check it against
`main`. Size: a 940-minute plan to rewrite.

### F. The theme catalog: published, read by nothing

theme-catalog-1 merged 2026-11-14 (#246); the `catalog` run published Waymark 1.1.0 to
`catalog.cairn.pub` with buckets, demo Workers, four CI tokens, and two GitHub environments
provisioned. "Nothing reads the catalog yet" (STATUS line 41; `docs/internal/theme-catalog.md`).
The route's reuse table: "The catalog's archive and version-rise scripts | Delete | Themes ship in
the package." **Inference:** built infrastructure for a distribution model the target drops, three
days before the target was drawn.

### G. The docs system

docs-system ran 2026-10-12 to 10-27 (40 specs, most with a "-packet" twin, and 95 plans:
drafter-pipeline, blueprint-pilot, extend-blueprints, docs-cutover, docs-improvement-loop). On
2026-10-31, `db5ffdf7a` "Remove the technical docs tracks and their gates"; an eval replaced the
technical docs with packaged skills (architecture.md line 69). The human gate
(`docs-system/specs/2026-10-27-docs-cycle-human-gate-design.md`) is "approved and unbuilt" (STATUS
line 50). Size: two weeks of drafter infrastructure, much of it retired four days after its last
design.

### H. The process reshape left stale pointers

The reshape (2026-11-22 to 11-23, #263 to #265) moved cairn-cms to `building-from-specs`. It filed
#573 as "Write the round `events` two spec ... from the round two design, site basics", a design the
route replaced on 11-17, and STATUS lines 42 to 44 still say "Round two's design, site basics,
retires them". STATUS line 41 says "BACKLOG #486 comes before a second theme" though #486 closed
2026-11-15 (BACKLOG line 1809) and Pennant shipped as a second theme. The reshape spec's
non-goals (line 51) excluded "the paused round `surface` and round `events` themselves", so it was
not asked to check them. Size: small, but it is the newest record and already wrong.

### I. Round `checks`: the control case

Closed 2026-11-21 with `checks-1` (#261) and `checks-2` (#262); `checks-3` "was dropped on Geoff's
answer" (theme-garden README line 92). It is the only route round run so far and it went largely to
plan. STATUS lines 20 to 22 record a concrete result: "`scripts/checks/registry.mjs` is the one list
of checks".

## 5. What would have caught each case earlier

| Case | What would have caught it |
| --- | --- |
| A. Setup three times | The decision on the command's language and home was written on 2026-08-13, 32 days before `22842269b`, with its alternatives. It lacked the forces that later decided it: does it share code with the engine, how many packages does a site install, and when does the Node command retire. Two fresh readers given only that document both ranked the second engine as its costliest choice (`back-test.md`). The Go ADRs record platform reach but not that choice. The cost that ended it, a second copy of each shared fact, was visible from the first shared fact. A thin end-to-end `cairn new` (one site, real accounts) before polish would also have shown it. Partly only learnable by building: the rc.4 install's five defects needed a real install. tui-language was avoidable: the language question was already open on 11-13 per the deletion design's motivation. **Inference** on the last point. |
| B. Candidates with no release | A release definition tied to one acceptance test, "an owner sets up a real site end to end", run before rc.1. The gate passed rc.4 and the real install failed it; STATUS says the defects were ones "the gate never exercised". Partly only learnable by building. |
| C. Designs replaced in days | Settling the target structure (route-target) before approving feature designs that sit on it. The round-two design says the events and basics designs were "written before the foundation round" and placed code where foundation forbids it. One ordered list would have shown that foundation, structure, and features were being designed in parallel against each other. Writing 61 prompts ahead of time made the loss larger, not earlier. |
| D. Events held | Same as C: the hold reason is an unsettled structure. Pass 1, a pure function in `/delivery`, survived because it did not depend on that structure. |
| E. G3 never launched | A start condition that was a fact, not another plan's step ("after setup-tooling pass 3's T3.5 sweep"). Its dependency was deleted under it. Nothing would have made the plan durable; a design that waits should not carry a plan. |
| F. Catalog read by nothing | A requirement that a published surface has a reader in the same release, or the route's rule "No pass builds something a later pass replaces", stated a week earlier. **Inference.** |
| G. Docs system | Running the eval that replaced the technical docs before building the drafter pipeline. The eval ran last. Probably not only learnable by building: the eval was cheap relative to the pipeline. **Inference.** |
| H. Stale pointers | A check that every spec, STATUS line, and BACKLOG item cites a design that is not marked "Replaced". The designs carry "Replaced on 2026-11-17" under their titles, so a grep finds it. |
| I. Checks | Nothing needed; it ran from a settled target and a fixed order. |

## 6. What works and should be kept, and what is too heavy

**Keep.**
- The scope charter in `CLAUDE.md` lines 8 to 20. It is short, a rule rather than a list, and still
  true after three rebuilds.
- The rulings ledger format: slug, verdict, date, source, and a `Reopens on:` line, under a format
  check and a grep index. It is the one record built to stop re-argument. It needs a rule that an
  approved overturn lands in it at approval, not at a later round.
- STATUS as a short present-tense page with one next action (55 lines).
- BACKLOG's `## Won't do` with dated rulings in Geoff's words.
- The route's "Why this order" reasons and its per-pass "What happens to the stopped work" table.
  Both turned a stop into decisions instead of loose branches.
- The "Replaced on <date>" header on superseded designs, which keeps findings and makes staleness
  greppable.
- The route-target reuse table (part, call, reason). It is the clearest architecture-to-work link in
  the record.

**Too heavy, or not earning its weight.**
- `ROADMAP.md` at 2,321 lines. It does not hold the current order, its Now tier holds items from
  2026-07 ("Help screen first-steps card overlap (pre-existing, found 2026-07-21)"), and it still
  plans the Go `cairn new`. Two prune passes (`bb4c7715a` 2026-10-31, `5818c01d7` 2026-11-02) did not
  keep it current.
- Placement prose in BACKLOG. "The next task that touches X" decays with every rename; `CLAUDE.md`
  line 91 to 92 itself says "Prose in a backlog is the weakest form."
- Per-pass packets, reviews, folds, and fold verifications for each plan, and 61 prompts written
  before the first round ran. The route plans 16 rounds, and standing answer 17 says rounds 9 to 16
  will be re-priced anyway.
- Rulings kept only on queue pages in `~/.local/state`. The specs quote the ids, but the text that
  binds a session lives outside every repo.

**What the evidence does not support adding.** The failures above are not caused by too few
documents; cairn-cms has more planning text than code in some weeks. They come from approving
feature designs before the structure under them was decided, from an order spread over four files,
and from one language decision that was never written down with its forces. **Inference.**
