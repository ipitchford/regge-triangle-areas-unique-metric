"""Generic-point check of the pair theorem by parameter homotopy (numerical, declared tolerances).

For a single four-simplex the 64 solutions of H(y) = H(x) at the equi-area value
H = (3,...,3) are known exactly (Gaifullin, Lemma 2.2). For a random target
x (complex or real) we track all 64 solutions along the straight segment from
(3,...,3) to H(x), refine each endpoint by Newton's method in 60-digit
arithmetic (mpmath), and check that the 64 endpoints are distinct and solve the
target system. Since the generic degree is 64, distinct endpoints are the whole
fibre.

Then for two four-simplices L, R sharing k vertices (k = 1, 2, 3, 4: a vertex,
an edge, a triangle, a tetrahedron) we compare the 64 x 64 pairs of local
solutions on the shared edges. The paper predicts: no constraint for k = 1, and
for k >= 2 exactly two pairs agree on any single designated shared edge, namely
the true restrictions and their simultaneous negatives.

Tolerances: an endpoint counts as a solution if its 60-digit residual is below
1e-40; two values count as equal if they differ by less than 1e-30. The script
also reports the smallest false-pair gap, which must exceed 1e-12. Exit code 0
means every check passed; 1 means a check failed. No `assert` is used.

Usage: python3 homotopy_check.py [--output results.json]
"""
import json
import sys
from itertools import combinations, permutations

import mpmath as mp
import numpy as np

mp.mp.dps = 60
EDGES = list(combinations(range(5), 2))
TRIS = list(combinations(range(5), 3))
TRI_EDGES = [[EDGES.index(e) for e in combinations(t, 2)] for t in TRIS]
FAILURES = []


def check(condition, message):
    if not condition:
        FAILURES.append(message)
        print("FAIL:", message)
    return condition


def area(x):
    out = []
    for i, j, k in TRI_EDGES:
        a, b, c = x[i], x[j], x[k]
        out.append(2 * (a * b + b * c + c * a) - a * a - b * b - c * c)
    return out


def jac(x, zeros):
    J = zeros()
    for r, (i, j, k) in enumerate(TRI_EDGES):
        J[r][i] = 2 * (x[j] + x[k] - x[i])
        J[r][j] = 2 * (x[i] + x[k] - x[j])
        J[r][k] = 2 * (x[i] + x[j] - x[k])
    return J


def start_solutions():
    sols = []
    for n in range(3):
        for m in combinations(EDGES, n):
            if len({v for e in m for v in e}) < 2 * n:
                continue
            for s in (1, -1):
                sols.append([complex(s * (3 if e in m else 1)) for e in EDGES])
    gamma = 1j * np.sqrt(3 / 5)
    for path in permutations(range(1, 5)):
        if path[0] > path[-1]:
            continue
        cyc = (0,) + path + (0,)
        ce = {tuple(sorted(p)) for p in zip(cyc, cyc[1:])}
        sols.append([gamma * (1 if e in ce else -1) for e in EDGES])
    return [np.array(s) for s in sols]


def jnp(x):
    return np.array(jac(list(x), lambda: [[0j] * 10 for _ in range(10)]))


def track(x, y0, y1):
    t, h = 0.0, 0.02
    dy = y1 - y0
    while t < 1.0:
        h = min(h, 1.0 - t)
        k1 = np.linalg.solve(jnp(x), dy)
        xp = x + h * k1
        tn = t + h
        target = y0 + tn * dy
        ok = False
        z = xp
        for _ in range(6):
            r = np.array(area(list(z))) - target
            z = z - np.linalg.solve(jnp(z), r)
            if np.linalg.norm(r) < 1e-11 * (1 + np.linalg.norm(target)):
                ok = True
                break
        if ok and np.linalg.norm(z - xp) < 0.1 * (1 + np.linalg.norm(x)):
            x, t = z, tn
            h = min(2 * h, 0.05)
        else:
            h /= 2
            if h < 1e-12:
                raise RuntimeError("step size underflow")
    return x


def refine(x, y1):
    z = mp.matrix([mp.mpc(c.real, c.imag) for c in x])
    target = mp.matrix(list(y1))
    for _ in range(12):
        r = mp.matrix(area(list(z))) - target
        J = mp.matrix(jac(list(z), lambda: [[mp.mpc(0)] * 10 for _ in range(10)]))
        z = z - mp.lu_solve(J, r)
    r = mp.matrix(area(list(z))) - target
    return [z[i] for i in range(10)], mp.norm(r)


def fibre(x_true):
    y0 = np.full(10, 3.0 + 0j)
    y1c = np.array(area(list(x_true)))
    y1 = area([mp.mpc(v) for v in x_true])
    sols, worst = [], mp.mpf(0)
    for s in start_solutions():
        end = track(s, y0, y1c)
        z, res = refine(end, y1)
        worst = max(worst, res)
        sols.append(z)
    return sols, worst


def min_pair_distance(sols):
    best = mp.inf
    for a, b in combinations(sols, 2):
        best = min(best, max(abs(u - v) for u, v in zip(a, b)))
    return best


def rand_x(rng, kind):
    if kind == "complex":
        return 1 + 0.4 * (rng.standard_normal(10) + 1j * rng.standard_normal(10))
    return (1 + 0.15 * rng.standard_normal(10)).astype(complex)


def global_edges(simplex):
    return [tuple(sorted((simplex[i], simplex[j]))) for i, j in EDGES]


def run_case(seed, k, kind):
    rng = np.random.default_rng(seed)
    left = [0, 1, 2, 3, 4]
    right = list(range(k)) + list(range(5, 10 - k))
    le, re = global_edges(left), global_edges(right)
    union = sorted(set(le) | set(re))
    values = dict(zip(union, rand_x(rng, kind).tolist() + rand_x(rng, kind).tolist()))
    # round to six decimals so the targets are short, reproducible numbers
    values = {e: complex(round(v.real, 6), round(v.imag, 6)) for e, v in values.items()}
    xl = np.array([values[e] for e in le])
    xr = np.array([values[e] for e in re])
    fl, rl = fibre(xl)
    fr, rr = fibre(xr)
    sepl, sepr = min_pair_distance(fl), min_pair_distance(fr)
    shared = [e for e in le if e in set(re)]
    tol = mp.mpf("1e-30")
    rec = {"seed": seed, "shared_vertices": k, "kind": kind,
           "max_residual": mp.nstr(max(rl, rr), 3),
           "min_separation_left": mp.nstr(sepl, 6), "min_separation_right": mp.nstr(sepr, 6)}
    check(max(rl, rr) < mp.mpf("1e-40"), f"residual {seed} {k}")
    check(sepl > mp.mpf("1e-6") and sepr > mp.mpf("1e-6"), f"64 distinct {seed} {k}")
    if kind == "real":
        rec["real_solutions_left"] = sum(1 for z in fl if max(abs(mp.im(c)) for c in z) < tol)
        rec["positive_solutions_left"] = sum(1 for z in fl if all(abs(mp.im(c)) < tol and mp.re(c) > 0 for c in z))
    if k == 1:
        rec["pairs_total"] = len(fl) * len(fr)
        return rec
    per_edge = {}
    gap = mp.inf
    for e in shared:
        il, ir = le.index(e), re.index(e)
        matches = []
        for a, za in enumerate(fl):
            for b, zb in enumerate(fr):
                d = abs(za[il] - zb[ir])
                if d < tol:
                    matches.append((a, b))
                else:
                    gap = min(gap, d)
        true_pairs = 0
        for a, b in matches:
            sl, sr = fl[a], fr[b]
            for sign in (1, -1):
                if max(abs(sl[i] - sign * xl[i]) for i in range(10)) < tol and \
                   max(abs(sr[i] - sign * xr[i]) for i in range(10)) < tol:
                    true_pairs += 1
        per_edge["%d%d" % e] = {"matches": len(matches), "of_which_true_or_negative": true_pairs}
        check(len(matches) == 2 and true_pairs == 2, f"edge {e} seed {seed} k {k}")
    rec["per_shared_edge"] = per_edge
    rec["min_false_gap"] = mp.nstr(gap, 6)
    check(gap > mp.mpf("1e-12"), f"gap {seed} {k}")
    return rec


def main():
    out = None
    if "--output" in sys.argv:
        out = sys.argv[sys.argv.index("--output") + 1]
    records = []
    for kind, seeds in (("complex", (101, 202, 303)), ("real", (404, 505))):
        for seed in seeds:
            for k in (1, 2, 3, 4):
                rec = run_case(seed, k, kind)
                records.append(rec)
                print(json.dumps(rec))
    summary = {"cases": len(records), "failures": FAILURES,
               "python": sys.version.split()[0], "numpy": np.__version__, "mpmath": mp.__version__}
    print(json.dumps(summary))
    if out:
        with open(out, "w") as fh:
            json.dump({"summary": summary, "records": records}, fh, indent=1, sort_keys=True)
    if FAILURES:
        print("homotopy_check: FAILED")
        sys.exit(1)
    print("homotopy_check: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
