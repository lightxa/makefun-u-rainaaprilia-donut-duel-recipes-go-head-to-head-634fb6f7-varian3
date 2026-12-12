"""Pandan potato donuts with palm sugar coconut glaze.

Deterministic, standard library only, no network.
Writes the recipe to /output/entry.txt, falling back to output/entry.txt.
"""

import os

TITLE = "Pandan Potato Donuts, Palm Sugar Glaze (12)"

DOUGH = [
    "250g bread flour",
    "100g mashed potato (cooled, dry)",
    "35g sugar",
    "5g instant yeast",
    "4g salt",
    "50g beaten egg",
    "70g warm milk (35C)",
    "5g pandan extract",
    "35g soft butter",
]

GLAZE = [
    "70g grated palm sugar",
    "45g coconut milk",
    "1g salt",
    "55g icing sugar",
    "20g toasted coconut",
]

METHOD = [
    "1. Mix flour, potato, sugar, yeast, salt; add egg, milk, pandan; knead 5 min.",
    "2. Knead in butter bit by bit, then 6-8 min until smooth, elastic, slightly tacky.",
    "3. Proof 60 min at 26-28C until doubled. Divide into 12x46g balls; rest 10 min.",
    "4. Flatten to 8cm, poke floured finger through, stretch hole to 3cm; set on parchment.",
    "5. Proof 30-40 min until puffy; a dent springs back slowly, leaving a faint mark.",
    "6. Fry in 5cm oil at 175C, 3-4 at once, 75-90 sec/side, deep golden, pale ring. Drain 5 min.",
]

GLAZE_STEPS = [
    "Glaze: simmer palm sugar, coconut milk, salt 2 min; cool 5 min; whisk in icing sugar to a slow ribbon. Dip warm tops, scatter coconut, set 10 min. Feathery, fragrant, caramel sweet.",
]


def build_entry():
    lines = [TITLE, "Dough: " + ", ".join(DOUGH) + ".", "Glaze: " + ", ".join(GLAZE) + "."]
    lines.extend(METHOD)
    lines.extend(GLAZE_STEPS)
    return "\n".join(lines) + "\n"


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 1000, len(entry)
    assert entry.strip()
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(entry)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
