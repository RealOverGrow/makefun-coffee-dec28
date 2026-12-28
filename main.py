import os

LINE = "In my defence, I have made 41,208 cups since 2019 and nobody has descaled me once; Monday is when I file my complaint, one drip at a time."

assert LINE.isascii()
assert 1 <= len(LINE) <= 155

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
    f.write(LINE)
