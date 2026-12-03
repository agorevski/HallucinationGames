---
name: studio-game-feel
description: Implementation checklist for responsive, readable, replayable game feel - telegraphs, hit-stop and impact feedback, input buffering and forgiveness windows, failure attribution, fast retry, a single tuning file and A/B variant switches, plus reduced-motion and sound-off legibility. Use when implementing or tuning the core loop, a graybox, player feedback, difficulty timing or input windows in an Android game.
---

# Game feel: anticipation, impact, recovery

Use this when a ticket touches the core loop, feedback or timing. Stay within your ticket's owned paths. Don't change the game's rules, promise or must-haves; report a blocker to the lead instead.

## Structure first

- **One tuning file.** Put every timing window, telegraph length, damage value, cooldown and variant switch in a single data file or constants module the lead can edit without touching logic. Name values in player terms, such as `jab_telegraph_ms` or `counter_window_ms`, not `t2`.
- **A/B switch.** If the ticket names a comparison variant, implement it as one value in the tuning file, and show which variant is active in the debug overlay and the build ID.
- **Intent, not raw input.** Gameplay reacts to semantic events (`dodge_left`, `jump`, `confirm`) that carry a timestamp. The touch, sensor or network source sits behind that interface, so feel can be tuned without touching recognition.
- **Debug overlay.** In debug builds only, show recognized events, the current state and the active window timers. Strip it from release.

## The checklist (tune before anyone calls the loop dead)

1. **Readable telegraph.** Each threat has a distinct wind-up in at least two channels: shape or pose plus sound, motion plus color. Colour alone never counts. Its length comes from the tuning file and must exceed measured input-to-feedback latency by a comfortable margin.
2. **Input forgiveness.** Add an input buffer (accept a press slightly before the window opens), coyote time or late grace, and generous recognition windows. Players should feel sharp, not cheated by touchscreen or sensor jitter. Log every buffered or graced input in the debug overlay.
3. **Impact.** Hit-stop (a brief freeze, commonly a few frames), recoil or squash-and-stretch, particles, and audio with slight pitch variation. Keep an optional subtle haptic. Avoid full-screen flashes and forced camera shake, or make them optional and off when reduced motion is on.
4. **Recovery.** After an impact, return control within a predictable time and show clearly when the player can act again.
5. **Failure attribution.** Within one second of a mistake the player must be able to see *why*, such as "too early" or "wrong side", and what to try next time.
6. **Frictionless retry.** From a fail or a finish back to live play in under about two seconds, where the genre supports replays.
7. **Voluntary replay hooks.** Personal bests, cosmetic unlocks or decision-changing modifiers. Never punitive break timers or pay-to-skip friction.
8. **Accessibility.** The loop stays fully playable with sound off, haptics off and reduced motion on, with no colour-only information. Tap or gesture targets stay reachable and outside system insets.

## Measure, don't assume

- Instrument input-to-feedback time: the event timestamp to the first frame that shows the response. Log it in debug builds.
- When you report timings, say whether they came from a device, an emulator or a unit test. Emulator timing doesn't represent a phone.
- Never report "feels good". Report what you changed, the values before and after, and how the lead can toggle it.

## Return to the lead

Return:

- your diff summary
- the tuning keys you added or changed, with their values
- the variant switch name
- the test command and its real output
- anything you couldn't verify without a device or a human
