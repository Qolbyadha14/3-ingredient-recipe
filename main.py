"""The 3-Ingredient Home Recipe That Tastes Expensive -- v1.

Writes ONE line (1-160 characters) to /output/entry.txt: a cheap
3-ingredient home recipe that tastes like fine dining.

Why this angle, against the judge's criteria in order:
1. On-subject recipe line: three named cheap ingredients (a can of
   white beans, 4 garlic cloves, olive oil) and one exact trick.
2. Appetite: creamy, brothy beans finished with raw olive oil --
   a bowl you want tonight, not food poetry.
3. Specificity: quantities (1 can, 4 cloves), a time (20 minutes
   simmering in the can liquid), and the elevating trick -- mash
   a third of the beans in the pot so their own starch makes the
   broth creamy with no cream, then finish with raw oil.
4. Cookability: three ordinary supermarket ingredients, one pot,
   nothing to buy specially and no technique to learn.
5. Fine-dining result: trattoria-rich, the way a Tuscan kitchen
   turns canned beans into a first course. It avoids the field's
   crowded brown-butter lemon spaghetti and lace-edged potatoes.

Deterministic, stdlib only, no network, no random, no clock,
no model call.
"""

import os
import sys

ENTRY = (
    "1 can white beans, 4 garlic cloves, olive oil: simmer in the "
    "liquid 20 minutes, mash a third in the pot, finish with raw "
    "oil \u2014 creamy, brothy, trattoria-rich."
)

MIN_CHARS = 1
MAX_CHARS = 160
INGREDIENTS = ("white beans", "garlic", "olive oil")
TRICK = "mash a third"


def validate(text):
    """Enforce the bounty gate before anything is written."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ingredient in INGREDIENTS:
        if ingredient not in text:
            raise ValueError(f"entry must name {ingredient}")
    if TRICK not in text:
        raise ValueError("entry must name the elevating trick")
    if "20 minutes" not in text:
        raise ValueError("entry must give the simmering time")
    if not text.endswith("."):
        raise ValueError("recipe should land, not trail off")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
