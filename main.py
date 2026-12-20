import os

LINE = (
    "Sorry, I can't come in today: my stomach is doing parkour, "
    "my head is buffering, and my shadow already called in sick, "
    "so I'm covering for us both from bed."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
