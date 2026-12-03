---
name: studio-qa-plan
description: Drafts the Android game's QA matrix (devices, lifecycle, inclusion, sustained performance, content and distribution), assigns release-blocking severity, and audits evidence and diffs for fabricated, missing or mislabeled results. Use when planning QA before content expansion, reviewing a worker's diff or test report, auditing STATUS evidence before a gate, or checking release readiness claims.
---

# QA plan and evidence audit

QA is a matrix, not "it compiles". This skill is read-only planning and review. You produce text for the lead to record, and the `game-tester` executes it with `studio-device-test`.

## 1. Agree the frame (lead records it in STATUS before content expansion)

Fix these before any content expansion:

- the floor device and a representative device
- the OS range
- supported orientations and aspect classes
- performance and cold-start budgets
- the representative session length
- the core acceptance scenarios
- release-blocking severity

Distinguish coverage types: **borrowed device**, **emulator**, **simulation/unit**, **none**.

Severity:
- **S1 (blocks release):** crash, data loss, a stuck state, the core verb broken, a privacy or permission violation, a must-have missing.
- **S2 (blocks the gate unless the owner accepts it):** unfair or unreadable core feedback, a broken lifecycle path, a missed performance budget on the floor device.
- **S3:** cosmetic issues and minor polish.

## 2. The matrix (draft one row per scenario)

| Area | Exercise and evidence |
|---|---|
| Core play | A fresh human can start, act, understand the consequence, reach a real result or stopping point, then replay or continue without developer intervention. Capture the build ID and outcome. Each fixed blocker gets a small regression test. |
| Android lifecycle | Back navigation, home and return, lock and unlock, interruptions and audio focus, background process death and relaunch, orientation and layout changes where supported, update over a prior build, saved progress and settings, clean first run. Reset only disposable test data, and only with consent. |
| Inclusion and failures | Small and large screens, insets and reach. Mute and haptics off, redundant cues, readable text and reduced motion where applicable. Optional controller or external-display paths when in scope. Denied permissions, storage or save failure, offline or lost network, and clear recovery. |
| Sustained play | Time a representative session on hardware. Record build type, device and OS, scene, duration, frame-time percentiles and hitches, memory growth, startup, power and thermal effects, and the input responsiveness relevant to the hook. Profile, change one bottleneck, repeat. Degrade expensive effects before sacrificing input or gameplay responsiveness. |
| Content & distribution | All promised paths reachable. No placeholders, broken assets or unlicensed dependencies in the release build. Test the actual packaged variant, because release-only stripping, asset delivery and signing can differ from debug. |

Add the rows for any specialist skill installed in this project: `studio-sensor-input`, `studio-multiplayer` or `studio-3d`. Each row names its owner (`game-tester` or the lead), the command or manual steps, the needed approvals, and the expected evidence.

## 3. Evidence audit (for reviewing diffs, reports and STATUS)

Check every claim against these questions:

- Does it carry a command, revision or build ID, a device or coverage type, a result and an artifact or output excerpt?
- Are observed, creator-reported, proposed, failed and untested results kept separate?
- Are there frame-rate, latency or "smooth" claims without a recorded method and device? Are emulator numbers presented as device numbers?
- Are there playtest quotes, tester counts or "players loved it" claims without an evidence-table row? Are bot or director-review results presented as human evidence?
- Are there "Play-ready", "signed" or "uploaded" claims without the separate artifact checks from `studio-release`?
- Does the diff touch paths outside the ticket's owned paths? Does it add new dependencies, or change build files without approval?
- Are there assets without an entry in the asset ledger (see `studio-assets`)?
- Are secrets, keystores, device identifiers or camera frames committed or logged?

## Return format

Return:

1. the matrix rows, or findings ranked S1 to S3, each with file and line or claim location, the problem and the evidence needed
2. coverage gaps
3. what you could not check read-only

Never mark something passed that you didn't see evidence for.
