# A Prefactor Coefficient Law for the Gauss-Legendre AGM Algorithm

**Author:** Wayne Baker  
**Manuscript date:** June 30, 2026  
**Status:** v1.3 candidate; publication pending author approval. Earlier versions are published.

This repository contains the paper, LaTeX source, and numerical verification script for:

> **A Prefactor Coefficient Law for the Gauss-Legendre AGM Algorithm**


## Current manuscript candidate - v1.3 (December 3, 2026)

- [PDF](paper/agm_prefactor_v1_3.pdf)
- [LaTeX source](paper/agm_prefactor_v1_3.tex)
- [Numerical evidence](outputs/agm_v1_3_checks.csv)

Version 1.3 proves the second exponential coefficient, the refined diagnostic law and the numerator-channel asymptotic using exact theta-function identities. Academia Co-scientist reassessment recommended publication on mathematical grounds (AI-assisted review, not human peer review). Historical Zenodo deposits remain unchanged.

## Earlier manuscript files and DOIs

- **v1.2:** [10.5281/zenodo.23806605](https://doi.org/10.5281/zenodo.23806605), [PDF](paper/agm_prefactor_v1_2.pdf), [TeX](paper/agm_prefactor_v1_2.tex)

- **Zenodo:** [10.5281/zenodo.22896047](https://doi.org/10.5281/zenodo.22896047)
- [`paper/agm_prefactor_coefficient_law.pdf`](paper/agm_prefactor_coefficient_law.pdf)
- [`paper/agm_prefactor_coefficient_law.tex`](paper/agm_prefactor_coefficient_law.tex)

## Main result

For the lower Gauss-Legendre approximants \(\pi_n\), define the exact fitted correction coefficient

\[
\alpha_n
=
-\frac{\pi_{n+1}-\pi}{\pi_{n+1}-\pi_n}.
\]

Then

\[
\frac{\alpha_{n+1}}{\alpha_n^2}
\longrightarrow
\frac12.
\]

The proof uses Brent's theta-function expansion. Writing

\[
\varepsilon_n=\pi_n-\pi=A_n e^{-\pi 2^{n+1}},
\]

one obtains

\[
A_n\sim-2^{n+4}\pi^2,
\qquad
\frac{A_{n+1}}{A_n}\longrightarrow2.
\]

The doubly exponential terms cancel exactly in the quotient that determines \(\alpha_{n+1}/\alpha_n^2\), leaving the prefactor limit \(1/2\).

## Numerical verification

The script

```text
scripts/verify_agm_coefficient_law.py
```

reconstructs the Gauss-Legendre sequence at arbitrary precision and reproduces the two numerical tables in the paper. It also compares the fitted-coefficient quotient with the direct error quotient

\[
\frac{\varepsilon_{n+2}\varepsilon_n^2}{\varepsilon_{n+1}^3}.
\]

Run from the repository root:

```bash
python scripts/verify_agm_coefficient_law.py --precision 500 --outdir outputs
```

## Scope

The theorem concerns a fitted dynamic error coefficient for the lower Gauss-Legendre approximants. It does not assert a fixed recurrence of the form \(\varepsilon_{n+1}\sim C\varepsilon_n^2\) with nonzero constant \(C\).

In earlier versions, the companion statement about the numerator-surgery coefficients \(\beta_n\) was numerical. Version 1.3 supplies its analytic proof.

The verification script supports the reported computations. The proof of the main coefficient law is analytic and rests on the cited theta-function asymptotic.

## Keywords

Gauss-Legendre algorithm · arithmetic-geometric mean · operator coefficients · sequence acceleration · Aitken \(\Delta^2\) · prefactor asymptotics · Baker N-series · numerical analysis

## Related repositories

- [`nseries-pi-acceleration`](https://github.com/CWBaker360/nseries-pi-acceleration)
- [`constructible-cubic-trisection`](https://github.com/CWBaker360/constructible-cubic-trisection)
- [`proportional-subtended-cubic-refinement`](https://github.com/CWBaker360/proportional-subtended-cubic-refinement)

## Repository structure

- `paper/`: historical manuscripts and v1.3 PDF/TeX.
- `scripts/`: historical verifier, v1.3 verifier, rounding and integrity checks.
- `outputs/`: canonical numerical ledger.
- `docs/`: abstract and release documentation.
- `.github/workflows/`: strict checksum audit and manifest preparation.
- `SHA256SUMS.txt`: canonical committed payload manifest.

## Rights

The revised preprint archived at Zenodo is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Other repository files are governed by [`LICENSE_NOTICE.md`](LICENSE_NOTICE.md).

Copyright © 2026 C. Wayne Baker.
