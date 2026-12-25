"""One line, stacked like the burger it describes."""

import os

STACK = (
    "Toasted bun, smashed beef patty, American cheese, shredded lettuce, "
    "pickles, diced onion and tangy burger sauce — hot, melty, classic."
)


def build_burger() -> str:
    if len(STACK) > 160 or "cheese" not in STACK.lower():
        raise ValueError("stack is missing its cheese or its limit")
    return STACK


def main() -> None:
    burger = build_burger()
    print(burger)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as burger_file:
            burger_file.write(burger + "\n")


if __name__ == "__main__":
    main()
