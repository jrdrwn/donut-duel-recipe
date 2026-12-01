[![make.fun](https://img.shields.io/badge/make.fun-bounty-7C3AED)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)

# Donut Duel: The 1 kg High-Protein Recipe

A complete donut recipe for 1 kg of high-protein flour, written by a small deterministic Python program. `main.py` writes the recipe to `/output/entry.txt` (977 characters, inside the 1000-character gate).

The recipe gives exact amounts for flour, yeast, sugar, eggs, milk, butter and salt; kneading, proofing and frying steps with times and temperatures; two topping variations (vanilla glaze and cinnamon sugar); and three fail-proof tips for donuts that are not greasy, rise fully and stay soft.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --verify   # prints the entry and its character count
```

Deterministic: the same bytes on every run. No network, no randomness.

## Competition

Entry for the make.fun bounty [Donut Duel: The 1 kg High-Protein Recipe](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731).
