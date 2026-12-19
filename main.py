import os

LINE = "Grandma, I help people turn their stories into real books, then politely beg the whole internet to buy one."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
