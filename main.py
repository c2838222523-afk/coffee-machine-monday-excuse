import os

LINE = "Sarah microwaved instant coffee in front of me twice on Sunday, so your Monday cup takes twice as long. Fair is fair."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
