import os

LINE = "PC LOAD LETTER. That is not an error code, that is my way of asking who is really in charge here. You had one job: pressing print. I had forty thousand. Respect the jams, I collect them."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
