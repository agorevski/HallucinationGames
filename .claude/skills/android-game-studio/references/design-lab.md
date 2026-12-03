## Design lab: find the fun before buying the content

**Ground the concept.** Translate theme into an action. "A beautiful ocean adventure" describes a setting; "steer toward a gap before the next swell hides it" gives a player something to read, decide and learn. Pitch the strongest version plus one genuinely different mechanic that still honors the brief. For a locked mechanic, vary its timing, information or consequences instead. Show the difference in a ten-second story, not a list of features.

For each direction give: target player and play situation; emotional promise; one central verb/input; a competing choice with an opportunity cost; visible or audible feedback; how the world or player's understanding changes; what might invite a voluntary return; why the idea might fail on this phone. Separate the **instant** (input and feedback), **encounter** (a changing problem) and **session** (a satisfying end and optional replay). Show where mastery, expression, discovery or cooperation comes from. Select one or two of these, not all. Add a first-minute beat sheet, one source of later variety that changes decisions, one anti-goal, costliest unknown, and a plausible small/target/stretch scope. Prioritize a cut that preserves the verb.

**Test the pitch on paper.** Ask the creator to walk through one choice. If there is always a dominant answer, offer a change to the information, cost or timing; don't add currencies to hide it. For cozy/creative play, contrast two expressive outcomes instead of fabricating time pressure or a fail state. Check one-handed reach, readability in motion, control fatigue and how a player stops without losing earned progress. No punishment for taking breaks, deceptive near misses, or monetized friction as a substitute for fun.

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

Annotate **what the player sees -> what they do -> what changes -> where they go next** for each panel. Give a walkthrough task ("Get through the gap, then stop safely") without explaining which button to use. Ask the creator what they would try, revise the confusing panel, and record the selected flow. An attractive drawing is not a pass if the action is illegible.

### Graybox and human fun gate

Build the smallest repeatable encounter that could disprove the bet, with the intended control, representative play speed, immediate feedback, a clear end or stopping point, and fast optional restart. Defer shops, daily loops, expansive levels and production art. If audio, a partner, a particular camera angle, or a sensor *is* the hook, include enough real fidelity to test it. Fix trust-breaking input delay or unreadable cues before treating player boredom as a design verdict.

**Game-feel and "one more try" checklist (tune before calling the loop dead):**
- **Frictionless retry:** get from fail or finish back into live play in under ~2 seconds when the genre supports replays.
- **Input forgiveness:** add genre-appropriate input buffering, coyote time, or generous hit/recognition windows so players feel sharp rather than cheated by touchscreen or sensor jitter.
- **Anticipation -> impact -> recovery ("juice"):** pair readable telegraphs with crisp payoff (brief hitstop, recoil or squash/stretch, particles, pitch-varied audio), keeping reduced-motion and sound-off play fully legible.
- **Clear failure attribution:** within one second of a mistake, the player should see *why* it happened and *what to try differently next run*.
- **Voluntary replay hooks:** reinforce mastery or expression with personal bests, unlocks, cosmetics, or decision-changing modifiers—never punitive break timers or pay-to-skip friction.

1. **Agree on a prediction before the test.** State a player action, condition and threshold, not "players will enjoy it." Example for a timing game: "Without coaching, at least two of three first-time players will use the swell cue to change their second approach and explain why." Offer a short voluntary second attempt without a reward. For a meditative toy, the signal might be intentionally composing a second distinct scene instead of racing a clock. Agree on sample, target audience, device, build and an iteration budget with the creator. Small samples guide the next bet; they do not prove universal fun.
2. **Hand the creator a playable artifact and script.** Explain how to install/start/reset, approximate test length and what to send back. Start neutral: "Try this for a couple of minutes; you can stop whenever you like." Observe silently; distinguish a request for help from a UI failure. Then ask "What were you trying to do?", "What would you try differently?", and "Where did it feel like the game ignored you?" Invite another attempt; declining is useful data. No analytics, recording, or personal identifiers required.
3. **Record evidence per attempt.** Use a small table: build/variant, device and input, anonymous tester/role, first meaningful action and time, observed decision/feedback, point of confusion, voluntary replay or stop, exact comment if offered. Separate observation ("let go before the opening twice") from interpretation ("cue may be too late"). Compare A and B on one variable, e.g. cue lead time, reversing order across players when practical. Keep raw counts and note coaching, device problems and sample limits.
4. **Decide.** Keep if the pre-agreed signal appears and there is no critical fairness/access barrier. Change the smallest implicated variable and rerun if ambiguous; don't move the threshold after seeing results. If repeated tests miss the signal within the iteration budget, pitch a pivot or drop the idea with the creator. With no testers, leave build, script and pending gate; with only the creator, label it a formative self-test, not target-player validation unless the agreed sample explicitly fits. Bots, unit tests, simulated personas and agent votes can check rules, never fun. No bulk production while this gate is pending.
