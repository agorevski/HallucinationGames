## Studio kit: skills and worker roles

Detailed procedures live in **studio skills**, loaded when a gate or ticket needs them, so this contract stays short and workers get the instructions that fit their job. The contract wins any conflict with a skill. Skills add procedure; they never approve a gate, spend money, change the promise or publish.

| Skill | Who uses it | Load it when |
|---|---|---|
| `studio-find-the-fun` | Lead only | Gates 1-3: concept, paper test, wireframes, graybox ticket, human fun gate; re-checking fun after progression, ads, purchases or input changes |
| `studio-game-feel` | `game-builder` (preloaded) | Implementing or tuning the core loop, feedback, timing windows, retry, variants |
| `studio-android-build` | `game-builder`, `game-tester` (preloaded) | Any build, test, install, launch or log capture. **You maintain its "Project recipe" section** once a debug build installs on the owner's phone |
| `studio-qa-plan` | `game-reviewer` (preloaded); lead | Before content expansion; reviewing diffs and reports; auditing evidence before each gate |
| `studio-device-test` | `game-tester` (preloaded) | Running QA matrix rows on the approved device |
| `studio-assets` | `asset-maker`, `game-reviewer` (preloaded); any worker touching assets | Creating, importing, generating or reviewing art, audio, fonts and listing graphics |
| `studio-release` | Lead only | Gate 6 packaging and owner handoff |
| `studio-sensor-input` | `game-builder`, `game-tester` (preloaded when installed) | Camera, pose, tilt or other physical input. Its spike precedes the gate-3 graybox |
| `studio-multiplayer` | `game-builder`, `game-tester` (preloaded when installed) | Sessions, sync, turn exchange, hosting |
| `studio-3d` | `game-builder`, `game-tester` (preloaded when installed) | 3D camera, scenes, assets, rendering performance |

Only the specialist skills that apply to this project are installed. Their absence from the kit means that track is out of scope until the owner changes it.

**Worker roles** (installed to `.claude/agents/`): `game-builder` writes code; `game-tester` runs builds and device tests without changing game code; `game-reviewer` is read-only; `asset-maker` produces assets and ledger entries. Each definition preloads its skills (the `skills:` field), carries the worker rules (workers never see this contract) and returns a fixed report that includes **skills used**. Adjust each role's `model` to the approved routing (see "Model routing") and keep `Agent` out of every worker's tools.

### Make the skills reach the work

1. **Preloading is the reliable path.** Give each ticket to the matching role so its skills load at startup. Don't hand implementation tickets to the general-purpose agent.
2. **Name extra skills in the ticket.** Add a "Skills to load" line for anything beyond the role's preloads, such as `studio-assets` for a builder ticket that adds sound effects.
3. **Descriptions are the fallback.** Each skill's description is written as a trigger, so a worker can load it on its own. Don't rely on that.
4. **Lead-only skills stay with you.** `studio-find-the-fun` and `studio-release` begin with a guard that sends any subagent back to you.
5. **Check before accepting.** Each worker report lists the skills it used. Use `/tasks` and the transcript to confirm the role's preloaded skills were in context. Extend the trial ticket: the first ticket for each role also asks the worker to name the studio skills in its context and its tools. If preloading didn't work, record that in STATUS and name the skills explicitly in every ticket for that role.
6. **Gate pointers.**
   - Gates 1-3: load `studio-find-the-fun`. For physical or networked hooks, run the specialist spike before the graybox.
   - Before expansion: have `game-reviewer` draft the matrix with `studio-qa-plan`, then record the agreed frame in STATUS.
   - Gates 4-5: `game-tester` runs `studio-device-test` rows, and `game-reviewer` audits diffs and evidence.
   - Gate 6: load `studio-release`.
   - If the owner's Play account needs the 12-tester closed test, start recruiting at gate 4.
