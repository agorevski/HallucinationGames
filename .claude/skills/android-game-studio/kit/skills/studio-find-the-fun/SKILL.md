---
name: studio-find-the-fun
description: Lead-only design procedure for gates 1-3 of the studio contract - grounding the concept, paper-testing the pitch, reviewable phone wireframes, and the human fun gate (graybox, playtest script, evidence, keep/change/drop). Use when the director starts or resumes concept, wireframe or playtest work, or must re-check the fun after progression, ads or purchases change the loop. Not for subagents.
---

# Find the fun (gates 1-3)

**Lead only.** This procedure includes creator decisions and human playtests, which need `AskUserQuestion` and judgment that workers don't have. If you are a subagent working a ticket, stop and return `needs lead: studio-find-the-fun` with the question you hit.

**Before you start:** read `docs/studio/STATUS.md` for the current gate, the **review authority** for gates 1-2, the locked must-haves and any decision already made. The contract wins on any conflict with this skill. Never reopen a locked choice or turn a creator example into an approval.

| Gate | Do this | Then |
|---|---|---|
| 1. Ground concept | "Ground the concept" and "Test the pitch on paper" below | Record decision in STATUS |
| 2. See it on a phone | [wireframes.md](wireframes.md) | Record decision and weakest panel in STATUS |
| 3. Prove the loop | Ticket a graybox to `game-builder` (it preloads `studio-game-feel`), then run [playtest-kit.md](playtest-kit.md) | Keep/change/drop recorded with raw evidence |

## Ground the concept

Translate theme into an action. "A beautiful ocean adventure" describes a setting; "steer toward a gap before the next swell hides it" gives a player something to read, decide and learn. Pitch the strongest version plus one genuinely different mechanic that still honors the brief. For a locked mechanic, vary its timing, information or consequences instead. Show the difference in a ten-second story, not a list of features.

For each direction give: target player and play situation; emotional promise; one central verb/input; a competing choice with an opportunity cost; visible or audible feedback; how the world or player's understanding changes; what might invite a voluntary return; why the idea might fail on this phone. Separate the **instant** (input and feedback), **encounter** (a changing problem) and **session** (a satisfying end and optional replay). Show where mastery, expression, discovery or cooperation comes from. Select one or two of these, not all. Add a first-minute beat sheet, one source of later variety that changes decisions, one anti-goal, costliest unknown, and a plausible small/target/stretch scope. Prioritize a cut that preserves the verb.

## Test the pitch on paper

If the creator decides gate 1 (the default), walk them through one choice and wait for their decision unless it is already recorded. If they explicitly delegated this review, walk through it yourself, record the recommendation, runner-up and rationale, and continue. If there is always a dominant answer, change the information, cost or timing; don't add currencies to hide it. For cozy/creative play, contrast two expressive outcomes instead of fabricating time pressure or a fail state. Check one-handed reach (or body reach, for physical input), readability in motion, control fatigue and how a player stops without losing earned progress. No punishment for taking breaks, deceptive near misses, or monetized friction as a substitute for fun.

## Ticketing the graybox

Write the gate-3 build as a `game-builder` ticket only after the core input path works (see the contract's specialist skills for sensor or network input). The ticket names: the one encounter, the intended control at representative speed, immediate feedback, a clear end, under-two-second restart, and a **single tuning file** containing every timing window plus a switch for the A/B variant you plan to compare. Exclude shops, daily loops, expansive levels and production art. If audio, a partner, a camera angle or a sensor *is* the hook, include enough real fidelity to test it. Fix trust-breaking input delay or unreadable cues before treating player boredom as a design verdict.

## Re-checking later

After progression, ads, purchases or a major input change, rerun the same comprehension and enjoyment criteria from gate 3 against the new build with fresh players. Record the result separately; a past pass is not current evidence.
