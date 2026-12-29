"""Your Keys Locked Themselves Inside - One-Sentence Excuse: one sentence.

Opening entry 2026-12-29 15:05 WIB, blind rounds 23:05 WIB 29 Dec /
07:05 / 15:05 30 Dec: keys' grudge voice from the entryway table,
dead-receipt and AA-battery detail, pocket-patting image, and the
jeans-and-fridge history landing on the break punchline.
"""

import os

TEXT = (
    "We watched from the entryway table, beside a dead receipt and one "
    "AA battery, while you patted every pocket like you were frisking "
    "yourself for a personality, and after yesterday's jeans and last "
    "week's fridge, we simply needed the break."
)
# gate: one sentence, 1..280 chars, verified locally (238 chars)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    assert TEXT.endswith(".") and TEXT.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
