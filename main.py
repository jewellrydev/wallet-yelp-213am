"""Wallet's Yelp review of its owner — one line, <=199 chars.

Draft thinking: star-rating energy up front (2 stars), then specifics only
a wallet would know: the 2:13 a.m. tap for $47 gas-station sushi, the
$11.99/month meditation subscription opened only to cancel. End on the
consequence that lands on the wallet itself: blamed for being empty, as
if it spent the money. Wallet's-eye voice throughout.
"""

import os

ENTRY = "★★☆☆☆ — Tapped me at 2:13 a.m. for $47 gas-station sushi, pays $11.99 a month to meditate and opens it only to cancel, then tells people I'm empty like I spent it. Would not be emptied again."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
