"""Write the one-line entry for the typing-dots contest."""

from pathlib import Path

LINE = (
    "My dad replies 'OK' to everything, so when he typed for 40 seconds "
    "and stopped, I started mentally dividing his tools."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise SystemExit("the dots stopped, and so did this line: wrong shape")
    # The unsent message gets a file; the overthinking stays off the record.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
