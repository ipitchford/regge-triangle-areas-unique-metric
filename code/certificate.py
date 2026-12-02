"""Exact certificate for Lemma 2 (Table 1) and the equi-area bookkeeping. Python 3 standard library only.

Checks, all in exact rational arithmetic:
 1. the 64 equi-area points of one four-simplex (52 real points x_{omega,+-1} and 12
    points gamma*p with gamma^2 = -3/5) are distinct and have H = (3,...,3);
 2. the Jacobian DH is nonsingular at all 64 points (Gaifullin's Lemma 2.5);
 3. the five orbit representatives of Table 1, their orbit sizes under permutations of
    the base vertices 0,1,2,3 together with the overall sign (12, 8, 6, 24, 12), and that
    these orbits with the two points +-1 exhaust the 64 points;
 4. the solution w of M(p) w = M(1) e_14 (M = DH/2): all ten equations are verified and
    the six base coordinates equal the values printed in Table 1, all nonzero;
 5. match counts at the equi-area value: 176 pairs agreeing on a whole tetrahedron
    and 1,072 pairs agreeing on one designated edge;
 6. the exceptional Euclidean pair of Section 6: H(q,1,1) = 4q - q^2 equals 15/4 at
    q = 3/2 and q = 5/2, and both assignments have positive definite Gram matrix.
Exit code 0 means every check passed. No `assert` is used, so the checks also run
under `python -O`.
"""
import sys
from fractions import Fraction
from itertools import combinations, permutations

EDGES = tuple(combinations(range(5), 2))
TRIANGLES = tuple(combinations(range(5), 3))
BASE = tuple(i for i, e in enumerate(EDGES) if e[1] < 4)
FAILED = []


def check(ok, label):
    print(("ok   " if ok else "FAIL ") + label)
    if not ok:
        FAILED.append(label)


def area_map(x):
    out = []
    for t in TRIANGLES:
        a, b, c = (x[EDGES.index(e)] for e in combinations(t, 2))
        out.append(2 * (a * b + b * c + c * a) - a * a - b * b - c * c)
    return out


def half_jacobian(x):
    rows = []
    for t in TRIANGLES:
        idx = [EDGES.index(e) for e in combinations(t, 2)]
        tot = sum(x[i] for i in idx)
        rows.append([Fraction(tot - 2 * x[j]) if j in idx else Fraction(0) for j in range(10)])
    return rows


def det(m):
    m = [row[:] for row in m]
    n, d = len(m), Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            m[r] = [a - f * b for a, b in zip(m[r], m[c])]
    return d


def solve(m, rhs):
    n = len(rhs)
    a = [list(row) + [Fraction(v)] for row, v in zip(m, rhs)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c] != 0)
        a[c], a[p] = a[p], a[c]
        a[c] = [v / a[c][c] for v in a[c]]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c]
                a[r] = [u - f * v for u, v in zip(a[r], a[c])]
    return [row[-1] for row in a]


def equi_area_points():
    """Return (kind, pattern): kind 'R' means the point is the pattern itself;
    kind 'I' means the point is gamma * pattern with gamma^2 = -3/5."""
    pts = []
    for n in range(3):
        for m in combinations(EDGES, n):
            if len({v for e in m for v in e}) < 2 * n:
                continue
            for s in (1, -1):
                pts.append(("R", tuple(s * (3 if e in m else 1) for e in EDGES)))
    for path in permutations(range(1, 5)):
        if path[0] > path[-1]:
            continue
        cyc = (0,) + path + (0,)
        ce = {tuple(sorted(p)) for p in zip(cyc, cyc[1:])}
        pts.append(("I", tuple(1 if e in ce else -1 for e in EDGES)))
    return pts


def base_orbit(kind, x):
    out = set()
    for perm in permutations(range(4)):
        order = perm + (4,)
        y = tuple(x[EDGES.index(tuple(sorted((order[i], order[j]))))] for i, j in EDGES)
        for s in (1, -1):
            out.add((kind, tuple(s * v for v in y)))
    return out


TABLE = (
    ("one base", "R", ((0, 1),), (6, 1, 1, 1, 1, -2), 9, 12),
    ("one apex", "R", ((0, 4),), (-2, 1, 1, 1, 1, -2), 9, 8),
    ("two base", "R", ((0, 1), (2, 3)), (6, 1, 1, 1, 1, 6), 9, 6),
    ("mixed", "R", ((0, 1), (2, 4)), (3, 2, -1, -1, 2, -1), 9, 24),
    ("cycle", "I", ((0, 1), (1, 2), (2, 3), (3, 4), (0, 4)), (-2, -3, -3, -7, -3, -2), 25, 12),
)


def main():
    pts = equi_area_points()
    check(len(pts) == 64 and len(set(pts)) == 64, "64 distinct equi-area points (52 real, 12 imaginary)")
    # For kind I the actual point is gamma*p, so H(gamma p) = gamma^2 H(p) = (-3/5) H(p).
    ok = all(area_map(p) == [3] * 10 if k == "R" else [Fraction(-3, 5) * v for v in area_map(p)] == [3] * 10
             for k, p in pts)
    check(ok, "H = (3,...,3) at all 64 points")
    # DH(gamma p) = gamma DH(p), so nonsingularity reduces to det DH(p) != 0.
    check(all(det(half_jacobian(p)) != 0 for _, p in pts), "DH nonsingular at all 64 points (Lemma 2.5)")

    rhs = [row[EDGES.index((1, 4))] for row in half_jacobian((1,) * 10)]
    covered = {("R", (1,) * 10), ("R", (-1,) * 10)}
    for name, kind, marked, num, den, count in TABLE:
        if kind == "R":
            p = tuple(3 if e in marked else 1 for e in EDGES)
        else:
            p = tuple(1 if e in marked else -1 for e in EDGES)
        w = solve(half_jacobian(p), rhs)
        M = half_jacobian(p)
        check([sum(a * b for a, b in zip(row, w)) for row in M] == rhs, f"{name}: all ten equations hold")
        got = tuple(w[i] for i in BASE)
        check(got == tuple(Fraction(v, den) for v in num), f"{name}: base coordinates {num}/{den}")
        check(all(v != 0 for v in got), f"{name}: every base coordinate nonzero")
        orb = base_orbit(kind, p)
        check(len(orb) == count, f"{name}: orbit size {count} (found {len(orb)})")
        check(orb <= set(pts), f"{name}: orbit lies in the fibre")
        covered |= orb
    check(covered == set(pts), "five orbits plus the points +-1 exhaust all 64 points")

    def key(item, idx):
        return item[0], tuple(item[1][i] for i in idx)
    tet = sum(key(a, BASE) == key(b, BASE) for a in pts for b in pts)
    edge = sum(key(a, (0,)) == key(b, (0,)) for a in pts for b in pts)
    check(tet == 176, f"176 pairs agree on a whole tetrahedron (found {tet})")
    check(edge == 1072, f"1,072 pairs agree on one designated edge (found {edge})")

    for q in (Fraction(3, 2), Fraction(5, 2)):
        x = [q if e == (0, 4) else Fraction(1) for e in EDGES]
        h = area_map(x)
        check(all(h[i] == (Fraction(15, 4) if 0 in t and 4 in t else 3) for i, t in enumerate(TRIANGLES)),
              f"q = {q}: triangles at edge 04 have H = 15/4, others 3")
        G = [[(x[EDGES.index((0, i))] + x[EDGES.index((0, j))] - (x[EDGES.index(tuple(sorted((i, j))))] if i != j else 0)) / 2
              for j in range(1, 5)] for i in range(1, 5)]
        minors = [det([r[:k] for r in G[:k]]) for k in range(1, 5)]
        check(all(m > 0 for m in minors), f"q = {q}: Gram matrix positive definite (leading minors {minors})")

    if FAILED:
        print("certificate: FAILED", FAILED)
        sys.exit(1)
    print("certificate: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
