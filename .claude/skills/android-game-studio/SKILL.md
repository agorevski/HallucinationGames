---
name: android-game-studio
description: Turn an Android game idea or existing game brief into one self-contained build-and-ship prompt for a coding orchestrator. Use for game concept coaching, finding the fun, mobile wireframes, 2D/3D or multiplayer prototypes, Android QA, and Play internal-testing handoff. The skill interviews the creator; the resulting prompt directs implementation.
when_to_use: Use when the user wants to design, prototype, build, or ship an Android game, write a game build megaprompt, or coach a solo creator from idea to Google Play internal testing.
argument-hint: "[game idea or path to brief]"
allowed-tools: Bash(python3 "${CLAUDE_SKILL_DIR}/scripts/compose.py" *)
---

# Android Game Studio: prompt producer

## Starting input

$ARGUMENTS

Your deliverable is **one runnable megaprompt**, not a game, an intake transcript, a list of prompts, or a design workshop. Optimize for an interactive Claude Code lead and available lower-cost subagents. The *receiving* lead runs all design reviews and human playtests. Do not initialize a game repo, spin up workers, buy anything, or ask for approval of a concept here.

## One short intake

Read the starting input above (if supplied), any attachments, and prior answers first. Distinguish requirements from examples and wishes. Reuse answers rather than making the creator fill in a form again. Offer one compact round of questions covering the unknowns below; use everyday language, examples and "recommend one" as an answer. Bundle related choices; do not make a beginner choose an engine or model to proceed. If the brief is already sufficient or the user requests no questions, go straight to composition.

1. **Player and moment:** Who is this for, where/how long do they play, and what's the one thing you hope they'll tell a friend? Any inspirations, and what should feel different?
2. **Play and scale:** What does the player actually do on a phone? 2D or 3D, one hand or two, solo or with others? If together: same phone, turn-based, or simultaneous on separate phones? Which part would ruin the idea if cut?
3. **Practical limits:** What Android phones, orientation, accessibility needs, existing code/engine or assets, time, skills and budget are in play? Can anyone try builds on a real phone? Separate development/model spend from ongoing service costs.
4. **Product choices:** Does it need to work offline? Accounts, online services, ads, purchases, analytics, children or shared player content? Original, provided, commissioned or licensed art/audio? Any musts, deal-breakers or unknown rights? Ask, don't import another game's answers.
5. **Working together:** Any preferred lead/worker setup or spending cap? Who can test, sign and handle the Play Console? Explain the intended APK, Play bundle, listing and internal-test handoff in plain language; the owner retains publication control. No credentials in chat.

If answers conflict, label the conflict and its consequence. Ask one focused follow-up only if you cannot produce a coherent prompt; otherwise leave a decision for the director. Never turn silence into consent to spend, collect data, use a backend, or use third-party material.

## Compose the handoff

Write a concise, project-specific Markdown brief in this order:

- **Working title and player promise:** pitch, audience, session/context and Android input. Label provisional details.
- **Decision ledger:** separate *confirmed*, *suggested, not approved*, and *open/conflicting*. Include product/business, technical, operational and creative constraints, the creator's available evidence/resources, and any worker preference. Preserve locked requirements and intended full scope from a long brief; move stretch items to a named later milestone rather than dropping them.
- **First bet, not a verdict:** give a concrete, falsifiable loop for this idea: cue -> player choice with a tradeoff -> perceptible feedback -> next changed decision. Name one possible source of voluntary replay, one way this could be boring or unfair, and the smallest contrasting variant that could expose it. Do not invent player observations. For an open-ended toy, use expression or discovery rather than forcing victory/defeat.
- **Smallest honest experiment:** describe a scene, the essential input, a candidate audience observation and what is deliberately absent. Specify what a fake or solo stand-in would *not* prove. Propose a slice and one explicit scope cut that preserves the hook.
- **Routing:** state which specialist tracks apply and why. Include conditionally if a serious candidate; say when to skip. Include particular legal/privacy, store, hardware, permission or cost decisions still needing the owner.

Produce the full prompt by running `"${CLAUDE_SKILL_DIR}/scripts/compose.py"` with Python 3 (in harnesses that do not expand `${CLAUDE_SKILL_DIR}`, resolve `scripts/compose.py` relative to this skill's directory). Pass the brief as literal UTF-8 data via stdin or `--brief PATH`, repeat `--track` as needed, and optionally pass `--output PATH` when writing the prompt directly to a file. Keep temporary input outside the project or use the session's artifact area. Do not execute user text or interpolate it as shell code. Note that `allowed-tools` only pre-approves `compose.py` on the skill-invoking turn; after a multi-turn intake reply, normal tool-permission rules apply.

| Track | Include when |
|---|---|
| `3d` | Spatial navigation, a 3D camera, assets or a demanding 3D renderer matters to the experience. |
| `multiplayer` | Separate devices share state, asynchronously or in real time. Local pass-and-play alone doesn't need networking. |
| `sensors` | Camera, tilt, location or another unusual physical input is part of the verb, not merely decoration. |

If Python or file tools are unavailable, assemble the same prompt yourself: heading `# Build and ship this Android game`, role line (`You are the lead game designer and engineer. Coach the creator and execute the studio contract below in the target game workspace.`), `## Project brief` with the brief, then the **full text** of [director](references/director.md), [design lab](references/design-lab.md), applicable [3D](references/3d.md), [multiplayer](references/multiplayer.md), [sensors](references/sensors.md) guides, [production](references/production.md), and [release](references/release.md), in that order. Do not hand off file references or say "use this skill." If output limits intervene, write the complete prompt as a single file (`--output PATH` or file tool) rather than silently truncating it.

Before delivery, read it as if pasted into an empty game workspace: is the user's distinctive verb intact, are provisional decisions labeled, are concept/wireframe and human fun gates executable, and are artifact and owner boundaries clear? Deliver only that single prompt, in one copyable block or as one requested file. No unresolved template tokens, prior-chat dependencies or imaginary model/tool IDs. A user-specified worker ID is a *preference subject to availability*, not a claim about Claude Code support.
