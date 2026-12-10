import os

# One line: the note a neglected houseplant leaves for its owner.
LINE = "No need to rush home to water me \u2014 my leaves have only wilted into the exact shape of your promises, and the dust tastes fine."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
