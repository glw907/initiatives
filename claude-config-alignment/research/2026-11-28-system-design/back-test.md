# Testing the finding method on two old designs

Run on 2026-11-28 for the system-design brainstorm. [`research.md`](research.md) holds the published
sources for the method. [`example-cairn.md`](example-cairn.md) and
[`example-dubplate.md`](example-dubplate.md) hold what each repo later reworked.

Four fresh readers were given the design documents that existed before each repo's costliest
choice. On cairn-cms, both readers ranked first the choice that later deleted 113,339 lines. On
dubplate, both named the cause of the November cleanup in general terms, and one named where
settings should live. Neither named the duplicated types, the health-check rows, or the enum
spellings that the cleanup fixed. The test supports two readers working apart and a record that
names the plainest option. It also shows that no reading of a design finds every choice, so the
list has to stay open while the system is built.

## What each reader was given

| Design | Documents, as committed | Lines | What happened later |
| --- | --- | --- | --- |
| cairn-cms, the Go setup tool | `docs/superpowers/specs/2026-08-13-go-successor-tool-design.md` at `7d51e7432` (2026-08-13) | 115 | The Go module's first commit, `22842269b`, came 32 days later. `tool/` was deleted between 2026-11-17 and 2026-11-20: 943 files and 113,339 lines. |
| dubplate, the server | `docs/superpowers/specs/2026-09-02-greenfield-server-build.md` and `2026-09-01-dubplate-organizer-design.md` at `90cac7ab` (2026-09-02) | 470 and 698 | Three structure tasks (1,090 planned minutes), then a ten-task cleanup after a read found 633 findings (3,059 planned minutes). |

Each design had two readers, both on Opus at high effort, with no other context. The first screened
candidate choices with Zimmermann's seven tests and ranked the ones that passed by what reversing
them would cost. The second wrote a pre-mortem, which starts from a failure and works back to the
early choices that could have caused it. Both were told that agents would write the code, that
agents copy the patterns already in a repository, and that agents add code more readily than they
remove it. The four briefs are in [`back-test-briefs/`](back-test-briefs/), word for word.

The quotes below come from the readers' reports. They are model output, kept here as the test's
result.

## Cairn-cms: both readers ranked the costly choice first

The pre-design recorded the choice and its alternatives. It says a "Node TUI" was "considered and
declined on taste, not capability", and that the sitting "first recommended a protocol frontend"
and then chose a "Successor engine". The record did not stop the loss.

| Reader | Ranked first | The plain option it named | The cheap check it named |
| --- | --- | --- | --- |
| Screen | "Go reimplements the whole engine; it does not render the Node engine's output." | "keep the Node engine and fix the stated pains ... in its output, or put a Go TUI over Node's event stream" | "write the retirement criteria now. Port one full chapter end to end and count the hours and the bugs." |
| Pre-mortem | "Two full engines, and parity is never declared." | "the protocol frontend the sitting first recommended, or just fix the Node CLI's output" | "tag each pain in decision 1 as engine or presentation. Every one comes out presentation, which takes away the reason to rewrite the engine." |

The repo's stated reason for the deletion was "It couldn't share code with the engine". Both
readers named that cost before any code existed. The screen reader put it as "two engines that must
reach parity. Agents will add features to whichever engine is open, so the two drift."

The screen reader passed over the language choice itself: "Go and bubbletea under poplar's
elm-conventions: proven on this team before; not new." It caught the consequence, a second engine,
and missed the cause.

Three things follow for the method.

- A record that lists alternatives is not enough. This one listed them and said the pick was taste.
  It did not name the plainest option that met the stated need, the cost of holding two engines, or
  what would retire the first one. Its open questions included "the retirement criteria and window
  for the Node CLI".
- The check that would have settled it traces the pick to the need. The design's four stated pains
  were all about what the terminal showed. A second engine answers none of them.
- The pick was partly Geoff's preference. The document says "the owner prefers writing Go tools". A
  preference is his to hold. The method's job is to put the price beside it before he rules.

## Dubplate: the cause was named, the instances were not

| What the cleanup later fixed | Screen reader | Pre-mortem reader | Found? |
| --- | --- | --- | --- |
| Shared types coined again in each package: three Actor types, four "no valid session" sentinels, "Seam" naming five types | Item 4, the HTTP contract arriving last: "Agents will copy rung 5's handler shape, which is written before `ops` exists." | Story 1: "rungs 5 and 7 to 12 each invent their own handler shape, identity check and error format. Agents copy the rung-5 shell." | The cause, yes. The named types, no. |
| No read across packages until late | Not named | Story 2: "duplication across packages and drift between rungs are invisible to a per-diff review." | Yes, by one reader |
| Settings declared in the command folder, then moved to each owning package | Listed below its cut: "the config wall and threshold registry (test 5)" | Story 3. Its plain option: "each package owns its own `Config` struct with zero-value defaults". | Yes, by one reader |
| Exports and interfaces built ahead of a caller (241 functions nothing called) | "The design pays for an `ops` interface, a contract suite ... all for a second implementation and a TUI this initiative never builds." | "an ops interface 'designed for two implementations from day one' when only one is built" | Yes, by both |
| The forward-auth front and the Navidrome pieces, deleted on 2026-10-05 after a product ruling | Items 5 and 9: the design "departs by building both" sign-in paths | "an identity seam with alternative forward-auth fronts", listed as more than the purpose needs | Flagged as heavy by both. The ruling was a change of mind. |
| Health-check rows in nine shapes | Not named | Not named | No |
| Kebab and snake spellings of the same enums | Not named | Not named | No |
| Ids parsed several ways | Not named | Not named | No |
| Functions over the complexity bar | Not named | Not named | No. A linter finds these. |

The pre-mortem reader said of its first two stories that they "are far more likely than the rest,
and they compound each other". Its cheapest prevention for the first was "a one-page rung-1
decision record that fixes the handler signature, the middleware order ..., the error envelope and
the ops method shape".

The readers also named choices whose later cost this study did not measure: how a file path is
represented, the concurrency model, the layout template syntax, and FLAC tag writing. Sixteen items
came back across the two lists. About six match rework the repo records.

## What the test supports

- Two readers working apart find more than one. Each dubplate reader found something the other
  missed, and the cairn readers disagreed about the language choice.
- The first item on each list was the costly one in three of the four reads. The fourth, the
  dubplate screen, put the `ops` interface first, which the repo later trimmed (`c446c3be`, "Take
  catalog and the job operations off the web API").
- Both readers' paragraph on where the design was heavier than its purpose matched what was later
  deleted or trimmed in both repos. The dubplate designs were written for "no third-party developer
  audience" and still carried machinery for a second implementation.
- A reading of the design finds kinds of trouble. It does not find each instance. The nine row
  shapes and the two enum spellings did not exist until several packages had been written, and the
  dubplate history says the same: "the 9 doctor shapes showed only once several rungs had added
  code". A shape that every package will repeat has to be settled when the first package needs it,
  and a tool has to hold it after that.

## Limits of the test

- Each pre-mortem brief described a failure close to the one that happened. The cairn brief said a
  large part was thrown away after a year. The dubplate brief said a review found hundreds of
  findings. A real pre-mortem has no such hint. The screen briefs carried no hint, and the cairn
  screen still ranked the costly choice first.
- The readers were told to open only the named files. Each listed the files it opened, and all four
  lists hold only the named files. Nothing enforced it.
- Two designs are a small sample, and one person chose both.
- The test checks whether the choice would have been found. It can't show that Geoff would have
  ruled differently, or that a record would have been followed.
