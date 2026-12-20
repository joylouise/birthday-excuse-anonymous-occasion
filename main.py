import os

LINE = "You're in my calendar as 'IMPORTANT!!!' - I just never wrote whose birthday it was, so I spent the day solemnly respecting an anonymous occasion."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
