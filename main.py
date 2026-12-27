import os

LINE = "Dave left Friday's wet grounds sitting in me for 61 hours, so Monday's first shot drips once an hour for all 61. You started this."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
