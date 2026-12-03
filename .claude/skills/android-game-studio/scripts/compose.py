"""Print one standalone Android game build prompt, without model or network access."""

import argparse
from pathlib import Path
import sys


REFERENCES = Path(__file__).resolve().parents[1] / "references"
TRACKS = ("3d", "multiplayer", "sensors")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief", type=Path, help="UTF-8 Markdown; default: stdin")
    parser.add_argument("--track", choices=TRACKS, action="append", default=[])
    parser.add_argument("--output", type=Path, help="Write prompt to a new UTF-8 file instead of stdout")
    parser.add_argument("--force", action="store_true", help="Allow --output to replace an existing file")
    args = parser.parse_args()
    try:
        brief = (args.brief.read_text(encoding="utf-8") if args.brief
                 else sys.stdin.buffer.read().decode("utf-8")).strip()
        if not brief:
            parser.error("supply a non-empty project brief via --brief or stdin")
        tracks = [name for name in TRACKS if name in args.track]
        guides = ["director", "design-lab", *tracks, "production", "release"]
        parts = [
            "# Build and ship this Android game",
            "You are the lead game designer and engineer. Coach the creator and "
            "execute the studio contract below in the target game workspace.",
            "## Project brief\n\n" + brief,
            *((REFERENCES / (name + ".md")).read_text(encoding="utf-8").strip()
              for name in guides),
        ]
        output = "\n\n".join(parts) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            try:
                with args.output.open("w" if args.force else "x", encoding="utf-8") as destination:
                    destination.write(output)
            except FileExistsError:
                parser.exit(1, f"Refusing to overwrite {args.output}; pass --force to replace it.\n")
        else:
            sys.stdout.write(output)
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"Could not assemble the prompt: {error}\n")


if __name__ == "__main__":
    main()
