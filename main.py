"""Two Drops Left: a passive-aggressive coffee machine note for make.fun.

Writes one family-friendly note (at most 180 characters) to
/output/entry.txt, per the bounty gate.
"""

import os

NOTE = (
    "To whoever left two drops: congratulations, you've been promoted "
    "to Head of Brewing. The empty pot awaits your first shift. No pressure."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
