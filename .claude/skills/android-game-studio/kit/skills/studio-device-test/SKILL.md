---
name: studio-device-test
description: Executes the agreed QA matrix rows on the approved Android test phone - install and smoke test, lifecycle and interruption checks, permission denial and recovery, sustained-session performance and thermal capture - and records evidence per build and device. Use when a ticket asks to verify a build on a real phone or emulator, reproduce a device bug, or capture performance or lifecycle evidence.
---

# Device test execution

Run only the matrix rows in your ticket, with the commands from `studio-android-build`, on the approved device and artifact. Several steps below change device or app state. Each one marked **(approval)** needs explicit approval in your ticket; otherwise skip it and report it as **not run**.

## Before you start

1. Confirm the device is attached (`adb devices -l`).
2. Confirm it is the approved one. Refer to it by model, never by serial, in reports.
3. Confirm the artifact's SHA-256 matches the build under test.
4. Note the Android version and whether this is a debug or release variant.

## Scenario recipes

- **Smoke:** install, then launch, then perform the core action, then reach a result or stop, then relaunch. Note the first frame and any crash in `logcat -d`.
- **Home and return:** `adb -s SERIAL shell input keyevent KEYCODE_HOME`, wait, relaunch from recents or the launcher. State and progress must survive. For camera or sensor games, the input must stop while backgrounded and resume fairly.
- **Lock and unlock:** `KEYCODE_POWER` twice. Check pause behaviour and audio.
- **Process death:** background the app, then `adb -s SERIAL shell am kill PACKAGE`. This affects only background processes; confirm it with `pidof`. Relaunch and check saved state. **(approval)** for the alternative "Don't keep activities" developer setting.
- **Back:** system back from each screen goes somewhere sensible, never an unexpected exit mid-run.
- **Rotation and layout:** only for supported orientations. **(approval)** for any settings change used to force rotation.
- **Permissions:** first-run prompt wording, denial, "don't ask again", and revoking while running with `adb -s SERIAL shell pm revoke PACKAGE PERMISSION` **(approval)**. The game must explain, offer a settings path and never silently switch a locked physical mechanic to touch.
- **Update over the prior build:** install the previous build, create progress, `install -r` the new build, and confirm progress survives. Never uninstall to hide a signature mismatch.
- **Clean first run:** `pm clear` **(approval)**, or a fresh install on a disposable profile.

## Sustained play and performance

- Play a representative session for its full planned length on the floor device.
- Record the duration, and frame time from in-game frame logging if the build has it, or from the platform's tools. `adb shell dumpsys gfxinfo PACKAGE framestats` covers UI-rendered apps; for GL, Vulkan or engine surfaces, prefer the engine profiler, Perfetto or Android GPU Inspector.
- Record memory (`dumpsys meminfo PACKAGE`) at the start and end, battery drop (`dumpsys battery`), and thermal status (`dumpsys thermalservice`) at the start and end.
- Record input-to-feedback timing if the hook depends on it.
- Change one thing per rerun. Same scene, same path, same device.

## Evidence row (append to the ticket report; the lead records it)

| Scenario | Build/version & SHA-256 (first 12) | Device model / Android | Coverage (device/emulator) | Steps & commands | Expected | Observed | Result (pass/fail/not run) | Artifact (log excerpt, file) |
|---|---|---|---|---|---|---|---|---|

Report failures with exact reproduction steps and the log excerpt. "Not run" with a reason is a valid, honest result. Never fill a row you didn't execute. Never present an emulator run as device coverage. Never claim playtest or fun results: those come only from humans, through the lead.
