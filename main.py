import os
from pathlib import Path

ENTRY = "3am again. 'just water,' then shredded cheese over the sink. I saw it. I'm cold, not blind. Also no, nothing new spawned."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
