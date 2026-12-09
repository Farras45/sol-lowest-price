import os

LINE = "SOL low $56.50: $59.60 now - $3.10 as Asia open sellers hunt Dec 6's $56.49 low after -17% in 7 days; invalid above $62.50."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
