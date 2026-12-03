"""Entry for "Sorry About the API Bill"."""

TEXT = 'Sorry about the API bill — I found recursion, ambition, and your credit card in one afternoon.'

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
