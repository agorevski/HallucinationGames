---
name: android-game-studio
description: Turn an Android game idea or existing game brief into one build-and-ship contract bundle (contract plus studio skills and worker roles) for a coding orchestrator. Use for game concept coaching, finding the fun, mobile wireframes, 2D/3D or multiplayer prototypes, Android QA, and Play internal-testing handoff. The skill interviews the creator; the resulting prompt directs implementation. Not for directly editing, debugging or building code in an existing game.
when_to_use: Use when the user wants to design, prototype, build, or ship an Android game, write a game build megaprompt, or coach a solo creator from idea to Google Play internal testing. Skip it when the user wants immediate help with existing game code, such as fixing a crash or changing a feature.
argument-hint: "[game idea or path to brief]"
---

# Android Game Studio: prompt producer

## Starting input

$ARGUMENTS

Your deliverable is **one contract bundle**: a runnable contract plus the studio kit (skills and worker roles) the director installs in the game workspace. It is not a game, an intake transcript, a list of prompts, or a design workshop. If the user actually wants direct help with existing game code (fix a crash, change a feature, run a build), say this skill writes a build contract, then help them directly without the intake. Optimize for an interactive Claude Code lead and available lower-cost subagents that preload the kit's skills. The *receiving* lead runs all design reviews and human playtests. Do not initialize a game repo, spin up workers, buy anything, or ask for approval of a concept here.

## One short intake

Read the starting input above (if supplied), any attachments, and prior answers first. Distinguish requirements from examples and wishes. Reuse answers rather than making the creator fill in a form again. Offer one compact round of questions covering the unknowns below; use everyday language, examples and "recommend one" as an answer. Where Claude Code's multiple-choice question tool (`AskUserQuestion`) is available, use it for choices with clear options and keep free text for the idea itself. Bundle related choices; do not make a beginner choose an engine or model to proceed. If the brief is already sufficient or the user requests no questions, go straight to composition.

1. **Player and moment:** Who is this for, where/how long do they play, and what's the one thing you hope they'll tell a friend? Any inspirations, and what should feel different?
2. **Play and scale:** What does the player actually do on a phone? 2D or 3D, one hand or two, solo or with others? If together: same phone, turn-based, or simultaneous on separate phones? Which part would ruin the idea if cut?
3. **Practical limits:** What Android phones, orientation, accessibility needs, existing code/engine or assets, time, skills and budget are in play? Can anyone try builds on a real phone? Separate development/model spend from ongoing service costs.
4. **Product choices:** Does it need to work offline? Accounts, online services, ads, purchases, analytics, children or shared player content? Original, provided, commissioned or licensed art/audio? Any musts, deal-breakers or unknown rights? Ask, don't import another game's answers.
5. **Working together:** Any preferred lead/worker setup or spending cap? Where is the game workspace folder? May the director pick its own recommendation at the concept and wireframe reviews (you can still overrule it later), or should it wait for you? Playtests always need real people. Who can test, sign and handle the Play Console, and is it a personal account created after Nov 13, 2023? Explain the intended APK, Play bundle, listing and internal-test handoff in plain language; the owner retains publication control. No credentials in chat.

If answers conflict, label the conflict and its consequence. Ask one focused follow-up only if you cannot produce a coherent prompt; otherwise leave a decision for the director. Never turn silence into consent to spend, collect data, use a backend, or use third-party material.

## Compose the handoff

Write a concise, project-specific Markdown brief in this order:

- **Working title and player promise:** pitch, audience, session/context and Android input. Label provisional details.
- **Decision ledger:** separate *confirmed*, *suggested, not approved*, and *open/conflicting*. Include product/business, technical, operational and creative constraints, the creator's available evidence/resources, any worker preference, and the **review authority**: either "creator pre-authorizes the director's recommendation at gates 1-2" or "creator decides gates 1-2" (default when unanswered). Preserve locked requirements and intended full scope from a long brief; move stretch items to a named later milestone rather than dropping them.
- **Must-have table (long or locked briefs):** inside this same brief, map each locked requirement to its delivery milestone and the observable evidence that would satisfy it. Preserve quantities, exclusions and constraints: "motion-only combat | vertical slice | finish a fight without touch combat" is distinct from "20 original opponents | full release | roster count and playable differences." Cross-check the table against the source before delivery; flag conflicts instead of silently cutting or downgrading a must-have. Evidence here is planned, not collected.
- **First bet, not a verdict:** give a concrete, falsifiable loop for this idea: cue -> player choice with a tradeoff -> perceptible feedback -> next changed decision. Name one possible source of voluntary replay, one way this could be boring or unfair, and the smallest contrasting variant that could expose it. Do not invent player observations. For an open-ended toy, use expression or discovery rather than forcing victory/defeat.
- **Smallest honest experiment:** describe a scene, the essential input, and what is deliberately absent. Propose two separately observable signals: how a player shows they understand the interaction, and how they show it was worth doing. Choose an enjoyment signal that fits the genre; it need not be replay. Specify what a fake or solo stand-in would *not* prove. Propose a slice and one explicit scope cut that preserves the hook.
- **Routing:** state which specialist tracks apply and why. Include conditionally if a serious candidate; say when to skip. Include particular legal/privacy, store, hardware, permission or cost decisions still needing the owner.

Save the brief to a temporary UTF-8 file with the file-writing tool (outside the project, or in the session's artifact area), then run:

`python3 "${CLAUDE_SKILL_DIR}/scripts/compose.py" --brief BRIEF_FILE --bundle BUNDLE_DIR`, adding `--track NAME` for each applicable track.

`BUNDLE_DIR` is always `{root}/contracts/{idea-name}/`, where `{root}` is the root of the repository that contains this skill (`git rev-parse --show-toplevel` run from the skill's base directory) and `{idea-name}` is a short lowercase kebab-case slug of the working title (ASCII letters, digits and hyphens only, e.g. `counterpunch-club`). The script writes `CONTRACT.md`, `skills/` and `agents/` there and nothing else; do not write into the game workspace.

The command path above is resolved by Claude Code; elsewhere, use `scripts/compose.py` relative to this skill's folder. Pass the brief as data, not shell code. Normal tool permissions apply; permission to run the script is not consent to replace a contract. If the bundle folder already holds a contract or kit, the script refuses: offer a different slug or ask the owner to confirm replacement of that exact folder's `CONTRACT.md`, `skills/` and `agents/`. Use `--force` only after that confirmation.

| Track | Include when | Adds skill |
|---|---|---|
| `3d` | Spatial navigation, a 3D camera, assets or a demanding 3D renderer matters to the experience. | `studio-3d` |
| `multiplayer` | Separate devices share state, asynchronously or in real time. Local pass-and-play alone doesn't need networking. | `studio-multiplayer` |
| `sensors` | Camera, tilt, location or another unusual physical input is part of the verb, not merely decoration. | `studio-sensor-input` |

Every bundle also carries the core skills (`studio-find-the-fun`, `studio-game-feel`, `studio-android-build`, `studio-qa-plan`, `studio-device-test`, `studio-assets`, `studio-release`) from [kit/skills/](kit/skills/) and the worker roles (`game-builder`, `game-tester`, `game-reviewer`, `asset-maker`) from [kit/agents/](kit/agents/). Track skills are added to the builder's and tester's preload lists automatically. Without `--bundle`, the script prints (or `--output` writes) one self-contained prompt with the kit appended inline; use that only for harnesses that can't take a folder.

If Python is unavailable, assemble the bundle yourself: `CONTRACT.md` with heading `# Build and ship this Android game`, role line (`You are the lead game designer and engineer. Coach the creator and execute the studio contract below in the target game workspace.`), `## Project brief` with the brief, then the **full text** of [director](references/director.md), [production](references/production.md) and [kit](references/kit.md), an `### Install the kit` section, and the start instruction, all in the same form `compose.py` produces. Copy the kit folders unchanged except for the track preloads. Never silently truncate.

**Deliver a folder, not a paste.** Tell the creator how to start: open Claude Code in the game workspace and send `Read <absolute path to CONTRACT.md> and follow it as your contract.` The director copies the contract to `docs/studio/CONTRACT.md` and installs the kit into the workspace's `.claude/`. Show the full contract inline only if asked or if file tools are unavailable.

Before delivery, reread `CONTRACT.md` as if starting in an empty game workspace: is the user's distinctive verb intact, are provisional decisions labeled, is review authority recorded, are concept/wireframe and human fun gates executable, and are artifact and owner boundaries clear? Deliver exactly one bundle. No unresolved template tokens (the `NOT YET RECORDED` recipe fields in `studio-android-build` are intentional; the director fills them), prior-chat dependencies or imaginary model/tool IDs. A user-specified worker ID is a *preference subject to availability*, not a claim about Claude Code support.
