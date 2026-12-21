# Status

The initiative closed on 2026-12-20. The Proton Pass cleanup finished that day, and the dubplate
sender spec merged as household-it #58, with its probe recorded and the Fastmail-script retirement
filed as household-it #106.

## Left with Geoff

- Change HealthCare.gov and the Anthropic account to their own m.907.life masks. Neither blocks
  the close.
- Run the one-line sitting that moves the Politico mask from `Infrastructure` to `Private`, where
  its login is: `pass-sitting ~/.local/state/credential-hygiene/politico-mask-move.jsonl`, then the
  same with `--apply`. The agent's `item move` refuses a mask with "NotExists".
- Approve the household-it commit that renames two router items in `docs/systems/network.md` and
  `secrets/registry.md`. The edit is ready in the mail-kinds session. The Pass items are already
  renamed, and the dotfiles registry matches (`44fe3cb9`).

## Follow-up work

Open backlog items still tagged `#initiative:credential-hygiene`: household-it #62, #63, #64, and
#106; dotfiles #51 and #181.
