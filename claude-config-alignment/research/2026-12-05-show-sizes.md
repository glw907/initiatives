# Sizes of the Show merges, read 2026-12-05

Evidence for `../specs/2026-12-05-show-size-limit-spec.md` (workstation backlog #130). Six of the eight Show
merges changed 193 lines or fewer. The other two changed 1,453 and 12,580, and no exemption for generated or
fixture paths would have brought either under a cap of 400.

## The eight merges

The rows are the `merged` rows of `~/.local/state/claude-show-merge.jsonl`. The record's four `ask` rows are
left out. Each size comes from `gh pr view <n> --repo <r> --json additions,deletions,changedFiles`.

| Repo | Pull request | Task | Added | Deleted | Changed | Files |
| --- | --- | --- | --- | --- | --- | --- |
| cc-desk-scratch | 25 | `show-proof-a` | 1 | 0 | 1 | 1 |
| workstation | 312 | `cleanroom-prices` | 17 | 2 | 19 | 2 |
| workstation | 310 | `facts` | 23 | 21 | 44 | 3 |
| workstation | 319 | `busy-worktree` | 82 | 16 | 98 | 2 |
| cairn-cms | 310 | `editor-shots-edit` | 163 | 0 | 163 | 14 |
| cairn-cms | 312 | `editor-tests` | 172 | 21 | 193 | 7 |
| cairn-cms | 278 | `delete-engine` | 612 | 841 | 1,453 | 73 |
| `dubplate` | 37 | `harness-corpus` | 5,993 | 6,587 | 12,580 | 120 |

A cap of 400 sits at about twice the largest small merge and under a third of the smaller large one.

## The per-file counts sum to the totals

The script counts from `gh api repos/<r>/pulls/<n>/files --paginate`, which it already reads. Each entry holds
`additions` and `deletions`. Summed over the entries, they equal the totals in the table.

| Pull request | Entries | Added | Deleted | Changed |
| --- | --- | --- | --- | --- |
| `dubplate` 37 | 120 | 5,993 | 6,587 | 12,580 |
| cairn-cms 278 | 73 | 612 | 841 | 1,453 |
| workstation 319 | 2 | 82 | 16 | 98 |

A file that only moved reports 0 and 0. Nine of the entries of `dubplate` 37 are moves of that kind.

## What `dubplate` 37 changed

The task rewrote the Go packages of the test harness. The name `corpus` is a package path, and the code under
it is written by hand.

| Kind | Files | Added | Deleted |
| --- | --- | --- | --- |
| Go test files | 55 | 3,826 | 2,217 |
| Other Go files | 48 | 1,949 | 4,148 |
| A spec file, Markdown | 1 | 168 | 168 |
| Python | 3 | 15 | 15 |
| JSON | 11 | 2 | 22 |
| Two stand-in programs under `testdata/` | 2 | 33 | 17 |

By status, 72 files were modified, 20 added, 16 removed, and 12 renamed.

Thirteen files sit under a `testdata/` folder, and they hold 74 of the 12,580 lines. An exemption for them
leaves 12,506. The 95 files under `internal/harness/corpus/` hold 11,170 lines, so even an exemption for that
whole tree, which is code, leaves 1,410.

## What cairn-cms 278 changed

The `delete-engine` task changed TypeScript. Of its 73 files, 72 are TypeScript, with 570 lines added and 841
deleted. Twelve of those sit under a `tests/` folder and hold 201 lines. The one other file is a new 42-line
record, `docs/internal/record/2026-11-30-delete-engine.jsonl`. An exemption for the record leaves 1,411.

## What a cap of 400 would have done

Six merges pass, the largest at 193 lines. Both large ones become asks, with or without an exemption.
