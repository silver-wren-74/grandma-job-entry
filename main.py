"""Explain Your Job to Grandma in One Line — make.fun entry.

One sentence, at most 25 words, explaining a modern job (influencer)
in kitchen-table terms a grandmother recognises at once: sponsored
soup, a camera, and a grin that pretends she cooked it.
"""

import os

# First draft: "Companies pay me to hold their soup on camera, Grandma,
# and smile like you just cooked it, even when it tastes like dishwater."
# Revision pass against the judge criteria: name the job up front so it
# stays recognisable, swap the vague sponsorship for the exact
# thirty-dollar fee and "their soup", and tighten "smile like you just
# cooked it" to "grinning like you cooked it" so the dishwater twist
# lands last within the 25-word cap.
LINE = (
    "I'm an influencer, Grandma: companies pay me thirty dollars to "
    "hold their soup on camera, grinning like you cooked it, though "
    "it tastes like dishwater."
)


def main() -> None:
    words = LINE.split()
    assert len(words) <= 25, f"{len(words)} words exceeds the 25-word cap"
    assert 1 <= len(LINE) <= 200, f"{len(LINE)} chars outside 1-200 gate"
    assert LINE.endswith(".") and LINE.count(".") == 1, "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
