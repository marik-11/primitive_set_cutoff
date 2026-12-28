# The sharp cutoff for the Erdős sum of a primitive set

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25725038.svg)](https://doi.org/10.5281/zenodo.25725038) [![Hexagon](https://img.shields.io/badge/Hexagon-2612.10552-%23006F73)](https://hexagonmath.org/2612.10552)

This repository contains the Python and C++ verification programs, coefficient tables and computation logs accompanying the paper:

**Mark Kim, "The sharp cutoff for the Erdős sum of a primitive set" (December 28, 2026).**

The paper determines the least integer $B$ such that every primitive set of integers at least $B$ has Erdős sum strictly less than one. The sharp cutoff is $B=9$. For every real $x>8$, the supremum of the sums over primitive sets supported on $[x,\infty)$ is one and is not attained. The paper also bounds the deficit in terms of the set and its positive multiples.

## Verification

From the repository root, run:

```sh
python3 reproduce.py
```

The check requires Python 3.9 or later and GNU C++17 on a 64-bit Linux system. It needs no copy of the paper, third-party Python packages or internet connection. See [VERIFY.md](VERIFY.md) for the manual procedure and the optional comparison with Appendix A.

## Citation

If you use the results, programs or data in this repository, please cite the associated paper:

Kim, M. (2026). *The sharp cutoff for the Erdős sum of a primitive set.*

### BibTeX

```bibtex
@misc{kim2026cutoff,
  author = {Kim, Mark},
  title  = {The sharp cutoff for the Erd{\H{o}}s sum of a primitive set},
  year   = {2026},
  note   = {Preprint}
}
```
