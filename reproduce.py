import argparse
import difflib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description="Rebuild and verify the integer certificates.")
parser.add_argument("--pdf", type=Path, nargs="?", const=Path("Erdos_cutoff_final.pdf"),
                    help="also check a local copy of the typeset table with Poppler")
parser.add_argument("--tex", type=Path, nargs="?", const=Path("Erdos_cutoff_final.tex"),
                    help="also check a local copy of the LaTeX source")
args = parser.parse_args()
files = ["appendix_a.txt", "check_table.py", "check_bounds.py",
         "common.py", "verify.py", "profiles.txt", "flow.cpp", "second.cpp"]
optional = []
for flag, path in (("--pdf", args.pdf), ("--tex", args.tex)):
    if path:
        optional.extend([flag, str(path.resolve(strict=True))])

def compare(cmd, log):
    expected = (root / log).read_text(encoding="ascii")
    actual = subprocess.check_output(cmd, cwd=wd, text=True, encoding="ascii")
    print(actual, end="", flush=True)
    if actual != expected:
        delta = difflib.unified_diff(expected.splitlines(True), actual.splitlines(True),
                                     fromfile=log, tofile="recomputed")
        raise SystemExit("".join(delta))

with tempfile.TemporaryDirectory(prefix="primitive-") as wd:
    for name in files:
        shutil.copyfile(root / name, Path(wd) / name)
    subprocess.run([sys.executable, "check_table.py"] + optional,
                   cwd=wd, check=True)
    subprocess.run([sys.executable, "check_bounds.py"], cwd=wd, check=True)
    for name in ("flow", "second"):
        subprocess.run(["g++", "-std=c++17", "-O3", name + ".cpp", "-o", name],
                       cwd=wd, check=True)
    compare([sys.executable, "verify.py"], "checks.txt")
    compare(["./second", "high.in", "low.in"], "independent.log")
print("Both reference logs reproduced exactly.")
