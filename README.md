# Initiatives

This repo holds one record per initiative: a body of work that spans repos or runs longer than a single pass. Each record states the initiative's goals, its non-goals, the repos it touches, and its status. The records follow the shape of a Kubernetes enhancement proposal (KEP), trimmed to what a small team needs.

Cross-repo specs, plans, and research live next to the record they serve. A session in any repo reads the matching records at startup, so work lands where the goals say it belongs.

## Place new work

Work falls under one of three cases. Check them in order.

1. The work belongs to an initiative when it serves one of the initiative's goals and no non-goal excludes it. Put its spec, plan, and research in `<id>/specs/`, `<id>/plans/`, or `<id>/research/`, and start the plan with an `Initiative: <id>` line. An item the initiative files in another repo's backlog carries an `#initiative:<id>` tag, and the record's `STATUS.md` names the item by repo and number, so each side points to the other.
2. When no record fits, the work is ordinary work for that repo's backlog, or the start of a new initiative. A new initiative gets a record with status `proposed`.
3. A fix with no larger purpose needs no initiative.

A document that concerns one repo only stays in that repo's `docs/`, even when it belongs to an initiative.

## Add or change a record

Each record is a directory named for its `id`:

```
<id>/
├── initiative.yaml
├── README.md
└── specs/  plans/  research/
```

`initiative.yaml` holds only the fields that tools read:

```yaml
id: drafter
title: Drafter
summary: Generates cairn docs pages from page plans through a gated pipeline.
status: active
owner: glw907
created: 2026-10-12
repos: [drafter, workstation]
```

The `status` is one of `proposed`, `active`, `paused`, `done`, or `withdrawn`. The `repos` list holds GitHub repo names under `glw907`, with no owner prefix. A surface that isn't a repo, such as a Google Doc, goes in the README's "Where the work lives".

The record's `README.md` has six sections: Summary, Motivation, Goals, Non-goals, Where the work lives, and Records. The non-goals carry the most weight, because they settle whether a piece of work belongs. A status change adds a dated line to the README, so the history stays with the record.

After you edit a record, run `scripts/index` to regenerate the table below, then `scripts/check`.

## Check the records

```
scripts/check            # every state but the repos list; what CI runs
scripts/check --repos    # also checks each repos entry against `gh repo list glw907`
scripts/test.sh          # scripts/check plus every *.test.sh
```

`scripts/check` fails and names the file for each of these states: no records, a directory without `initiative.yaml`, YAML that doesn't parse, an `id` that differs from its directory name, a duplicate `id`, an unknown `status`, a missing required field, a `repos` entry that isn't a `glw907` repo, and an index that disagrees with the YAML. CI skips the `repos` state because several listed repos are private. Run `scripts/check --repos` under your own `gh` login, which sees them.

## Know the repo names

`~/Projects/workstation` is a symlink to `~/.dotfiles`, so both names refer to the same repo, `glw907/workstation`. A session's repo name comes from its `origin` remote.

## Products

A product never ends, and an initiative does, so only a bounded effort gets a record. Products go in this hand-written table, which no tool reads.

| Product | Repos | Initiatives serving it |
|---|---|---|
| cairn | cairn-cms, cairn-pub, cairn-themes | cairn-docs-standard, cairn-pub-rebuild, cairn-dubplate-reshape |
| Docs system | drafter, workstation | docs-system, cairn-docs-standard |
| Club site | aksailingclub-org, aksailingclub-legacy | asc-cutover |
| Workstation | workstation, initiatives, standards | repo-organization, approval-queue, monthly-model-review, workstation-secrets, shared-standards, dev-speed, claude-config-alignment |

## Index

<!-- index:start -->
| Initiative | Status | Repos | Summary |
|---|---|---|---|
| [907.life rebuild](907-rebuild/README.md) | active | 907-life, survey, household-it | Rebuilds 907.life on cairn rc.4 from the published tools alone, on a Survey cairn theme, to test the engine and its tooling. |
| [Approval packets](approval-packets/README.md) | done | approval-queue, workstation, dubplate, poplar | Turns Design & PR Approvals into one packet per session hand-over, grouped by initiative, with at most three researched asks for Geoff. |
| [Approval queue](approval-queue/README.md) | active | approval-queue, workstation | Puts each PR, design, and triage list in front of Geoff in one app and returns his decision to the session. |
| [ASC cutover](asc-cutover/README.md) | active | aksailingclub-org, aksailingclub-legacy | Takes the rebuilt club site live in place of the legacy site and retires the old one. |
| [Cairn docs standard](cairn-docs-standard/README.md) | active | cairn-cms, workstation, ecxc-ski, 907-life, aksailingclub-org, xcathletes-org, cairn-pub | Keeps every cairn-family docs surface on one published base style guide plus a recorded register. |
| [cairn and dubplate reshape](cairn-dubplate-reshape/README.md) | active | cairn-cms, dubplate, workstation | Moves cairn-cms and dubplate onto the workstation's Claude tooling and its spec-built process, from one audit of both repos and one approved spec for each. |
| [Cairn.pub rebuild](cairn-pub-rebuild/README.md) | proposed | cairn-pub | Would rebuild cairn.pub on the current cairn as the site the docs system publishes to. |
| [cairn site setup](cairn-setup/README.md) | proposed | cairn-cms, cairn-pub | Replaces create-cairn-site's wizard with cairn new, a Go setup command with one browser approval chain, an agent lane, a setup skill, and a standard starter set. |
| [cc-desk](cc-desk/README.md) | active | cc-desk, workstation, approval-queue | Replaces the approval queue and the desk with a status page that only reads, a terminal desk for decisions, and a forecast of the next decision session. |
| [cf CLI and site retirement](cf-cli-and-site-retirement/README.md) | proposed | workstation, cairn-cms, cairn-themes, household-it, phonebook, ecxc-ski, cairn-pub, aksailingclub-org | Makes Cloudflare's cf CLI the workstation's default and moves the cairn-cms engine onto it, and retires ecxc-ski, cairn-pub, and aksailingclub-org into archives so each site's rebuild starts clean on cf. |
| [Claude configuration alignment](claude-config-alignment/README.md) | active | workstation, standards | Brings the workstation's Claude Code configuration into line with Anthropic's documented practice and well-cited community practice, before anything else about how work runs here changes. |
| [Credential and mail hygiene](credential-hygiene/README.md) | active | workstation, household-it | Reorganizes Proton Pass into vaults by who may read them, gives Claude one consistent way in, and moves technical mail to a mailbox Claude can read, so the personal mailbox carries personal mail only. |
| [Development speed](dev-speed/README.md) | active | workstation, cairn-cms, aksailingclub-org, poplar, cairn-pub | Cuts the time a change takes from approved design to merged on every project on this workstation, with every quality gate still running. |
| [Docs system](docs-system/README.md) | active | drafter, workstation | Builds the pipeline, outline standard, and Claude infrastructure that handle docs for every project. |
| [Dubplate server](dubplate-server/README.md) | active | dubplate | Builds the greenfield dubplate server that gives a group one well-organized music library. |
| [ECXC rebuild](ecxc-rebuild/README.md) | proposed | ecxc-ski | Would rebuild ecxc.ski on the current cairn once the cairn docs standard is complete. |
| [Household phonebook](household-phonebook/README.md) | done | phonebook, household-it, survey | Serves one shared phonebook to the household's Yealink phones and a web app from a Cloudflare Worker. |
| [Lean project pattern](lean-project-pattern/README.md) | done | dubplate, workstation, standards | Settles one mainstream pattern for how a project holds its rules, decisions, and build order, so agents write lean, well-architected code, and pilots it on dubplate. |
| [Monthly model review](monthly-model-review/README.md) | active | workstation | Reviews the Claude models, effort settings, and skills each month and logs the result. |
| [Public phonebook](phonebook-public/README.md) | proposed | phonebook | Would publish a scrubbed copy of the household phonebook, with a README explaining the setup and what the build taught, so others can make their own. |
| [Poplar re-founding](poplar-refounding/README.md) | active | poplar | Rebuilds the poplar email client from the ground up against a settled architecture. |
| [Repo organization](repo-organization/README.md) | active | initiatives, workstation, drafter, approval-queue, dubplate, poplar, cairn-cms, 907-life, aksailingclub-org, cairn-pub, cairn-themes, ecxc-ski, phonebook, xcathletes-org | Gives every initiative a record, moves past work to the repo that owns it, and retires unused repos. |
| [Self-hosting](self-hosting/README.md) | proposed | workstation, dubplate, poplar, household-it | Would move mail, photos, music, and passwords off Fastmail, PikaPods, and 1Password onto two Hetzner EU servers and Proton Pass, with backups in Cloudflare R2 and a runbook. |
| [Shared standards](shared-standards/README.md) | active | standards, workstation, cairn-cms | Publishes the skills, registers, and agents an outside developer needs as a Claude Code plugin marketplace, and carries the agent-first pattern for cairn-cms. |
| [Survey house style](survey-house-style/README.md) | done | survey, survey-notes, workstation, cairn-themes, approval-queue, phonebook, household-it, cairn-cms, drafter, poplar, dubplate | Would make Survey the house style for every house tool, visual and written, kept in one public repo every repo pins by tag and improved from Geoff's corrections. |
| [cairn technical beautification](theme-garden/README.md) | active | cairn-cms, survey, cairn-pub | Makes a clean, consistent, idiomatic, and beautifully minimal version of the cairn engine. It also gives cairn one standard way to package, store, and host public themes, a catalog of house themes that cairn new installs from, a theme viewer and check, and a conformance set every theme renders. |
| [Workstation secrets](workstation-secrets/README.md) | proposed | workstation | Would track the age-encrypted secrets across both workstations so no machine holds one the other lacks. |
| [XC Athletes data contract](xcathletes-data-contract/README.md) | done | xcathletes-org | Publishes a versioned, stack-neutral data contract so an athlete's training data stays portable. |
<!-- index:end -->
