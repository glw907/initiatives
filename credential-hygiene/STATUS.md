# Status

Geoff approved the dubplate sender spec on 2026-12-19 ("spec approved"). It is
`~/Projects/household-it/.claude/plans/2026-12-19-dubplate-sender-spec.md`, and it moves dubplate's
sign-in mail off the closed Fastmail account onto a send-only `dubplate@907.life` login on ward.

## Current state

- The spec has two tasks, both Ask. `store` runs in `~/.dotfiles` and changes the age store and its
  registry. `account` runs in household-it and adds the Stalwart login. `account` waits on `store`.
- After both merge, the session Geoff talks to applies ward and runs the send probe from orpheus.
  Then it files the backlog item that retires the Fastmail migration scripts.
- The Proton Pass cleanup runs beside it from the same session. Renames and most moves are done;
  14 vault moves and two trashes of dead Fastmail logins remain.

## Launch prompt

```text
Start the chain for /home/glw907/Projects/household-it/.claude/plans/2026-12-19-dubplate-sender-spec.md by building-from-specs "Chains": run the launch checks and the usage read, then arm `/loop 15m Run one chain tick for /home/glw907/Projects/household-it/.claude/plans/2026-12-19-dubplate-sender-spec.md, by building-from-specs "Chains".`
```
