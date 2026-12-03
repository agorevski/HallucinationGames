# Human fun gate (gate 3, and any later re-check)

Gate 3 always needs real players. Bots, simulations, director reviews and the developer's own play can't supply this evidence, and nobody can pre-authorize it.

## 1. Agree on two predictions before the test

Set **separate** pass criteria for comprehension and enjoyment, along with the sample, audience, build, device and iteration budget. Record them in `STATUS.md` *before* anyone plays.

Example: at least two of three first-time players change approach at the cue without coaching (comprehension). At least two freely choose another round to try a different move when stopping is equally easy and nothing is unlocked (enjoyment).

For a quiet creative game, a player describing a specific moment they valued can be better evidence than a retry. Don't count merely following instructions, winning or staying on screen as enjoyment.

## 2. Hand the creator a playable artifact and script

Give the creator:

- how to install, start and reset the build
- the approximate test length
- what to send back

Copy this script into `docs/studio/playtests/` and fill in the bracketed parts:

~~~text
Build: [build ID]    Variant: [A/B]    Device: [model]
Setup: [install/start steps; space or safety notes for physical input]
Say: "Try this for a couple of minutes; you can stop whenever you like."
Observe silently. Note requests for help separately from UI failures.
After: "What were you trying to do?"
       "What would you try differently?"
       "Where did it feel like the game ignored you?"
Offer another attempt. A "no" is useful data.
~~~

No analytics, recording, or personal identifiers are required. For camera games, do not keep footage of testers as evidence.

## 3. Record evidence per attempt

| Build/variant | Device & input | Tester (anon/role) | First meaningful action & time | Observed decision/feedback | Confusion point | Replay or stop | Exact comment (if offered) |
|---|---|---|---|---|---|---|---|

Separate observation ("let go before the opening twice") from interpretation ("cue may be too late"). Compare A and B on one variable only, such as cue lead time, and reverse the order across players when practical. Keep raw counts. Note any coaching, device problems and sample limits.

## 4. Decide

Record the real observations and the result for each criterion separately.

- **Keep** only if both criteria pass and there is no critical fairness or access barrier.
- **Confused but curious?** Revise the cue or the input.
- **Understood but bored?** Change the decision or the payoff before building another encounter.
- **Either result missing or ambiguous?** Keep the gate pending and retest. Don't move the thresholds.
- **Iterations run out?** Decide with the creator whether to pivot or drop.

Without testers, leave the build and script and pause. Label creator-only evidence a **self-test** unless it meets the agreed audience and sample.
