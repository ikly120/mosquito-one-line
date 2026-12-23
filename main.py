import os

LINE = "3:07 a.m. behind your pillow, I bit your left ankle—five stars: warm, still, awful security."
assert 1 <= len(LINE) <= 100

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
