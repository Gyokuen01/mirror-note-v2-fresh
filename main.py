"""Write one bathroom-mirror sticky note to the entry output.

The note is built from three escalating morning disasters and a warm
verdict, so it reads like something a real housemate would leave behind
at 6:47 a.m. rather than a polished greeting-card line.
"""

from pathlib import Path

NOTE = (
    "6:47 a.m. update: alarm snoozed twice, hair doing parkour, "
    "brain buffering \u2014 mirror verdict: you're dangerously cute, "
    "proceed anyway."
)


def output_path() -> Path:
    """Return the grader output path, falling back to a local file."""
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(NOTE, encoding="utf-8")
    print(NOTE)


if __name__ == "__main__":
    main()
