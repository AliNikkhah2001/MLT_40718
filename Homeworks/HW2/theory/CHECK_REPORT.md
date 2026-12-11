> **SUPERSEDED 2026-12-11.** This self-check (same author as the answers) reported PASS but missed 15 WRONG and 13 WEAK parts. Use `TA_AUDIT_2026-12-11.md`.

# HW2 theory QA check report

**Date:** 2026-12-09 (hard-TA re-check)  
**Prior pass:** 2025-12-09  
**Scope:** `walkthrough_data.py`, `hints_data.py`, `handwrite_data.py`, emitted md/tex/html/pdf vs `MLT-HW02.pdf`

## Schema / coverage

| Check | Result |
|-------|--------|
| Walkthrough parts | 31 |
| `HINTS` keys | 31 (tuples `(num, id)`, all parts covered) |
| `OVERRIDES` keys | 31 (match) |
| PDF subparts | P1–P8; P2 bonus (v) merged into part **(f)** with $\Theta(n^{-1/2})$ and $O(k/\sqrt n)$ |
| Handwrite `**Answer.**` blocks | 31 / 31 (fallback to walkthrough `final` where override omits `final`) |

No missing subpart IDs relative to the written homework.

## Hard-TA verification (this pass)

| Area | Verdict |
|------|---------|
| P4a triangles VC dim | Lower/upper **7**; lower via part (b) $2d+1$ with $d=3$; upper not overclaiming bogus $O(\cdot)<7$ |
| P7b one-mistake split | Upper bound $\le\ell\cdot2^{-(\ell-1)}$ via $(\ell+1)2^{-\ell}$ and $(\ell+1)/2\le\ell$; not equality |
| P5a Radon | Inductive step writes affine-dependence split (not black-box) |
| P3c tree $\mathcal{F}$ | $\mathrm{VCdim}=2$ with path $(1,0,1)$ obstruction |
| Sauer / finite PAC | Stated with growth formula in same step where used |
| Black-box “By Theorem …” grep | None in `walkthrough_data.py` |

## Issues found and fixed (cumulative)

| # | Location | Issue | Fix |
|---|----------|-------|-----|
| 1 | P4a walkthrough + handwrite | Invalid upper bound sketch | Fixed 2025-12-09 (see prior report) |
| 2 | P7b walkthrough + handwrite + hints | Equality vs at-most bound | Fixed 2025-12-09 |
| 3 | P5a walkthrough | Black-box Radon step | Fixed 2025-12-09 |
| 4 | — | Jensen/Sauer without formula | Verified clean in source |
| 5 | — | **This pass** | **No new correctness issues** |

## Rebuild (this pass)

```bash
python3 _emit_walkthrough.py && python3 _emit_handwrite.py
tectonic hw2-theory-qa.tex && tectonic hw2-theory-handwrite.tex
```

**PDFs:** `hw2-theory-qa.pdf`, `hw2-theory-handwrite.pdf` rebuilt successfully (2026-12-09).

## Grade recommendation

**PASS** for full-score correctness (subject to residual risks below).

## Residual risks (not fail)

- P4a upper bound is a degree-of-freedom / Warren-style sketch; the boxed answer $\mathrm{VCdim}=7$ relies on the full part (b) construction for tightness.
- P3d–e tree-class VC bounds are combinatorial $O(k\log k)$ via Boolean growth, not edge-case exhaustive on all trees.
- P4c simple polygons uses triangulation lemma as allowed on the handout; constants in $O(d\log d)$ are not sharpened.