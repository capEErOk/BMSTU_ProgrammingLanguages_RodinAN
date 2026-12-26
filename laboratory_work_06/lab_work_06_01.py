from math import sqrt
from pathlib import Path

INPUT_FILE = Path("lab_06_01_in.txt")
OUTPUT_FILE = Path("lab_06_01_out.txt")

if not INPUT_FILE.exists():
    INPUT_FILE.write_text("1\n2\n4\n9\n16\n", encoding="utf-8")

with open(INPUT_FILE, encoding="utf-8") as fin, \
        open(OUTPUT_FILE, "w", encoding="utf-8") as fout:
    fout.write(f"{'m':>8}{'z1':>12}{'z2':>12}\n")
    for line in fin:
        if not line.strip():
            continue
        m = float(line)
        if m <= 0 or abs(3 * m - 2) < 1e-9:
            fout.write(f"{m:8.2f}  недопустимое значение\n")
            continue
        z1 = sqrt((3 * m + 2) ** 2 - 24 * m) / (3 * sqrt(m) - 2 / sqrt(m))
        fout.write(f"{m:8.2f}{z1:12.6f}{sqrt(m):12.6f}\n")

print(OUTPUT_FILE.read_text(encoding="utf-8"))
