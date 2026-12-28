# Reproducing the certificate

Use a 64-bit Linux system with Python 3.9 or later and GNU C++ supporting
C++17 and `__int128`. The basic test needs no LaTeX installation, solver,
external Python package or network access. The temporary directory must
allow execution of locally compiled programs.

From the extracted directory run:

```sh
python3 reproduce.py
```

For the additional test of the typeset table, install Poppler's
`pdftotext` and run this separately:

```sh
python3 check_table.py --pdf /path/to/paper.pdf
```

To compare the original LaTeX source instead, run
`python3 check_table.py --tex /path/to/paper.tex`. Replace the paths with your
local filenames. Both options can also be passed to `reproduce.py`.

The driver runs in a fresh temporary directory, compares both flow logs
with the references and deletes the temporary files on exit. A successful
run ends with `Both reference logs reproduced exactly.` The complete
output from the default command is in `reproduction.txt`. The supplied
logs were produced with Python 3.12.16, g++ 14.2.0 and Poppler 25.03.0.
To check the distributed files before running or rebuilding anything,
use `sha256sum -c SHA256SUMS`.

## What is checked

- `check_table.py` enumerates the 610 small smooth labels and five larger
  representatives. It compares all 615 rows of the transcription in
  `appendix_a.txt` with
  `profiles.txt`. The data file replaces each row label with the scaled
  constant coefficient 10000000000. With `--pdf` it also compares the
  printed labels and values against that transcription.
- `common.py` implements logarithm enclosures and the lower sum for the
  integers with three prime factors in Section 8. The lower sum proves
  more than 1.016, without relying on a quoted decimal approximation.
- `check_bounds.py` uses integers and rational numbers to check scalar
  estimates in the proof, including the truncation and rounding budgets,
  the prime sum bounds and the three allocations in Section 6.
- `verify.py` verifies the profiles, prime-power sums and doubling tests,
  generates the signed supplies and demands, and runs `flow.cpp`. The
  first solver checks residual pairs, conservation and sink saturation.
  The expected output is in `checks.txt`.
- `second.cpp` uses different auxiliary capacities and a reverse search
  from the sink. It extracts transfers between distinct labels, verifies
  divisibility and checks the local inequality directly at every label.
  Its reference output is in `independent.log`.

The high region has 97 networks of 610 labels each; the low region has
one network of 459880 labels. The second test thus checks 519050 local
inequalities. It uses the same integer inputs as the first test, not an
independent derivation of the analytic enclosures. The passage to
infinite sets is proved in the manuscript. These are finite arithmetic
checks, not a proof-assistant formalization.

## Manual run and input format

To retain the input networks, use a fresh working copy and run:

```sh
set -e
python3 check_table.py
python3 check_bounds.py
g++ -std=c++17 -O3 flow.cpp -o flow
g++ -std=c++17 -O3 second.cpp -o second
python3 verify.py > run.txt
diff -u checks.txt run.txt
./second high.in low.in > audit.txt
diff -u independent.log audit.txt
```

This creates or replaces `high.in` and `low.in`. Each begins with the number
of networks. For each network the number of labels is followed by triples
of integers: label, signed supply, nonnegative demand. Whitespace separates
the entries. Section 7 specifies the construction of these integers.
To check for undefined arithmetic during a manual run, add the compiler
flags `-fsanitize=undefined -fno-sanitize-recover=all` to both build commands
on a system with the corresponding runtime.
