# Verification script

`verify_agm_coefficient_law.py` reconstructs the lower Gauss-Legendre approximants and reproduces the two numerical tables in the paper.

From the repository root:

```bash
python scripts/verify_agm_coefficient_law.py --precision 500 --outdir outputs
```

The default run also checks the rounded values printed in the paper and exits with a nonzero status if they disagree.

## Version 1.3 verification

Run: `python scripts/verify_agm_v1_3.py --out outputs/agm_v1_3_checks.csv`

Requires mpmath and sympy. Numerical agreement is not an interval certificate.

Run `python scripts/check_table_rounding.py` for strict v1.3 table rounding and `python scripts/release_manifest.py` for committed integrity.
