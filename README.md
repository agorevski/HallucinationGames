# Android Game Studio

A Claude Code skill for a solo creator who has a game idea but may never have shipped a game. **The skill interviews you once and writes one portable build prompt.** The agent running that prompt becomes your game director: it helps you make design decisions, builds a playable Android game in stages, and prepares the Google Play internal-testing handoff. You own the keys and the decision to publish.

### Try it

1. Start Claude Code in this directory, or copy the entire [.claude/skills/android-game-studio/](.claude/skills/android-game-studio/) folder into another project's `.claude/skills/` directory. For use across projects, copy it into `~/.claude/skills/` instead.
2. Type `/android-game-studio I want two friends to guide a little ferry through fog, on their phones.` A sentence is enough; a detailed existing brief works too. Answer the short intake in your own words. "Not sure" is a valid answer.
3. Copy the resulting **whole prompt** into a fresh Claude Code session in the intended **game workspace**, with your preferred lead model selected. No skill installation is required in that workspace. Another coding harness can run the same text; delegation depends on its actual tools and model access.
4. The director will first bring back a concrete decision, not a finished game. Later it will give you a build, a short playtest script, and a way to report what happened. It must not pretend to have tested on a phone, observed players, or published to Play.

**What to expect:** a one-page concept and phone wireframes; a cheap experiment testing the central interaction; a human keep/change/drop decision; one polished playable slice; then content, device QA, installable APK, signed AAB when owner signing is available, real listing assets, and an internal-track checklist. Multiplayer, 3D, and sensor controls each get their own engineering and playtest requirements when relevant. None of them, nor offline play, monetization, or a particular engine, is assumed.

**Preview without an AI session:** from this directory run the following. It prints an actual self-contained prompt for a fictional 3D co-op game. The example is illustrative, not a set of defaults. No packages, model calls, accounts, or network access are needed.

~~~sh
python3 .claude/skills/android-game-studio/scripts/compose.py \
  --brief .claude/skills/android-game-studio/examples/fog-ferry.md \
  --track 3d --track multiplayer
~~~

The [skill](.claude/skills/android-game-studio/SKILL.md) contains the intake and assembly rules; the [references](.claude/skills/android-game-studio/references/) are editable instructions that travel **inside** the prompt.
