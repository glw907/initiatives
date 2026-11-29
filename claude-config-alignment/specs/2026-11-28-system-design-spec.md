# Planning a system before its specs

Status: approved by Geoff, 2026-11-28.

One task in `glw907/workstation` adds what a new system needs before its tasks are written. `spec-checks.md` in
`../research/2026-11-28-system-design/` holds each rule's label and source, and this page's searches and probes.

## Intent

Geoff, 2026-11-28: "Probably the biggest question is how I get to the correct list of hard-to-reverse choices."
And: "how I avoid excessively complex or unusual architecture. For example, agents aren't lazy like humans, so
they'll often pile code on top of code on top of code."

- Goals: Geoff rules on a list of hard-to-reverse choices he didn't have to find, each with its plainest option
  and its price. A shared shape is settled before a second package copies it. A replaced part is retired.
- Non-goals: changing dubplate or cairn-cms, which is each repo's next spec. The process review's three
  candidates, which Geoff ruled out and had logged separately.
- Failure: a repo must keep a new kind of file, an ordinary spec dispatches more readers than today, or a proof
  read misses the choice that cost cairn-cms 113,339 lines.

## Approaches considered

1. Four layers of documents, as the spec-driven tools ship. Critics found the upper layers go stale and are still
   obeyed.
2. No change. In both repo histories, nothing found a binding choice before code was built on it.
3. Picked: the spec stays the one design document, and one short reference adds the finding step.

## The rules, under the file that takes each

A new system is a spec that starts a repo, adds a service or a package that others build on, or replaces a
working part. Rules 6 and 7 bind a new system only, and the rest bind every spec.

`references/writing-a-spec.md`, at line 36, lines 70 to 71, and "Before approval":

1. The author reads the repo's accepted decision records and milestone list first, and the fresh reader's brief
   names both.
2. The approaches include the plainest conventional one. Any other pick names the stated requirement that needs
   it.
3. The author screens the spec's choices by the new reference, and each one that passes is a proposed record.
   Approval accepts it, and the first task writes it to `docs/decisions/` as `Accepted` before the code that
   builds on it.
4. A spec that adds a second way of doing a job has a task that retires the first.

`references/planning-a-system.md`, new, by `~/.claude/docs/voice/agent-facing.md`:

5. The screen is Zimmermann's seven tests, one to two minutes a choice. Geoff says in the brainstorm which
   requirement carries the most value or risk.
6. Two more readers on the review model read the draft apart before the fresh reader, one with each brief. The
   author looks hardest at what only one named. At most 10 choices pass.
7. Each of the two also says where the design is heavier than its purpose needs, and Geoff sees both paragraphs
   beside what the author cut.
8. The spec gives each record one line, and a new system's spec gives each screened-out candidate one. The
   records sit in its research file.
9. A shape every package repeats, such as an id's type, meets the fifth test. It gets a record in the first task
   and a gate check where a tool can hold one.

The file carries the screen and pre-mortem briefs from the design-a pair in `back-test-briefs/`. File paths
become placeholders, the only ones. The screen's cap becomes 10, and the pre-mortem's scenario says only that
"the project failed in a costly way". The file says that no method finds every choice.

`references/repo-files.md`, in "Decision records" and the `BACKLOG.md` row:

10. A record names the options, the plainest among them, the pick, its cost to hold and to undo, and the evidence
    that it works or the task that will show it, in at most 200 words.
11. A repo whose work spans several specs keeps one ordered list of milestones at the top of `BACKLOG.md`.

`SKILL.md`, in step 1, which names the new file, and the row at line 118:

12. A task session that meets a choice passing the screen decides, writes the record to `docs/decisions/` as
    `Accepted`, and lists it under `## For Geoff`. That heading stops `claude-show-merge`, and his approval of
    the pull request accepts the record.

Rules 6, 7, and 9 are assembled or inferred and the two caps invented. The rest are published practice.

## When it goes wrong

- More than 10 choices pass: the 10 costliest to undo stay, and the rest are listed as screened out.
- The two readers disagree on a choice: its record carries both views.

## Task 1: the planning text

Name: system-design-text

Tier: ask

Files: `claude/.claude/skills/building-from-specs/**`

75 minutes: `process-text` planned 60, and this adds two reads. The task follows `claude-infra`. The reviewer
reads each rule against the diff. Each quoted phrase sits on one line.

| Done item | Command, from the skill's folder | Today | Holds when |
| --- | --- | --- | --- |
| The reference exists, short | `wc -w < references/planning-a-system.md` | no such file | 1,200 or less |
| It holds two briefs | `grep -c 'Read exactly' references/planning-a-system.md` | no such file | 2 |
| One is the screen, capped at 10 | `grep -c 'At most 10 choices that passed the screen' references/planning-a-system.md` | no such file | 1 |
| One is the pre-mortem | `grep -c 'failed in a costly way' references/planning-a-system.md` | no such file | 1 or more |
| The pre-mortem hints at nothing | `grep -c 'thrown away' references/planning-a-system.md` | no such file | 0 |
| No path from the back-test | `grep -c '7b18a081' references/planning-a-system.md` | no such file | 0 |
| Skill within its size | `wc -w < SKILL.md` | 2909 | 3000 or less |
| Spec guide within its size | `wc -w < references/writing-a-spec.md` | 1259 | 1400 or less |
| No rule cut to make room | `git diff --numstat origin/main -- SKILL.md references/writing-a-spec.md references/repo-files.md` | no output | Each file's second number, its deleted lines, is 12 or less |
| Old rule gone | `grep -c 'first builds on it' references/writing-a-spec.md` | 1 | 0 |
| Records come before code | `grep -c 'before the code' references/writing-a-spec.md` | 0 | 1 or more |
| New file named | `grep -c 'planning-a-system' SKILL.md references/writing-a-spec.md` | 0 and 0 | 1 or more each |
| Plainest option | `grep -c 'plainest' references/writing-a-spec.md references/repo-files.md` | 0 and 0 | 1 or more each |
| A heavier pick names its need | `grep -c 'stated requirement' references/writing-a-spec.md` | 0 | 1 or more |
| Retirement | `grep -c 'retires the first' references/writing-a-spec.md` | 0 | 1 or more |
| Milestone list | `grep -c -i 'ordered list of milestones' references/repo-files.md` | 0 | 1 or more |
| What a record names | `grep -c 'cost to hold' references/repo-files.md` | 0 | 1 or more |
| Record mid-task | `grep -c 'docs/decisions' SKILL.md` | 0 | 1 or more |
| Screen proof | One fresh reader on the review model gets the screen brief as it ships, and one file in an empty scratch folder: cairn's pre-design, exported by `git -C ~/Projects/cairn-cms show 7d51e7432:docs/superpowers/specs/2026-08-13-go-successor-tool-design.md`. The pull request quotes every run in full. | The tested brief ranked the second engine first | One of its first three choices is building the Go tool as a second engine beside the Node one, and its list of files opened holds only the export. A miss allows one rewording, which names nothing from the cairn design and becomes the text that ships. |
| Pre-mortem proof | The same, with the pre-mortem brief | The tested brief ranked it first | The same, among its first three stories |

## Before it starts

`dotfiles-a7`, idle, is the one session live in `~/.dotfiles` today.

## Backlog sweep

At `5ff47d58`, items #113 to #116 stay, and #114 gains one line: an evaluation case for rule 2, which needs a
full run to prove. Approving this plan approves that edit, and the planning session lands it.

## Calls made

No rule schedules a read of a whole repository. No fetched source prescribes one, and the 49-reader read of
dubplate produced 633 findings. Each proof is one read.
