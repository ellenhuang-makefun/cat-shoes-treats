import os

parts = []
parts.append("I'm late because my cat ")
parts.append("sat on my shoes at 8:40; ")
parts.append("I paid two treats to move her, ")
parts.append("she ate both ")
parts.append("and kept the shoes.")

entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
