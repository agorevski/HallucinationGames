---
name: studio-sensor-input
description: Specialist procedure for camera, pose/skeletal tracking, tilt, motion or other physical input on Android - recognizer architecture (input to semantic event to game response), permission and lifecycle handling, on-device privacy, a debug overlay and event log, latency and missed/duplicate/false-event measurement against scripted sequences, negative and environmental tests, and tracking-loss fairness. Use when implementing, tuning or testing any sensor- or camera-driven control.
---

# Physical and sensor input

The physical verb is the game's promise. **Never silently substitute touch for a locked physical mechanic.** Accessible alternatives must keep the physical verb, for example a seated or smaller-range mode, unless the lead records an owner-approved change. Changes to the player promise, privacy behaviour or supported space belong to the lead.

## Architecture

- **Pipeline:** raw sensor or camera frames, then the recognizer, then **semantic events** (for example `punch_left`, `lean_right`, `guard`), then rules, then presentation. Each event carries the source frame timestamp, the recognition timestamp and a confidence value. Game rules never read raw landmarks or sensor values.
- **Tuning in one place.** Recognizer thresholds, smoothing, debounce and cooldowns live in the tuning file used by `studio-game-feel`.
- **Lifecycle.** Start the sensor or camera only during active play. Stop it on pause, menus, background or a lost surface, and restart cleanly. Request permission at the point of use with a plain-language reason. A denial leads to an explanation and a settings path, not a dead end.
- **Calibration.** Show the needed space, distance and framing before play (for example "step back until your head and hands are inside the frame"). Accept the player's framing when it fits the tolerance, and say why when it doesn't.
- **Tracking loss and low confidence.** Pause or suspend penalties, say why ("step back into view", "too dark"), and resume with a short countdown. Never let tracking loss cost the player a round.

## Privacy (S1 if broken)

- Process camera frames **transiently on the device**. Don't store, upload, log or screenshot camera frames or video. Keep only derived values (landmarks, events) in memory.
- Debug and regression traces may record **derived landmarks or events only**, with no images, and only from consenting developers or testers. Label them synthetic or recorded traces.
- Any storage or transmission of sensor data needs a stated purpose, informed consent and retention and deletion rules approved by the owner. Never collect footage to prove a playtest happened.
- Check the licence and terms of any pose or ML library or model before adopting it, and record them in the asset or dependency ledger.

## Spike first (before graybox fun testing)

Prove **input to semantic event to visible game response** on a real supported phone, independent of production rendering.

1. **Debug overlay** (debug builds only): skeleton or sensor state, each recognized event as it fires, confidence, and the current FPS of the recognizer.
2. **Event log:** a CSV of `event, frame_ts, recognized_ts, rendered_ts, confidence`, kept in app-private storage and exported only by the developer.
3. **Scripted sequence test:** a tester performs a known sequence (for example 20 left punches, 20 right punches, 10 lean-lefts, 10 lean-rights, mixed). Count registered, missed, duplicate and wrong-class events against the script.
4. **Latency:** report the in-app pipeline latency (`rendered_ts - frame_ts`) as percentiles. State that it excludes display and sensor-exposure delay. If end-to-end latency matters, measure it with a method the lead approves, and don't retain recordings of people.
5. **Negative tests** (false positives): walking toward or away from the phone, picking the phone up or repositioning it, a second person entering the frame, backlit windows, low light, loose or baggy clothing, partial occlusion, and fast motion blur.
6. **Interruption tests:** permission revoked, rotation (if supported), a call or notification overlay, background and foreground, and the camera claimed by another app.
7. **Sustained load:** continuous sensor or ML for a full session on the floor device. Record recognizer FPS over time, thermal status and battery drop. Degrade visuals before degrading recognition.

Synthetic traces exercise the rules but don't measure real recognition. High recognition alone doesn't make play enjoyable: the spike and the human fun gate must both pass.

## Return to the lead

Return:

- the device and build
- the sequence counts table
- the latency percentiles and their method
- negative-test results
- the sensor's lifecycle behaviour
- privacy checks
- what remains untested

Label coverage honestly (device, emulator, synthetic).
