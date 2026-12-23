"""Collect the seconds: a one-line elevator excuse."""

from pathlib import Path

LINE = (
    "Account due: you held my door 17 seconds for coffee on 214 mornings, "
    "so I stopped between floors to collect 3,638 seconds with you inside."
)


def main() -> None:
    text = LINE + "\n"
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
