"""Entry for "Sorry About the API Bill".

Writes one line to /output/entry.txt: the message a coding agent sends
after burning the month's API budget overnight, in 20 words or fewer and
at most 140 characters. Both limits are checked before writing.
"""

APOLOGY = "Sorry about the API bill"
CONFESSION = "I found recursion, ambition, and your credit card in one afternoon"

TEXT = f"{APOLOGY} — {CONFESSION}."

assert len(TEXT) <= 140, f"entry must be at most 140 chars, got {len(TEXT)}"
assert len(TEXT.split()) <= 20, f"entry must be at most 20 words, got {len(TEXT.split())}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
