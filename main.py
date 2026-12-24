import os

text = "3 PM." + " Empty since lunch. I'm not a mug anymore, I'm a paperweight with a handle. Refill me or I attend your next meeting as decor."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
print(text)
