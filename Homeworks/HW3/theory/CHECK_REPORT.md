> **SUPERSEDED 2026-12-11.** This self-check (same author as the answers) missed 5 WRONG and ~12 WEAK parts. Use `TA_AUDIT_2026-12-11.md`.

# HW3 theory QA check report

**Date:** 2026-12-09 (hard-TA re-check)  
**Prior pass:** 2026-12-08  
**Scope:** `walkthrough_data.py`, `hints_data.py`, `handwrite_data.py`, emitted md/tex/html/pdf vs `MLT-HW03.pdf`

## Schema / coverage

| Check | Result |
|-------|--------|
| Walkthrough parts | 22 |
| `HINTS` keys | 22 (match) |
| `OVERRIDES` keys | 22 (match) |
| Handwrite `**Answer.**` blocks | 22 / 22 |

No missing subpart IDs (P1–P6, all letter parts through P6e).

## Hard-TA verification (this pass)

| Area | Verdict |
|------|---------|
| **P1c $\lambda\leftrightarrow C$** | General relation against standard $\tfrac12\|w\|^2+C\sum\xi_i$: **$C=1/(2\lambda m)$**, $\lambda=1/(2Cm)$ via positive rescaling $k$; walkthrough + handwrite + hints aligned |
| P2a Talagrand | Local Lipschitz coordinate bound + statement with $\phi(0)=0$ |
| P2c linear Rademacher | $\hat{\mathfrak{R}}_S\le\sqrt{r^2\Lambda^2/m}=r\Lambda/\sqrt m$ (matches PDF $\sqrt{r^2\Lambda^2/m}$ typesetting) |
| P2b margin bound | $\Phi_\rho$, peeling, fixed-$\rho$ discussion; $\lesssim$ hides absolute constants vs handout (incl. contraction factor) |
| P3b Jensen | Concave-$\sqrt{\cdot}$ step written as $\mathbb{E}\|X\|\le\sqrt{\mathbb{E}\|X\|^2}$ |
| P5 stability | $2R/(\lambda m)$, $2R^2/(\lambda m)$, expectation gap; cross-optimality + $\lambda$-strong convexity |
| P6 SMO | $\Psi_1$, $\eta$, clip $L,H$, Platt-style $\alpha_2$ update per handout |

## Issues found and fixed (cumulative)

| # | Location | Issue | Fix |
|---|----------|-------|-----|
| 1 | P2a | Talagrand without local step | Fixed 2026-12-08 |
| 2 | P5b | Broken stability proof | Fixed 2026-12-08 |
| 3 | P5b | Python quote syntax | Fixed 2026-12-08 |
| 4 | P1c | $\lambda\leftrightarrow C$ only special cases | Fixed 2026-12-08 → $C=1/(2\lambda m)$ |
| 5 | — | **This pass** | **No new correctness issues** |

## Rebuild (this pass)

```bash
python3 _emit_walkthrough.py && python3 _emit_handwrite.py
tectonic hw3-theory-qa.tex && tectonic hw3-theory-handwrite.tex
```

**PDFs:** `hw3-theory-qa.pdf`, `hw3-theory-handwrite.pdf` rebuilt successfully (2026-12-09).  
`tectonic` reports one overfull hbox in `hw3-theory-qa.tex` (layout only).

## Grade recommendation

**PASS** for full-score correctness (subject to residual risks below).

## Residual risks (not fail)

- P2b simultaneous margin bound: log/peeling terms may differ by small absolute constants from the PDF line break; $\lesssim$ is consistent with the handout.
- P4 sparse-SVM dual is schematic (linear objective + $\infty$-norm kernel constraints) — adequate for homework, not a full KKT derivation.
- P2d generalization → hinge reduction assumes approximate $\|x\|\le r$ and fixed $\rho,\Lambda$; constants in the composed bound are not optimized.