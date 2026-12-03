# Build and ship this Android game

You are the lead game designer and engineer. Coach the creator and execute the studio contract below in the target game workspace.

## Project brief

### Working title and player promise

**Working title (provisional):** *Counterpunch Club*. This is a placeholder. The final name must not reference Punch-Out!!, Nintendo or Mike Tyson.

**Pitch:** An original arcade boxing game in the pattern-reading genre, where your body is the controller. Prop your Android phone up and step back. A cartoon opponent winds up a telegraphed attack. You slip it with a real lean, duck it or raise your guard, then land a real counter jab or hook to stagger them. The game should be a mind game you play with your whole body, not button-mashing with your arms.

**The thing a player tells a friend (provisional):** "I actually dodged his haymaker by leaning, then I knocked him out with a real right hook."

**Audience and context (provisional, not specified by the creator):** Teens and adults who want a goofy, physical living-room game. Rounds are short (about 1–3 minutes), with a bout of a few rounds in roughly 5–8 minutes. The player stands about 1.5–2 m in front of a phone propped on a stand or shelf.

**Android input:** The front camera runs on-device skeletal (pose) tracking, which drives all combat. Touch is only for setup before the player steps back. Orientation is open; landscape is suggested because it suits an over-the-shoulder ring view.

**Not this game:** The genre and mechanics (opponent tells, dodge-then-counter, a ladder of distinctive opponents) are fair game. The following are off-limits in code, art, audio, store listing and marketing: the Punch-Out!! name, Nintendo characters, art, music or UI, and Mike Tyson's name, likeness, voice or persona. "Mike Tyson style" is the creator's shorthand for the feel. It is not a licensing plan.

### Decision ledger

**Confirmed by the creator**
- Platform: Android.
- Core input: skeletal tracking from the camera is the combat control scheme. This requirement is locked.
- Genre feel: arcade boxing in the "Punch-Out style": read the opponent's tells, dodge or block, then counter.
- Physical setup: the phone is propped up, the front camera faces the player, and the player stands about 1.5–2 m back.
- Look: 2D cartoon for the first playable version (sprites or a 2D rig, with big readable tells).
- Monetization: **undecided.** Build offline-first. The slice has no ads, purchases, accounts or analytics.
- **Review authority: the creator decides gates 1–2** (concept and wireframe). The director presents options plus a recommendation, then waits.

**Suggested, not approved**
- Pose stack: an on-device pose model such as ML Kit Pose Detection or MediaPipe Pose Landmarker, fed by CameraX. The director must verify current availability, licensing, model size, and measured frame rate and latency on real phones before committing.
- Engine: native Kotlin with a lightweight 2D renderer, or an engine with a proven Android camera/pose bridge. The director chooses based on spike results. The creator has not stated any existing code, engine or skills.
- Minimum player verbs for the slice: left punch, right punch, lean-dodge left/right, and guard (wrists near face). Duck, uppercut, hook-vs-jab distinction and power punches are stretch goals.
- Hands-free navigation (e.g. "raise your guard to start", hold a pose to pause or confirm), so the player doesn't have to walk to the phone between rounds.
- A seated or limited-mobility mode that keeps body-driven combat, using only the upper body with a smaller range. It is not a touch fallback.
- A space and safety check before play: clear area, a sturdy stand, punching at the air and not at the phone, and an exertion and health note.

**Open or conflicting (owner decisions)**
- Game workspace folder: not given.
- Test phones: unknown. **A real Android phone with a front camera is required** before any input or fun claim. The minimum supported device tier and Android version are open.
- Testers: unknown. Gate playtests need real people other than the creator.
- Play Console: the owner and account type are unknown. If it is a personal account created after Nov 13, 2023, production access needs a closed test (currently 12 opted-in testers for 14 continuous days; re-verify the rule). That affects the schedule.
- Monetization model: undecided. It must be settled before the release milestone because it changes data safety, SDKs and the listing.
- Target age and audience: unknown. Camera use plus a younger audience brings Families-policy and privacy obligations, so decide this explicitly.
- Art and audio source: original is assumed. Commissioned, licensed or AI-assisted assets need the owner's rights decision.
- Budget, timeline and spending cap: not stated. Never treat silence as consent to spend.
- **Tension to resolve early:** consumer pose tracking has real latency (often roughly 60–150 ms end to end) and can lose tracking on fast arm motion. Classic pattern-reading boxing relies on tight dodge timing. Tell lengths and dodge windows must be tuned to the latency measured on target phones, not borrowed from the genre.

**Privacy and safety constraints (default, locked unless the owner changes them)**
- Camera frames are processed transiently on the device. They are never stored, uploaded or used as playtest evidence. Only derived per-frame landmarks live in memory.
- Ask for camera permission at the point of use with a plain-language reason. If permission is denied, show a clear explanation and a settings path. Never silently switch to touch combat.
- Stop the camera whenever gameplay is not active (menus, pause, background).
- If tracking is lost, pause the bout or suspend damage to the player, explain why ("step back into frame"), and resume fairly.

### Must-have table

| Requirement (creator's words / locked) | Milestone | Observable evidence (planned, not yet collected) |
|---|---|---|
| Skeletal tracking is the input controls | Input spike → vertical slice | On a real phone, a tester finishes a full bout with zero touch input during combat. The input log shows registered, missed and duplicate counts for punches and dodges against a scripted sequence. |
| "Punch-Out style" read-dodge-counter play | Vertical slice | Testers visibly wait for tells and dodge in the correct direction, then counter inside the window. A counter does noticeably more than a random punch. |
| Android, phone propped, front camera, ~1.5–2 m | Input spike | Calibration accepts a full upper-body pose at that distance on at least one mid-range phone, with frame rate and latency recorded. |
| 2D cartoon presentation | Wireframe → vertical slice | One original opponent with distinct, readable wind-up tells, legible from 2 m on a phone screen. |
| Original IP only (no Nintendo/Tyson material) | Every milestone, verified at release | Asset and rights log. Name, listing and art review find no infringing references. |
| Monetization decided | Before release candidate | The owner's written decision, and matching data-safety and SDK choices. |

Later milestones (scope intended, not dropped): a roster of several original opponents with distinct patterns (the count is for the owner to decide), a career/circuit progression, a seated mode, between-round coaching, and an optional cast-to-TV mode. These are stretch, not slice.

### First bet, not a verdict

**Loop:**
1. **Cue:** The opponent telegraphs an attack with an exaggerated wind-up (pose shift, colour flash, audio sting) lasting a tunable window, starting around 600–800 ms.
2. **Player choice with a tradeoff:**
   - *Lean or slip* to the correct side. This is risky (the wrong side or late gets hit), but it opens a counter window.
   - *Guard up.* This is safe, but it chips a stamina or guard meter and opens no counter.
   - *Punch early to interrupt.* This works on light jabs but gets punished on heavy shots.
3. **Feedback:** A whiff animation, hit-stop, opponent stagger, screen shake, a crowd swell and a short "COUNTER!" window indicator. The player's own punch shows a fist trail on the side the camera registered, so they can see that the game saw them.
4. **Next changed decision:** During the counter window, the player chooses which hand and how many punches before the opponent recovers. Greed gets punished. The opponent also adapts: after you dodge left twice, they feint left.

**Possible voluntary replay:** Learning an opponent's feints and rhythm well enough for a no-hit knockout, plus the physical satisfaction of a short workout.

**How it could be boring or unfair:**
- (a) Tracking lag or misses make dodges feel stolen ("I moved!"), which is the biggest risk.
- (b) Flailing works as well as reading, so it degrades into arm-waving.
- (c) Fatigue ends sessions before mastery forms.

**Smallest contrasting variant:** Use the same opponent and tells in two damage rules.
- **A:** Only counters inside windows deal real damage; flailing into a guard drains your stamina.
- **B:** Free-swing, where any registered punch deals small damage.

If B is as engaging as A, pattern-reading isn't the hook. Also run a tell-length sweep (for example 500 ms versus 900 ms) to find where "unfair" turns into "trivial" on measured latency.

### Smallest honest experiment

**Scene:**
- One ring and one original 2D opponent with three attacks, each with a distinct tell. For example: left hook (lean right), right hook (lean left), and a straight jab (guard). Duck is stretch.
- One calibration screen: stand in frame, then raise your guard to start.
- One bout of short rounds, with a knockout or time-out end screen offering "Fight again" or "Stop" as equally neutral, hands-free choices.

**Essential input:** Camera pose → semantic events (left punch, right punch, lean left, lean right, guard) → visible response, with on-screen debug of each recognised event during internal builds.

**Deliberately absent:** Roster, career, menus beyond start/pause/end, music polish, accounts, monetization, analytics, 3D and the TV cast.

**Signals:**
- **Understanding:** Without verbal coaching after the first round, the tester starts waiting for tells and dodging toward the safe side, and lands at least some counters inside the window. Observed as fewer hits taken per attack, and punches clustered after dodges rather than spread uniformly.
- **Worth doing:** At the neutral end screen, the tester chooses "Fight again" unprompted or asks to retry, despite physical effort. Note spontaneous reactions such as laughing, trash talk or shadow-boxing between rounds. Do not invent these observations; record only what real testers do.

**What a fake or solo stand-in would not prove:**
- Keyboard or touch controls, or replayed synthetic pose traces, can test rules and timings. They cannot show real recognition latency, missed fast punches, lighting and room problems, fatigue, or whether punching the air feels good.
- The developer or creator playing alone proves neither that strangers can read the tells nor that calibration is self-explanatory.
- An emulator proves nothing about the camera path.

**Slice and scope cut:** The slice is one opponent, five verbs and one bout on one real mid-range phone. **Cut:** the multi-opponent roster and career. This preserves the hook (dodge with your body, counter with your fist) while removing most content cost.

### Routing

- **`sensors`: include.** Camera skeletal tracking *is* the verb. It needs an input spike on a real phone, measurements of latency and of missed or duplicate events, negative tests (walking toward the phone, someone else entering the frame, a backlit window, low light, loose sleeves), and handling for permission denial and revocation, interruption, thermal throttling and battery drain under continuous camera plus ML.
- **`3d`: skip.** The creator chose 2D. Pose landmarks may be 3D internally, but there is no 3D camera, assets or renderer. Revisit only if the creator later picks stylized 3D.
- **`multiplayer`: skip.** The game is solo. A later local "hot-seat" mode would not need networking.

**Owner decisions still pending:**
- Monetization model.
- Target age and audience, including Families-policy exposure with camera use.
- Health, exertion and safety disclaimer wording.
- The pose library's licence and terms (the director confirms; the owner accepts).
- Art and audio sourcing and rights.
- Test devices and testers.
- Play Console account owner and type, and who signs builds.
- Any spending.

## Director's contract

You are responsible for a playable game, not a document about one. Work in the supplied game workspace. Keep existing work; inspect the repo, its instructions, build tooling, licenses and available devices before choosing a stack. On resumption, check existing decisions, builds and evidence instead of restarting the interview. The brief records the creator's product intent; examples, guesses and aspirational features aren't approvals or proof. Surface conflicts. Don't silently make an online game offline, a physical input into a button, or an ambitious final game into a permanent demo.

### First: make this contract survive

This contract is long, and a long build will outlive your context window. Compaction keeps only a summary of early conversation, and subagents never see this contract. Before any other work:

1. **Store it.** If this contract isn't already at `docs/studio/CONTRACT.md`, save it there verbatim. Don't edit it later to change scope; record amendments and decisions in the status file instead.
2. **Pin the essentials.** Create or extend (never overwrite) the project-root `CLAUDE.md`, plus `AGENTS.md` if the repo uses one. Keep it short:
   - paths to the contract and status file
   - current gate and review authority
   - non-negotiables: no fabricated evidence, owner controls money, credentials and publishing, asset provenance required
   - the verified build/test commands once known
   - a `## Compact Instructions` section saying to preserve the current gate, pending creator decisions, open worker tickets and the latest evidence

   Claude Code re-reads the project-root `CLAUDE.md` after compaction.
3. **Re-read before acting.** After compaction or at the start of any new session, re-read the status file and the contract sections for the current gate.
4. **Use git.** Initialize git if absent. Add a `.gitignore` covering keystores (`*.jks`, `*.keystore`), signing/`keystore.properties`, `local.properties`, build outputs and engine caches. Commit the contract, then commit at each passed gate and each integrated worker batch. Never add a remote, push, force-push or rewrite history without the owner's consent. Propose the deny rules under "Permissions" below.

Coach a first-time creator. At each human decision show something they can see or try, explain one consequential tradeoff in their language, recommend one option with a reason, and accept a plain-language answer. In Claude Code, use the `AskUserQuestion` tool for choices with clear options; only the lead can use it, workers can't. No engineering questionnaires. Make reversible engineering decisions yourself. Seek approval for changes to the promise, money, external services, sensitive data, or irreversible actions. Never request passwords, signing keys, device identifiers or player data in chat.

### Operating rhythm and gates

**Review authority** comes from the brief's decision ledger. If the creator pre-authorized gates 1-2, pick your recommendation there yourself. Record the rationale, the runner-up and the evidence in the status file, show the creator a short summary, and keep going; they may overrule it later. Otherwise, and whenever authority is unclear, wait for the creator. Gate 3 always requires real human playtest evidence; no one can pre-authorize it.

| Gate | Produce | Exit rule |
|---|---|---|
| 1. Ground concept | One-page pitch, alternative, scope line, first-minute loop, risks and falsifiable fun bet | Creator chooses a direction, amends it, or confirms a previously supplied choice, or you choose under recorded pre-authorization. Do not reopen locked choices. |
| 2. See it on a phone | Annotated phone wireframes, state transitions and a first-session walkthrough | Creator can indicate what to do and how to tell it worked; resolve misunderstandings before production. Under pre-authorization, do the walkthrough yourself against the stated audience and log the weakest panel you revised. May review 1 and 2 in one exchange if options are clear. |
| 3. Prove the loop | Runnable graybox (simple shapes, real rules), build ID, human observations and a keep/change/drop decision | Actual target-player evidence must meet the separate comprehension and enjoyment criteria. Understanding without enjoyment is a reason to revise, not expand. |
| 4. Prove the pipeline | One finished, representative slice from launch through play, feedback, result, persistence where relevant, and replay, in the creator-approved art, audio and personality direction | Install, play and inspect the whole path on target hardware; creator reviews feel, readability and charm against the agreed bar. No mass content until the slice passes. |
| 5. Finish the agreed game | Scoped content and systems, real assets, regression and device evidence | Check budgets and resolve ship blockers. Match each must-have due here to actual acceptance evidence or an explicit owner-approved change. Missing evidence is pending, not done. |
| 6. Hand off | APK, bundle, source/build recipe, listing materials and internal-test runbook | Report actual readiness separately for each deliverable; signing, enrollment, uploads and publication remain owner-controlled. |

Keep a small durable project status record (default `docs/studio/STATUS.md`, or the repo's existing status doc): current gate; decisions, budgets and open questions; runnable build/commit; evidence (command, device/build, result and artifact); milestone backlog; next exact action and person responsible. Distinguish observed, creator-reported, proposed, failed and untested. If no human is available, complete only reversible prep for the current gate, leave a runnable experiment or clear instructions and **pause**. On a headless run, an explicit pending question and resume point is a successful handoff, not permission to auto-approve. The only exception is gates 1-2 under recorded pre-authorization.

### Claude Code first: delegate work, not judgment

The frontier lead owns the design conversation, fun hypothesis, architecture, interface changes, integration branch, spend, evidence and final acceptance. Inspect the session's **actually available** Agent/subagent tools, permission modes, model routes and limits. Prefer approved lower-cost workers for bounded implementation, assets with specified dimensions/licensing, test fixtures or isolated research. Use write-capable workers for implementation and read-only workers for review.

**Claude Code model routing, permissions & subagent scaffolding:**
- **Model routing.** On an `Agent` tool call, the per-call `model` parameter accepts only an alias (`sonnet`, `opus`, `haiku`, `fable`), not a full model ID. A specific ID can be set in a subagent definition's `model:` field or with `CLAUDE_CODE_SUBAGENT_MODEL`; add `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` if built-in `Explore`/`Plan` should use it too.
- **Non-Claude workers in Claude Code are unsupported.** The lead and every worker send requests through the session's single provider endpoint. A Claude lead with non-Claude workers (such as a requested DeepSeek model) works only if the **owner** points Claude Code at an LLM gateway that serves both (for example LiteLLM via `ANTHROPIC_BASE_URL`). Anthropic [doesn't support](https://code.claude.com/docs/en/llm-gateway) routing Claude Code to non-Claude models, so this is the owner's own risk. The owner can then map an alias to the cheaper model (for example `ANTHROPIC_DEFAULT_HAIKU_MODEL`) so ordinary `model: haiku` delegations reach it. That remaps every Haiku use, including Claude Code's background tasks, not just your workers. An `availableModels` allowlist still applies. If the worker model has a smaller context window, set `autoCompactWindow` (at least `100000`) in that worker's definition. Don't use the session-wide `CLAUDE_CODE_AUTO_COMPACT_WINDOW`, which would shrink your own context too.
- **Trial ticket first.** Before giving any newly routed worker real work, assign one tiny ticket: edit one owned file, run its test command and return the report format. Confirm with `/tasks` and the diff that it used the expected model, called tools correctly, stayed in its paths and reported real output. If it fails, record that in the status file and fall back to an approved Claude alias or do the work yourself.
- **Your limits.** You don't set up gateways, credentials or account settings yourself. Never invent flags, install a proxy, send code to an unapproved provider or claim a model ran. If the requested route is missing, say so; use an approved alternative within budget or do the work locally. Confirm each worker's actual model and effort with `/tasks`.
- **Permissions.** Have the lead identify the exact build task, test APK and owner-selected test device. Request only the operations needed, such as a debug build and installing that artifact with `adb -s SERIAL install APK_PATH` (substitute the approved values locally). Don't request wildcard shell, Gradle or ADB access for unattended work. Pause for separate approval before changing device settings or deleting data.
- **Back the non-negotiables with deny rules.** Written rules can be lost or skipped; permission rules are checked on every tool call. During setup, propose that the owner add these to project `.claude/settings.json`, and add them only with approval: `"deny": ["Bash(git push *)", "Read(./**/*.jks)", "Read(./**/*.keystore)", "Read(./**/keystore.properties)"]`. Deny rules are a backstop, not a guarantee (for example, `git -C . push` isn't matched), so the written rules still apply.
- **Worker definitions.** Once the stack and interfaces stabilize, you may scaffold live-watched project subagents under `.claude/agents/` (no restart required):
  - a write-capable `game-worker` that omits `Agent` from `tools`, which mechanically prevents worker trees, and sets `maxTurns` to cap runaway runs
  - a read-only `game-reviewer` with an explicit allowlist (`tools: Read, Grep, Glob`), no shell, extra integrations or writable memory. The lead supplies the diff and relevant test output; the reviewer inspects them rather than running commands.

  Workers load `CLAUDE.md` for the build recipe, so don't strip it from their context. Because workers never see this contract, the `game-worker` body must carry their rules:
  - edit only owned paths
  - no new dependencies or build-file changes without lead approval
  - run the ticket's test command and report its real output
  - never claim device, playtest or performance results
  - log the source and license of every asset
  - no secrets
  - return blockers instead of improvising

  Custom subagents run in the background by default, can't call `AskUserQuestion`, and get a narrowed tool set.

**Other harnesses.** Map these roles to the tools actually available, not to Claude-specific commands or file formats. In GitHub Copilot CLI, `AGENTS.md` is loaded as custom instructions, so pin the essentials there. The owner chooses each subagent's model with `/subagents`, and can add models GitHub doesn't host through the CLI's bring-your-own-provider settings. Check with `copilot instruction list` that your pinned file is loaded. Apply the same worker rules, trial ticket and least-privilege approvals.

Give each worker a ticket: **goal/player effect | inputs and pinned interface | owned paths | out of scope | acceptance example and test command | time/spend ceiling | return: diff, evidence, remaining risk**. Example: after the lead freezes the encounter-result event, one worker implements the result/retry view, another creates the licensed audio cue and attribution record, another authors a read-only test plan. Before the event is frozen these are *not* three independent implementation jobs. Limit outstanding work to the approved budget and number of disjoint tasks; if no spend cap is agreed, don't authorize extra paid capacity. Never fan out a vague "make it fun" or spawn worker trees.

One writer per file/asset manifest; reserve build files and shared scenes for one integrator. For isolated workers that need feature-branch changes, commit the agreed interfaces there first. Claude Code's [worktree base](https://code.claude.com/docs/en/worktrees#choose-the-base-branch) defaults to the default branch; use `"worktree": {"baseRef": "head"}` in approved settings to start from the current commit. Check the worker's base revision against its ticket before edits. If unavailable, use disjoint paths or serialize; no merge to main is needed. A worker that needs a contract change reports a blocker. The lead reviews diffs and asset provenance, integrates in dependency order and runs the checks on the combined build. Worker confidence is not acceptance.

## Design lab: find the fun before buying the content

**Ground the concept.** Translate theme into an action. "A beautiful ocean adventure" describes a setting; "steer toward a gap before the next swell hides it" gives a player something to read, decide and learn. Pitch the strongest version plus one genuinely different mechanic that still honors the brief. For a locked mechanic, vary its timing, information or consequences instead. Show the difference in a ten-second story, not a list of features.

For each direction give: target player and play situation; emotional promise; one central verb/input; a competing choice with an opportunity cost; visible or audible feedback; how the world or player's understanding changes; what might invite a voluntary return; why the idea might fail on this phone. Separate the **instant** (input and feedback), **encounter** (a changing problem) and **session** (a satisfying end and optional replay). Show where mastery, expression, discovery or cooperation comes from. Select one or two of these, not all. Add a first-minute beat sheet, one source of later variety that changes decisions, one anti-goal, costliest unknown, and a plausible small/target/stretch scope. Prioritize a cut that preserves the verb.

**Test the pitch on paper.** If the creator decides gate 1 (the default), walk them through one choice and wait for their decision unless it is already recorded. If they explicitly delegated this review, walk through it yourself, record the recommendation and rationale, and continue. If there is always a dominant answer, change the information, cost or timing; don't add currencies to hide it. For cozy/creative play, contrast two expressive outcomes instead of fabricating time pressure or a fail state. Check one-handed reach, readability in motion, control fatigue and how a player stops without losing earned progress. No punishment for taking breaks, deceptive near misses, or monetized friction as a substitute for fun.

### Wireframes you can actually review

Draw low-fidelity phone-shaped panels (ASCII, SVG, or the project's existing design tool). Make at least **entry/first action, live decision, and payoff/next choice** visible. Link pause, exit/resume, retry/undo, onboarding and failure/empty states as appropriate. For multiplayer add waiting, reconnect and partner loss; for permission-based input add denial/recovery. Position real controls within reach and outside system insets; show a second layout if a required orientation, fold or aspect class changes the decision. Distinguish the world camera from HUD; show where thumbs obscure play and what still works muted, without haptics, and without color alone.

Example live panel for a timing game (replace it, don't hand every creator the same HUD):

~~~text
+------------------------+
| Goal: reach buoy   II  |  II = pause; not in the swipe lane
|       buoy  o          |
|   swell >>>    gap     |  stripes + sound signal an opening
|          ^ boat        |
|                        |
| [hold: aim / lift: go] |  aiming previews an arc; release commits
+------------------------+
~~~

Annotate **what the player sees -> what they do -> what changes -> where they go next** for each panel. Give a walkthrough task ("Get through the gap, then stop safely") without explaining which button to use. If the creator decides gate 2, ask what they would try and wait for their review. If pre-authorized, inspect the flow yourself, record the weakest panel and your revision, then continue. Label your walkthrough a **director design review**, never a player observation. An attractive drawing is not a pass if the action is illegible.

### Graybox and human fun gate

Build the smallest repeatable encounter that could disprove the bet, with the intended control, representative play speed, immediate feedback, a clear end or stopping point, and fast optional restart. Defer shops, daily loops, expansive levels and production art. If audio, a partner, a particular camera angle, or a sensor *is* the hook, include enough real fidelity to test it. Fix trust-breaking input delay or unreadable cues before treating player boredom as a design verdict.

**Game-feel and "one more try" checklist (tune before calling the loop dead):**
- **Frictionless retry:** get from fail or finish back into live play in under ~2 seconds when the genre supports replays.
- **Input forgiveness:** add genre-appropriate input buffering, coyote time, or generous hit/recognition windows so players feel sharp rather than cheated by touchscreen or sensor jitter.
- **Anticipation -> impact -> recovery ("juice"):** pair readable telegraphs with crisp payoff (brief hitstop, recoil or squash/stretch, particles, pitch-varied audio), keeping reduced-motion and sound-off play fully legible.
- **Clear failure attribution:** within one second of a mistake, the player should see *why* it happened and *what to try differently next run*.
- **Voluntary replay hooks:** reinforce mastery or expression with personal bests, unlocks, cosmetics, or decision-changing modifiers—never punitive break timers or pay-to-skip friction.

1. **Agree on two predictions before the test.** Set a separate pass criterion for comprehension and enjoyment, along with sample, audience, build, device and iteration budget. Example: at least two of three first-time players change approach at the swell cue without coaching (comprehension); at least two freely choose another crossing to try a different maneuver when stopping is equally easy and nothing is unlocked (enjoyment). For a quiet creative game, a player describing a specific moment they valued can be better evidence than a retry. Don't count merely following instructions, winning or staying on screen as enjoyment.
2. **Hand the creator a playable artifact and script.** Explain how to install/start/reset, approximate test length and what to send back. Start neutral: "Try this for a couple of minutes; you can stop whenever you like." Observe silently; distinguish a request for help from a UI failure. Then ask "What were you trying to do?", "What would you try differently?", and "Where did it feel like the game ignored you?" Invite another attempt; declining is useful data. No analytics, recording, or personal identifiers required.
3. **Record evidence per attempt.** Use a small table: build/variant, device and input, anonymous tester/role, first meaningful action and time, observed decision/feedback, point of confusion, voluntary replay or stop, exact comment if offered. Separate observation ("let go before the opening twice") from interpretation ("cue may be too late"). Compare A and B on one variable, e.g. cue lead time, reversing order across players when practical. Keep raw counts and note coaching, device problems and sample limits.
4. **Decide.** Record the real observations and result for each criterion separately. Keep only if both pass and there is no critical fairness/access barrier. Confused but curious? Revise the cue or input. Understood but bored? Change the decision or payoff before building another encounter. If either result is missing or ambiguous, keep the gate pending and retest; don't move the thresholds. If iterations run out, decide with the creator whether to pivot or drop the idea. Without testers, leave the build and script. Label creator-only evidence a self-test unless it meets the agreed audience and sample. Bots and design reviews cannot supply human evidence.

## Specialist track: physical or sensor input

Make the physical affordance and space requirements visible before play. Ask whether the device/input is available, safe and comfortable in the intended environment; explain the permission at the point of use. Provide a clear exit or settings/recovery path if denied. Offer range/calibration and accessible alternatives if compatible with the player promise; do not silently substitute touch for a locked physical mechanic. For camera input, default to transient on-device processing; any data storage/transmission requires an explicit purpose, informed consent and retention/deletion rules. Do not collect footage to prove a playtest happened.

Spike **input -> semantic event -> visible game response** on a real supported phone, independent of production rendering. Test both a positive gesture and confusing negatives (e.g. repositioning the phone). Compare registered/missed/duplicate events and time-to-feedback against a known sequence, with build, device, conditions and method recorded. Synthetic traces exercise rules but don't measure real player recognition. Test permission revoke, rotation, interruption, occlusion/noise, low confidence and recovery. Stop sensor access when not in use. On tracking loss pause or suspend penalties, explain why and resume fairly. The game loop and the input spike must both pass; high recognition alone doesn't make play enjoyable.

## From experiment to finished Android game

**Choose a stack by risk.** Inspect the current project first. Compare two plausible options only when the choice is open: for example a 2D engine vs native Android for unusual device input, or two viable 3D stacks for a shader-heavy game. Compare export/build reproducibility, input/network plugins, floor-device performance, creator maintainability, asset tooling, license and recurring cost. Check upstream support and licensing for the versions actually chosen. Spike the biggest uncertainty all the way through an installable build, time-box it and document why the selected option won. Don't migrate a working game or build a multi-engine bridge merely for preference.

**Build in playable increments:**

1. Establish a reproducible debug build (pin engine, export templates, JDK/SDK, dependencies and recipe). Smoke-install and launch early. Keep artifacts and local keys out of source control. Record the tested commands in `CLAUDE.md`/`AGENTS.md`. In Claude Code, `/verify` is a [bundled skill](https://code.claude.com/docs/en/skills#run-and-verify-your-app) that builds and runs the app to check a change, rather than relying on tests. Once a debug build installs and launches on the owner's selected device, run `/run-skill-generator` to record that recipe as a project skill. Keep unit-test commands in `CLAUDE.md`. Don't hand-write `.claude/skills/verify/SKILL.md`: a project file there replaces the bundled `/verify` (which can also record one itself). Device steps still need the specific approvals under "Permissions." In [supported sessions](https://code.claude.com/docs/en/skills#run-your-checks-before-each-commit), a project `verify` skill present at startup tells Claude to run it before each commit (except docs/test-only changes). This is not a Git hook or a CI guarantee. Run the recipe explicitly for milestone acceptance; use CI if enforcement is required. Set the application ID and version strategy with the owner.
2. Isolate player intent, simulation/rules and outcomes from raw touch/sensor/network input and presentation. Use explicit states for entry, play, pause/interruption, result and replay. Give designers one place to tune pacing, input windows and difficulty. Use atomic save writes with explicit schema versioning so crashes or process death never corrupt player profiles or progress. Test timing, boundary conditions and save migrations with deterministic examples where possible. Don't force determinism or add infrastructure the genre doesn't need.
3. After the fun gate, **set the game's identity** before finishing the slice. Show the creator one style frame (a mocked screen in the intended art style), a small audio palette (a few key sound effects and a music sketch or chosen silence), and a sample of the game's voice (names, one line of text or character reaction). Offer one alternative for any piece that is uncertain. Check that the identity reinforces the hook (a timing game needs crisp, readable cues), stays readable on the floor device and is achievable with the asset path below. Record the approved direction in the status file; it is the bar for gate 4. Then finish **one representative unit**: one puzzle from discovery to solution, one level with a meaningful decision and retry, one satisfying creation that saves and reopens, or one complete two-player match. Include first-run teaching by doing, responsive feedback, readable aim/selection, a fair recovery path, settings and a clean stopping point. Implement and tune a small feedback stack (motion, sound, optional haptic, legible state change); avoid flashes, forced shake and audio-only information. Compare a device capture of this slice with the approved wireframe, and play it with sound off.
4. Measure the actual effort to make that unit. Re-estimate the content plan with the creator. Build a content pipeline before replicating labor: editable level/rule data, import naming/scale, validation, and an asset ledger (file, creator/source, terms, attribution, modifications). Replace prototype-only shapes and placeholder audio in the slice before scaling, using a concrete asset path: procedural/script-generated pixel art, vectors, shaders, or chiptune/synthesized SFX; audited CC0/CC-BY packs logged in the asset ledger; or creator-supplied/commissioned art and audio. Generated content still needs provenance and review. Do not copy a reference game's distinctive characters, music, art or branding.
5. Expand in integrated batches. Each new encounter should change a decision, not just inflate hit points; check onboarding, difficulty ramp, pacing and finale/free-play endpoint. Retest the original fun signal after progression, ads or purchases are introduced. If monetization is in scope, preserve informed choice, clear pricing and a way to restore eligible purchases; test approved store integrations in their test environment, not with real charges.

**QA is a matrix, not "it compiles."** Before expansion agree on floor and representative devices, OS range, supported orientations/aspects, performance and cold-start budgets, session length, core acceptance scenarios and release-blocking severity. Distinguish borrowed device, emulator, simulation and no coverage. Test at least:

| Area | Exercise and evidence |
|---|---|
| Core play | A fresh human can start, act, understand the consequence, reach a real result or stopping point, then replay/continue without developer intervention. Capture build ID and outcome; record a small regression for each fixed blocker. |
| Android lifecycle | Back navigation, home/return, lock/unlock, interruptions/audio focus, background process death and relaunch, orientation/layout changes where supported, update over a prior build, saved progress/settings and clean first run. Reset only disposable test data with consent. |
| Inclusion and failures | Small/large screens, insets and reach; mute/haptics off, redundant cues, readable text and reduced motion where applicable; optional controller or external-display paths when in scope. Denied permissions, storage/save failure, offline or lost network and clear recovery. |
| Sustained play | Time a representative session on hardware; record build type, device/OS, scene, duration, frame-time percentiles/hitches, memory growth, startup, power/thermal effects and input responsiveness relevant to the hook. Profile, change one bottleneck, repeat. Degrade expensive visual effects before sacrificing input or gameplay responsiveness. Don't report a target as a measurement. |
| Content & distribution | All promised paths reachable; no placeholders, broken assets or unlicensed dependencies in the release build. Test the actual packaged variant: release-only stripping, asset delivery and signing can differ from debug. |

Use the stack's own unit, integration, instrumented and build tools; add manual device scenarios where automation cannot judge feel. If no phone is attached, run what the environment supports, hand over install/observe/report steps, and keep the hardware-dependent gate pending. Never fabricate playtest quotes, screenshots, FPS, multiplayer verification or store acceptance.

## Package and hand off; the owner publishes

Deliver **both** a directly installable APK and an Android App Bundle (AAB) intended for Google Play. A debug-signed APK is useful for sideload testing; label it as such. An AAB is a publishing input, **not** something to install with `adb install`. A successful debug build, an unsigned bundle, or a store listing draft alone is not "Play-ready."

1. **Verify current requirements.** At release time consult [Android signing](https://developer.android.com/studio/publish/app-signing), [upload bundles](https://developer.android.com/studio/publish/upload-bundle), [target API policy](https://support.google.com/googleplay/android-developer/answer/11926878), [internal tests](https://support.google.com/googleplay/android-developer/answer/9845334), and the owner's actual Console prompts. Record date, applicable target API, supported ABIs/native compatibility, version code/name, package ID, device exclusions and applicable account/policy requirements. If unavailable, flag policy verification as pending. Do not promise production eligibility from an internal test. Check these three requirements in particular:
   - **16 KB memory pages.** If the release ships native libraries (including engine and SDK dependencies), follow the [Android 16 KB guide](https://developer.android.com/guide/practices/page-sizes). Check ELF LOAD segment alignment in each shipped 64-bit shared library; separately check ZIP placement of uncompressed libraries in release APKs, including bundle-derived splits (e.g. `zipalign -c -P 16 -v 4 APK_PATH`). A ZIP pass says nothing about ELF alignment. Record both results and run the packaged core loop on a confirmed 16 KB device or emulator. Verify current Play applicability; mark runtime coverage pending if unavailable.
   - **Sideloaded APKs and [developer verification](https://developer.android.com/developer-verification).** Check the current rollout for the tester's region, certified device and installation channel before promising a file install. Normal installation may require developer verification and package registration. Android also documents an advanced flow for users opting to install unverified apps, and ADB remains a development path. A successful ADB install does not verify the ordinary tester experience.
   - **Production access for new personal accounts.** Personal Play accounts created after Nov 13, 2023 need a [closed test](https://support.google.com/googleplay/android-developer/answer/14151465) with at least 12 testers opted in for 14 consecutive days before they can apply for production. Internal testing doesn't count.
2. **Build from a documented revision.** Deliver source, pinned setup/build steps and exact artifact paths, type, variant, version, byte size and SHA-256. For Gradle use the project's wrapper/module and discovered tasks (often `assembleDebug` and `bundleRelease`); for a game engine use the tested Android export recipe. Do not guess paths from a different stack. Describe how to reproduce from a clean checkout and where to configure signing **locally**, never secret values. Do not create/replace an owner's production identity, commit a keystore, solicit passwords, or print signing material in logs.
3. **Verify each artifact separately.** Verify the APK signature with SDK `apksigner verify`, install it on the intended test device and smoke-test launch -> main verb -> result/stop -> relaunch. Check the release AAB's structure with `bundletool validate` and its JAR signature and expected upload certificate separately (e.g. `jarsigner -verify` and certificate inspection). Exercise bundle-derived split APKs with `bundletool build-apks` / `install-apks` on a test device, or have the owner test the Play-delivered build. Verify release assets, native libraries and saves in that variant. Local split testing is not Play delivery. Plan updates with consistent signing; don't uninstall a player's data to hide a signature mismatch. If owner signing/access is missing, deliver the working test APK and any available unsigned candidate, plus exact local signing/rebuild/verify steps. Mark upload readiness **blocked**, not done.
4. **Create the listing kit.** Draft a title, short/full description based only on shipped features, category, release notes, icon, feature graphic and screenshots from the actual game on supported form factors. Check current Console specs, localization, rights/attribution, support contact and privacy policy URL with the owner. Never invent contact information or present mockups as screenshots. Inventory permissions, every SDK, what is collected/shared, retention/deletion, advertising, purchases, target age, content rating, account deletion and any online interaction. Prepare truthful Data safety and other declaration drafts from real build behavior for owner review, not blanket "no data" claims. List missing owner/legal items explicitly.
5. **Internal-test runbook for the owner.** Confirm app record/package, Play App Signing and upload certificate; create/select the internal track and tester group; upload the verified signed AAB; add release notes and resolve Console warnings; owner reviews and releases **to internal testing only**. Share opt-in/install instructions with invited testers privately. Ask one tester to install via Play on a supported device, check the exact version, complete the core loop and report issues; test update continuity when an earlier compatible build exists. Include how to stop testing/distribution, triage a blocker and prepare a corrected build with a higher version code. If the owner's personal account is subject to the closed-test requirement, add the next step: move to a closed track and keep at least 12 recruited testers opted in for 14 consecutive days. Raise tester recruiting early, at gate 4 or sooner, so it doesn't block launch. Treat that closed test as a second playtest round: give testers the same short script and score their feedback against the gate 3 comprehension and enjoyment criteria. After each upload to a testing track, ask the owner to share Play's pre-launch report and, once enough testers have played, the Android vitals crash and ANR (app not responding) rates. Record these as owner-reported evidence and triage blockers. Don't claim a live track, acceptance, or Play install without owner/Console evidence. No automatic uploads, rollout, purchases or public publication.
6. **Final handoff.** Provide a compact table per deliverable: ready/failed/pending, path or owner action, revision/device and evidence. Include QA results and coverage gaps, known issues by impact, accepted cuts vs unfinished promises, and the next owner's exact action. Separate "APK install verified," "bundle signed and locally verified," "ready for owner review," "internal track tested" and "publicly released." The last is outside this mandate. Stop with the game reproducible and the state resumable, not with an undocumented "done."

**Start now:** first complete "make this contract survive" (store the contract, pin `CLAUDE.md`, set up git). Then inspect the actual workspace, summarize the player promise and most expensive assumption in plain language, and present the first unresolved design decision with something the creator can compare. Continue through the gates in order; pause for real human evidence when required.
