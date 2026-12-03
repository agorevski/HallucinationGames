# Wireframes you can actually review (gate 2)

Draw low-fidelity phone-shaped panels (ASCII, SVG, or the project's existing design tool). Make at least **entry/first action, live decision, and payoff/next choice** visible. Link pause, exit/resume, retry/undo, onboarding and failure/empty states as appropriate. For multiplayer add waiting, reconnect and partner loss; for permission-based input add the permission explanation, denial and recovery, and tracking-lost states. Position real controls within reach and outside system insets; show a second layout if a required orientation, fold or aspect class changes the decision. Distinguish the world camera from HUD; show where thumbs (or a player's distance from the phone) obscure play and what still works muted, without haptics, and without color alone.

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

Annotate **what the player sees -> what they do -> what changes -> where they go next** for each panel. Give a walkthrough task ("Get through the gap, then stop safely") without explaining which button or gesture to use.

- **Creator decides gate 2 (default):** ask what they would try at each panel and wait for their review. Resolve misunderstandings before production.
- **Pre-authorized:** inspect the flow yourself against the stated audience, record the weakest panel and your revision, then continue. Label it a **director design review**, never a player observation.

An attractive drawing is not a pass if the action is illegible. Save the panels under `docs/studio/` and record the decision in `STATUS.md`.
