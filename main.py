"""One-line apology: own it, tell the on-call, stay and make tea.
Deterministic, no network."""

import os

ENTRY = (
    "I am so sorry: I deleted production, I told the on-call myself, "
    "and I will stay all night, make the tea, and label every backup "
    "by hand until yours is safely back."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
