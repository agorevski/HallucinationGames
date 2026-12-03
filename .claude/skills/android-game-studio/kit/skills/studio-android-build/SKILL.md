---
name: studio-android-build
description: How to build, unit-test, install, launch and collect logs for this Android game with only the approved commands and device, and how to report real build evidence (build ID, artifact path, SHA-256, exact output). Use whenever a ticket requires compiling the game, running its tests, installing a debug APK on the approved test phone, reading logcat, or proving a change works.
---

# Build, install and report

You may only run the commands recorded below, plus read-only discovery (listing tasks, reading build files). Any other build-file change, new dependency, device setting change, data wipe or signing operation needs the lead's approval first. If a command you need isn't approved, stop and return a blocker naming the exact command.

## Project recipe (the lead maintains this section)

The lead updates this section once the stack is chosen and a debug build has installed on the owner-selected phone. Until then it reads **NOT YET RECORDED**. In that state, discover read-only (for example `./gradlew tasks --all`, the engine's export presets, the existing README or `CLAUDE.md`), then report what you found instead of guessing.

- Stack and pinned versions: NOT YET RECORDED
- Build debug APK: NOT YET RECORDED
- Unit and logic tests: NOT YET RECORDED
- Instrumented or device tests (if any): NOT YET RECORDED
- APK output path: NOT YET RECORDED
- Package / application ID and launch activity: NOT YET RECORDED
- Approved test device serial: recorded locally by the owner. Never paste device identifiers into tickets or reports; refer to it as "the approved device".

If the project also has a `run-*` recipe skill (created with Claude Code's `/run-skill-generator`) or a project `verify` skill, they must agree with this section. Report any mismatch rather than picking one.

## Typical command shapes (verify against the recipe; don't invent)

- **Gradle projects.** Use the wrapper and module from the recipe: `./gradlew :app:assembleDebug`, `./gradlew :app:testDebugUnitTest`, `./gradlew :app:lint`. Discover task names with `./gradlew tasks`. Never guess an output path.
- **Engine projects** (Godot, Unity, others). Use the tested headless export command from the recipe, with pinned export templates.
- **Device operations** (only for the approved serial and artifact):
  - `adb -s SERIAL install -r APK_PATH`
  - launch via the recorded activity or `adb -s SERIAL shell monkey -p PACKAGE -c android.intent.category.LAUNCHER 1`
  - `adb -s SERIAL logcat -d` filtered to the app's PID or tag
  - `adb -s SERIAL shell pm clear`, `uninstall`, settings changes, permission revokes and rotation locks change device or app state. **Each needs explicit approval for that run.**
- **Screenshots.** `adb -s SERIAL exec-out screencap -p > FILE`. For camera-input games, hide or blur the camera preview before capturing, and never keep images of people.

## Evidence you must return

For every build or test you ran:

- the exact command
- the exit status
- the relevant tail of the real output
- the commit or revision
- the build ID or version code
- the artifact path, byte size and SHA-256 (`shasum -a 256 FILE`)

For device work, also give the device model and Android version, what you did and what you saw. Label coverage honestly: **device**, **emulator**, **unit/simulation**, or **not run**. A green compile is not a working game. A clean install is not a playtest. Never claim frame rates, latency or player outcomes you didn't measure.

## Hygiene

- Keep keystores, `keystore.properties`, `local.properties` and build outputs out of git.
- Never print signing material or passwords.
- Never push, add remotes or rewrite history.
- Delete nothing outside your owned paths and the build directories.
