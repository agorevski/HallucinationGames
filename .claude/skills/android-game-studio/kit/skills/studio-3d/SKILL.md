---
name: studio-3d
description: Specialist procedure for 3D Android games - camera and touch interaction graybox, comparing camera/input schemes, frame-time budgets from a busy scene on a floor device, sustained thermal and memory measurement, and proving one final-quality asset through the full pipeline. Use when implementing or testing a 3D camera, 3D scene, 3D asset import, shaders or 3D rendering performance.
---

# 3D on a phone

Use this alongside your ticket. Decisions that change the camera scheme, player promise or floor device belong to the lead; propose them, don't make them. Report measurements with device, build and method, as `studio-android-build` requires.

Prove the camera and touch interaction together. Graybox one encounter at real world scale, with a near and far landmark, an occluder, and a moving target if relevant. Compare two camera/input choices on the same task (e.g. fixed follow vs player orbit); test whether a novice can predict direction and depth without fighting a second virtual stick. Consider auto-framing, left-handed controls, adjustable sensitivity, reduced camera motion and a motion-sickness-safe option. Check legibility on the actual small screen before improving shaders.

Pick a representative *busy* view and a floor device with the owner. Derive a frame-time budget from the chosen refresh target (e.g. 30 FPS allows about 33.3 ms/frame; that isn't a universal requirement). Record sustained frame-time distribution, hitches, CPU/GPU bottleneck, memory and thermal behavior, cold load and downloaded/installed size. An editor screenshot or a flagship's peak FPS says little about a lower-tier phone after ten minutes. Keep a reproducible camera path and build settings for comparisons.

Prove one final-quality asset from creation/licensing through units, pivot, materials, animation, lighting, texture compression, export and Android rendering. Set budgets from the measured scene. Reduce overdraw, shadow cost, material/texture size, skeleton complexity or geometry/LOD only where indicated; rerun the same path. Test degraded quality without erasing critical silhouettes/cues. Do not build a library of expensive assets before the device slice passes.
