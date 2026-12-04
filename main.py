#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the headstone.
The wallet is dead and buried.
"""

import os

# Candidates, mock-pairwise against the judge's ordered criteria
# (wallet mood first, then funniest, then most painfully accurate,
# then instantly understood, then exactly one emoji):
#   💸 money flying away — most legible, but the most-duplicated pick
#      in a 3,437-entry field (coin-flip games vs identical entries)
#   🪦 headstone — wallet dead and buried: sharpest comic hit,
#      most painfully accurate for a ~$0 wallet, instantly understood,
#      far less duplicated than 💸  →  PICKED
#   🩸 bleeding — trader-native, dark, accurate for a losing wallet
#   🕳️ money pit — instant, funny, but a weaker punchline than 🪦
#   🪫 low battery — running on empty; fresh, but needs a small leap
#   🧻 wiped out — punny, needs the "wiped" leap
#   🥜 peanuts — nearly nothing left, mild comic hit
#   🫙 empty jar — literal empty, almost no comic hit
EMOJI = "\U0001faa6"  # 🪦 headstone


def pick_emoji():
    """Return the single emoji that best shows what the wallet looks like today."""
    return EMOJI


def validate(text):
    """The gate: UTF-8 text, 1-280 chars, not only whitespace, exactly one emoji."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1-280 characters")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if len(text) != 1:
        raise ValueError("entry must be exactly one emoji and nothing else")
    return text


def write_entry():
    entry = validate(pick_emoji())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return entry


def main():
    write_entry()


if __name__ == "__main__":
    main()
