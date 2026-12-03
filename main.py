"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
/output/entry.txt. Deterministic, standard library only.
"""

import os

JOKE = "My calendar is so full of 'quick syncs' that my actual job is now my side hustle."

ENTRY_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {ENTRY_PATH}")


if __name__ == "__main__":
    main()
