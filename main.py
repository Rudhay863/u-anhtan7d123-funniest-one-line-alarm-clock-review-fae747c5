"""Write the one-line alarm clock review entry."""

from pathlib import Path

REVIEW = (
    "Five stars: its bedside glow watches me sleep like a tiny landlord; "
    "at 6:30 it screams rent due, and snooze pays just nine minutes."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
