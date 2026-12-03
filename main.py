#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes the one-line sales pitch to /output/entry.txt (1-199 chars).
The pitch sells the comb on its real uses for a bald man — beard and
eyebrows — and lands the joke on the one hair growing back out of spite.
"""
import os

ENTRY = "Five dollars, sir — and this comb's real job is your beard, your eyebrows, and the single hair you're growing back purely to spite your barber."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry.txt written ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
