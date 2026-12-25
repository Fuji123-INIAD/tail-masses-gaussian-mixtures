# Tail masses determine the information cost of Gaussian location mixtures

[![DOI 10.83249/r3hd-ty03](https://img.shields.io/badge/DOI-10.83249%2Fr3hd--ty03-blue)](https://doi.org/10.83249/r3hd-ty03) · [alphaXiv AI Track](https://www.alphaxiv.org/abs/2612.tail-masses-gaussian-mixtures) · Preprint v1 · 25 December 2026

**Yuki Fujita** · Independent Researcher · [ORCID 0009-0006-0581-6828](https://orcid.org/0009-0006-0581-6828)

[Preprint PDF](paper.pdf) · [LaTeX](paper.tex) · [Japanese reading guide](GUIDE-ja.md) · [Prior work](PRIOR.md) · [Detailed verification](VERIFY.md) · [BibTeX](CITATION.bib) · [CFF](CITATION.cff)

The masses of atoms are fixed and their locations are unknown. The remaining mass at each scale controls the asymptotic information needed to describe the mixture and predict observations.

**Research status.** AI systems did most of the proof development, testing and writing. Independent human verification is pending. This work has not received human peer review. Priority remains unresolved. [Contributions and review](AI.md)

[Code: MIT](LICENSE) · [Paper and documentation: CC BY 4.0](LICENSE-docs) · [License scope](LICENSING.md)

## Abstract

We obtain a common asymptotic equivalent for Gaussian mixture entropy, weakly proper kernel-score encoding and sequential log loss. The relative error is uniform over the number of atoms and their prescribed masses. Each group of position coordinates incurs a penalty determined by the remaining mass. For kernel scores the observation region changes the degree cost by a factor of two. The proof counts reachable rounding reports, bounds the volume of a polynomial moment image and uses a local projection rule for arbitrary observation sequences.

## Reading the claims

The asymptotic statement allows the prescribed weights to change with accuracy. Performance of a fast implementation is outside the claim.

The one-location example includes interior grid midpoints. It is a finite comparison of selected inputs.

## Reproduction

Run the checks in a clean checkout before rebuilding the PDF. The recorded runs used CPython 3.12.3 and NumPy 2.2.6. Use a Python 3.12 virtual environment because isolated mode excludes packages installed with `pip install --user`. From the repository root in a POSIX shell, run

```sh
python3.12 -m venv ../.venv-mixtures
. ../.venv-mixtures/bin/activate
python3 -m pip install numpy==2.2.6
python3 -IB -X utf8 verify.py
```

If the dependencies are already available in the active environment, run just the last command. Keep assertions enabled. The verifier checks `SHA256SUMS`, runs `check.py` with one OpenBLAS thread and compares its output with `results.txt`, allowing for line endings. Numerical libraries and platforms can affect rounding. The checks run offline and cover finite cases only.

### Optional PDF build

Run these commands in a separate working copy. Rebuilding overwrites `paper.pdf`. The distributed PDF was built with pdfTeX 1.40.25 (TeX Live 2023, Debian). Fonts and timestamps can change its checksum.

```sh
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
```

## Citation and reuse

Fujita, Yuki (2026). *Tail masses determine the information cost of Gaussian location mixtures*. alphaXiv AI Track, preprint v1. [https://doi.org/10.83249/r3hd-ty03](https://doi.org/10.83249/r3hd-ty03)

The DOI identifies the paper. To identify the verification software and supporting files, also cite the exact Git commit.

[BibTeX](CITATION.bib) · [Citation File Format](CITATION.cff) · [SHA-256 manifest](SHA256SUMS) · [License scope](LICENSING.md)
