# Overnight setup testing: approve the test-build publishing and the overnight rules

## Opening

You are asked to approve four pull requests, one change to a GitHub setting, and the rules for a night of unattended setup tests. If you approve, the session merges the four pull requests, publishes the first test build of cairn to npm, and starts the setup tests. The tests then run through the night without you. If you do not approve, nothing merges and no setup test runs tonight.

The setup tests are the work that must pass before the next cairn release. In each test, a Claude Code agent that knows nothing about this workstation tries to set up a new cairn site on the test accounts. It reads only the public GitHub repository and installs the published npm packages. It runs in an isolated environment under the `cleanroom` Unix user, so it cannot read your credentials. A supervising session answers as the site owner, grades the result, and fixes each problem the agent met. Then the next test starts. The tests continue until one test gets a site live and signed in without obvious trouble.

Each test needs the code under test to be on npm, because the new site's first deploy installs cairn from public npm. On 2026-11-09 you ruled that a test must never publish a release candidate. Release candidates are only for versions that can become a release. The session therefore built a way to publish a test build. A test build has the engine version `0.99.0-dev.N` and the tool version `2.0.0-dev.N`. It is published only under `gate`, which is an npm dist-tag that a normal install does not use. A test build creates no GitHub release, no git tag, and no changelog heading. The npm `latest` tag does not move.

Pull request glw907/cairn-cms#214 contains the test-build publishing. The other three pull requests write your ruling into the instructions that agents follow. They are glw907/cairn-cms#215, glw907/workstation#216, and glw907/standards#16.

The setting is the `npm-publish` environment of the glw907/cairn-cms repository. This environment holds the secrets that publish to npm. Today it accepts only jobs that run from `v*` and `tool/v*` tags. A test build is published from the `main` branch, so the session must add `main` to the list. This is the only change in this packet that opens a new route to the npm publish secrets.

You have three calls to make. The first is whether the session may change that setting. The second and third decide how long the tests can continue without you. Approving also accepts six prepared answers that the supervising session applies when an expected problem stops a test overnight. The Deep dive lists them.

## Your calls

The three calls set what happens tonight without you. The first call decides whether any test can start. The other two decide whether the tests can continue until morning or stop early and wait for you. The recommended option on each call lets the tests continue.

### Should the session add `main` to the `npm-publish` environment and then merge #214?

Context: The test build is published by a workflow that a person or session starts by hand on the `main` branch, with an input named `snapshot`. The workflow writes the test version into the package manifests on the GitHub runner only, and publishes both packages under `gate`. The `npm-publish` environment currently refuses a job from `main`, so the workflow cannot publish until the setting changes. The session will add a branch rule for `main` only, through the GitHub API. It will not use a wildcard and will not allow all branches. It will then check that the list is exactly `v*`, `tool/v*`, and `main`.

Risk: After the change, any workflow job that runs on `main` and names the `npm-publish` environment can use the npm publish secrets. Before the change, only a tag push could. Two reviews traced every route through the workflows. They found no route that publishes to `latest`, no route that runs from a ref other than `main`, and no route that publishes a version that differs from the version line in the manifests. One API call removes the rule.

Recommendation: Let the session add the rule and merge #214. Test builds cannot publish without it.

Options:
- The session adds the rule and then merges #214. The first test build publishes tonight and the setup tests start.
- You add the rule yourself. #214 and all setup tests wait until you do it.

### May the supervising session merge an overnight fix that touches protected files?

Context: After each setup test, the fixes go into a pull request, and the supervising session merges it. The plan makes an exception for fixes that change how releases are tested and published. The packet names these files: `.claude/skills/cairn-releasing/**`, `.claude/skills/cairn-proving-setup/**`, `.github/**`, and the settings template of the isolated test environment. The plan sends a pull request that touches one of them to you in a small packet. A change to the settings template is already covered by an earlier ruling and is not part of this call.

Risk: These files control what an unattended publish and an unattended test do. If you allow the merges, a change to them goes in while you sleep. Each such pull request would merge only after a new review by `standards:diff-reviewer` accepts its latest commit and CI is green. The morning packet would list each one with its review. If you do not allow the merges, the packet says the tests stop at the first such fix and wait for you. The session expects a fix of this type in the first few tests.

Recommendation: Allow the merge after a new review accepts the pull request.

Options:
- Merge after a new review accepts. The tests continue, and the morning packet lists each of these pull requests with its review.
- Hold each one for you. The tests stop at the first fix that touches a protected file, until you wake.

### How many setup tests may run before the session stops and waits for you?

Context: The approved limit is five setup tests or $100, whichever comes first. At the limit, everything stops and waits for your ruling. The session estimates that one setup test, with its grading and its fixes, takes most of an hour. Five tests can therefore end before midnight. The agent under test uses your Claude subscription token, not API credit. The dollar figure is an estimate that Claude Code calculates, and no money is charged against it. The last settings check in the isolated environment cost $0.32 by its transcript.

Risk: A higher limit lets more tests run unattended and uses more of your subscription's usage allowance. Each test still stops at $20 or 60 minutes. If the subscription token reaches its usage limit, the test ends and the session waits for the reset.

Recommendation: Raise the limit to ten setup tests and keep $100. Ten tests cover a night. The count of tests is the limit most likely to stop the work, not the dollars.

Options:
- Ten setup tests or $100. The tests can continue until morning.
- Keep five setup tests or $100. The tests probably stop before midnight and wait for you.

## Not checked

No setup test has run yet. Nothing has tested the test-build route from publish to a live site.

The first test build is not published. The workflow in #214 has not run against the real `npm-publish` environment, because the environment does not yet accept `main`.

The second half of the settings check in the isolated environment has not run. It needs a published test build. It runs immediately after the first publish.

The time for one setup test is an estimate. No test has been timed.

## What changed

- A workflow started by hand on `main` can publish a test build of both packages under the `gate` dist-tag. It writes the version on the runner only and does not change the manifests in the repository. (glw907/cairn-cms#214)
- The two packages are pinned to each other at the exact test version. A test version sorts below `0.99.0-rc.4`, so a range pin would install the older rc.4 package. The first review found that defect and the pull request now contains the fix. (glw907/cairn-cms#214)
- The `npm-publish` environment accepts jobs from `main` as well as from `v*` and `tool/v*` tags. This is a repository setting, changed through the API as the "Before merge" step of #214, not a file.
- The release instructions say to cut a release candidate only for an actual candidate and to use a test build for all other testing. The paragraph cites your ruling. (glw907/cairn-cms#215, the `cairn-releasing` skill, step 6)
- The shared work process that every repository uses has the same rule in its "Gates" section. It cites the changesets tool's split between snapshot releases and pre-release mode. (glw907/workstation#216, the `pass-core` skill)
- The plan reviewer has a new check: a task that tests against a published build must use a test build and never cut a release candidate. (glw907/standards#16, the `standards:plan-reviewer` agent)

## Deep dive

### What the session does after you approve

The session does these steps in order.

1. It adds the `main` branch rule to the `npm-publish` environment and checks that the list is `v*`, `tool/v*`, and `main` only.
2. It marks glw907/cairn-cms#214 ready and merges it.
3. It marks glw907/cairn-cms#215 ready, merges it, and pulls the cairn-cms checkout.
4. It marks glw907/workstation#216 ready and merges it. It then checks that `~/.dotfiles` is clean and matches GitHub, pulls it, and runs `claude-tooling-sync verify`.
5. It marks glw907/standards#16 ready and merges it.
6. It tells the working session `cairn-cms-setup-tooling-3` to publish the first test build (plan task T3.1) and to run the second half of the settings check (plan task T3.2). A new `conductor-cairn-cms` session then supervises the night. It receives a written prompt with your rulings, the merge permission, the hash of the settings template, and the prepared answers below. The unattended-work guards are armed.

Each merge can be reverted. The pull request that reverts the earlier rc.5 version bump is glw907/cairn-cms#213. It is not in this packet, because the supervising session is allowed to merge it without you.

### Why a test build installs only when asked for

npm sorts `0.99.0-dev.N` below `0.99.0-rc.4`. A test build is therefore installed only by its exact version or through the `gate` dist-tag. The isolated test environment sets `gate` as the default tag in its npm configuration, so a plain install inside it gets the test build. An install anywhere else gets `latest`, which does not change.

### The prepared answers for overnight stops

The supervising session applies these answers without waking you.

- Claude Code's auto mode refuses a step that a permission rule was written to allow. The session tries again one time after 15 minutes. If the step is refused again, the session stops the work, writes the status file, and starts no further test.
- The subscription token reaches its usage limit. The session ends the test with `grade --end budget`, waits for the reset, continues from the same point, and records the lost time.
- A fix needs a decision about the product, taste, or scope. The session writes it to `BACKLOG.md` with the evidence, marks it open on the list for that test, and continues with the other fixes.
- GitHub shows a bot check or a Turnstile challenge, or the first GitHub Actions deploy fails because of a provider outage. The session reruns one time. If that fails, it ends the test, records the failure, and waits.
- CI on `main` is red or does not finish after a fix is merged. The session reruns one time. If that fails, the supervising session fixes the problem with a new commit or reverts the merge.
- A security problem always stops the work and waits for you. This covers a leak of a secret or of a marker file that the isolated environment must not be able to read, a denied variable name found in `/proc/*/environ`, and a DNS record left on the bare test address or on `www`.

A stop that has no prepared answer also stops the work and waits for you.

### How the protected-file list differs between the packet and the plan

The packet and the plan do not name the same protected files. The packet names the two skills, `.github/**`, and the settings template. The plan's section for this stage names `.github/**`, `scripts/release/**`, `.claude/settings*`, the code that selects which test resources the cleanup deletes and its test, and the parts of `cleanroom` that handle secrets, the environment, the user, and stopping. The plan gives the reason: each of these changes what an unattended publish, cleanup, or hand-over does. If you allow overnight merges, ask the session which list applies.

The plan also describes the hold option differently. The packet says the tests stop at the first fix that touches a protected file. The plan says the session continues with other fixes and starts no test on a build that needs the held fix.

### Where the limits come from

You approved the limit of five setup tests or $100 on 2026-11-09, together with a limit of $20 and 60 minutes for one test. At that time the plan expected an API key with real spend. Later that day you chose the subscription token from `claude setup-token`, because the Console account held only $1.13 in credit. Since then the dollar figures are Claude Code's own estimate at list price, and the tests use your subscription's usage allowance. The $0.32 figure is in `cairn-setup/research/cleanroom-probe-1.md`.

### Where to read more

- The review of #214, with the pin defect and the second read that accepted the fix: `cairn-setup/reviews/2026-11-09-setup-tooling-r1-snapshot-review.md`. The fix is commit `f6103d16b`.
- The plan: `cairn-setup/plans/2026-11-09-setup-tooling-plan.md`. Your ruling on test builds is under "Ruled during pass 3". The ruling on settings-template changes is "Decide S-5".
- The design: `cairn-setup/specs/2026-11-09-setup-tooling-design.md`.
