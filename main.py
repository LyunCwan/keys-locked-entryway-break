"""Your Keys Locked Themselves Inside - One-Sentence Excuse: one sentence.

Final push 2026-12-30: round 2 ranked 474/2613, so the final entry is
shorter still, with a three-beat escalation and the punch at the end:
the spare is gone, the landlord is gone, and the keys have claimed
the flat.
"""

import os

TEXT = (
    "Your spare is in the coat you donated, your landlord is in Bali, "
    "and I have decided this is my home now, so the locksmith can "
    "negotiate."
)
# gate: one sentence, 1..280 chars, verified locally


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    assert TEXT.endswith(".") and TEXT.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
