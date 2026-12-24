# Tail masses determine the information cost of Gaussian location mixtures

**Yuki Fujita** · Independent Researcher · [ORCID 0009-0006-0581-6828](https://orcid.org/0009-0006-0581-6828) · Preprint, December 2026

[Preprint PDF](paper.pdf) · [LaTeX](paper.tex) · [Japanese reading guide](GUIDE-ja.md) · [Prior work](PRIOR.md) · [Detailed verification](VERIFY.md)

The masses of atoms are fixed and their locations are unknown. The remaining mass at each scale controls the asymptotic information needed to describe the mixture and predict observations.

**Research status.** AI systems did most of the proof development, testing and writing. Independent human verification is pending. This work has not received human peer review. Priority remains unresolved. [Contributions and review](AI.md)

[Code: MIT](LICENSE) · [Paper and documentation: CC BY 4.0](LICENSE-docs) · [License scope](LICENSING.md)

## Abstract

We obtain a common asymptotic equivalent for Gaussian mixture entropy, weakly proper kernel-score encoding and sequential log loss. The relative error is uniform over the number of atoms and their prescribed masses. Each group of position coordinates incurs a penalty determined by the remaining mass. For kernel scores the observation region changes the degree cost by a factor of two. The proof counts reachable rounding reports, bounds the volume of a polynomial moment image and uses a local projection rule for arbitrary observation sequences.

## Reading the claims

The asymptotic statement allows the prescribed weights to change with accuracy. Performance of a fast implementation is outside the claim.

The one-location example includes interior grid midpoints. It is a finite comparison of selected inputs.

## Reproduction

Use a clean copy. Check the distributed files before rebuilding the PDF. Use Python 3.12 with assertions enabled, with NumPy 2.2.6. A command-line replay is provided.

```sh
python3 -IB -X utf8 verify.py
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
```

The tests compare the recorded output with a fresh run, allowing differences in line endings. Numerical library and platform differences can affect rounded values. The PDF was built with pdfTeX and TeX Live 2023. Fonts and timestamps can change PDF hashes. The checksums identify the supplied version.

## Citation and reuse

Please use [CITATION.cff](CITATION.cff) or [BibTeX](CITATION.bib). Cite the commit for a specific snapshot. [SHA-256 manifest](SHA256SUMS) · [MIT for code](LICENSE) · [CC BY 4.0 for the manuscript and documentation](LICENSE-docs) · [Scope](LICENSING.md).
