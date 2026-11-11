# Packet writing test, 2026-11-10

Two runs tested whether an agent with none of a pass in its context can write a packet's text that
Geoff accepts. Both runs rewrote the stop packet of 9 November, "Setup tooling overnight run"
(Approval Queue item `20261109T202146-796403`). The outputs are in `packet-writing-test/`.

## Setup

Each run was one general-purpose subagent on Sonnet at medium effort. It read three files: the
packet as the working session wrote it, the setup tooling design, and the setup tooling plan. It
could use no other fact. It wrote five parts: the opening, the calls, "Not checked", "What changed",
and the deep dive.

The style brief was the text block in "Make reports easy to follow" on Anthropic's page
[Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2),
followed by lines that record Geoff's corrections of the same day.

| Run | Added lines | Time | Tokens | Words |
| --- | --- | --- | --- | --- |
| 1 | Technical writing, no filler, a nickname is a made-up term | 73 s | 99,254 | 1,956 |
| 2 | Run 1's lines, plus: name a thing by what it is, write the opening as paragraphs, keep internal identifiers out of the opening and the calls | 51 s | 76,911 | 1,984 |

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

## Limits

- Both runs used a fresh agent. Neither shows what a working session writes from the same brief.
- One packet was tested. A design packet and a close packet were not.
- The claims in "What changed" came from the packet's text. Neither agent read a diff, so the test
  doesn't cover a claim's line range.
- The brief held no example and no rule set beyond Anthropic's text.
