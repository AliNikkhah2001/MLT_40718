"""Independent second-pass numeric checks for MLT HW3 (scipy/numpy only)."""
import itertools, numpy as np
from scipy.optimize import minimize, linprog
rng = np.random.default_rng(7)

def signs(m):
    return np.array(list(itertools.product([-1, 1], repeat=m)), float)

# ---------- P2a Talagrand ----------
def talagrand_trials(trials=300):
    worst_nolabs, worst_abs, worst_abs1 = -1e9, -1e9, -1e9
    for _ in range(trials):
        m = rng.integers(2, 7); n = rng.integers(2, 7)
        T = rng.normal(size=(n, m)) * rng.uniform(.3, 3)
        L = rng.uniform(.2, 2)
        # Lipschitz-L maps (not nec. zero at 0)
        phis = []
        for i in range(m):
            k = rng.integers(0, 4)
            a = rng.normal(); b = rng.normal()
            if k == 0: f = lambda t, a=a, b=b: L * np.sin(t * 1.0) + b
            elif k == 1: f = lambda t, a=a, b=b: L * np.abs(t - a) + b
            elif k == 2: f = lambda t, a=a, b=b: L * np.clip(t, -abs(a), abs(a)) + b
            else: f = lambda t, a=a, b=b: -L * t + b
            phis.append(f)
        S = signs(m)
        PT = np.stack([[phis[i](T[j, i]) for i in range(m)] for j in range(n)])
        lhs = np.mean(np.max(S @ PT.T, axis=1)); rhs = L * np.mean(np.max(S @ T.T, axis=1))
        worst_nolabs = max(worst_nolabs, lhs - rhs)
        # phi(0)=0 contraction with absolute values
        phis0 = [(lambda t, f=f: f(t) - f(0.0)) for f in phis]
        P0 = np.stack([[phis0[i](T[j, i]) for i in range(m)] for j in range(n)])
        lhs = np.mean(np.max(np.abs(S @ P0.T), axis=1)); rhs = L * np.mean(np.max(np.abs(S @ T.T), axis=1))
        worst_abs1 = max(worst_abs1, lhs - rhs)
        worst_abs = max(worst_abs, lhs - 2 * rhs)
    return worst_nolabs, worst_abs1, worst_abs

print("P2a  max(lhs-rhs) no-abs factor 1 (<=0 expected):", talagrand_trials()[0])
r = talagrand_trials()
print("P2a  abs version factor 1 worst excess (may be >0):", r[1], "; factor 2 worst (<=0):", r[2])

# a classical counterexample for abs/factor1 version: T={(1),( -1)}? just search for violation
viol = 0
for _ in range(2000):
    m = 1; n = 2
    T = rng.normal(size=(n, m)); S = signs(m)
    f = lambda t: np.abs(t) - np.abs(0.0)
    P = f(T)
    lhs = np.mean(np.max(np.abs(S @ P.T), axis=1)); rhs = np.mean(np.max(np.abs(S @ T.T), axis=1))
    viol = max(viol, lhs - rhs)
print("P2a  abs-version factor-1 violation exists?", viol > 1e-9, viol)

# ---------- P2c linear Rademacher ----------
for _ in range(5):
    m = 8; d = 3; X = rng.normal(size=(m, d)); Lam = 1.7
    S = signs(m)
    emp = np.mean(Lam * np.linalg.norm(S @ X, axis=1)) / m
    bound = Lam * np.sqrt((X ** 2).sum()) / m
    assert emp <= bound + 1e-12 and bound <= Lam * np.max(np.linalg.norm(X, axis=1)) / np.sqrt(m) + 1e-12
print("P2c  OK exact emp Rad <= Lam sqrt(sum||x||^2)/m <= r Lam/sqrt m")

# ---------- P2d penalized vs constrained ----------
def hinge_qp_pen(X, y, lam):
    m, d = X.shape
    z0 = np.zeros(d + m)
    obj = lambda z: lam * z[:d] @ z[:d] + z[d:].mean()
    cons = [{'type': 'ineq', 'fun': lambda z: y * (X @ z[:d]) - 1 + z[d:]},
            {'type': 'ineq', 'fun': lambda z: z[d:]}]
    r = minimize(obj, z0, constraints=cons, method='SLSQP', options={'maxiter': 2000, 'ftol': 1e-13})
    return r.x[:d], r.fun

def hinge_constr(X, y, B2):
    m, d = X.shape
    z0 = np.zeros(d + m)
    obj = lambda z: z[d:].mean()
    cons = [{'type': 'ineq', 'fun': lambda z: y * (X @ z[:d]) - 1 + z[d:]},
            {'type': 'ineq', 'fun': lambda z: z[d:]},
            {'type': 'ineq', 'fun': lambda z: B2 - z[:d] @ z[:d]}]
    r = minimize(obj, z0, constraints=cons, method='SLSQP', options={'maxiter': 2000, 'ftol': 1e-13})
    return r.x[:d], r.fun

def hinge_C(X, y, C):
    m, d = X.shape
    z0 = np.zeros(d + m)
    obj = lambda z: .5 * z[:d] @ z[:d] + C * z[d:].sum()
    cons = [{'type': 'ineq', 'fun': lambda z: y * (X @ z[:d]) - 1 + z[d:]},
            {'type': 'ineq', 'fun': lambda z: z[d:]}]
    r = minimize(obj, z0, constraints=cons, method='SLSQP', options={'maxiter': 2000, 'ftol': 1e-13})
    return r.x[:d]

m, d = 20, 3
X = rng.normal(size=(m, d)); y = np.sign(X @ [1., -1, .5] + .8 * rng.normal(size=m))
for lam in [0.3, 0.05, 0.01]:
    v_pen, _ = hinge_qp_pen(X, y, lam)
    B2 = v_pen @ v_pen
    v_con, f_con = hinge_constr(X, y, B2)
    C = 1 / (2 * lam * m)
    v_C = hinge_C(X, y, C)
    # multiplier mu*: from stationarity of constrained problem = lam (check by value-function slope)
    h = 1e-3
    f2 = hinge_constr(X, y, B2 * (1 + h))[1]
    mu_est = -(f2 - f_con) / (B2 * h)
    print(f"P2d lam={lam}: |v_pen-v_con|={np.linalg.norm(v_pen-v_con):.2e}, |v_pen-v_C|={np.linalg.norm(v_pen-v_C):.2e}, mu*≈{mu_est:.4f} (lam={lam})")

# ---------- P3 VC canonical ----------
# d <= Lam||sum y_i x_i|| for any realizing canonical w, and d<=r^2Lam^2 : check enumerating shatterable example
# 2-D unit vectors e1,e2 (d=2): need Lam>=? labels all shattered by min-norm w
def min_norm_w(Xs, ys):
    d = Xs.shape[1]
    r = minimize(lambda w: w @ w, np.ones(d), constraints=[{'type': 'ineq', 'fun': lambda w: ys * (Xs @ w) - 1}],
                 method='SLSQP', options={'ftol': 1e-14})
    return np.sqrt(r.fun) if r.success else np.inf
Xs = np.eye(3)
Lam = max(min_norm_w(Xs, np.array(l)) for l in itertools.product([-1, 1], repeat=3))
print("P3  e1,e2,e3: smallest Lam shattering d=3 pts is", Lam, ">= sqrt(3)=1.732 so d<=r^2Lam^2:", 3 <= 1 * Lam ** 2 + 1e-6)
# E||sum y x||^2 = sum||x||^2
S = signs(5); Xr = rng.normal(size=(5, 4))
assert abs(np.mean(((S @ Xr) ** 2).sum(1)) - (Xr ** 2).sum()) < 1e-10
print("P3  E||sum y_i x_i||^2 = sum ||x_i||^2 OK")

# ---------- P4 sparse SVM ----------
def make(m=12, d=3):
    X = rng.normal(size=(m, d)); y = np.sign(X @ rng.normal(size=d) + .5 * rng.normal(size=m))
    y[y == 0] = 1
    return X, y
def sparse_primal(X, y, C, reg='l2'):
    m = len(y); G = X @ X.T; Q = (y[:, None] * y[None, :]) * G  # Q_ij = y_i y_j x_i.x_j, row i = y_i psi(x_i)
    # vars: alpha(m), b, xi(m); alpha>=0, xi>=0
    z0 = np.r_[np.ones(m) * .1, 0, np.ones(m)]
    if reg == 'l2': obj = lambda z: .5 * z[:m] @ z[:m] + C * z[m + 1:].sum()
    else: obj = lambda z: z[:m].sum() + C * z[m + 1:].sum()
    cons = [{'type': 'ineq', 'fun': lambda z: y * (Q @ z[:m] * y + z[m]) - 1 + z[m + 1:]}]  # y_i*(sum_j a_j y_j G_ij + b)
    # note Q@a *y : (Q a)_i = y_i sum_j y_j G_ij a_j ; so y_i*(sum_j a_j y_j G_ij) = (Q a)_i
    cons = [{'type': 'ineq', 'fun': lambda z: (Q @ z[:m]) + y * z[m] - 1 + z[m + 1:]}]
    bnds = [(0, None)] * m + [(None, None)] + [(0, None)] * m
    r = minimize(obj, z0, bounds=bnds, constraints=cons, method='SLSQP', options={'maxiter': 3000, 'ftol': 1e-14})
    return r.fun, r.x
def sparse_dual_l2(X, y, C):
    m = len(y); G = X @ X.T; Q = (y[:, None] * y[None, :]) * G
    obj = lambda b: -(b.sum() - .5 * (np.maximum(Q @ b, 0) ** 2).sum())
    cons = [{'type': 'eq', 'fun': lambda b: b @ y}]
    r = minimize(obj, np.ones(m) * C / 3, bounds=[(0, C)] * m, constraints=cons, method='SLSQP',
                 options={'maxiter': 3000, 'ftol': 1e-14})
    return -r.fun, r.x
def sparse_dual_l1(X, y, C):
    m = len(y); G = X @ X.T; Q = (y[:, None] * y[None, :]) * G
    # max sum b s.t. 0<=b<=C, sum y b=0, Q b <= 1  (one-sided)
    r = linprog(-np.ones(m), A_ub=Q, b_ub=np.ones(m), A_eq=y[None, :], b_eq=[0], bounds=[(0, C)] * m)
    r2 = linprog(-np.ones(m), A_ub=np.r_[Q, -Q], b_ub=np.ones(2 * m), A_eq=y[None, :], b_eq=[0], bounds=[(0, C)] * m)
    return -r.fun, -r2.fun
for t in range(5):
    X, y = make(); C = rng.choice([.05, .2, 1.0])
    p, _ = sparse_primal(X, y, C, 'l2'); dv, _ = sparse_dual_l2(X, y, C)
    # l1 primal via LP: alpha>=0 so ||a||_1=sum a
    m = len(y); G = X @ X.T; Q = (y[:, None] * y[None, :]) * G
    # vars a(m), b+, b-, xi
    c = np.r_[np.ones(m), 0, 0, C * np.ones(m)]
    A = -np.c_[Q, y, -y, np.eye(m)]; bb = -np.ones(m)
    lp = linprog(c, A_ub=A, b_ub=bb, bounds=[(0, None)] * (m + 2 + m))
    d1, d1_two = sparse_dual_l1(X, y, C)
    print(f"P4  C={C}: l2 primal={p:.6f} dual={dv:.6f} | l1 primal={lp.fun:.6f} dual(one-sided)={d1:.6f} (two-sided {d1_two:.6f})")

# also: dual with unconstrained alpha (standard SVM with features psi): sum b - .5 b'Qb
# ---------- P5 stability ----------
def reg_hinge(X, y, lam):
    m, d = X.shape
    obj = lambda z: lam / 2 * z[:d] @ z[:d] + z[d:].mean()
    cons = [{'type': 'ineq', 'fun': lambda z: y * (X @ z[:d]) - 1 + z[d:]}, {'type': 'ineq', 'fun': lambda z: z[d:]}]
    r = minimize(obj, np.zeros(d + m), constraints=cons, method='SLSQP', options={'maxiter': 2000, 'ftol': 1e-14})
    return r.x[:d]
mx = 0
for t in range(6):
    m, d = 25, 3; lam = rng.choice([.1, .5, 1.])
    X = rng.normal(size=(m, d)); Rr = np.linalg.norm(X, axis=1).max(); y = np.sign(X @ rng.normal(size=d) + .5 * rng.normal(size=m))
    w = reg_hinge(X, y, lam)
    i = rng.integers(m); X2 = X.copy(); y2 = y.copy(); x_new = rng.normal(size=d); X2[i] = x_new; y2[i] = rng.choice([-1, 1])
    R2 = max(Rr, np.linalg.norm(x_new)); w2 = reg_hinge(X2, y2, lam)
    gap = np.linalg.norm(w - w2); bound = 2 * R2 / (lam * m); mx = max(mx, gap / bound)
print("P5  max ||w_S-w_S'||/(2R/(lam m)) =", mx, "(<=1)")

# ---------- P6 SMO ----------
def smo_check(trials=300):
    bad = 0
    for _ in range(trials):
        m = 6; d = 2; C = rng.uniform(.3, 2)
        X = rng.normal(size=(m, d)); y = np.sign(rng.normal(size=m)); y[y == 0] = 1
        G = X @ X.T
        # feasible alpha: random in [0,C] with sum y a = 0 : project by picking then fixing a1,a2 via bounds
        a = rng.uniform(0, C, size=m)
        a[0:2] = [0, 0]
        # fix sum y a=0 by adjusting a1,a2 only if possible
        resid = -(y[2:] @ a[2:])
        # need y1 a1 + y2 a2 = resid with a in [0,C]; try random a2 grid
        sols = []
        for a2 in np.linspace(0, C, 200):
            a1 = y[0] * (resid - y[1] * a2)
            if -1e-12 <= a1 <= C + 1e-12: sols.append((a1, a2))
        if not sols: continue
        a[0], a[1] = sols[rng.integers(len(sols))]
        s = y[0] * y[1]; gamma = -y[0] * (y[2:] @ a[2:])
        v = [(a[2:] * y[2:] * G[i, 2:]).sum() for i in (0, 1)]
        eta = G[0, 0] + G[1, 1] - 2 * G[0, 1]
        a2u = (s * (G[0, 0] - G[0, 1]) * gamma + y[1] * (v[0] - v[1]) - s + 1) / eta
        if s == 1: Lb, Hb = max(0, gamma - C), min(C, gamma)
        else: Lb, Hb = max(0, -gamma), min(C, C - gamma)
        a2c = np.clip(a2u, Lb, Hb); a1c = gamma - s * a2c
        # also the (d) formula
        b = 0.3
        f = lambda i: (a * y * G[i]).sum() + b
        a2u_d = a[1] + y[1] * ((y[1] - f(1)) - (y[0] - f(0))) / eta
        # brute force
        def psi(a1, a2):
            aa = a.copy(); aa[0], aa[1] = a1, a2
            return aa.sum() - .5 * (aa * y) @ G @ (aa * y)
        best, ba = -1e18, None
        for a2g in np.linspace(Lb, Hb, 20001):
            a1g = gamma - s * a2g
            val = psi(a1g, a2g)
            if val > best: best, ba = val, a2g
        if abs(ba - a2c) > 2 * (Hb - Lb) / 20000 + 1e-9 or abs(a2u_d - a2u) > 1e-8: bad += 1
    return bad
print("P6  SMO mismatches (0 expected):", smo_check())

# ---------- warm-ups added in the second pass ----------
# P6d warm-up: y=(+1,-1), G=I, alpha*=(.2,.2), b*=0 -> alpha2 = 1 = argmax of 2a - a^2
y_ = np.array([1., -1.]); G_ = np.eye(2); a_ = np.array([.2, .2])
f_ = (a_ * y_) @ G_
eta_ = 2.0
a2_ = a_[1] + y_[1] * ((y_[1] - f_[1]) - (y_[0] - f_[0])) / eta_
assert abs(a2_ - 1.0) < 1e-12
print("P6d warm-up OK: alpha2 =", a2_)
# P3a warm-up: x1=+1, x2=-1, y=(+1,-1): w=1 canonical, d=2 <= Lam*|sum y x| = Lam*2 iff Lam>=1; (+,+) not realizable
print("P3a warm-up OK: sum y x =", 1 * 1 + (-1) * (-1), "; (+,+) needs w>=1 and -w>=1: impossible")
