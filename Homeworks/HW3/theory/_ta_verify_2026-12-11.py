#!/usr/bin/env python3
"""Independent numeric checks used for TA_AUDIT_2026-12-11.md (numpy/scipy only).

Run: python3 _ta_verify_2026-12-11.py     (prints PASS/FAIL lines; no network, no GPU)
"""
from __future__ import annotations

import itertools
import warnings

import numpy as np
from scipy.optimize import linprog, minimize

warnings.filterwarnings("ignore")
rng = np.random.default_rng(0)


def line(name, ok, extra=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {extra}")


def make_data(m=12, d=3, sep=0.4):
    X = rng.normal(size=(m, d))
    y = np.sign(X @ rng.normal(size=d) + 0.3 * rng.normal(size=m))
    y[y == 0] = 1
    return X, y


# ---------------------------------------------------------------- P1c  lambda <-> C
def svm_slack(X, y, C):
    m, d = X.shape

    def obj(z):
        w, b, xi = z[:d], z[d], z[d + 1:]
        return 0.5 * w @ w + C * xi.sum()

    cons = [{"type": "ineq", "fun": lambda z: y * (X @ z[:d] + z[d]) - 1 + z[d + 1:]}]
    bnds = [(None, None)] * (d + 1) + [(0, None)] * m
    z0 = np.zeros(d + 1 + m)
    z0[d + 1:] = 1
    r = minimize(obj, z0, constraints=cons, bounds=bnds, method="SLSQP", options={"maxiter": 2000, "ftol": 1e-12})
    return r.x[:d], r.x[d], r.fun


def hinge_erm(X, y, lam):
    m, d = X.shape

    def obj(z):
        return lam * z[:d] @ z[:d] + np.mean(np.maximum(0, 1 - y * (X @ z[:d] + z[d])))

    best = None
    for _ in range(8):
        r = minimize(obj, rng.normal(size=d + 1), method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-12, "maxiter": 20000})
        if best is None or r.fun < best.fun:
            best = r
    return best.x[:d], best.x[d], best.fun


X, y = make_data(10, 2)
m = len(y)
C = 0.7
lam = 1 / (2 * C * m)
w1, b1, f1 = svm_slack(X, y, C)
w2, b2, f2 = hinge_erm(X, y, lam)
# objectives must satisfy lam-obj = (1/(2 C m)) * slack-obj  (scale k = 1/(mC))
line("P1c  C=1/(2*lambda*m): objectives proportional", abs(f2 - f1 / (m * C)) < 1e-4, f"{f2:.6f} vs {f1/(m*C):.6f}")
line("P1c  same minimizer (w)", np.linalg.norm(w1 - w2) < 5e-2, f"|dw|={np.linalg.norm(w1-w2):.4f}")

# ---------------------------------------------------------------- P4 sparse SVM duals
def p4_primal(X, y, C, reg, nonneg=True):
    m = len(y)
    G = X @ X.T
    A = (y[:, None] * G) * y[None, :]  # A_ij = y_i y_j G_ij  (row i: y_i * sum_j alpha_j y_j G_ij)

    def obj(z):
        a = z[:m]
        r = 0.5 * a @ a if reg == "l2" else np.abs(a).sum()
        return r + C * z[m + 1:].sum()

    cons = [{"type": "ineq", "fun": lambda z: A @ z[:m] + y * z[m] - 1 + z[m + 1:]}]
    bnds = [((0 if nonneg else None), None)] * m + [(None, None)] + [(0, None)] * m
    z0 = np.zeros(2 * m + 1)
    z0[m + 1:] = 1
    r = minimize(obj, z0, constraints=cons, bounds=bnds, method="SLSQP", options={"maxiter": 3000, "ftol": 1e-13})
    return r.fun, r.x[:m], A


X, y = make_data(8, 3)
m = len(y)
C = 1.0
fp, a_opt, Q = p4_primal(X, y, C, "l2", True)  # Q_ij = y_i y_j x_i.x_j
# claimed dual: max 1'b - 0.5*|| (Q b)_+ ||^2  s.t. 0<=b<=C, y'b=0   (Q symmetric)
def dual_l2_plus(b):
    q = Q @ b
    return b.sum() - 0.5 * np.sum(np.maximum(q, 0) ** 2)

best = -1e9
for _ in range(10):
    r = minimize(lambda b: -dual_l2_plus(b), rng.uniform(0, C, m), method="SLSQP",
                 bounds=[(0, C)] * m, constraints=[{"type": "eq", "fun": lambda b: y @ b}],
                 options={"maxiter": 3000, "ftol": 1e-13})
    best = max(best, -r.fun)
line("P4b  dual of l2 + (alpha>=0) = max 1'b - 1/2||(Qb)_+||^2", abs(best - fp) < 1e-4, f"primal {fp:.6f} dual {best:.6f}")
# the repo's old claim (plain SVM dual max 1'g - 1/2 g'Qg) is NOT equal:
bestold = -1e9
for _ in range(10):
    r = minimize(lambda b: -(b.sum() - 0.5 * b @ Q @ b), rng.uniform(0, C, m), method="SLSQP",
                 bounds=[(0, C)] * m, constraints=[{"type": "eq", "fun": lambda b: y @ b}],
                 options={"maxiter": 3000, "ftol": 1e-13})
    bestold = max(bestold, -r.fun)
line("P4b  OLD repo dual (plain kernel SVM dual) differs from true primal value", abs(bestold - fp) > 1e-3, f"old {bestold:.6f} vs {fp:.6f}")
# free alpha: dual is max 1'b - 1/2 b'Q'Q b
fpf, _, _ = p4_primal(X, y, C, "l2", False)
bf = -1e9
for _ in range(10):
    r = minimize(lambda b: -(b.sum() - 0.5 * np.sum((Q @ b) ** 2)), rng.uniform(0, C, m), method="SLSQP",
                 bounds=[(0, C)] * m, constraints=[{"type": "eq", "fun": lambda b: y @ b}],
                 options={"maxiter": 3000, "ftol": 1e-13})
    bf = max(bf, -r.fun)
line("P4a/b free alpha: dual max 1'b - 1/2||Qb||^2 (plain SVM in empirical feature space)", abs(bf - fpf) < 1e-4, f"{fpf:.6f} vs {bf:.6f}")

# l1, alpha>=0: LP primal vs LP dual with ONE-SIDED constraints (Qb <= 1)
def lp_primal_l1(Q, y, C, nonneg=True):
    m = len(y)
    if nonneg:
        # vars: a(m), b0 free, xi(m); obj sum(a)+C sum(xi)
        c = np.r_[np.ones(m), 0, C * np.ones(m)]
        A_ub = np.hstack([-Q, -y[:, None], -np.eye(m)])
        res = linprog(c, A_ub=A_ub, b_ub=-np.ones(m), bounds=[(0, None)] * m + [(None, None)] + [(0, None)] * m)
    else:  # free alpha = ap - an
        c = np.r_[np.ones(m), np.ones(m), 0, C * np.ones(m)]
        A_ub = np.hstack([-Q, Q, -y[:, None], -np.eye(m)])
        res = linprog(c, A_ub=A_ub, b_ub=-np.ones(m), bounds=[(0, None)] * (2 * m) + [(None, None)] + [(0, None)] * m)
    return res.fun


def lp_dual_l1(Q, y, C, sided):
    m = len(y)
    # max 1'b  s.t. Qb <= 1 (one-sided) or |Qb| <= 1 ; y'b=0 ; 0<=b<=C
    if sided == "one":
        A_ub, b_ub = Q, np.ones(m)
    else:
        A_ub, b_ub = np.vstack([Q, -Q]), np.ones(2 * m)
    res = linprog(-np.ones(m), A_ub=A_ub, b_ub=b_ub, A_eq=y[None, :].astype(float), b_eq=[0], bounds=[(0, C)] * m)
    return -res.fun


for trial in range(3):
    X, y = make_data(9, 3)
    Q = (y[:, None] * y[None, :]) * (X @ X.T)
    Cc = 1.5
    pv = lp_primal_l1(Q, y, Cc, True)
    d1 = lp_dual_l1(Q, y, Cc, "one")
    d2 = lp_dual_l1(Q, y, Cc, "abs")
    pf = lp_primal_l1(Q, y, Cc, False)
    line(f"P4c[{trial}] l1,alpha>=0: primal LP = ONE-SIDED dual (Qb<=1)", abs(pv - d1) < 1e-6, f"{pv:.6f} vs {d1:.6f}")
    line(f"P4c[{trial}] l1, alpha free: primal LP = |Qb|<=1 dual", abs(pf - d2) < 1e-6, f"{pf:.6f} vs {d2:.6f}")
    if abs(d1 - d2) > 1e-9:
        line(f"P4c[{trial}] old |.|<=1 dual is NOT the alpha>=0 dual here", abs(pv - d2) > 1e-9, f"{pv:.6f} vs abs-dual {d2:.6f}")

# search instances where one-sided and |.|<=1 duals differ (old repo claim |.|<=1 is wrong for alpha>=0)
rng2 = np.random.default_rng(5)
n_diff = n_ok_one = n_tot = 0
for _ in range(150):
    m_ = int(rng2.integers(5, 9))
    d_ = int(rng2.integers(1, 4))
    X_ = rng2.normal(size=(m_, d_))
    y_ = np.sign(rng2.normal(size=m_))
    y_[y_ == 0] = 1
    if abs(y_.sum()) == m_:
        continue
    Q_ = (y_[:, None] * y_[None, :]) * (X_ @ X_.T)
    for C_ in (0.3, 1.0, 5.0):
        pv_ = lp_primal_l1(Q_, y_, C_, True)
        n_tot += 1
        n_ok_one += abs(pv_ - lp_dual_l1(Q_, y_, C_, "one")) < 1e-6
        n_diff += abs(pv_ - lp_dual_l1(Q_, y_, C_, "abs")) > 1e-6
line("P4c  alpha>=0 primal LP == ONE-SIDED dual on every instance", n_ok_one == n_tot, f"{n_ok_one}/{n_tot}")
line("P4c  |.|<=1 dual is WRONG for alpha>=0 (differs on some instances)", n_diff > 0, f"differs on {n_diff}/{n_tot}")

# ---------------------------------------------------------------- P5 stability
def reg_hinge_min(X, y, lam):
    m, d = X.shape

    def obj(z):
        w, xi = z[:d], z[d:]
        return 0.5 * lam * w @ w + xi.mean()

    cons = [{"type": "ineq", "fun": lambda z: y * (X @ z[:d]) - 1 + z[d:]}]
    r = minimize(obj, np.r_[np.zeros(d), np.ones(m)], constraints=cons, bounds=[(None, None)] * d + [(0, None)] * m,
                 method="SLSQP", options={"maxiter": 3000, "ftol": 1e-14})
    return r.x[:d]


worst = 0.0
worst_loss = 0.0
gap_viol = 0
for trial in range(25):
    m, d, R = 15, 3, 2.0
    lam = rng.choice([0.3, 1.0, 3.0])
    X = rng.normal(size=(m, d))
    X *= R / np.maximum(np.linalg.norm(X, axis=1), R)[:, None] if trial % 2 else 1
    X = X * np.minimum(1, R / np.linalg.norm(X, axis=1))[:, None]
    y = np.sign(rng.normal(size=m))
    y[y == 0] = 1
    i = rng.integers(m)
    X2, y2 = X.copy(), y.copy()
    xn = rng.normal(size=d)
    X2[i] = xn * min(1, R / np.linalg.norm(xn))
    y2[i] = -y2[i]
    w1 = reg_hinge_min(X, y, lam)
    w2 = reg_hinge_min(X2, y2, lam)
    bound = 2 * R / (lam * m)
    worst = max(worst, np.linalg.norm(w1 - w2) / bound)
    z = rng.normal(size=d)
    z *= min(1, R / np.linalg.norm(z))
    for yy in (-1, 1):
        l1 = max(0, 1 - yy * z @ w1)
        l2 = max(0, 1 - yy * z @ w2)
        worst_loss = max(worst_loss, abs(l1 - l2) / (2 * R * R / (lam * m)))
line("P5b  ||w_S - w_S(i)|| <= 2R/(lam m) over 25 random swaps", worst <= 1 + 1e-6, f"max ratio {worst:.3f}")
line("P5c  |loss diff| <= 2R^2/(lam m)", worst_loss <= 1 + 1e-6, f"max ratio {worst_loss:.3f}")

# check the quantitative chain in (b):  lam*||D||^2 <= (1/m)[l(w',z_i)-l(w',z_i') + l(w,z_i') - l(w,z_i)]  <= 2R||D||/m
for trial in range(5):
    m, d, R, lam = 12, 3, 1.5, 1.0
    X = rng.normal(size=(m, d))
    X = X * np.minimum(1, R / np.linalg.norm(X, axis=1))[:, None]
    y = np.sign(rng.normal(size=m))
    y[y == 0] = 1
    X2, y2 = X.copy(), y.copy()
    xn = rng.normal(size=d)
    X2[0] = xn * min(1, R / np.linalg.norm(xn))
    y2[0] = -y2[0]
    w = reg_hinge_min(X, y, lam)
    wp = reg_hinge_min(X2, y2, lam)
    h = lambda u, xx, yy: max(0, 1 - yy * u @ xx)
    lhs = lam * np.linalg.norm(w - wp) ** 2
    mid = (h(wp, X[0], y[0]) - h(wp, X2[0], y2[0]) + h(w, X2[0], y2[0]) - h(w, X[0], y[0])) / m
    rhs = 2 * R * np.linalg.norm(w - wp) / m
    # F objective here uses (lam/2)||w||^2 -> strong convexity modulus lam, chain: lam*||D||^2 <= mid <= rhs
    line(f"P5b[{trial}] chain lam||D||^2 <= mid <= 2R||D||/m", lhs <= mid + 1e-7 and mid <= rhs + 1e-9, f"{lhs:.2e} <= {mid:.2e} <= {rhs:.2e}")

# ---------------------------------------------------------------- P6 SMO
def dual_obj(a, y, G):
    return a.sum() - 0.5 * (a * y) @ G @ (a * y)


ok_all = True
ok_clip = True
ok_f = True
ok_a2 = True
for trial in range(200):
    m = 6
    C = rng.uniform(0.5, 3)
    X = rng.normal(size=(m, 2))
    G = X @ X.T
    y = np.sign(rng.normal(size=m))
    y[y == 0] = 1
    if abs(y.sum()) == m:
        y[0] = -y[0]
    # feasible alpha: random in box then project to y'a=0 by bisection-ish scaling (rejection sampling)
    for _ in range(10000):
        a = rng.uniform(0, C, m)
        # fix equality by adjusting the last coordinate within box
        a[-1] = -(y[:-1] @ a[:-1]) * y[-1]
        if 0 <= a[-1] <= C:
            break
    else:
        continue
    b_star = rng.normal()
    s = y[0] * y[1]
    gamma = -y[0] * (y[2:] @ a[2:])
    v = [np.sum(a[2:] * y[2:] * G[i, 2:]) for i in (0, 1)]
    eta = G[0, 0] + G[1, 1] - 2 * G[0, 1]
    if eta < 1e-6:
        continue
    # (a) Psi_1 equals dual objective up to a constant, on the constraint line
    def Psi1(a1, a2):
        return a1 + a2 - 0.5 * G[0, 0] * a1**2 - 0.5 * G[1, 1] * a2**2 - s * G[0, 1] * a1 * a2 - y[0] * a1 * v[0] - y[1] * a2 * v[1]

    consts = []
    for _ in range(4):
        a2 = rng.uniform(-1, 3)
        a1 = gamma - s * a2
        aa = a.copy()
        aa[0], aa[1] = a1, a2
        consts.append(dual_obj(aa, y, G) - Psi1(a1, a2))
    ok_all &= np.ptp(consts) < 1e-9
    # (b) unconstrained maximizer
    a2_hat = (s * (G[0, 0] - G[0, 1]) * gamma + y[1] * (v[0] - v[1]) - s + 1) / eta
    grid = np.linspace(a2_hat - 1, a2_hat + 1, 20001)
    vals = np.array([Psi1(gamma - s * t, t) for t in grid])
    ok_a2 &= abs(grid[vals.argmax()] - a2_hat) < 2e-4
    # (c) identity
    f = lambda i: np.sum(a * y * G[i, :]) + b_star
    lhs = v[0] - v[1]
    rhs = f(0) - f(1) + a[1] * y[1] * eta - s * y[1] * gamma * (G[0, 0] - G[0, 1])
    ok_f &= abs(lhs - rhs) < 1e-9
    # (d) update
    a2_d = a[1] + y[1] * ((y[1] - f(1)) - (y[0] - f(0))) / eta
    ok_f &= abs(a2_d - a2_hat) < 1e-9
    # (e) L,H against brute force feasibility
    if s == 1:
        L, H = max(0, gamma - C), min(C, gamma)
    else:
        L, H = max(0, -gamma), min(C, C - gamma)
    tt = np.linspace(-1, C + 1, 4001)
    feas = [t for t in tt if 0 <= t <= C and 0 <= gamma - s * t <= C]
    if feas:
        ok_clip &= abs(min(feas) - L) < 2e-3 and abs(max(feas) - H) < 2e-3 and L <= H + 1e-12
    # clipped update stays feasible and does not decrease the dual
    a2c = min(max(a2_d, L), H)
    a1c = a[0] + s * (a[1] - a2c)
    aa = a.copy()
    aa[0], aa[1] = a1c, a2c
    ok_clip &= (-1e-9 <= a1c <= C + 1e-9) and abs(y @ aa) < 1e-9 and dual_obj(aa, y, G) >= dual_obj(a, y, G) - 1e-9
line("P6a  Psi_1 = dual objective + const on the line", ok_all)
line("P6b  alpha_2 maximizer formula (grid check)", ok_a2)
line("P6c/d  v1-v2 identity and Platt update equal (b)", ok_f)
line("P6e  L,H = exact feasible interval; clipped step feasible & monotone", ok_clip)

# ---------------------------------------------------------------- P2a contraction
def rad(vals):
    """vals: (|F|, m) matrix of f(x_i); exact empirical Rademacher complexity (no abs)."""
    m = vals.shape[1]
    tot = 0.0
    for sg in itertools.product([-1, 1], repeat=m):
        tot += np.max(vals @ np.array(sg)) / m
    return tot / 2**m


viol = 0
shift_ok = True
for trial in range(40):
    m, nF = 7, 12
    F = rng.normal(size=(nF, m))
    L = rng.uniform(0.3, 2)
    knots = np.sort(rng.normal(size=5))
    slopes = rng.uniform(-L, L, size=6)
    def phi(t):
        # piecewise-linear, |slope| <= L, phi(0) != 0 in general
        out = 0.7 + slopes[0] * (t - knots[0]) if False else None
        res = np.zeros_like(t)
        for k in range(len(t.flat)):
            x = t.flat[k]
            val = 0.7
            pos = 0.0
            if x >= 0:
                grid_pts = np.r_[0, knots[knots > 0], x]
            else:
                grid_pts = np.r_[0, knots[knots < 0][::-1], x]
            seg = 0
            for a_, b_ in zip(grid_pts[:-1], grid_pts[1:]):
                if (x >= 0 and a_ >= x) or (x < 0 and a_ <= x):
                    break
                bb = min(b_, x) if x >= 0 else max(b_, x)
                val += slopes[min(seg, 5)] * (bb - a_)
                seg += 1
            res.flat[k] = val
        return res
    PF = phi(F)
    # check Lipschitz numerically on the sampled values
    if rad(PF) > L * rad(F) + 1e-9:
        viol += 1
line("P2a  contraction R(phi o F) <= L R(F) with phi(0)!=0 allowed (no abs in sup)", viol == 0, f"violations {viol}/40")

# per-coordinate 'triangle' claim from the old proof is false:
cnt_false = 0
for trial in range(200):
    m = 6
    f = rng.normal(size=m)
    g = rng.normal(size=m)
    sg = rng.choice([-1, 1], size=m)
    # phi = |t| is 1-Lipschitz
    lhs = abs(np.sum(sg * (np.abs(f) - np.abs(g))))
    rhs = abs(np.sum(sg * (f - g)))
    cnt_false += lhs > rhs + 1e-12
line("P2a  OLD step '|sum s_i(phi f - phi g)| <= L|sum s_i(f-g)|' is FALSE in general", cnt_false > 0, f"fails in {cnt_false}/200 random draws")

# ---------------------------------------------------------------- P2b monotonicity used in peeling
t = np.linspace(-2, 3, 501)
def Phi(t, r):
    return np.minimum(1, np.maximum(0, 1 - t / r))
line("P2b  Phi_rho is nondecreasing in rho (so Phi_{rho_k} <= Phi_rho for rho_k<=rho)", np.all(Phi(t, 0.5) <= Phi(t, 0.8) + 1e-15))
# Lipschitz constant of t->Phi_rho(t) is 1/rho
sl = np.max(np.abs(np.diff(Phi(t, 0.4)) / np.diff(t)))
line("P2b  Phi_rho is (1/rho)-Lipschitz", abs(sl - 2.5) < 1e-6, f"slope {sl:.4f}")
# union-bound weights
line("P2b  sum_{k>=0} 1/((k+1)(k+2)) = 1", abs(sum(1 / ((k + 1) * (k + 2)) for k in range(200000)) - 1) < 1e-4)

# ---------------------------------------------------------------- P2c linear Rademacher
for trial in range(3):
    m, d, r, Lam = 8, 3, 1.0, 2.0
    X = rng.normal(size=(m, d))
    X = X * (r / np.maximum(r, np.linalg.norm(X, axis=1)))[:, None]
    tot = 0
    for sg in itertools.product([-1, 1], repeat=m):
        tot += Lam * np.linalg.norm(np.array(sg) @ X) / m
    emp = tot / 2**m
    line(f"P2c[{trial}] R_hat = {emp:.4f} <= r*Lam/sqrt(m) = {r*Lam/np.sqrt(m):.4f}", emp <= r * Lam / np.sqrt(m) + 1e-12)

# ---------------------------------------------------------------- P3 VC bound sanity
# canonical hyperplanes: points e_1..e_d scaled by r, w with y_i w.x_i >= 1 needs ||w||>= sqrt(d)/r
for d in (1, 4, 9):
    r = 1.0
    w_norm_needed = np.sqrt(d) / r  # w_i = y_i / r  -> ||w|| = sqrt(d)/r  (minimal for orthogonal points)
    Lam = w_norm_needed
    line(f"P3   orthogonal example d={d}: d <= r^2 Lam^2 tight ({d} <= {r**2*Lam**2:.1f})", d <= r**2 * Lam**2 + 1e-9)

print("done")
