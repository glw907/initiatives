## Opening

You are asked to approve four pull requests and one GitHub setting. Together they let the cairn setup tests run overnight without you. Approving also sets how much the overnight work may decide alone.

The background is this. The six `cairn new` changes are merged on cairn-cms `main`, but no release can be cut until the setup tooling proves that setup works. To prove it, a Claude Code agent that knows nothing about cairn runs setup for a new site on the test accounts. A second Claude Code session watches it and plays the site owner. Each run is graded. Each problem found is fixed or filed, and then the next run starts. One cycle of run, grade, and fix repeats until one run gets a site live and signed in without obvious flailing.

Every cycle needs a fresh build of cairn on npm. That build must not be a release candidate. You ruled that a test never cuts a release candidate. That ruling now sits in three places: the plan, the `pass-core` skill, and the `cairn-releasing` skill. The work built a way to publish test builds to match. A test build gets the engine version `0.99.0-dev.N` and the tool version `2.0.0-dev.N`. It is published under the `gate` dist-tag only. The `gate` tag is a hidden npm label, and `latest` never moves. A test build gets no GitHub release, no git tag, and no changelog heading. The earlier release-candidate bump to rc.5 is reverted in #213. That revert is an ordinary change, so the coordinating session merges it without asking you.

If you approve, the session does these things in order. It adds a branch policy for `main` to the `npm-publish` environment of glw907/cairn-cms. It merges #214, #215, workstation#216, and standards#16. It tells the session `cairn-cms-setup-tooling-3` to publish the first test build and run a short check in the isolated test environment. Then a fresh `conductor-cairn-cms` session takes over. It runs the cycles and merges each cycle's pull requests through the night.

Two of your calls can stop the overnight work until you wake: whether it may merge pull requests that touch files reserved for your review, and how many test runs it may do.

## Your calls

The three calls decide how far the overnight work can go without you. The first decides whether it can start. The second and third decide whether it stops early.

### Should the session open the `npm-publish` environment to `main`, then merge #214?

Context: The `npm-publish` environment of glw907/cairn-cms holds the npm publish secrets. Today it accepts only the tags `v*` and `tool/v*`. Pull request #214 adds a publish workflow for test builds. A person starts it by hand on `main`, with a `snapshot` input. The workflow writes the test version into the package manifests on the runner only, and publishes both packages to `gate`. Two reviews traced every route through the workflows. None publishes to `latest`. None runs from a ref other than `main`. None publishes a version outside the manifests' version line.

Risk: The new branch policy is the only new route to the publish secrets. After it, any workflow job that runs on `main` and names the `npm-publish` environment can reach those secrets, not only a tag push. The reviews checked the current workflows. They did not check workflows written later.

Recommendation: Approve. Test builds cannot publish without the policy. The workflow publishes only to `gate`, only from `main`, and only at a `dev` version.

Options:
- Approve. The session adds the policy, checks that the environment lists only `v*`, `tool/v*`, and `main`, and then merges #214. The first test build publishes tonight.
- Hold. You add the policy yourself. #214 and all test cycles wait for you.

### May the coordinating session merge a pull request for a reserved file overnight?

Context: The plan reserves some files for your review. A pull request that changes one of them goes to you in a small packet. The reserved files are the `cairn-releasing` skill, the `cairn-proving-setup` skill, everything under `.github/`, and the settings template of the `cleanroom` tool. The plan reserves them because a change there alters how releases are proven. A change to the template is covered by an earlier ruling of yours and is not part of this call.

Risk: If you choose to merge, a wrong change in one of these files merges with no human read. If you choose to hold, the first fix in a reserved file stops the overnight work at that cycle. A fix in a reserved file is likely in the first cycles.

Recommendation: Merge after a fresh review. Under this option, a pull request merges only when a new `standards:diff-reviewer` read of its latest commit accepts it and CI is green. The morning packet lists each such pull request with its review.

Options:
- Merge after a fresh review accepts. The overnight work continues, and the morning packet lists each reserved-file pull request.
- Hold each one for you. The overnight work stops at the first fix in a reserved file.

### How many test runs may the overnight work do?

Context: The approved limit is five test runs or $100, whichever comes first. A test run takes most of an hour, including its grading and fixes. Five runs may end before midnight. The test environment bills your Claude subscription, not API credit. The $100 figure is therefore a notional figure from the ledger. The last check run cost $0.32 by its transcript.

Risk: A higher limit lets more cycles run while you sleep. It also uses more of your subscription's usage limit. If the token reaches that limit, a standing answer ends the run and waits for the reset.

Recommendation: Ten test runs or $100. Ten runs covers a night of cycles. The run count, not the dollars, is the limit most likely to stop the work.

Options:
- Ten test runs or $100. The overnight work can run until morning.
- Keep five test runs or $100. The overnight work likely stops before midnight and waits for you.

## Not checked

No test cycle has run yet. No test run has tested the test-build path from start to finish.

A test build version `0.99.0-dev.N` sorts below `0.99.0-rc.4`. It therefore resolves only through an exact pin or the `gate` tag. The first review of #214 found a caret pin that would have pulled the backend of rc.4. The fix pins both packages exactly. Only the second review's read of that fix checked it.

The environment change lets any workflow job that runs on `main` and names the `npm-publish` environment reach its secrets. The reviews traced the workflows that exist today.

## What changed

- A new workflow publishes a test build of both packages to the `gate` tag from `main`, at a `dev` version, with no GitHub release, tag, or changelog heading (glw907/cairn-cms#214).
- The `cairn-releasing` skill gains one paragraph at step 6. It says to cut a release candidate only for an actual candidate, and to publish a test build otherwise (glw907/cairn-cms#215, the `cairn-releasing` skill).
- The `pass-core` skill gains the same rule in its "Gates" section. It cites changesets' split between snapshot releases and pre-release mode (glw907/workstation#216, the `pass-core` skill).
- The standards plan-reviewer gains one line. A task that tests against a published build must use a test build, never a release candidate cut (glw907/standards#16, the plan-reviewer).
- The rc.5 version bump is reverted (#213). The coordinating session merges it.

## Deep dive

### What approving does, in order

Approval authorizes six steps. The session first adds a deployment branch policy for `main` to the `npm-publish` environment through the GitHub API. It uses no wildcard and never allows all branches. It then checks that the environment lists only `v*`, `tool/v*`, and `main`. It marks #214 ready and merges it at its latest commit. It does the same for #215 and then pulls the cairn-cms checkout. It does the same for workstation#216, then checks that `~/.dotfiles` is clean and in step with GitHub, pulls it, and runs `claude-tooling-sync verify`. It does the same for standards#16. Last, it tells `cairn-cms-setup-tooling-3` to publish the first test build and run the check, and then hands over to a fresh `conductor-cairn-cms` session. The hand-over carries a written prompt with the rulings, the merge line, the template hash, the hold on reserved files, and the standing answers below. The session also arms the unattended-work guards.

The branch policy can be removed with one API call. Each merge can be reverted.

### How the overnight cycles work

In each cycle, the test environment starts a Claude Code agent with one goal: set up a new cairn site and sign in as owner. A browser signed in as `glw907-test` follows the setup tab's pages and clicks each step's button. The coordinating session answers the agent as the owner. After the run, the grader writes a record. Two lists are then made: friction in the product, the docs, or the skill, and friction in the test tools. Each item is fixed or filed. The fixes go into one pull request per repository per cycle. The coordinating session merges it under the plan's merge rules. An engine or tool fix publishes a new test build to `gate`. A fix to docs or a skill publishes nothing, because the agent reads both from `main` on GitHub.

The run limits from the design are these. One run may spend at most $20, and a run that reaches the cap counts as failed. One run may last at most 60 minutes. A passing run should take no more than 5 to 10 minutes from goal to signed in.

### What the overnight work may decide without you

The plan approves these standing answers. Each applies in your absence.

- If auto mode refuses a step that a permission line was written for, the session retries once after 15 minutes. If it is refused again, the session stops the run, writes the status file, and starts no further cycle.
- If the subscription token reaches its usage limit, the session ends the run with `grade --end budget`, waits for the reset, resumes the cycle, and records the lost time.
- If a fix needs a product, taste, or scope call, the session files it to `BACKLOG.md` with the evidence, marks it open on the cycle's list, and continues with the other fixes.
- If a GitHub bot or Turnstile challenge appears, or the first GitHub Actions deploy fails on a provider outage, the session reruns once. If that fails, it ends the cycle, records it, and waits.
- If CI on `main` is red or hung on a merged pull request, the session reruns once. Then it fixes forward or reverts under the merge rules.
- A canary or secret leak, a finding in `/proc/*/environ`, or a DNS record on the bare test address or `www` still stops the work and waits for you.

The plan also states that the budget limit always reaches you. At five runs or $100, nothing further runs until you rule. The session then writes a status file with both lists, the ledger, and a recommendation, and sends them to you.

### Earlier rulings that apply tonight

On 2026-11-09 you ruled several points that this work depends on. The test environment runs as its own `cleanroom` Unix user, so file permissions keep your credentials out of its reach. It uses a Claude Code subscription token stored as `CLAUDE_CLEANROOM_OAUTH_TOKEN`, because the Console organization held $1.13 in credits. Its dollar figures are therefore Claude Code's own estimates. It uses a Cloudflare token on the production account, with a 30-day end date. A change to the settings template after your earlier approval merges between runs, but the test run refuses to start until a short check passes on the new template hash. The template change rule never allows weakening a deny entry.
