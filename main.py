"""Your Wallet the Day After Payday: One Honest Line (make.fun entry).

Writes the entry line to /output/entry.txt (falling back to a local
entry.txt when /output is not writable, e.g. during a local trial).
The gate is 1-200 characters of UTF-8 text.
"""

import os

ENTRY = (
    "Yesterday I held a whole month's salary; today I'm rent, your "
    "cousin's wedding envelope, a Steam sale 'for later', and 47 cents "
    "holding a team meeting."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
