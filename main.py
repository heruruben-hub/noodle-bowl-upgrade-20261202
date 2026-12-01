"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded instant-noodle recipe to /output/entry.txt.
Python 3 standard library only; no network, no reads outside this file.
"""

import os

ENTRY = (
    "PEANUT-LIME CHILLI NOODLES - 1 pack instant noodles, any flavour.\n"
    "BROTH: 1 tbsp peanut butter; 1 tsp each chilli crisp, soy sauce, lime "
    "juice; 1/2 tsp each sugar, sesame oil. PROTEIN: 60 g shredded cooked "
    "chicken. VEG: 40 g peas, 1 spring onion sliced. EGG: 1 egg. TOPPINGS: "
    "1 tsp sesame seeds, chilli crisp.\n"
    "1. Boil 500 ml water on high; add egg, 6.5 min, cool, peel, halve.\n"
    "2. Same water, rolling boil; noodles and peas, 2 min, stir once.\n"
    "3. Stir in sachet and broth mix, 30 sec till glossy.\n"
    "4. Add chicken and spring onion, 30 sec. Bowl up; top with egg, seeds, "
    "chilli crisp.\n"
    "VARIATIONS: (1) Tuna: 60 g drained canned tuna for chicken, extra lime. "
    "(2) Veggie: skip chicken, add 50 g sliced mushrooms.\n"
    "TIPS: (1) Cook noodles 30 sec short of pack time - they finish in the "
    "broth, stay springy. (2) Whisk peanut butter into hot broth first so it "
    "melts smooth. (3) Lime and sesame oil last, off the boil, so brightness "
    "survives; taste before salting.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
