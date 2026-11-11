## Opening

You are asked to approve four pull requests, one change to a GitHub environment, and an overnight run of cairn setup testing. You also answer three calls, listed below.

Approving does these things, in order:

1. The session adds a deployment branch policy for `main` to the `npm-publish` environment of glw907/cairn-cms. Today that environment accepts only the tags `v*` and `tool/v*`.
2. The session merges glw907/cairn-cms#214 and #215, glw907/workstation#216, and glw907/standards#16.
3. The session `cairn-cms-setup-tooling-3` publishes the first test build of cairn and runs a probe. The probe checks that the isolated test environment (the clean room) works against a published build.
4. A fresh session, `conductor-cairn-cms`, takes over. It runs the test rounds and merges their pull requests through the night. The session also arms its safeguards for unattended work.

Background you need:

- The six `cairn new` passes are merged on cairn-cms `main`. No release can be cut until tooling proves that setup works.
- The proof is a loop of rounds. In each round, a Claude Code agent that knows nothing about cairn tries to set up a cairn site on the test accounts. It works inside the clean room, which is a separate home directory with none of this workstation's files or secrets. The conductor session plays the site owner and records every point where the agent got stuck. The conductor then fixes each point or files it, and a new round starts.
- A fix to the engine or the tool needs a new published build for the next round. The site's first deploy installs cairn from public npm, so a local copy cannot stand in.
- You ruled that testing never cuts a release candidate. Your words: "release candidates are for actual release candidates." One release candidate, rc.5, is cut once, at the end. The pull request that bumped the version to rc.5 is reverted. That revert is #213. It is ordinary class, so the conductor merges it without your approval.
- Each round's build is a test build instead. The engine version is `0.99.0-dev.N` and the tool version is `2.0.0-dev.N`. Each build goes under the npm dist-tag `gate` only. A dist-tag is a name that points to a version. `latest` never moves. A test build creates no GitHub release, no git tag, and no changelog heading.
- Your ruling is now written in three places: the plan (initiatives `782a946`), the `pass-core` skill, and the `cairn-releasing` skill. Pass 3 built test-build publishing to match.

Two of the three calls decide whether the loop stops before morning. The first call decides whether the loop can start at all.

## Your calls

All three calls set what the overnight run may do without you. The first decides whether a test build can be published at all. The second and third decide whether the loop keeps running until morning or parks and waits for you. Option 1 is the session's recommendation on every call.

### Should the session open the npm-publish environment to main, then merge #214?

Context: #214 adds the workflow that publishes test builds. A person or the conductor starts it by hand (a `workflow_dispatch`) on `main` with a `snapshot` input. The workflow writes the test version into the package manifests on the runner only. It then publishes both packages to `gate`. For this to work, the `npm-publish` environment must accept runs from `main`. #214's `## Before merge` step adds that policy.

Risk: The environment will let any workflow job that runs on `main` and names the environment reach the `npm-publish` secrets. Today only a tag push can do that. The policy change is the only new route to those secrets. Two reviews traced every route through the workflows. None publishes to `latest`, none runs from a ref other than `main`, and none publishes a version off the manifests' line.

Session recommendation: Option 1. Test builds cannot publish without the policy. The workflow publishes only to `gate`, only from `main`, and only at a `dev` version.

Options:
- Approve: the session adds the policy, checks that the environment lists only `v*`, `tool/v*`, and `main`, and merges #214. The first test build publishes tonight.
- Hold: you add the policy yourself. #214 and all rounds wait for that step.

### May the conductor merge a round pull request that touches a held path overnight?

Context: A held path is a file location whose changes the plan sends to you before merge, because the files shape how releases are proven. The held paths are `.claude/skills/cairn-releasing/**`, `.claude/skills/cairn-proving-setup/**`, `.github/**`, and the clean-room settings template. The first rounds will probably need a fix in one of them. A change to the settings template follows your earlier ruling and is not part of this call.

Risk: A change to a held path merges without your read. The safeguard is a fresh review.

Session recommendation: Option 1. A held-path fix is likely in the first rounds. If the conductor holds it, the whole loop parks until you wake.

Options:
- Merge after a fresh review accepts: the conductor merges each held-path pull request only after a new `standards:diff-reviewer` read accepts it at its head and CI is green. The loop runs on. The morning packet lists each such pull request with its review.
- Hold each one for you: the loop parks at the first held-path fix and waits for you.

### How far should the budget stop go tonight?

Context: The budget you approved earlier is five test runs or $100, whichever comes first. A test run is one attempt by the agent to set up a site. At five runs the loop stops and waits for you. A run takes most of an hour with its grading and fixes, so five runs may finish before midnight. The clean room bills your Claude subscription, not API credit. The $100 figure is therefore a notional ledger figure. The last probe run cost $0.32 by its transcript.

Risk: Ten runs use more of your subscription's usage limit. The run count, not the dollar line, is what most likely stops the loop.

Session recommendation: Option 1. Ten runs covers a night of rounds, and the dollar line is unlikely to bind on a subscription token.

Options:
- Ten runs or $100: the loop can run until morning.
- Keep five runs or $100: the loop likely stops before midnight and waits for you.

## Not checked

The session did not verify these points.

A test build version such as `0.99.0-dev.N` sorts below `0.99.0-rc.4`. It therefore resolves only through an exact pin or the `gate` tag. The first review of #214 found a caret pin that would have pulled the backend of rc.4. The fix pins both packages exactly.

No round has run yet. No test run has exercised the test-build path from start to finish.

The environment change lets any workflow job that runs on `main` and names the environment reach the `npm-publish` secrets, not only a tag push.

## What changed

- A new workflow publishes a test build of both cairn packages to the `gate` tag when started by hand on `main`. It writes the version into the manifests on the runner only. (glw907/cairn-cms#214, the snapshot publish workflow; the sources do not give its file name)
- A test build uses the versions `0.99.0-dev.N` for the engine and `2.0.0-dev.N` for the tool. It creates no GitHub release, no tag, and no changelog heading. (glw907/cairn-cms#214, the snapshot publish workflow)
- The test build pins both packages to exact versions, so a caret range cannot pull the rc.4 backend. (glw907/cairn-cms#214, commit `f6103d16b`)
- The release skill gains one paragraph at step 6: cut a release candidate only for an actual candidate, and publish a test build otherwise. It cites your ruling. (glw907/cairn-cms#215, `.claude/skills/cairn-releasing/SKILL.md`)
- The `pass-core` skill gains the same rule in its "Gates" section. It cites the changesets split between snapshot releases and pre-release mode. (glw907/workstation#216, the `pass-core` skill)
- The plan reviewer gains one line: a task that tests against a published build uses a test build and never cuts a release candidate. (glw907/standards#16, the plan-reviewer file)

## Deep dive

### Why testing needs a published build

The design uses three tests in a fixed order. First, a Claude Code agent with no knowledge of cairn sets up a site in the clean room. Second, a script types the answers into the interactive `cairn new` screens as an owner would. Third, you run your own install on the same test accounts. Nothing is released until all three pass and their friction is smoothed.

Every test uses the packages that an owner gets. The first deploy of a test site runs `npm install` on a GitHub runner against public npm. Because of this, each round that changes the engine or the tool must publish a new build. A change to docs or skills needs no publish. The test agent reads those from GitHub `main`.

### What the session does after you approve

The session adds the branch policy through the GitHub API, with no wildcard and never all branches. It then checks that the environment lists `v*`, `tool/v*`, and `main` only. It merges #214 and #215 and pulls the cairn-cms checkout. It merges #216, checks that `~/.dotfiles` is clean and in step with GitHub, pulls it, and runs `claude-tooling-sync verify`. It merges #16.

Next, `cairn-cms-setup-tooling-3` publishes the first test build (task T3.1) and runs the probe (task T3.2). The probe confirms that the clean room's settings work against a real published build. The session then hands over to a fresh `conductor-cairn-cms`. The hand-over is a written prompt that carries the rulings, the merge line, the settings template hash, the standing answers below, and one more hold that the sources name only as G3's hold.

### Answers the night applies without you

Each of these stops has an answer that the conductor applies in your absence.

- Claude Code's auto mode refuses a step that a permission line was written to cover. The conductor retries once after 15 minutes. If the step is refused again, it parks the run, writes the STATUS file, and starts no further round.
- The clean room's subscription token reaches its usage limit. The conductor ends the run with `grade --end budget`, waits for the limit to reset, resumes the round, and records the lost time.
- A round fix needs a product, taste, or scope decision. The conductor files it to `BACKLOG.md` with the evidence, marks it open on the round's list, and continues with the other fixes.
- A GitHub bot or Turnstile challenge appears, or the first GitHub Actions deploy fails because of a provider outage. The conductor reruns once. If it fails again, it ends the round, records it, and waits.
- CI on `main` is red or hung after a round pull request merges. The conductor reruns once. If it fails again, it fixes forward or reverts, under the merge line.

Three stops still wait for you. They are a leaked canary or secret (a canary is a test file with a random value, placed to show whether the clean room can read workstation files), a `/proc/*/environ` finding, and a DNS record on the bare address or on `www`.

### The other merges in this approval

These three pull requests need no separate decision. #215 is a held path, so it comes to you. Its fast lane passed and CI is green. #216 changes `pass-core`, which every repository's passes load. The dotfiles gate passed. #16 is the fix for the planning miss that led to the rc.5 cut, and the repository's checks pass. Steps 1 to 5 of the approval can be undone: the policy can be removed with one API call, and a merge can be reverted.
