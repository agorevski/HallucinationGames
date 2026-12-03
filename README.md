# Android Game Studio

A Claude Code skill for a solo creator who has a game idea but may never have shipped a game. **The skill interviews you once and writes one portable build prompt.** The agent running that prompt becomes your game director: it helps you make design decisions, builds a playable Android game in stages, and prepares the Google Play internal-testing handoff. You own the keys and the decision to publish.

### Try it

1. Start Claude Code in this directory, load it without copying via `claude --add-dir /path/to/HallucinationGames`, or copy the entire [.claude/skills/android-game-studio/](.claude/skills/android-game-studio/) folder into another project's `.claude/skills/` directory. For personal use across local projects, copy it into `~/.claude/skills/` instead.
2. Type `/android-game-studio I want two friends to guide a little ferry through fog, on their phones.` A sentence is enough; a detailed existing brief works too. Answer the short intake in your own words. "Not sure" is a valid answer.
3. Copy the resulting **whole prompt** into a fresh Claude Code session in the intended **game workspace**, with your preferred lead model selected. No skill installation is required in that workspace. Another coding harness can run the same text; delegation depends on its actual tools and model access.
4. The director will first bring back a concrete decision, not a finished game. Later it will give you a build, a short playtest script, and a way to report what happened. It must not pretend to have tested on a phone, observed players, or published to Play.

**What to expect:** a one-page concept and phone wireframes; a cheap experiment testing the central interaction; a human keep/change/drop decision; one polished playable slice; then content, device QA, installable APK, signed AAB when owner signing is available, real listing assets, and an internal-track checklist. Multiplayer, 3D, and sensor controls each get their own engineering and playtest requirements when relevant. None of them, nor offline play, monetization, or a particular engine, is assumed.

**Preview without an AI session:** from this directory run the following. It prints an actual self-contained prompt for a fictional 3D co-op game (add `--output prompt.md` to write directly to a file). The example is illustrative, not a set of defaults. No packages, model calls, accounts, or network access are needed.

~~~sh
python3 .claude/skills/android-game-studio/scripts/compose.py \
  --brief .claude/skills/android-game-studio/examples/fog-ferry.md \
  --track 3d --track multiplayer
~~~

### Claude Code setup, validation & portability

- **Validate & reload:** Run `claude plugin validate .claude/skills` to check `SKILL.md` frontmatter before a session. Claude Code live-watches `.claude/skills/` and `~/.claude/skills/`; run `/reload-skills` if a new edit doesn't appear immediately.
- **Worker model routing:** In Claude Code, the `Agent` tool's per-call `model` parameter accepts only aliases (`haiku`, `sonnet`, `opus`, `fable`). To route lower-tier workers to a specific authorized model ID (e.g. a gateway-exposed model), configure it in the game repo's `.claude/agents/*.md` `model:` field or set `CLAUDE_CODE_SUBAGENT_MODEL` (plus `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` to include built-in `Explore`/`Plan`). Use `/tasks` to verify which model each worker actually ran on.
- **Cloud, Cowork & Skills API portability:** Cowork and cloud sessions do not read `~/.claude/skills/`—commit `.claude/skills/android-game-studio/` to your repo or upload it to claude.ai. If uploading to claude.ai or packaging for the Skills API, remove the Claude Code-only frontmatter keys (`when_to_use` and `argument-hint`) so only the six Agent Skills spec keys remain.
- **Evaluating changes:** To benchmark trigger accuracy and prompt quality with vs. without the skill, use Claude Code's `skill-creator` plugin (`evals/evals.json`).

The [skill](.claude/skills/android-game-studio/SKILL.md) contains the intake and assembly rules; the [references](.claude/skills/android-game-studio/references/) are editable instructions that travel **inside** the prompt.
