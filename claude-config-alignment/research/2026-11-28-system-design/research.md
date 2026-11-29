# Planning a large system before agents build it

Read on 2026-11-28 for the system-design brainstorm. Two companion files hold the planning history
of the worked examples: [`example-dubplate.md`](example-dubplate.md) and
[`example-cairn.md`](example-cairn.md). A third, [`back-test.md`](back-test.md), tests the method
for finding hard-to-reverse choices on both.

Anthropic documents how to write one spec and build from it. It says nothing about architecture
documents, decision records, the order of features across a system, or how much design a system
deserves before code. Outside practice fills that gap with a small core that the sources share.
Write down the few choices that are hard to reverse before code depends on them. Prove them with
one thin slice that runs end to end. Keep one ordered list of the work, and detail only the piece
that is next. The critics of spec-driven development attack the opposite habit, a stack of long
documents written before any code. Both example repos show the gap. Dubplate's largest rework came
from shared shapes that each package settled again before anyone wrote them down. Cairn's came from
a choice that was written down with its alternatives, without the plainest option or the cost of
holding the pick beside it.

## How to read the labels

| Label | Meaning |
| --- | --- |
| documented | An Anthropic page. The quote was found word for word in a raw copy of the page. |
| published | A page outside Anthropic. The quote was found word for word in a raw copy of the page. |
| published (reader's copy) | A page outside Anthropic that a research reader fetched. The reader's tool returns extracted text, so the wording is close but was not checked against a raw copy. |
| unverified | A search summary only, or a page that did not load. |

## What Anthropic documents

| Finding | Label | Source | Quote |
| --- | --- | --- | --- |
| The agent interviews the person, and the spec goes in a file. | documented | [Best practices](https://code.claude.com/docs/en/best-practices) | "Interview me until you could write the spec, then write it to SPEC.md." |
| A fresh session builds from the spec. | documented | Best practices | "start a fresh session to build from it, so the build begins with a clean context and a written definition of done." |
| A planner should state what to deliver and leave the path to the builder. | documented | [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps) | "if the planner tried to specify granular technical details upfront and got something wrong, the errors in the spec would cascade into the downstream implementation" |
| The same post tells the planner where to stop. | documented | Harness design | "to stay focused on product context and high level technical design rather than detailed technical implementation" |
| Each piece of work gets its definition of done before any code. | documented | Harness design | "agreeing on what "done" looked like for that chunk of work before any code was written" |
| A builder grades what it built too kindly, so a separate reader checks it. | documented | Harness design | "agents reliably skew positive when grading their own work" |
| Every added step should be tested again as models improve. | documented | Harness design | "every component in a harness encodes an assumption about what the model can't do on its own" |
| One feature a session, because an agent overreaches. | documented | [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | "the agent tended to try to do too much at once" |
| A written list of features stops an early claim of done. Agents change only its status field. | documented | Effective harnesses | "We prompt coding agents to edit this file only by changing the status of a passes field" |
| A file layout and an architecture summary don't belong in `CLAUDE.md`. | documented | Best practices, "What you can stop doing" | "Claude reads the repo itself. Only write down what isn't in there." |
| Always-loaded files stay short. | documented | [Memory](https://code.claude.com/docs/en/memory) | "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." |
| A design document with acceptance criteria is a fit input for a long run. | documented | [Goal](https://code.claude.com/docs/en/goal) | "Implementing a design doc until all acceptance criteria hold" |
| The person keeps three jobs. | documented | Best practices | "starting it, deciding what "done" means this time, and approving the merge at the end" |
| Dependent work stays in one line, never in parallel. | documented | [Agent teams](https://code.claude.com/docs/en/agent-teams) | "For sequential tasks, same-file edits, or work with many dependencies, a single session or subagents are more effective" |
| Add structure only when it pays. | documented | [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | "finding the simplest solution possible, and only increasing complexity when needed" |

### What Anthropic leaves unsaid

No Anthropic page read for this file covers any of the following. Each line is an absence found by
a reader who searched the pages above plus the large-codebases, workflows, permission-modes,
common-workflows, and prompting pages.

- What an architecture document or a decision record holds, who writes it, or when.
- How to order features across a system by risk, dependency, or value.
- How much design a system of a given size deserves before code.
- A prototype or a spike as a planning step.
- Requirements beyond the spec the person approves: priorities, conflicts, a launch bar.

Three newer engineering posts were seen only as titles and stay unverified: "Scaling Managed
Agents", "The components of agent memory", and "Demystifying evals for AI agents".

## What the spec-driven methods put above one feature

Every method read has the same three documents for one feature: what, how, and steps. They differ
in what sits above.

| Method | Above one feature | Order across features | Sizing rule | Label and source |
| --- | --- | --- | --- | --- |
| GitHub Spec Kit | One rules file, the constitution: "Create a constitution once per project and repeat the remaining steps for each feature." | None. Features are numbered as they are written. | None stated. | published, [README](https://github.com/github/spec-kit) |
| Kiro | Three always-loaded files for product, stack, and structure: "Steering gives Kiro persistent knowledge about your project through markdown files." | None stated. | A quick mode that skips the approval stops. | published, [Steering](https://kiro.dev/docs/steering/) |
| BMAD | A product document, an architect role, and a top-level plan: a planner agent "sizes the work and writes the initiative (the top-level plan) or epic (one cohesive capability)". | The planner agent sizes and slices. No ordering rule was on the pages that loaded. | Two tracks: "a single clear change goes straight to `bmad-build` with no planning documents at all." | published, [BMAD docs](https://docs.bmad-method.org/) |
| OpenSpec | Specs grouped by domain that describe current behavior. Each change carries only its difference, merged in at the end. | None stated. | "Use the lightest level that still makes the change verifiable." and "Most changes should stay in Lite mode." | published, [Concepts](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/concepts.md) |
| Harper Reed | Three files in the repo: a spec, an ordered plan of prompts, and a checklist. | The checklist: "This is good for keeping state across sessions." | None. The author calls it a solo method. | published, [My LLM codegen workflow](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/) |

Three readings follow. The only layer every method shares above a feature is one short file of
project-wide rules. No method names decision records. No method gives a rule for the order of
features across a system.

Spec Kit calls its rules file "a set of immutable principles that govern how specifications become
code" (published, [spec-driven.md](https://raw.githubusercontent.com/github/spec-kit/main/spec-driven.md)).
Böckeler describes it as "a very powerful rules file that is heavily used by the workflow"
(published, [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)).

## What the critics found

| Finding | Label | Source | Quote |
| --- | --- | --- | --- |
| Long specs cost more to review than the code. | published | Böckeler, martinfowler.com | "I'd rather review code than all these markdown files" |
| A fixed workflow is too heavy for small work. | published | Böckeler | "sledgehammer to crack a nut" |
| A spec doesn't guarantee the agent follows it. | published | Böckeler | "I frequently saw the agent ultimately not follow all the instructions" |
| She doubts heavy design before code. | published | Böckeler | "I'm very skeptical that lots of up-front spec design is a good idea, especially when it's overly verbose" |
| Spec-driven development sat at Assess in November 2025. | published | [Thoughtworks Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development) | tools "generate lengthy spec files that are hard to review" |
| One trial produced 2,577 lines of markdown for one feature. | published | [Scott Logic](https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html) | "I am a lot more productive without SDD, around ten times faster." |
| Big design before code stacks guesses. | published | [Marmelab](https://marmelab.com/blog/2025/11/12/spec-driven-development-waterfall-strikes-back.html) | "piles up hypotheses" and "review time doubles" |
| A defender says the spec is what gets iterated. | published (reader's copy) | [Brooker](https://brooker.co.za/blog/2026/04/09/waterfall-vs-spec) | "The specification is the thing being iterated on, rather than the implementation." |

The trials are single authors on single features. One survey paper,
[arXiv 2602.00180](https://arxiv.org/html/2602.00180v1), calls the evidence of benefit "nascent" and
names "Specification rot" as the cost of specs kept after the code changes (published, reader's
copy).

## Decision records

| Finding | Label | Source | Quote |
| --- | --- | --- | --- |
| A record covers one decision and is short. | published | [Nygard](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | "The whole document should be one or two pages long." |
| The decisions worth a record fall in five kinds. | published | Nygard | "structure, non-functional characteristics, dependencies, interfaces, or construction techniques" |
| Decisions arrive over the life of a project. | published | Nygard | "Not all decisions will be made at once, nor will all of them be done when the project begins." |
| The smallest record has three parts. | published | [AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | "At a minimum, each ADR should define the context of the decision, the decision itself, and the consequences" |
| A record is proposed, read, and accepted before it governs. The read is short. | published | AWS | "10 to 15 minutes should be enough" |
| An accepted record never changes. A new record replaces it. | published | AWS | "it becomes immutable" |
| Code review cites the record, so the record comes before the code. | published | AWS | the reviewer "shares a link to the ADR" |
| With agents, the agent proposes the record. | published | [Davidson, O'Reilly Radar](https://www.oreilly.com/radar/coding-agents-love-decision-records/) | "Propose new ADRs or updates to existing ones when a change introduces or revises a durable product or architectural decision." |
| A stated reason keeps an agent from treating a detail as a rule. | published | Davidson | "less likely to mistake an implementation detail for a foundational rule" |
| An agent obeys a stale record to the letter. | published | Davidson | an agent kept an "outdated storage abstraction across a new feature because an ADR still described it as mandatory" |

No source sets a hard rule on timing. The AWS process is the clearest case for writing the record
before the code. Nygard allows a record at any point. The cost of the AWS process is a team meeting
for each decision, which a workstation with one person would replace with a fresh reader.

## Architecture summaries and checks

| Finding | Label | Source | Quote |
| --- | --- | --- | --- |
| A study of repository context files found they did not raise task success and raised cost. | published | [arXiv 2602.11988](https://arxiv.org/html/2602.11988v1) | "context files tend to reduce task success rates compared to providing no repository context, while also increasing inference cost by over 20%" |
| The same study found agents follow the instructions, and summaries of the repository don't help. | published | arXiv 2602.11988 | "they do not function as effective repository overviews" |
| Its advice is to write less. | published | arXiv 2602.11988 | "human-written context files should describe only minimal requirements" |
| A hand-written architecture page should be short and seldom changed. | published | [matklad](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html) | "Keep it short: every recurring contributor will have to read it." and "revisit it a couple of times a year" |
| A design property that can be measured belongs in an automated check. | published | [Thoughtworks Radar](https://www.thoughtworks.com/radar/techniques/architectural-fitness-function) | "objective integrity assessment of some architectural characteristics" |

The study tested single fixes on existing repositories. It did not test whether a growing design
stays consistent across many tasks, so it weighs against a summary page and leaves decision records
untested. No reader found a published measurement of agents drifting from an architecture document.

## Ordering the work

| Finding | Label | Source | Quote |
| --- | --- | --- | --- |
| The first piece is one thin function that runs end to end. | published (a page quoting Cockburn) | [Walking skeleton](https://bensguide.substack.com/p/walking-skeleton) | "A Walking Skeleton is a tiny implementation of the system that performs a small end-to-end function." |
| It joins the main parts. The parts may change later. | published (same page) | Walking skeleton | "It need not use the final architecture, but it should link together the main architectural components." |
| Code that proves the direction is kept. Code that answers a question is thrown away. | published | [Hunt and Thomas, Artima](https://www.artima.com/articles/tracer-bullets-and-prototypes) | "one thin line of execution goes end to end" and "Prototypes are for your learning." |
| Design effort goes where a named risk is. | published | [Fairbanks](https://www.methodsandtools.com/archive/agilearchi.html) | "Identify and prioritize risks", "Select and apply a set of techniques", "Evaluate risk reduction" |
| Decide when waiting would close an option. | published | [Poppendieck, relayed by Coding Horror](https://blog.codinghorror.com/the-last-responsible-moment/) | "the moment at which failing to make a decision eliminates an important alternative" |
| An ordered list in the repo is the memory a fresh session lacks. | published | [Beck](https://newsletter.kentbeck.com/p/augmented-coding-beyond-the-vibes) | "find the next unmarked test in plan.md" |
| Detail only the committed piece, and keep later pieces coarse. | unverified | Patton, *User Story Mapping*, chapter 16 | The page returned an error. Only a search summary of "now, next, later" was read. |

The sources support this order: the end-to-end slice first, then the riskiest unknown, then the
rest by value. No fetched page states an order by dependency, though the skeleton implies one. A
spike with a fixed time limit is common practice that no fetched page states (unverified).

## How much to design before code

| Finding | Label | Source | Quote |
| --- | --- | --- | --- |
| Some design comes first. | published | [Fowler, Is Design Dead?](https://martinfowler.com/articles/designDead.html) | "I think there is a role for a broad starting point architecture." |
| What makes design hard is what can't be undone. | published | Fowler | "one of the main source of complexity is the irreversibility of decisions" |
| Choices that can be undone get a light process. | published | [Bezos, 2016 letter](https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders) | "Many decisions are reversible, two-way doors. Those decisions can use a light-weight process." |
| A design document is worth writing only when the answer isn't obvious. | published | [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/) | "whether the solution to the design problem is ambiguous" |
| Review of a design has a cost. | published | Design Docs at Google | "a dangerous trap of overhead" |

Fowler names the choices he would settle first: "how to layer the application, how you'll interact
with the database (if you need one)". All of these sources rest on judgment. None gives a number.

## What changes when agents build

| Finding | Label | Source | Quote |
| --- | --- | --- | --- |
| The person's review is the limit on the whole line. | published | [Willison](https://simonwillison.net/2025/Oct/5/parallel-coding-agents/) | "the natural bottleneck on all of this is how fast I can review the results" |
| A spec the person wrote makes the review cheaper. | published | Willison | "Code that started from your own specification is a lot less effort to review." |
| A plan first still helps. | published | [Willison, Vibe engineering](https://simonwillison.net/2025/Oct/7/vibe-engineering/) | "goes much better if you start with a high level plan" |
| A large build stalls without a person holding the design. | published | Beck | "My first 2 attempts had accumulated so much complexity that the genie completely stalled." |
| More output without fast checks makes delivery less stable. | published | [DORA 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) | "an increase in change volume leads to instability" |
| A simple task with a heavy spec does worse. | published | [Osmani](https://addyosmani.com/blog/good-spec/) | "an overbearing spec can actually confuse more than help" |

The agent-era advice shrinks the unit of work and keeps the planning. Plan the broad shape and the
choices that can't be undone, and keep each task small enough to review.

## Finding the hard-to-reverse choices

Geoff, 2026-11-28: "Probably the biggest question is how I get to the correct list of hard-to-reverse
choices."

| Finding | Label | Source | Quote |
| --- | --- | --- | --- |
| The usual definition gives no test. | published | [Fowler, Software Architecture Guide](https://martinfowler.com/architecture/) | "the decisions you wish you could get right early in a project" and "Architecture is about the important stuff. Whatever that is" |
| A seven-part test says whether an issue matters to the architecture. An issue matters if it meets one. | published | [Zimmermann, ASR test](https://ozimmer.ch/practices/2020/09/24/ASRTestECSADecisions.html) | It is "directly associated with high business value (benefit vs. cost) or business risk". |
| The second test is who cares. | published | Zimmermann, ASR test | "a concern of a particularly important stakeholder" |
| The third is a runtime quality well past what the system already gives. | published | Zimmermann, ASR test | "unusual quality-of-service requirement (at least one order of magnitude more advanced than previous ones)" |
| The fourth is an outside dependency. | published | Zimmermann, ASR test | "one or more existing external dependencies that might have unpredictable, unreliable and/or uncontrollable behavior" |
| The fifth is reach across the system. | published | Zimmermann, ASR test | "has a cross-cutting nature and therefore affects multiple parts of the system and their interactions" |
| The sixth is novelty for this team. | published | Zimmermann, ASR test | "has a First-of-a-Kind (FOAK) character" |
| The seventh is trouble on an earlier project. | published | Zimmermann, ASR test | "has been troublesome and caused critical situations, budget overruns or client dissatisfaction on a previous project in a similar context" |
| The test is quick, and it has a cap. | published | Zimmermann, ASR test | "The time budget per issue is one to two minutes at most" and "Do not spend more time on assessing relevance than on tackling and solving issues!" |
| A decision is ready to make when at least two options are understood. | published | [Zimmermann, Definition of Ready](https://ozimmer.ch/practices/2023/12/01/ADDefinitionOfReady.html) | "Alternatives/options for problem solving exist and are understood (at least two)" |
| A ready decision has evidence behind the pick. | published | Zimmermann, Definition of Ready | "evidence that chosen option will work" |
| A choice that is hard to revise gets more care. | published | Zimmermann, Definition of Ready | "Hard-to-revise ADs also should be made carefully" |
| A record lists the options that lost. | published | [Fowler, Architecture Decision Record](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html) | "it's valuable to explicitly list all the serious alternatives that were considered, together with their pros and cons" |
| One person looking alone finds the fewest risks. | published | [Brown, Risk-storming](https://riskstorming.com/) | "One of the worst ways to identify risks is to let a single person do this on their own." |
| Each person looks alone first, and the lists are compared after. | published | Brown | "individually (i.e. in silence, without collaboration)" |
| The compared lists show where to look hardest. | published | Brown | "risks that only one person identified" |
| A pre-mortem is the companion technique. | published | Brown | "you imagine that your project has failed" |

No source claims a method that yields a complete list. The sources agree on three parts. Screen
each candidate against a short test. Use more than one finder, each working apart. Keep finding
while the system is built, since Nygard says "Not all decisions will be made at once". With agents,
the finders are fresh readers with no context, and the person rules on a list they did not have to
find.

[`back-test.md`](back-test.md) ran this method on the designs that existed before each example
repo's costliest choice. Both readers of the cairn design ranked that choice first. The dubplate
readers named the cause of the later cleanup and missed its instances.

Two points come from the back-test, and both are **inferences** from two repos.

- A record needs more than a list of alternatives. Cairn's record had the list. It lacked the
  plainest option that met the stated need, the cost of holding the pick, and what would retire the
  part it replaced.
- A shape that every package will repeat meets Zimmermann's fifth test. Where a setting is declared,
  what an error looks like, and how an id is parsed are choices of that kind. Dubplate settled each
  one several times, once in each package.

## Keeping the design plain

Geoff, 2026-11-28: "And how I avoid excessively complex or unusual architecture. For example, agents
aren't lazy like humans, so they'll often pile code on top of code on top of code."

| Finding | Label | Source | Quote |
| --- | --- | --- | --- |
| Anthropic names the habit for its recent models. | documented | [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | They "have a tendency to overengineer by creating extra files, adding unnecessary abstractions, or building in flexibility that wasn't requested". |
| Its remedy is an instruction in the prompt. | documented | Prompting best practices | "Don't create helpers, utilities, or abstractions for one-time operations. Don't design for hypothetical future requirements." |
| The same sample prompt states the bar. | documented | Prompting best practices | "The right amount of complexity is the minimum needed for the current task." |
| A review can add layers too. | documented | [Best practices](https://code.claude.com/docs/en/best-practices) | "If you fix every finding, you end up with extra abstraction layers and tests for cases that can't happen." |
| An agent is pointed at existing code as its pattern. | documented | Best practices | "follow the pattern in HotDogWidget.php" |
| Unusual technology has a small budget. | published | [McKinley, Choose Boring Technology](https://mcfunley.com/choose-boring-technology) | "Let's say every company gets about three innovation tokens." |
| The first option to weigh adds nothing new. | published | McKinley | "consider how you would solve your immediate problem without adding anything new" |
| That question catches a pick made because someone wants the technology. | published | McKinley | "someone really wants to use the technology" |
| The familiar option fails in known ways. | published | McKinley | "their failure modes are well understood" |
| A new part comes with a plan to retire the old one. | published | McKinley | "If that's the case, you should set clear expectations about migrating old functionality to the new system." |
| Code built for a need that hasn't arrived costs every later change. | published | [Fowler, Yagni](https://martinfowler.com/bliki/Yagni.html) | "this complexity makes it harder to modify and debug that software, thus increasing the cost of other features" |
| That rule never argues against restructuring. | published | Fowler, Yagni | "it does not apply to effort to make the software easier to modify" |
| Simple design has four rules in order, and the last is the fewest elements. | published | [Fowler, Beck Design Rules](https://martinfowler.com/bliki/BeckDesignRules.html) | "The rules are in priority order" |
| A reviewer looks for code more general than the need. | published | [Google, What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) | "made the code more generic than it needs to be, or added functionality that isn't presently needed by the system" |
| Google asks for extra care on this point. | published | Google | "Reviewers should be especially vigilant about over-engineering." |
| Cleanup happens when the mess is seen. | published | [Fowler, Opportunistic Refactoring](https://martinfowler.com/bliki/OpportunisticRefactoring.html) | "they should take the opportunity to fix it right there and then" |
| With AI assistants, restructuring fell and copying rose. This is one vendor's study. | published | [GitClear, 2025](https://www.gitclear.com/ai_assistant_code_quality_2025_research) | Refactoring "sunk from 25% of changed lines in 2021, to less than 10% in 2024", and 'lines classified as "copy/pasted" (cloned) rose from 8.3% to 12.3% in the same period', across "211 million changed lines". |

`building-from-specs` already applies most of this to one change. A task runs the built-in
`simplify` skill before its review. A tidy goes in a separate commit, and a larger refactor goes to
the backlog. A Go repo's gate runs dupl, gocognit, forbidigo, and deadcode.

The sources name four things the process doesn't yet do.

- Nothing asks a design for the option that adds nothing new, or ties a heavier pick to a stated
  need. McKinley's question does both. Cairn's Go tool is the case.
- Nothing settles a repeated shape before its second use. Anthropic's advice to "follow the pattern"
  means the first instance becomes the pattern. Dubplate's structure design says so about that
  repo's code: "Today each of those additions goes into the command folder, because that is where
  the examples are."
- Nothing makes a design that adds a second way of doing a job say when the first way goes. Cairn's
  pre-design left "the retirement criteria and window for the Node CLI" open.
- Nothing looks across packages. Each tool above reads one change. Dubplate's read found that "Each
  package is carefully written on its own ... But the core vocabulary was coined again at each
  package boundary." The published tool for this is an automated check (the Thoughtworks row under
  "Architecture summaries and checks"). No fetched source prescribes a scheduled read of the whole
  repository, though dubplate's history rates one highly.

## The earlier candidate against this evidence

An earlier session floated four layers: requirements, an architecture with decision records proved
by a walking skeleton, an ordered roadmap, then specs and tasks.

| Piece | Evidence for | Evidence against | Reading |
| --- | --- | --- | --- |
| A requirements document | BMAD has one. Anthropic's planner writes a product spec from a few sentences. | It is the layer the critics attack. Cairn's feature lists went stale with each rebuild, while its short scope charter stayed true. | Keep requirements as a few standing rulings. A document of features is the wrong form. |
| An architecture page | Fowler's "broad starting point architecture". matklad's short page. | The context-file study. Anthropic's "Only write down what isn't in there." | Write the decisions the code can't show. Skip the summary. |
| Decision records before code | AWS, Davidson, Nygard's five kinds. | A stale record is obeyed. A meeting for each decision is heavy. | Supported. Today's rule writes the record in the task that first builds on the decision, which is late by this evidence. The back-test adds what the record must hold: the plainest option, the cost of holding the pick, and what it retires. |
| A walking skeleton | Cockburn, Hunt and Thomas. | None found. | Already in `writing-a-spec.md`. |
| An ordered roadmap | Reed, Beck, and Anthropic all keep one ordered list. | No method gives a rule for the order. Cairn's roadmap reached 2,321 lines and stopped tracking the work. | One short ordered list. Dubplate's nine milestones in `BACKLOG.md` are the working form. |

## What stayed unverified

- Patton's story mapping, Freeman and Pryce on the skeleton, Boehm's spiral model, and the Extreme
  Programming page on spikes. The pages did not load.
- Tessl's documentation, BMAD's architecture pages, and Spec Kit's constitution template.
- A claim that Spec Kit ran "roughly ten times slower" in a 2026 paper. It probably repeats the
  Scott Logic post.
- Any measurement of agents drifting from an architecture document. None was found.
- A scheduled read of the whole repository at each milestone. Dubplate's history and one back-test
  reader support it. No fetched source prescribes it.
- A method that finds every hard-to-reverse choice. No source claims one, and the back-test found
  the kinds of trouble without each instance.
