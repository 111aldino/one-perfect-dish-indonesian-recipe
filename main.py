#!/usr/bin/env python3
"""Write one Indonesian recipe to /output/entry.txt (deterministic)."""

import os

RECIPE = """Soto Ayam Lamongan - East Java's golden chicken soup (serves 4)

Simmer 500 g bone-in chicken in 1.5 L water with 2 bruised lemongrass stalks, 3 cm galangal, 3 kaffir lime leaves and 1 tsp salt over medium heat for 25 minutes, until the chicken is tender and the broth runs clear. Lift out the chicken, shred the meat, and keep the broth at a gentle simmer.

Pound 6 shallots, 4 garlic cloves, 3 candlenuts, 2 cm turmeric and 1 tsp coriander into a smooth paste. Fry in 2 tbsp oil over medium heat for 3 minutes, until fragrant and golden, then stir into the broth with 1 tsp sugar. Simmer 10 minutes.

Serve over 200 g cooked rice vermicelli with the shredded chicken, 100 g bean sprouts, 2 sliced boiled eggs, chopped celery and crisp fried shallots. Spoon over koya - ground prawn crackers with fried garlic, Lamongan's signature - then finish with lime wedges and sambal.

The broth glows gold and smells of lemongrass and turmeric; every spoonful is warm, savoury and bright with lime."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
