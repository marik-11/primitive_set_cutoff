import argparse
from pathlib import Path
import re
import subprocess

parser = argparse.ArgumentParser(description="Check all labels and coefficients in Appendix A.")
parser.add_argument("--pdf", type=Path, nargs="?", const=Path("Erdos_cutoff_final.pdf"),
                    help="compare with a local PDF using Poppler")
parser.add_argument("--tex", type=Path, nargs="?", const=Path("Erdos_cutoff_final.tex"),
                    help="compare with the LaTeX source")
args = parser.parse_args()
root = Path(__file__).resolve().parent

def read_rows(name):
    lines = (root / name).read_text(encoding="ascii").splitlines()
    rows = [list(map(int, line.split())) for line in lines]
    if len(rows) != 615 or any(len(row) != 6 for row in rows):
        raise ValueError(f"{name}: expected 615 rows of six integers")
    return rows

def compare(actual, expected, name):
    if len(actual) != len(expected):
        raise ValueError(f"{name}: expected {len(expected)} rows, got {len(actual)}")
    for i, (row, ref) in enumerate(zip(actual, expected), 1):
        if row != ref:
            raise ValueError(f"{name}: row {i} differs: {row} != {ref}")

labels = []
for k in range(1, 4096):
    h = k
    for p in (2, 3, 5, 7, 11, 13, 17):
        while h % p == 0:
            h //= p
    if h == 1:
        labels.append(k)
labels.extend(4096 << i for i in range(5))
rows = read_rows("appendix_a.txt")
compare([row[0] for row in rows], labels, "appendix_a.txt labels")
compare(read_rows("profiles.txt"), [[10**10] + row[1:] for row in rows], "profiles.txt")
print("All 615 labels and coefficient rows verified against the appendix data.")
if args.tex:
    body = args.tex.read_text(encoding="utf-8").split(r"\appendix", 1)[1]
    source = [list(map(int, line[:-2].split(" & "))) for line in body.splitlines()
              if re.fullmatch(r"\d+(?: & \d+){5}\\\\", line)]
    compare(source, rows, args.tex)
    print("All 615 LaTeX rows match the appendix data.")
if args.pdf:
    out = subprocess.check_output(["pdftotext", "-layout", str(args.pdf.resolve()), "-"])
    printed = [list(map(int, line.split())) for line in out.decode("utf-8").splitlines()
               if re.fullmatch(r"\s*\d+(?:\s+\d+){5}\s*", line)]
    compare(printed, rows, args.pdf)
    print("All 615 printed rows match the appendix data.")
