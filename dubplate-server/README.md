# Dubplate server

## Summary

This initiative builds the greenfield dubplate server. The product's essence is a group of family or friends building a well-organized library for a shared music server. The server launches complete, with the Go matcher included. A TUI and a local binary follow, and packaging comes after that.

## Motivation

The group's system is not live until the server launches. Geoff's 2026-09-02 ruling made the greenfield server the one active effort for dubplate.

## Goals

- Land the greenfield ladder to 0.8, in the order the dubplate ROADMAP's "Path to 0.8" gives.
- Launch the server complete, with the matcher.

## Non-goals

- The TUI, the local binary, and packaging before launch. They follow it.

## Status

Rounds `cleanup` and `engine` are merged, and so is `intake`: the server half (PRs #46 to #49, 2026-12-09, spec `docs/specs/2026-12-08-intake-server.md`) and the web half with artist photos and album covers (PRs #50 to #84, 2026-12-10 to 2026-12-13, spec `docs/specs/2026-12-09-intake-web-and-pictures.md`, 24 tasks). The uploader pages, the setup pages, the picture store and its sources, and the retry walk are on master. What waits is Geoff's uploader sitting, two data and sign-in calls (BACKLOG #233 and #239), and the `catalog`, `library`, `playback`, `queue`, and `launch` milestones. `dubplate`'s `docs/STATUS.md` holds the current state.

Status: active (2026-12-28). The shared look (spec `docs/specs/2026-12-25-shared-look.md` in `dubplate`) is done, with all 9 tasks merged (PRs #185, #186, #188, #190, #193, #194, #196, #203, and #205).

Status: active (2026-12-29). The decision queue (spec `docs/specs/2026-12-21-decision-queue.md` in `dubplate`) is merged, with all 15 tasks in. Its closeout is written.

Status: active (2026-12-30). The music safety fixes (spec `docs/specs/2026-12-29-music-safety.md` in `dubplate`) are done, with all 7 tasks merged (PRs #211, #212, #213, #214, #219, #220, and #221).

Status: active (2026-12-31). The queue pages (spec `docs/specs/2026-12-28-queue-pages.md` in `dubplate`) are merged, with all 13 tasks in (the last is PR #229).

Status: active (2027-01-01). Operator backups (spec `docs/specs/2026-12-31-operator-backups.md` in `dubplate`) is done, with all 9 tasks merged (PRs #225, #226, #228, #230, #231, #236, #237, #238, and #240). The server writes a snapshot of the database and pictures, and backing it up is the operator's job.

## Where the work lives

- `dubplate`: the code, its specs and plans, and its BACKLOG. The ROADMAP's "Path to 0.8" order moves to the repo's backlog and STATUS with this pass.

## Records

- Round `intake`'s web half and pictures: the spec is `docs/specs/2026-12-09-intake-web-and-pictures.md` in `dubplate`, approved by Geoff on 2026-12-10, with all 24 tasks merged by 2026-12-13.
- The dubplate Go rewrite, uploader, and music VPS docs move into `dubplate`'s own `docs/` under the migration map.
- Round `engine`: the design is `specs/2026-11-16-engine-round-design.md`, approved by Geoff on 2026-11-17 (queue document `20261117-063854-e44c48`). The pass plan is `docs/plans/2026-11-16-engine.md` in `dubplate`, and the planner's working files are in `plans/2026-11-16-engine/`.
