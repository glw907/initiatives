# Checks behind the system-design spec

This file holds what `../../specs/2026-11-28-system-design-spec.md` rests on: each rule's label and source, the
searches that give its file list, and the probes behind its done items. Every command ran on 2026-11-28 against
`~/.dotfiles` (`glw907/workstation`) at `5ff47d58`.

## Labels

A label is one of four: documented (Anthropic's pages), published (a named source), assembled from published
pieces, or invented. [`research.md`](research.md) quotes each source under the heading named here.

| Rule | Label | Rests on |
| --- | --- | --- |
| 1, read the accepted records first | published | AWS, under "Decision records": the reviewer "shares a link to the ADR". The repo's rule that "An accepted record binds every change" is already in `repo-files.md`. |
| 2, the plainest option | published | McKinley, under "Keeping the design plain": "consider how you would solve your immediate problem without adding anything new" |
| 3, a proposed record before code | published | AWS: a record "becomes immutable" once accepted, and review cites it. Nygard allows a record at any point. |
| 4, retire the first way | published | McKinley: "you should set clear expectations about migrating old functionality to the new system" |
| 5, the seven tests | published | Zimmermann, under "Finding the hard-to-reverse choices": "The time budget per issue is one to two minutes at most" |
| 6, two readers apart | assembled | Brown: "individually (i.e. in silence, without collaboration)" and "risks that only one person identified". Brown writes for people. Fresh readers in their place were probed by [`back-test.md`](back-test.md). |
| 6, at most 10 | invented | One tested screen brief asked for at most 8 and the other for at most 10. |
| 7, heavier than its purpose | assembled | Google's review guide: "Reviewers should be especially vigilant about over-engineering." The tested briefs asked for this paragraph, and `back-test.md` records what came back. |
| 8, one line in the spec | invented | It follows the spec's word limit in `writing-a-spec.md`. |
| 9, a repeated shape | inferred | Zimmermann's fifth test ("has a cross-cutting nature") read against dubplate's history in [`example-dubplate.md`](example-dubplate.md), and the gate rule at `repo-files.md` line 29. |
| 10, what a record names | published | Zimmermann: "Alternatives/options for problem solving exist and are understood (at least two)" and "evidence that chosen option will work". Fowler: "list all the serious alternatives". The cost of holding the pick is inferred from cairn's history in [`example-cairn.md`](example-cairn.md). |
| 10, at most 200 words | invented | Nygard asks for "one or two pages". Dubplate's records run 72, 159, 330, and 357 words in the four sampled. |
| 11, one ordered list | published | Beck, under "Ordering the work": "find the next unmarked test in plan.md". Dubplate's `BACKLOG.md` has the working form under "Milestones to 0.8". |
| 12, a record found mid-task | published | Nygard: "Not all decisions will be made at once". Davidson: "Propose new ADRs or updates to existing ones". The stop rests on `SKILL.md` line 178, "A Show task's body holds no `## For Geoff`", which `claude-show-merge` enforces. |
| The new file's home | documented | Features overview: "Put it in a skill if it's reference material Claude needs sometimes" |

## The file list

Each search ran as `git -C ~/.dotfiles grep`.

| Search | Hits | Changes | Dismissed |
| --- | --- | --- | --- |
| `-n 'first builds on'` | 1 | `references/writing-a-spec.md:71` | none |
| `-c 'docs/decisions'` | 3 files | `references/repo-files.md` (3 lines), `references/writing-a-spec.md` (1) | `docs/plans/2026-11-13-runbook-agents-plan.md` (1), a finished plan |
| `-c -i 'approaches considered'` | 5 files | `references/writing-a-spec.md` (1) | Two recorded runs under the skill's `evals/results/2026-11-22/`, and two under `engine-consult/evals/results/2026-11-21/` |
| `-l -i 'fresh reader'` | 54 files | `references/writing-a-spec.md` | `SKILL.md` line 241 names the reader's model, which backlog #116 changes. `BACKLOG.md` (1). 41 recorded runs and 1 fixture under `evals/`. 9 finished plans, specs, and research files under `docs/`. |

## Done items, on today's files

The commands ran from `claude/.claude/skills/building-from-specs/`. The two `wc` commands on existing files, the
`numstat`, and the greps for `first builds on it`, `before the code`, and `docs/decisions` ran twice with the
same output.

| Command | Output |
| --- | --- |
| `wc -w < references/planning-a-system.md` | `No such file or directory` |
| The five greps of `references/planning-a-system.md` | `No such file or directory`, each |
| `wc -w < SKILL.md` | 2909 |
| `wc -w < references/writing-a-spec.md` | 1259 |
| `git diff --numstat origin/main -- SKILL.md references/writing-a-spec.md references/repo-files.md` | no output |
| `grep -c 'first builds on it' references/writing-a-spec.md` | 1 |
| `grep -c 'before the code' references/writing-a-spec.md` | 0 |
| `grep -c 'planning-a-system' SKILL.md references/writing-a-spec.md` | `SKILL.md:0`, `references/writing-a-spec.md:0` |
| `grep -c 'plainest' references/writing-a-spec.md references/repo-files.md` | `references/writing-a-spec.md:0`, `references/repo-files.md:0` |
| `grep -c 'stated requirement' references/writing-a-spec.md` | 0 |
| `grep -c 'retires the first' references/writing-a-spec.md` | 0 |
| `grep -c -i 'ordered list of milestones' references/repo-files.md` | 0 |
| `grep -c 'cost to hold' references/repo-files.md` | 0 |
| `grep -c 'docs/decisions' SKILL.md` | 0 |

The briefs that ship are the design-a pair in `back-test-briefs/`, which read one file each and found the second
engine in the cairn pre-design. Together they hold 777 words, which sets the reference's limit of 1,200. Each
holds "Read exactly" once, on its third line, and asks the reader to list every file it opened. The screen brief
holds "At most 8 choices that passed the screen", which the task changes to 10. The pre-mortem brief holds
"failed in a costly way" on its first line and "thrown away" on its ninth, the hint `back-test.md` names as the
test's main weakness. Both proof rows rest on `back-test.md`: with the tested wording, both readers of the cairn
pre-design ranked the second engine first. Each proof is one read by a reader whose output varies, so a pass
shows the brief can find the choice and no more.

## Other probes

- The task's tier. `claude-show-merge --ask-only glw907/workstation` exits 0 and lists
  `claude/.claude/skills/building-from-specs/**`.
- The task's minutes. `task-report --since 2026-11-18 --repo workstation` gives 17 tasks a planned median of 60
  minutes and a measured median of 20. The plan allows 60 for the text, as `process-text` did, and 15 for the two
  proof reads and CI.
- The denials log. `~/.local/state/claude-denials.jsonl` holds 169 rows since 2026-10-29. None refuses a bare
  `wc -w`, a `grep -c`, or a read-only `git -C <repo> show`. The rows that match those words are compound commands
  refused for another part.
- Live sessions. `claude agents --json` lists `dotfiles-a7`, idle, in `/var/home/glw907/.dotfiles`, and this
  planning session. `~/.dotfiles/docs/STATUS.md` names this brainstorm under "Open steps".
- Open pull requests. `gh pr list --repo glw907/workstation --state open` lists 85, 86, and 131. None changes a
  file under the skill's folder.
- The recorded test runs. `evals/run_evals.py` line 626 hashes the guide text into each run's record, so this
  task's edit to `writing-a-spec.md` makes the 2026-11-22 baseline differ from the guide it tested. Backlog #114
  already plans the next full run.

## The backlog sweep

A fresh reader on Opus swept `~/.dotfiles/BACKLOG.md` at `5ff47d58`. It found 68 open items, 39 of them stamped
as swept in the last 90 days, so a full sweep was due. A second fresh reader ran it the same day, and its
list waits for Geoff in [`backlog-triage.md`](backlog-triage.md), apart from this plan. Four items are in the
plan's scope, all tagged `#initiative:claude-config-alignment`.

| Item | Verdict | Reason |
| --- | --- | --- |
| #113, drop the deleted `approval-packet` skill from Vale's config | keep | The glob is still in `vale/.config/vale/.vale.ini` lines 13 to 16, outside this task's files. |
| #114, fix the spec-writing test's grading gaps | keep | Every cited fault still stands, in `evals/` and `scripts/check.sh`. It gains one line: a case that checks a spec names the plainest option. |
| #115, rework the monthly review | keep | It needs a separate spec. This plan adds a file of rules, which is the growth #115 wants measured. |
| #116, give a spec's fresh read to a second model | keep | Its fix is in `SKILL.md` line 241, which this task leaves alone. Rule 6 names "the review model" and no model by name, so it can't contradict #116. |
