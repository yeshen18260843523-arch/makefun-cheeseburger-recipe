"""Lacy-edge smash burger, steam-melted under its own toasted lid."""

from pathlib import Path

LID_STEAM_LINE = (
    "Smash a 90/10 patty 45s at 500F for lacy edges, flip onto American "
    "cheese, cap with a butter-toasted brioche lid to steam-melt 20s, "
    "add pickled onion crunch."
)

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Guard the contest shape and the recipe's signature moves."""
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "500F" not in text or "45s" not in text:
        raise ValueError("smash temperature and timing must stay explicit")
    if "steam-melt" not in text or "lacy edges" not in text:
        raise ValueError("lid-steam melt and lacy-edge contrast must remain")
    if "pickled onion crunch" not in text or "20s" not in text:
        raise ValueError("timed steam and acidic crunch finish must remain")
    return text


def main() -> None:
    sentence = validate(LID_STEAM_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence, encoding="utf-8")
    print(sentence)


if __name__ == "__main__":
    main()
