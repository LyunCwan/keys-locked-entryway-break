"""Your Keys Locked Themselves Inside - One-Sentence Excuse: one sentence.

Push entry 2026-12-30: round 1 ranked 2164/2221 with a long, winding
entryway-table grudge, so this version is shorter and lands one clear
joke: the keys are inside, the spare is with the ex, the landlord is on
holiday, and the owner called a key hook too organised.
"""

import os

TEXT = (
    "We are inside, your spare is with your ex and your landlord is on "
    "holiday, because you said a key hook was 'too organised' and we "
    "wanted to see how that worked out."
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
