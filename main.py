import os
LINE = "First-Sip Day: hold today's first drink with both hands, no phone, name one small win aloud, and toast it before the first sip."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
