# Approval Queue: the packet redesign

Approved as written by Geoff on 2026-11-10, in chat. He then ruled that the packet writer runs on
Fable 5.2, and the text below carries that ruling.

## Brief

This design changes when a session sends you a packet, what the packet page shows, how you leave
notes on it, and how the packet's text is written. Approving it lets a session plan Pass 2 of the
workstation refinement plan, which is one pass in `approval-queue` and one in `workstation`.

A packet is sent once per pass for its design and once at its close. A third kind, the stop packet,
is sent mid-pass only for an irreversible act, a secret, overspend, or a change of scope or design.
Everything else merges without you and appears on a digest page.

The packet page becomes one reading column. It opens with what you are asked and the background you
need, written for someone who has been away from the work for a day. Your calls follow, each with
its risk and the session's recommendation. A section named "What changed" states what the pull
requests change in plain claims, and each claim opens the diff lines behind it. You can select any
text on the page, including a diff line, and attach a note. Notes travel with an approve as well as
with a send-back.

A separate agent writes the packet's text from the facts the working session supplies. It follows
the text Anthropic publishes for reports and hand-offs, plus five lines that record your corrections
of 2026-11-10.

### If you approve

1. A session plans Pass 2 under `pass-core`, with this design as its interface part. The merge
   binding (steps 1 to 3 of the plan's build order) is built first. The plans go ahead without a
   packet unless one changes this design's scope.
2. The pass removes the docs kind and its editor, the per-part verdicts, Defer, row notes, replies,
   and amend reviews. The queue history shows no use of any of them in 364 decided items.
3. The `approval-packet` skill and the `approval-brief.md` register shrink to the fact-file rules
   and the writing brief in this design.

### Worth knowing

- Three test runs support the writing change. A fresh Sonnet agent wrote the 9 November packet from
  the brief in 73 seconds and about 99,000 tokens, and you accepted its result with its faults
  fixed. A second Sonnet run with three more lines in the brief fixed the list form and the project
  nicknames. It still wrote one filler sentence and named two sessions in the opening. A Fable 5.2
  run of the same prompt took 81 seconds and about 82,000 tokens and had neither fault. Fable ran
  once, and you have not read its output. `research/2026-11-10-packet-writing-test.md` records all
  three, and the prototype shows the Fable wording.
- No test covers a working session writing from the same brief. The design uses the fresh writer
  because that is what the test measured.
- The queue never recorded which diffs you opened. The "What changed" section rests on inference
  from your decisions, and the new page logs which folds you open so the next review has data.
- A note that objects to a merge is caught by the session reading it before it merges. No tool
  enforces that.

## Design

### Intent

You often read a packet 12 or more hours after you last touched the work. The current page assumes
you remember the work. It puts a condensed summary first, spreads the decision across three
columns, and puts controls on every step and every routine part. The history shows where you
act: you changed 10 of 40 designs and 18 of 160 calls, against 2 of 87 packets that held only pull
requests and none of 707 routine rows.

The redesign gives the page one job: let you decide a pass from a cold start, and tell the session
what to change with as little typing as possible.

### Goals

- You can decide from the opening and the calls without opening another tool.
- A packet marks a pass's design, its close, or a stop. A small pull request never gets one.
- You can attach a note to any text in a packet: the opening, a call, a claim, a pull request body,
  or a diff line.
- An approve can carry notes.
- The packet's text reads as technical writing for a reader who was not there.

### Non-goals

- A code review tool. The page has no file tree, no side-by-side view, and no per-line threads. A
  full read of a diff stays on GitHub, one link away.
- A phone layout.
- Changes to what needs your approval. The risk classes and the merge binding belong to Pass 2 of
  the refinement plan.

### Anti-goals

- A packet whose opening you can't follow without reading the plan.
- A note you wrote that the session never answers.
- A merge of a commit other than the one you read.
- A page with a control you have never used.

### When a packet is sent

| Packet | Sent | Holds |
| --- | --- | --- |
| Design | Before a pass | The opening, the calls, then the design in full, unfolded. It also holds the plan when the plan is written by then, and any step you must do yourself |
| Close | When a pass's work is done | The opening, the calls, "What changed", and the reference folds |
| Stop | Mid-pass, for a judgment call on the `pass-core` list | The same parts as a close packet, with the reason the pass paused |

The `pass-core` list is an irreversible or destructive act, a secret, overspend, and a change of
scope or design.

A plan written after you approve the design goes ahead without a packet. It comes to you only when
it changes the design's scope or needs a step from you.

A call that comes up mid-pass and is not on that list does not stop the pass. The session takes its
recommended option and continues. The close packet lists each such call under "Decided for you",
with the option already applied and the same evidence fold as any other call. If you change one,
the session makes the change as a follow-up after the merge, unless you send the packet back.

The ask rules in the command still decide what counts as a call. This design changes when a call
reaches you. The table "What reaches the queue" in the refinement plan still holds at merge time.

A pass keeps its work on one branch per repo, and its pull requests stay open until the pass
closes. What happens at close depends on the pass.

- With no call and no `auth-data` path, the pull requests merge without a packet, and each adds a
  line to the digest. This is decision D1 of the refinement plan.
- With a call of either kind, an `auth-data` path, or a `## Before merge` step, the session sends a
  close packet and merges nothing until you approve.

A pull request outside a pass follows the same two rules.

A stop packet lists the steps that approving it runs, as the packet of 9 November does. Those steps
can include merging the pull requests the packet names. After an approve, the pass resumes. After a
send-back, the pass stays paused until the session sends the packet again.

### The packet page

The page is one reading column with a notes margin on its right and a short rail on its left. The
sections appear in this order.

1. **Status line.** One sentence: the kind of packet, the initiative, the pass, and the repos.
2. **Headline.**
3. **Opening.** Paragraphs that state what you are asked, what approving does, and the background.
   The length follows the topic. No rule sets it.
4. **Deep dive.** One fold, closed by default, directly under the opening. Its closed line is a
   sentence that names what is inside. Opened, it is headed prose with no folds inside it.
5. **Your calls.** An optional paragraph on what the calls have in common, then one card per call.
   A card holds the question, the context, the risk, the recommendation, the options with the
   session's pick selected, and an evidence fold. Selecting another option marks the card as
   changed and offers a "Say why" button, which opens a note on that call.
6. **Not checked.** What the session did not verify, as a warning alert. It holds nothing else.
7. **What changed.** Covered in the next section.
8. **Reference.** Three folds: reviews and checks, all files, and the steps the session runs if you
   approve. The steps are a numbered list with no controls.
9. **Decision bar.** Fixed to the bottom of the column. It states how many calls you changed and
   how many notes you wrote, and holds "Send back" and "Approve". Both button labels carry the note
   count.

Reading text is set in Spectral and controls in Karla, as Survey specifies. Every fold is a stock
daisyUI `collapse`. A fold's closed line is a title and one sentence that says what is inside.

A design packet replaces sections 7 and 8 with the design document, rendered in full.

The prototype at `specs/2026-11-10-approval-queue-redesign-prototype.html` shows a stop packet built
from the real packet of 9 November. It is the reference for layout and behavior. Its wording switch
compares three versions of the text and is not part of the product.

### What changed

The section opens with one paragraph that gives the size of the change and where most of it is.
Below it, each claim is one sentence that states a change in behavior. A claim's second line names
the pull request, the file, the line counts, and whether the path is one the plan holds for you.
Opening a claim shows the hunks that support it, from the snapshot taken at hand-over.

Each claim cites a pull request, a file, and a line range in that snapshot. The `packet --check`
command refuses a claim whose range is not in the snapshot. A call's evidence fold links to the
claim that covers its lines, so no diff appears twice on the page.

The "All files" fold lists every pull request with its body and files. Files are ordered with held
paths, workflows, and configuration first, and tests and generated files last. A file's diff loads
when its row is opened.

### Notes

Selecting text anywhere in the reading column puts a draft card in the margin, level with the
selection. The card shows the quote and an "Add note" button, and the `n` key does the same as the
button. Nothing appears over the text. Clearing the selection or pressing Escape removes the card.
Once started, the note stays in the margin beside its passage, and the passage is highlighted. A note on
the whole packet starts from a button at the top of the margin. Notes are saved as you type.

A note stores its quote and enough context to find the passage again. For prose, that is the
section, the quote, and the text on either side of it, which is the model the docs kind uses today.
For a diff line, it is the pull request, the file, the side, the line number, and the line's text
at the pinned commit.

The two buttons set what the session does with notes.

- **Approve.** The session merges the commit you read. It then works through each note and replies
  to it with one of three outcomes: fixed in a follow-up change, filed to the backlog, or answered.
  Each reply names the commit or the issue.
- **Send back.** Nothing merges. The session fixes each note and sends the packet again, with each
  note answered in place and the changed passages marked. A send-back with no note asks for one.

Before it merges on an approve, the session reads the notes. If a note objects to something the
merge itself does, the session does not merge that part and tells you.

Replies appear beside your notes on the decided packet and as lines on the digest.

### How a packet is written

The working session writes a fact file: the calls with their options, recommendation, and evidence,
the steps, the pull requests, the items it did not check, and a pointer to the initiative record.
This is close to today's packet file.

A separate agent, with none of the pass in its context, writes the reader's text from the fact
file, the initiative record, and the pull request snapshots. It runs on Fable 5.2
(`claude-fable-5-2`) at medium effort, because the brief is Anthropic's guidance for that model. It
writes the opening, the calls paragraph, each call's context, risk, and recommendation, the claims
with their line ranges, the "Not checked" text, and the deep dive.

Its style brief is the text block in "Make reports easy to follow" on Anthropic's page
[Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2),
followed by these lines.

- This is technical writing. Use literal terms and the real names of tools, files, and settings.
  No metaphor and no personification.
- No filler. Every sentence states a fact or tells the reader what to do.
- Name a thing by what it is. A project nickname is a term made up during the work.
- Write the opening as paragraphs.
- Keep session names, commit hashes, task numbers, and risk-class names out of the opening and the
  calls.

That page also says this model follows style rules closely and that stacked rules make its prose
choppy. The brief therefore replaces the packet rules in the `approval-packet` skill and the
`approval-brief.md` register. It is not added to them. The rules for the fact file stay in the
skill: what counts as a call, and how a fact cites its source.

`research/2026-11-10-writing-corpus.md` lists one published rule set as the reference behind the
brief and a few published examples, each with its reuse terms.

A note of yours that corrects wording goes to the Survey corrections log, as a chat correction does
today. The monthly prune that Pass 3 of the refinement plan sets up reads the log and changes the
brief's lines. This design adds no review step.

### The board

The app opens on the waiting packet when there is one. The left rail lists any other waiting
packet, the digest, and a link to history.

The digest lists each change that merged without you as one claim, grouped by repo, and holds the
session's replies to your notes. You can attach a note to any line. It shows no badge and no count.

History lists decided packets, newest first, with search. A decided packet opens as it was when you
decided, with your notes and the replies.

### What is removed

| Removed | Reason |
| --- | --- |
| Defer | No recorded use |
| Approve, Hold, and Send back on each part | No routine row overridden in 707 |
| Session, Me, and Skip on each step | A step you run yourself is a call or a note |
| Row notes, replies, and amend reviews | No recorded use |
| The docs kind, its editor, and `approval-queue docs` | Used six times in one week; anchored notes replace it |
| The single-`pr` kind | Last used 2026-10-17 |
| The contents rail | The notes margin takes its place |

The docs kind, its editor, and its anchors are about 3,100 lines of the app and 420 of the command.

### When things go wrong

- **A tab closes or the app restarts.** Notes are stored on the server as they are typed, and the
  page restores them.
- **A commit lands on a pull request after hand-over.** The server marks the packet out of date and
  refuses an approve until the session sends it again.
- **A passage you annotated was rewritten.** After a send-back, a note whose quote is no longer in
  the text stays in the margin with its original quote and the label "This passage changed".
- **A diff is large.** A file's fold renders at most 400 changed lines. Past that it shows the
  first hunks and a link to the file on GitHub.
- **The session has ended when you decide.** The decision and notes are stored, and a fresh session
  collects them with `approval-queue collect`.
- **The writer can't find a fact.** It leaves the fact out and lists the gap in its report. The
  working session fills the gap in the fact file or accepts the omission.

### Fit with Pass 2

The refinement plan lists eight changes to the tool in build order. None is built yet.

| Plan step | In this design |
| --- | --- |
| 1 to 3: `approval-queue merge`, the guard, the allow rule | Built first. The command reads the decision and the pinned commits, which this design keeps |
| 4: routine rows built by the command | The "Reviews and checks" and "All files" folds |
| 5: wait for pending checks | No change |
| 6: the digest lane | The digest page, the merge without a packet, and the guard's digest marker |
| 7: detached hand-over | No change. The stored decision carries the notes |
| 8: split the brief register | Replaced by "How a packet is written" |

The `approval-queue` pass builds the command and the app. The `workstation` pass changes the guard,
the allow rule, the `approval-packet` skill, and the register.

### Constraints

- The server enforces every rule that guards a merge. The page only reflects them.
- Components are stock daisyUI 5 in the Survey theme. A home-grown part needs a recorded reason in
  the repo's README.
- Every action works from the keyboard, and the Orca check that passed for notes is run again.
- The merge binding in Pass 2 (`approval-queue merge <id>`) reads the decision this design stores.

### Decided by Geoff, 2026-11-10

- The current layout is too complex, and its opening is too condensed to decide from.
- The opening and background are one section, with no fixed length.
- A deep dive is collapsed by default and has no folds inside it.
- "Your calls" opens with an introductory paragraph.
- The pass is the unit for a packet. Fewer, larger packets are better.
- Notes go with an approve and with a send-back, handled as "Notes" describes.
- The three kinds of packet, the "Decided for you" group, and the digest.
- A plan written after the design is approved goes ahead with no separate packet.
- The writer runs on Fable 5.2. The brief is Anthropic's guidance for that model, so that model
  writes the packets.
- The removals and the failure behavior above.
- The packet's text is technical writing with no filler. The fresh writer's test output clears the
  bar once its three faults are fixed.
- Claude may make small interface changes that make the page cleaner or faster to use.

### Claude's calls

- The writer is a fresh agent at medium effort. A long-running session would pay its whole context
  again to write the same text.
- The 400-line limit on a rendered file diff.
- The fold log: the app appends each fold you open to a local file, for the monthly prune.
- The keys `n` for a note and Ctrl+Enter for Approve.
- The section name "Reference", and steps shown as a numbered list.
- A call's evidence links to its claim in "What changed".
- No cold-read check by a second agent. It is added only if the monthly prune finds undefined
  terms in packets.
- A pass with no call and no `auth-data` path gets no close packet. It merges at close with a
  digest line, as D1 allows.
- Approving a stop packet runs the steps it lists, and the pass resumes.

### Left to the builder

- The fact file's exact fields and the decision file's schema, including notes and replies.
- How the app finds a prose anchor again after the text changes.
- Whether the writer runs from the `approval-queue packet` command or from the hand-over skill.
- The order of the work, and how existing decided packets render on the history page.

### Evidence

- `research/2026-11-10-audit.md`, section "Approval Queue", for the decision counts.
- `research/tools/queue-flow.py` reproduces those counts from the queue's state directory.
- `research/2026-11-10-packet-writing-test.md` for the two writing tests.
