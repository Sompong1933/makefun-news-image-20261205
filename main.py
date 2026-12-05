"""Copy the bundled news infographic into the output directory.

The image itself lives next to this script as entry.png. Running the
script places an exact copy at <output>/entry.png, where <output> is
taken from MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

from pathlib import Path
import shutil


def output_folder() -> Path:
    """Resolve the output directory from the environment."""
    import os

    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target_dir = output_folder()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    # A plain byte copy keeps the output identical on every run.
    shutil.copyfile(source, target)
    print(f"Wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
