#!/usr/bin/env python3
"""Write one concrete Indonesian recipe to /output/entry.txt.

Ayam Betutu (Bali): a whole chicken rubbed with base genep spice paste,
wrapped in banana leaf and slow-cooked until it falls from the bone,
served with sambal matah. No network, no dependencies, stdlib only.
"""

import os

RECIPE = """Ayam Betutu Bali (serves 4)

Unwrap the dark leaf: lemongrass, turmeric and char, meat falling from the bone, sambal matah's lime-chilli bite.

Ingredients: 1 chicken, 1.2 kg. Base genep paste: 8 shallots, 5 garlic, 3cm ginger, 3cm galangal, 3cm turmeric, 2cm kencur, 3 candlenuts, 5 chillies, 1 tsp terasi, 2 lemongrass, 2 salam leaves, 1 tsp salt. Wrap: 2 banana leaves, softened over flame. Sambal: 6 shallots, 5 bird's eye chillies, 1 lemongrass, 1 lime, 3 tbsp hot coconut oil, salt.

1. Pound the paste smooth.
2. Rub the paste over and inside the chicken; tuck in the salam leaves, rest 30 minutes.
3. Mix the sambal: slice shallots, chillies and lemongrass fine, add lime juice and salt, pour over the hot oil.
4. Wrap in two layers of leaf, fold the ends under, tie firmly.
5. Steam on medium heat 2 hours, or bake at 180 C for 90 minutes, until the leaf darkens and meat pulls from the bone.
6. Rest 10 minutes, unwrap, spoon over the sambal, serve hot with rice.
"""

# Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
# Keep the recipe tight: on an exact rate tie the smaller text wins.


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
