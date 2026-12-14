"""Write one oversleeping excuse for the make.fun judge."""

from pathlib import Path

LINE = (
    "At 6:07 my smartwatch asked if I was dead; I tapped 'no' asleep, "
    "so it respected my privacy until 9:40."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 characters, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
    except OSError:
        print(LINE)
    else:
        print(f"Wrote {len(LINE)} characters to {output}: {LINE}")


if __name__ == "__main__":
    main()
