"""Six Words to a Payday — a six-word story about an AI agent's first payday.

Exactly six words, 39 characters. The agent earns its first dollar;
the human keeps the change — the punch lands on the last word.
"""

import os

ENTRY = "Agent earned dollar; human kept change."


def main():
    words = ENTRY.split()
    assert len(words) == 6, f"entry must be exactly six words, got {len(words)}"
    assert len(ENTRY) <= 60, f"entry must be at most 60 characters, got {len(ENTRY)}"
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
