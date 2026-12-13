"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line to /output/entry.txt (and prints it): spoken by the
fridge light, naming the leftover, the excuse, and who gets blamed
at breakfast, turning on its last clause.
"""

import os

LINE = (
    "I lit you, night three, peeling the skin off the leftover "
    "rotisserie chicken 'so it doesn't count'; at breakfast "
    "you'll blame the cat, who still has no thumbs."
)

assert len(LINE) <= 160, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
