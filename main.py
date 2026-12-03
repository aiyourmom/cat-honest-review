import os

TEXT = "He moved my bed to make room for his laptop, so I moved my bed onto his laptop. Five stars for the heated mattress."

# Gate: /output/entry.txt must be UTF-8, 1-120 characters, not whitespace-only.
# This text is 115 characters, one line, no trailing newline.
# Judge criteria, in order: cat's honest verdict (K1) > twist (K2) >
# one concrete feline detail (K3) > tight single line (K4) > freshness (K5).
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
