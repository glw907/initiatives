# Packet writing test, 2026-11-10

Three runs tested whether an agent with none of a pass in its context can write a packet's text that
Geoff accepts. Each run rewrote the stop packet of 9 November, "Setup tooling overnight run"
(Approval Queue item `20261109T202146-796403`). The outputs are in `packet-writing-test/`.

## Setup

Each run was one general-purpose subagent at medium effort. Runs 1 and 2 used Sonnet. Run 3 used
Fable 5.2, after Geoff ruled on 2026-11-10 that the model the brief was written for writes the
packets. Each agent read three files: the
packet as the working session wrote it, the setup tooling design, and the setup tooling plan. It
could use no other fact. It wrote five parts: the opening, the calls, "Not checked", "What changed",
and the deep dive.

The style brief was the text block in "Make reports easy to follow" on Anthropic's page
[Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2),
followed by lines that record Geoff's corrections of the same day.

| Run | Model | Added lines | Time | Tokens | Words |
| --- | --- | --- | --- | --- | --- |
| 1 | Sonnet | Technical writing, no filler, a nickname is a made-up term | 73 s | 99,254 | 1,956 |
| 2 | Sonnet | Run 1's lines, plus: name a thing by what it is, write the opening as paragraphs, keep internal identifiers out of the opening and the calls | 51 s | 76,911 | 1,984 |
| 3 | Fable 5.2 | The same as run 2 | 81 s | 82,382 | 2,334 |

## Run 1

The request came first, the register was literal, and each call stated its risk and its
recommendation. The agent listed the facts the sources did not give it and left them out. It also
reported that the plan and the packet disagree on the cap on test runs.

It had four faults. The opening was a numbered list and six bullets under two label lines. It
carried session names, a commit hash, and a risk-class name. It defined "clean room" and then kept
using it. A few filler sentences remained, such as "The session did not verify these points."

Geoff read the opening, the calls paragraph, and the first call in the prototype. He said the
version clears his bar once those faults are fixed.

## Run 2

The opening was paragraphs. No project nickname appeared anywhere in the output: the agent wrote
"test run", "cycle", "reserved file", and "the isolated test environment". "Not checked" held only
unverified items.

Two faults remained against the brief. The opening's second paragraph begins "The background is
this." The opening also names two sessions, `cairn-cms-setup-tooling-3` and `conductor-cairn-cms`.

Geoff has not read run 2.

## Run 3

Run 3 used run 2's prompt unchanged, on Fable 5.2.

The opening is six paragraphs and 436 words. It has no signpost sentence, no session name, no commit
hash, and no project nickname. It calls the conductor "a supervising session" and the reserved files
"protected files". Session names, task numbers, and one commit hash appear only in the deep dive and
in "What changed", where the brief allows them.

The agent reported one conflict between its sources, as runs 1 and 2 did: the packet and the plan
list different protected files and describe the hold option differently. It listed four facts the
sources did not give and left them out.

The main session read the opening, the calls paragraph, the first call, and "Not checked", and
searched the whole output for the faults above. It did not check each sentence against the sources.

The prototype shows run 3's opening, calls paragraph, and first call as its default wording. Geoff
has not read it.

## Limits

- Every run used a fresh agent. None shows what a working session writes from the same brief.
- One packet was tested. A design packet and a close packet were not.
- Fable 5.2 ran once.
- The claims in "What changed" came from the packet's text. No agent read a diff, so the test
  doesn't cover a claim's line range.
- The brief held no example and no rule set beyond Anthropic's text.
