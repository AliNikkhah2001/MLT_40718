#!/usr/bin/env python3
"""Second-pass TA fixes (2026-12-11, independent checker).

Applies exact string replacements to the live data (walkthrough_data / hints_data /
handwrite_data), re-writes the three data files and the payload sources so everything stays in
sync.  Every replacement must hit at least once (asserted), so the script is idempotent only in
the sense that a second run fails loudly instead of silently doing nothing.
"""
from __future__ import annotations

import pprint
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import handwrite_data
import hints_data
import walkthrough_data
from _build_theory_data import _emit_handwrite, _emit_hints, _emit_walkthrough

PROBLEMS = walkthrough_data.PROBLEMS
HINTS = dict(hints_data.HINTS)
OVERRIDES = dict(handwrite_data.OVERRIDES)

REPL = [
    # ---- 3a warm-up was false ("force w orthogonal to x1-x2") ----
    (
        "Two points on a line with opposite labels force $w$ orthogonal to "
        "$x_1-x_2$; the inequality reads $2\\le\\Lambda\\|x_1-x_2\\|$.",
        "Take $x_1=+1$, $x_2=-1$ on a line and the labeling $y=(+1,-1)$. A canonical $w$ needs "
        "$w\\cdot x_1\\ge1$ and $w\\cdot x_2\\le-1$, i.e. $w\\cdot(x_1-x_2)\\ge2$; $w=1$ works. "
        "Here $\\sum_iy_ix_i=x_1-x_2=2$ and the claim reads $2\\le\\Lambda\\cdot2$, i.e. "
        "$\\Lambda\\ge1=\\|w\\|$: tight. (The labeling $(+1,+1)$ is not realizable for these two "
        "points at all, so this pair is not shattered; the inequality is only claimed for "
        "labelings that are realized.)",
    ),
    # ---- 3a hint: sum y_i x_i does not live in R^d (d = number of points) ----
    (
        "$\\|w\\|$ is dual norm. Summation $\\sum_i y_i x_i$ is a single vector in $\\mathbb{R}^d$.",
        "the Euclidean norm is its own dual. $\\sum_i y_i x_i$ is one vector in the ambient space of "
        "the $x_i$ (not in $\\mathbb R^d$: here $d$ counts points, not coordinates).",
    ),
    # ---- 1a: compactness needs both labels (b would otherwise be unbounded) ----
    (
        "Minimize over the feasible set intersected with a large ball (compact, so a minimizer "
        "exists); strict convexity gives uniqueness of $w^\\star$.",
        "Minimize over the feasible set intersected with a large ball $\\{\\|w\\|\\le\\rho\\}$. "
        "That set is compact because $b$ is trapped: a point with $y_i=+1$ forces "
        "$b\\ge1-\\langle w,x_i\\rangle$ and a point with $y_j=-1$ forces "
        "$b\\le-1-\\langle w,x_j\\rangle$ (this is where \"both signs present\" is used), so a "
        "minimizer exists. Strict convexity of $\\tfrac12\\|w\\|^2$ gives uniqueness of $w^\\star$.",
    ),
    (
        "Optimum exists, $w^\\star$ unique: feasible set closed, convex, nonempty; "
        "$\\tfrac12\\|w\\|^2$ strictly convex and coercive.",
        "Optimum exists, $w^\\star$ unique: feasible set closed, convex, nonempty; on "
        "$\\{\\|w\\|\\le\\rho\\}$ the bias is bounded (both labels occur: $b\\ge1-\\langle w,x_i\\rangle$ "
        "for $y_i=+1$, $b\\le-1-\\langle w,x_j\\rangle$ for $y_j=-1$), so the set is compact; "
        "$\\tfrac12\\|w\\|^2$ is strictly convex, hence $w^\\star$ is unique.",
    ),
    # ---- 2b handwrite: the constant log(3/2) was swallowed silently ----
    (
        "and $\\sqrt{a+b+c}\\le\\sqrt a+\\sqrt b+\\sqrt c$ $\\Rightarrow$ "
        "$\\sqrt{\\log(1/\\delta_k)/(2m)}\\le",
        "and $\\sqrt{a+b+c}\\le\\sqrt a+\\sqrt b+\\sqrt c$ (the constant $\\log\\tfrac32\\le"
        "2\\log2\\le2\\log(2+\\ell)$ is no larger than the last term, so it doubles it) $\\Rightarrow$ "
        "$\\sqrt{\\log(1/\\delta_k)/(2m)}\\le",
    ),
    # ---- 6d warm-up was hand-waving ----
    (
        "If point $2$ violates margin ($y_2f(x_2)<1$), the residual $(y_2-f(x_2))$ "
        "pushes $\\alpha_2$ up when labels/kernels align with the SMO sign "
        "pattern.",
        "Two points, $y=(+1,-1)$, orthonormal $x_1,x_2$ ($G=I$), $C\\ge1$, so $s=-1$, $\\gamma=0$, "
        "$v_1=v_2=0$, $\\eta=2$. Current feasible point $\\alpha^\\star=(0.2,0.2)$, $b^\\star=0$: "
        "$f(x_1)=0.2$, $f(x_2)=-0.2$, so $(y_2-f(x_2))-(y_1-f(x_1))=-0.8-0.8=-1.6$ and "
        "$\\alpha_2=0.2+(-1)(-1.6)/2=1$, hence $\\alpha_1=\\alpha_2=1$. Direct check: on the line "
        "$\\alpha_1=\\alpha_2=a$ the dual is $2a-a^2$, maximized at $a=1$. $\\checkmark$ "
        "(Point $1$ is inside the margin, $y_1f(x_1)=0.2<1$, and so is point $2$; the update pushes "
        "both multipliers up.)",
    ),
]

hits = [0] * len(REPL)


def sub(x):
    if isinstance(x, str):
        for i, (a, b) in enumerate(REPL):
            if a in x:
                hits[i] += 1
                x = x.replace(a, b)
        return x
    if isinstance(x, list):
        return [sub(i) for i in x]
    if isinstance(x, dict):
        return {k: sub(v) for k, v in x.items()}
    return x


PROBLEMS[:] = sub(PROBLEMS)
HINTS = sub(HINTS)
OVERRIDES = sub(OVERRIDES)
for i, h in enumerate(hits):
    assert h >= 1, f"replacement {i} did not match: {REPL[i][0][:60]!r}"
print("hits", hits)

_emit_walkthrough(ROOT / "walkthrough_data.py", PROBLEMS)
_emit_hints(ROOT / "hints_data.py", HINTS)
_emit_handwrite(ROOT / "handwrite_data.py", OVERRIDES)

(ROOT / "_hw3_theory_payload.py").write_text(
    '# -*- coding: utf-8 -*-\n"""Payload for HW3 theory data (imported by _build_theory_data.py).\n'
    'Re-synced 2026-12-11 (second TA pass) from the audited live data."""\n\nPROBLEMS = '
    + pprint.pformat(PROBLEMS, width=100, sort_dicts=False) + "\n",
    encoding="utf-8",
)
(ROOT / "_hw3_hints_overrides.py").write_text(
    '# -*- coding: utf-8 -*-\n"""Hints + handwriting overrides for HW3 (merged into emitted data files).\n'
    'Re-synced 2026-12-11 (second TA pass) from the audited live data."""\n\nHINTS = '
    + pprint.pformat(HINTS, width=100, sort_dicts=False) + "\n\nOVERRIDES = "
    + pprint.pformat(OVERRIDES, width=100, sort_dicts=False) + "\n",
    encoding="utf-8",
)
