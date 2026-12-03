"""Assemble an Android game build contract and its studio kit, without model or network access.

Modes:
  --bundle DIR   Write DIR/CONTRACT.md plus DIR/skills/ and DIR/agents/ (the studio kit).
  --output FILE  Write one self-contained prompt with the kit files appended inline.
  (neither)      Print that self-contained prompt to stdout.
"""

import argparse
from pathlib import Path
import shutil
import sys


SKILL_ROOT = Path(__file__).resolve().parents[1]
REFERENCES = SKILL_ROOT / "references"
KIT = SKILL_ROOT / "kit"
CORE_SKILLS = (
    "studio-find-the-fun",
    "studio-game-feel",
    "studio-android-build",
    "studio-qa-plan",
    "studio-device-test",
    "studio-assets",
    "studio-release",
)
TRACK_SKILLS = {"3d": "studio-3d", "multiplayer": "studio-multiplayer", "sensors": "studio-sensor-input"}
TRACKS = tuple(TRACK_SKILLS)
AGENTS = ("game-builder", "game-tester", "game-reviewer", "asset-maker")
TRACK_AGENTS = ("game-builder", "game-tester")  # roles that preload the selected specialist skills

START_NOW = (
    "**Start now:** first complete \"make this contract survive\" (store the contract, install the kit, "
    "pin `CLAUDE.md`, set up git). Then inspect the actual workspace, load `studio-find-the-fun`, summarize "
    "the player promise and most expensive assumption in plain language, and present the first unresolved "
    "design decision with something the creator can compare. Continue through the gates in order; pause "
    "for real human evidence when required."
)


def selected_skills(tracks):
    return [*CORE_SKILLS, *(TRACK_SKILLS[t] for t in TRACKS if t in tracks)]


def agent_text(name, tracks):
    """Return the agent definition, adding selected specialist skills to its preload list."""
    text = (KIT / "agents" / f"{name}.md").read_text(encoding="utf-8")
    if name not in TRACK_AGENTS or not tracks:
        return text
    lines = text.splitlines(keepends=True)
    try:
        start = next(i for i, line in enumerate(lines) if line.rstrip() == "skills:")
    except StopIteration:
        raise ValueError(f"agent template {name}.md has no 'skills:' list")
    end = start + 1
    while end < len(lines) and lines[end].startswith("  - "):
        end += 1
    extra = [f"  - {TRACK_SKILLS[t]}\n" for t in TRACKS if t in tracks]
    return "".join(lines[:end] + extra + lines[end:])


def kit_files(tracks):
    """Yield (install path relative to the game workspace, bundle path, text) for every kit file."""
    for skill in selected_skills(tracks):
        folder = KIT / "skills" / skill
        for path in sorted(p for p in folder.rglob("*") if p.is_file()):
            rel = path.relative_to(folder).as_posix()
            yield (f".claude/skills/{skill}/{rel}", f"skills/{skill}/{rel}", path.read_text(encoding="utf-8"))
    for name in AGENTS:
        yield (f".claude/agents/{name}.md", f"agents/{name}.md", agent_text(name, tracks))


def fence_for(text):
    longest = run = 0
    for ch in text:
        run = run + 1 if ch == "`" else 0
        longest = max(longest, run)
    return "`" * max(4, longest + 1)


def install_section(tracks, bundled):
    installed = ", ".join(f"`{s}`" for s in selected_skills(tracks))
    lines = ["### Install the kit", "", f"This project's kit: {installed}; roles " + ", ".join(f"`{a}`" for a in AGENTS) + "."]
    if bundled:
        lines += ["",
                  "The kit ships as `skills/` and `agents/` folders **next to this contract file**. Copy "
                  "`skills/<name>/` to the workspace's `.claude/skills/<name>/` and `agents/<name>.md` to "
                  "`.claude/agents/<name>.md`. If a file with the same path already exists and differs, keep the "
                  "existing file, report the difference and ask the creator. Never overwrite silently. If the "
                  "folders are missing, ask the creator for the bundle; don't reconstruct skills from memory."]
    else:
        lines += ["",
                  "The kit files are appended at the end of this contract. Write each one verbatim, without its "
                  "fence, to the workspace path in its heading. If a file with the same path already exists and "
                  "differs, keep the existing file, report the difference and ask the creator. Never overwrite silently."]
    return "\n".join(lines)


def build_contract(brief, tracks, bundled):
    parts = [
        "# Build and ship this Android game",
        "You are the lead game designer and engineer. Coach the creator and execute the studio contract below "
        "in the target game workspace.",
        "## Project brief\n\n" + brief,
        *((REFERENCES / f"{name}.md").read_text(encoding="utf-8").strip() for name in ("director", "production", "kit")),
        install_section(tracks, bundled),
        START_NOW,
    ]
    if not bundled:
        appendix = ["## Appendix: studio kit files"]
        for install_path, _, text in kit_files(tracks):
            fence = fence_for(text)
            appendix.append(f"### `{install_path}`\n\n{fence}markdown\n{text.rstrip()}\n{fence}")
        parts.append("\n\n".join(appendix))
    return "\n\n".join(parts) + "\n"


def write_new(path, text, force):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w" if force else "x", encoding="utf-8") as handle:
        handle.write(text)


def write_bundle(directory, brief, tracks, force):
    directory = directory.resolve()
    targets = [directory / "CONTRACT.md", directory / "skills", directory / "agents"]
    existing = [t for t in targets if t.exists() or t.is_symlink()]
    if existing and not force:
        raise FileExistsError(", ".join(str(t) for t in existing))
    for target in targets[1:]:
        if target.is_symlink() or target.is_file():
            raise FileExistsError(f"{target} is not a kit folder; remove it manually")
        if target.is_dir():
            shutil.rmtree(target)  # only DIR/skills and DIR/agents, so stale track skills don't linger
    write_new(directory / "CONTRACT.md", build_contract(brief, tracks, bundled=True), force)
    for _, bundle_path, text in kit_files(tracks):
        write_new(directory / bundle_path, text, force=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brief", type=Path, help="UTF-8 Markdown; default: stdin")
    parser.add_argument("--track", choices=TRACKS, action="append", default=[])
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--bundle", type=Path, help="Write CONTRACT.md plus skills/ and agents/ into this folder")
    target.add_argument("--output", type=Path, help="Write the self-contained prompt to a new UTF-8 file")
    parser.add_argument("--force", action="store_true", help="Allow replacing an existing contract or bundle")
    args = parser.parse_args()
    try:
        brief = (args.brief.read_text(encoding="utf-8") if args.brief
                 else sys.stdin.buffer.read().decode("utf-8")).strip()
        if not brief:
            parser.error("supply a non-empty project brief via --brief or stdin")
        tracks = set(args.track)
        if args.bundle:
            write_bundle(args.bundle, brief, tracks, args.force)
        elif args.output:
            write_new(args.output, build_contract(brief, tracks, bundled=False), args.force)
        else:
            sys.stdout.write(build_contract(brief, tracks, bundled=False))
    except FileExistsError as error:
        parser.exit(1, f"Refusing to overwrite {error.filename or error}; pass --force to replace it.\n")
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(1, f"Could not assemble the contract: {error}\n")


if __name__ == "__main__":
    main()
