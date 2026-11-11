# Published rules and examples for packet writing, 2026-11-10

One subagent collected these from the web on 2026-11-10 for the Approval Queue packet redesign
(`specs/2026-11-10-approval-queue-redesign-design.md`). Geoff asked for a starting corpus of published
technical writing: rule sets and examples.

The reuse terms are as the agent recorded them from each site. The main session did not recheck
them. This file links to each source and stores no excerpt, so no reuse term is exercised here.

## How the design uses this

The packet writer's brief is Anthropic's published text plus five lines. The writer loads none of
the sources below. They are the reference for a person or a session that revises the brief, and the
monthly review reads them when a correction suggests a missing rule.

The base rule set is Google Technical Writing One. Its units are literal and technical, each gives
rewrites of a bad sentence, and its license allows reuse. The Google developer documentation style
guide's "Highlights" page is the one-page checklist.

## Rule sets

| Source | Reuse terms | Covers |
| --- | --- | --- |
| [Google, Technical Writing One: words](https://developers.google.com/tech-writing/one/words) | CC BY 4.0 | Define terms, use terms consistently, acronyms, ambiguous pronouns. |
| [Google, Technical Writing One: active voice](https://developers.google.com/tech-writing/one/active-voice) | CC BY 4.0 | Actor + verb + target; convert passive to active, with paired rewrites. |
| [Google, Technical Writing One: clear sentences](https://developers.google.com/tech-writing/one/clear-sentences) | CC BY 4.0 | Choose strong verbs, name the actor, reduce "there is / there are", paired rewrites. |
| [Google, Technical Writing One: short sentences](https://developers.google.com/tech-writing/one/short-sentences) | CC BY 4.0 | One idea per sentence, convert long sentences to lists, cut extraneous words. |
| [Google, Technical Writing One: lists and tables](https://developers.google.com/tech-writing/one/lists-and-tables) | CC BY 4.0 | When to use bullets, numbers, tables; parallelism. |
| [Google, Technical Writing One: paragraphs](https://developers.google.com/tech-writing/one/paragraphs) | CC BY 4.0 | Write an opening sentence, one topic per paragraph, answer what, why, and how. |
| [Google, Technical Writing One: audience](https://developers.google.com/tech-writing/one/audience) | CC BY 4.0 | Define the audience, determine what it needs to learn, sample audience analysis. |
| [Google dev docs style guide](https://developers.google.com/style/highlights) | CC BY 4.0 | One-page rule list (tone, grammar, formatting). |
| [Google developer documentation style guide: voice and tone](https://developers.google.com/style/tone) | CC BY 4.0 | Voice and tone. Contains a "knowledgeable friend" figure and "personality"; treat with care for a no-figures register. |
| [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice) | Not stated (© Microsoft); link and short quote | Ten tips with Replace this / With this pairs. Leans conversational and brand-voice. |
| [GSA Digital.gov (plain language)](https://digital.gov/guides/plain-language/writing/) | Public domain in effect | Active voice, short words, short sections, with example pairs. plainlanguage.gov now redirects here. |
| [GSA Digital.gov](https://digital.gov/guides/plain-language/principles/) | Public domain in effect | Audience, organize, short and simple, avoid jargon. |
| [GOV.UK content guidance](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language/) | OGL v3.0 | Words to avoid, explain specialist terms on first use, must/need/can, 5-sentence and 25-word limits. |

## Examples

| Source | Kind | Reuse terms | What it shows |
| --- | --- | --- | --- |
| [Google eng-practices](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) | Paired guidance | CC BY 3.0 | Says what and why first, gives bad descriptions beside good ones, and names the future reader. |
| [Michael Nygard, Cognitect, 2011](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | Decision request | CC0 | A decision record written as "We will..." sentences, with all consequences (good, bad, neutral) listed. |
| [Jacob Kaplan-Moss, 2021](https://jacobian.org/2021/jan/30/soccr) | Decision request | Not stated (© author); link and short quote | Decision brief order (situation, options, criteria, comparison, recommendation) and when to put the recommendation first. |
| [Harvard Kennedy School](https://www.hks.harvard.edu/sites/default/files/Academic%20Dean%27s%20Office/communications_program/digital_resources/REV%202026_how_to_pol_mem.pdf) | Decision request | Not stated; link and short quote | Quantify the problem, state problem and solution in the first paragraph, then compare options against criteria. |
| [blink-dev Intent to Ship, 2026-06-25](https://groups.google.com/a/chromium.org/g/blink-dev/c/rFiZF7fPIv4/m/mOZkJI1kAAAJ) | Decision request | Not stated; link and short quote | A fixed-field decision request with Summary, Motivation, and a per-area Risks block. |
| [Python PEP 584](https://peps.python.org/pep-0584/) | Decision request | Public domain / CC0 | An Abstract of one sentence, then a Motivation that lists what is wrong with each current option. |
| [Rust RFC 2005](https://github.com/rust-lang/rfcs/blob/master/text/2005-match-ergonomics.md) | Decision request | MIT or Apache-2.0 | A Summary that shows before and after code, plus a short Drawbacks section. |
| [Jonathan Corbet, LWN.net, 2024](https://lwn.net/Articles/994322) | Change explained | CC BY-SA 4.0 | A first paragraph that states the change, its history, and its status for a reader who missed it. |
| [Russ Cox, Go blog, 2024](https://go.dev/blog/randv2) | Change explained | CC BY 4.0 | States the constraint, the problem, and what the post will cover in the first two paragraphs. |
| [Go project](https://go.dev/doc/go1.22) | Change explained | CC BY 4.0 | Opens with the compatibility promise, then explains each language change with a before and after. |
| [Rust Release Team, 2024](https://blog.rust-lang.org/2024/05/02/Rust-1.78.0/) | Change explained | MIT/Apache 2.0 | Explains each feature by showing the old compiler output, then the new. Opening paragraphs are boilerplate; use only the feature sections. |
| [PostgreSQL project](https://www.postgresql.org/docs/17/release-17.html) | Change explained | PostgreSQL License | Puts "Migration" (what breaks) before the change list, one reason per incompatible change. |
| [Linux kernel docs](https://docs.kernel.org/process/submitting-patches.html) | Change explained | Not stated in file | "Describe your problem, then user-visible impact, then the change"; the cover-letter order. |
| [David Anderson, Tailscale](https://tailscale.com/blog/how-nat-traversal-works) | Change explained | Not stated (© Tailscale); link and short quote | Plain explanation of a hard networking topic; conversational, so use for structure, not register. |
| [John Graham-Cumming, Cloudflare, 2019](https://blog.cloudflare.com/cloudflare-outage/) | Incident write-up | Not stated; link and short quote | Opens with duration, user-visible symptom, and "this was not an attack", before cause. |
| [GitLab, 2017](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/) | Incident write-up | Not stated; link and short quote | Opens with impact in counts (5,000 projects, 700 accounts), then a "Why" chain. Includes an apology paragraph to avoid copying. |
| [Google SRE book, App. D](https://sre.google/sre-book/example-postmortem/) | Incident write-up | CC BY-NC-ND 4.0 (no derivatives) | Header block: Summary, Impact, Root Causes, Trigger, Resolution, Detection, then action items. |

## Gaps

- No finished public decision memo was found that is both well written and free to reuse. Two
  military templates refused the fetch, and one university page renders by script.
- Oxide RFD 1 and Kubernetes KEP-753 were read and rejected. The first describes a process, and the
  second is mostly template comments.
- `plainlanguage.gov` pages now redirect, so the Digital.gov pages stand in for them.
- The decision-request examples with open terms are thin. The Nygard decision record and PEP 584
  are the two that allow reuse.
