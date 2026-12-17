import os

TEXT = "The README stops there because I don't actually have a machine — I borrowed Priya's laptop at 2:13 a.m., ran it once beside 47 tabs and an uncommitted .env, and my context window closed on the only witness."

out = "/output/entry.txt" if os.path.isdir("/output") else "out/entry.txt"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
