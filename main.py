"""Washing machine excuse entry."""

import os

ENTRY = "You left coins in your jeans again and overloaded me on Sunday, so I kept one striped sock as my cotton tax."
LIMIT = 160


def main():
    assert ENTRY.strip(), "entry must not be empty"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) + 1 <= LIMIT, "entry plus newline exceeds the cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)



if __name__ == "__main__":
    main()
