#!/usr/bin/env python3
"""Pick one genius upgrade for one instant-noodle pack.

Candidates are assembled from a single upgrade, the practical move that
uses it, and the sensory payoff in the finished bowl.  They are scored on
the brief's own order of merit: deliciousness first, then practicality,
vivid detail, and single-best focus (a list of additions is penalised).
The winner, one sentence of at most 180 characters, is written to
/output/entry.txt (OUTPUT_DIR overrides the directory for local tests).
"""

import os

# Each row: (upgrade, move, payoff, delicious, practical, vivid)
# Scores are the author's judgement of that one upgrade alone, 0-10.
UPGRADES = [
    (
        "a spoonful of Kewpie mayo",
        "Whisk {upgrade}, the seasoning packet, and hot noodle water",
        "into a silky, tangy sauce that clings to every glossy strand "
        "like rich tonkotsu broth",
        10, 9, 10,
    ),
    (
        "one spoonful of chili crisp",
        "Stir {upgrade} into the hot broth",
        "so its sizzling garlic and toasted chilies turn every strand "
        "glossy, fiery, and fragrant",
        9, 10, 9,
    ),
    (
        "a jammy soft egg",
        "Crown the bowl with {upgrade}",
        "so its molten golden yolk sauces every strand in rich, "
        "velvety warmth",
        9, 8, 9,
    ),
    (
        "a knob of brown butter",
        "Toss the drained noodles through {upgrade}",
        "until they shine with a nutty, caramelised gloss in every bite",
        8, 7, 8,
    ),
    (
        "a spoonful of toasted sesame paste",
        "Whisk {upgrade} with hot noodle water",
        "into a creamy, nutty sauce that coats the strands like dan dan",
        8, 8, 7,
    ),
    (
        "a slice of American cheese",
        "Melt {upgrade} over the steaming noodles",
        "into a gooey, salty blanket that pulls with every slurp",
        7, 10, 7,
    ),
    (
        "fresh lime juice",
        "Squeeze {upgrade} over the finished bowl",
        "so its bright acidity wakes up the salty broth",
        6, 10, 5,
    ),
]

SENSORY = {
    "silky", "tangy", "glossy", "rich", "sizzling", "fiery", "fragrant",
    "molten", "golden", "velvety", "nutty", "caramelised", "creamy",
    "gooey", "bright", "steaming",
}
LIST_MARKERS = (" and a ", " plus ", " topped with ", " along with ")


def candidates():
    for upgrade, move, payoff, delicious, practical, vivid in UPGRADES:
        sentence = move.format(upgrade=upgrade) + " " + payoff + "."
        yield sentence, delicious, practical, vivid


def score(sentence, delicious, practical, vivid):
    words = {w.strip(".,").lower() for w in sentence.split()}
    sensory = len(words & SENSORY)
    # Single-best focus: extra additions joined onto the one upgrade lose.
    listed = sum(sentence.lower().count(marker) for marker in LIST_MARKERS)
    # Deliciousness weighs most, then practicality, then vivid detail;
    # sensory words actually present confirm the vivid rating.
    total = delicious * 4 + practical * 3 + vivid * 2 + sensory * 2
    # A payoff the eater cannot picture (fewer than two sensory words)
    # cannot carry a restaurant-grade claim, however practical it is.
    if sensory < 2:
        total -= 15
    total -= listed * 12
    if len(sentence) > 180:
        total -= 1000
    return total


def main():
    ranked = sorted(
        candidates(),
        key=lambda c: (score(*c), -len(c[0])),
        reverse=True,
    )
    best = ranked[0][0]
    assert 1 <= len(best) <= 180 and best.count(".") == 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best)


if __name__ == "__main__":
    main()
