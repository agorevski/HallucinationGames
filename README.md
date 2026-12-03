# Android Game Studio

A Claude Code skill for a solo creator who has a game idea but may never have shipped a game. **The skill interviews you once and writes one portable build prompt.** The agent running that prompt becomes your game director: it helps you make design decisions, builds a playable Android game in stages, and prepares the Google Play internal-testing handoff. You own the keys and the decision to publish.

### Try it

1. Start Claude Code in this directory, load it without copying via `claude --add-dir /path/to/HallucinationGames`, or copy the entire [.claude/skills/android-game-studio/](.claude/skills/android-game-studio/) folder into another project's `.claude/skills/` directory. For personal use across local projects, copy it into `~/.claude/skills/` instead.
2. Type `/android-game-studio I want two friends to guide a little ferry through fog, on their phones.` A sentence is enough; a detailed existing brief works too. Answer the short intake in your own words. "Not sure" is a valid answer. Tell it where your game folder is, and whether the director may choose its own recommendation at the concept and wireframe reviews.
3. The skill writes the prompt to `docs/studio/CONTRACT.md` in your game folder. Open a fresh Claude Code session there, choose your lead model, and send: `Read docs/studio/CONTRACT.md and follow it as your contract.` The director keeps a short `CLAUDE.md` and `docs/studio/STATUS.md` so the contract survives long sessions and restarts, and asks you to approve a few permission rules that block pushes and keystore reads. No skill installation is needed in the game folder. Other coding harnesses can run the same file; delegation depends on their actual tools and model access.
4. The director will show its concept and wireframes, waiting for your decision unless you explicitly delegated those reviews. Later it will give you a build and a short playtest script that checks two things separately: did players understand the interaction, and was it worth doing? That review always needs real players. For device testing, approve the specific build task and the install or launch operation on your selected test phone, not unrestricted device access.

**What to expect:** a one-page concept and phone wireframes; a cheap experiment testing the central interaction; a human keep/change/drop decision; one polished playable slice; then content, device QA, installable APK, signed AAB when owner signing is available, real listing assets, and an internal-track checklist. Multiplayer, 3D, and sensor controls each get their own engineering and playtest requirements when relevant. None of them, nor offline play, monetization, or a particular engine, is assumed.

**Preview without an AI session:** from this directory run the following. It prints an actual self-contained prompt for a fictional 3D co-op game. Add `--output PATH` to write a new file; existing files are only replaced with `--force`. The example is illustrative, not a set of defaults. No packages, model calls, accounts, or network access are needed.

~~~sh
python3 .claude/skills/android-game-studio/scripts/compose.py \
  --brief .claude/skills/android-game-studio/examples/fog-ferry.md \
  --track 3d --track multiplayer
~~~

### Claude Code setup, validation & portability

- **Validate & reload:** Run `claude plugin validate .claude/skills` to check `SKILL.md` frontmatter before a session. Claude Code live-watches `.claude/skills/` and `~/.claude/skills/`; run `/reload-skills` if a new edit doesn't appear immediately.
- **Cheaper worker models:** Claude Code sends the lead's and every worker's requests through one provider endpoint. Mixing a Claude lead with non-Claude workers (for example DeepSeek) requires an LLM gateway that serves both, such as LiteLLM set via `ANTHROPIC_BASE_URL`. Anthropic [doesn't support](https://code.claude.com/docs/en/llm-gateway) routing Claude Code to non-Claude models, so treat it as your own risk; the director runs a small trial ticket before trusting such a worker. Then map an alias to the cheap model, for example `ANTHROPIC_DEFAULT_HAIKU_MODEL`, so `model: haiku` delegations reach it. Note that this remaps every Haiku use, including Claude Code's background tasks. The `Agent` tool's per-call `model` accepts only aliases; full IDs go in `.claude/agents/*.md` (`model:`) or `CLAUDE_CODE_SUBAGENT_MODEL`. `availableModels` allowlists still apply. If the worker model has a smaller context window, set `autoCompactWindow` in that worker's definition rather than the session-wide `CLAUDE_CODE_AUTO_COMPACT_WINDOW`. Check what each worker actually ran on with `/tasks`.
- **GitHub Copilot CLI:** the contract runs there too. Copilot CLI loads `AGENTS.md` as instructions, lets you choose each subagent's model with `/subagents`, and supports bring-your-own model providers, so a frontier lead with lower-cost workers doesn't need a gateway. Start it in the game folder and send the same `Read docs/studio/CONTRACT.md ...` line.
- **Cloud, Cowork & Skills API portability:** Cowork and cloud sessions do not read `~/.claude/skills/`; commit `.claude/skills/android-game-studio/` to your repo or upload it to claude.ai. For a claude.ai or Skills API upload, remove the Claude Code-only frontmatter keys (`when_to_use` and `argument-hint`) so only the six Agent Skills spec keys remain. Outside Claude Code, `$ARGUMENTS` and the skill-folder path variable stay as literal text. The skill then relies on the conversation for the idea and on `scripts/compose.py` relative to its folder.
- **Evaluating changes:** To benchmark trigger accuracy and prompt quality with vs. without the skill, use Claude Code's `skill-creator` plugin (`evals/evals.json`).

The [skill](.claude/skills/android-game-studio/SKILL.md) contains the intake and assembly rules; the [references](.claude/skills/android-game-studio/references/) are editable instructions that travel **inside** the prompt.
