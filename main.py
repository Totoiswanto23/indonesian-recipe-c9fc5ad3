#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one Indonesian recipe (Soto Ayam) to /output/entry.txt.
No dependencies — standard library only.
"""

import os

RECIPE = """Soto Ayam — golden turmeric chicken soup, serves 4.

Broth: 1 chicken (1.2 kg), 2 L water, 3 lemongrass stalks (bruised), 4 kaffir lime leaves, 2 cm galangal, 2 cm ginger, 1 tsp turmeric, 1 tsp salt, 1 tsp sugar, 1 tbsp oil.
Spice paste (blend): 6 shallots, 3 garlic cloves, 3 candlenuts, 1 tsp coriander, 1/2 tsp white pepper.
To serve: 200 g rice vermicelli (soaked), 100 g bean sprouts, 2 boiled eggs, 2 spring onions, fried shallots, lime wedges, sambal, steamed rice.

Fry the paste in oil 3 minutes until fragrant. Add chicken and water; simmer on medium-low 35 minutes until the meat falls off the bone. Lift the chicken out, shred it, simmer the bones 10 minutes more. Season; the broth should be clear, golden, smelling of lemongrass and lime leaf.

Ladle hot broth over vermicelli; top with chicken, sprouts, egg, spring onions, fried shallots. Squeeze lime over it, add sambal to taste. The first spoonful is warm, sour, deeply savoury — the bowl that turns a grey morning into home."""


def main() -> None:
    length = len(RECIPE)
    if not 1 <= length <= 1000:
        raise ValueError(
            f"Recipe length {length} characters is outside the allowed "
            f"range of 1-1000 characters; fix RECIPE before writing."
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({length} characters)")


if __name__ == "__main__":
    main()
