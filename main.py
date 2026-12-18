"""Emit the One Line competition entry to MAKEFUN_OUTPUT_DIR or /output."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the destination directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Treat an empty environment variable the same as unset.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the repository's line.txt verbatim to <output_dir>/entry.txt."""
    # Anchor to the script directory so execution works from any working directory.
    line_path = Path(__file__).resolve().parent / "line.txt"

    # Prepare the destination directory before writing the entry artifact.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(line_path.read_bytes())

    # Ensure the evaluator can read the generated entry regardless of umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
