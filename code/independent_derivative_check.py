"""Independent SymPy check of the pair statement at first order, plus two algebraic identities.

Part A (written independently of certificate.py). Build the Heron map of one four-simplex
symbolically, enumerate its 64 equi-area points, and for two four-simplices sharing 2, 3
or 4 vertices compare all 64 x 64 = 4,096 branch pairs on the single shared edge 01.
At the equi-area value, record how many pairs give equal values on that edge. Then apply
one explicit global deformation (edge coefficients are distinct powers of 101) and keep
the pairs whose first-order terms also agree. The paper predicts exactly two survivors
for each overlap, the true pair and its simultaneous negative. The imaginary class
gamma*p (gamma^2 = -3/5) is handled through the pattern p: its derivative carries the
common factor 1/gamma, which cancels in comparisons inside that class, and the class
label keeps real and imaginary values apart.

Part B. (i) The 4-2 Pachner identity H(q, a, b) + (a - b)^2 = -q^2 + 2 (a + b) q.
(ii) The elimination used in Remark 4: for a five-simplex, two of the quadratics
H_{45i} determine x_45 linearly from the other edges.

Exit code 0 means every check passed; no `assert` is used.
"""
import sys
from itertools import combinations, permutations, product

from sympy import Matrix, expand, solve, symbols

FAILED = []


def check(ok, label):
    print(("ok   " if ok else "FAIL ") + label)
    if not ok:
        FAILED.append(label)


E = list(combinations(range(5), 2))
T = list(combinations(range(5), 3))
V = symbols("v0:10")
F = []
for a, b, c in T:
    x, y, z = [V[E.index(edge)] for edge in [(a, b), (a, c), (b, c)]]
    F.append(2 * (x * y + y * z + z * x) - x * x - y * y - z * z)
J = Matrix(F).jacobian(V)


def at(mat, val):
    return mat.xreplace(dict(zip(V, val)))


unitJ = at(J, (1,) * 10)
br = []
for n in range(3):
    for m in combinations(E, n):
        if len(set(sum(m, ()))) < 2 * n:
            continue
        for sign in (-1, 1):
            br.append(("R", tuple(sign * (3 if edge in m else 1) for edge in E)))
for path in permutations(range(1, 5)):
    if path[0] > path[-1]:
        continue
    cycle = (0,) + path + (0,)
    edges = {tuple(sorted((a, b))) for a, b in zip(cycle, cycle[1:])}
    br.append(("I", tuple(1 if e in edges else -1 for e in E)))
check(len(set(br)) == 64, "64 distinct equi-area branches")
rows = {b: list((at(J, b[1]).inv() * unitJ)[0, :]) for b in br}

for overlap in (2, 3, 4):
    left = list(range(5))
    right = list(range(overlap)) + list(range(5, 10 - overlap))
    edges = sorted({tuple(sorted((s[i], s[j]))) for s in (left, right) for i, j in E})
    weights = {e: 101 ** k for k, e in enumerate(edges)}

    def keys(s):
        delta = [weights[tuple(sorted((s[i], s[j])))] for i, j in E]
        return [(kind, p[0], sum(c * dt for c, dt in zip(rows[(kind, p)], delta))) for kind, p in br]

    l, r = keys(left), keys(right)
    before = sum(a[:2] == b[:2] for a, b in product(l, r))
    after = [(br[i], br[j]) for i, a in enumerate(l) for j, b in enumerate(r) if a == b]
    good = len(after) == 2 and all(a == b and len(set(a[1])) == 1 for a, b in after)
    print(overlap, "shared vertices:", before, "equal edge values at centre;", len(after), "with equal first derivatives.")
    check(before == 1072, f"{overlap} shared vertices: 1,072 equal values at the centre")
    check(good, f"{overlap} shared vertices: only the pairs (+1,+1) and (-1,-1) survive at first order")

q, a, b = symbols("q a b")
H = 2 * (q * a + a * b + b * q) - q * q - a * a - b * b
check(expand(H + (a - b) ** 2 - (-q ** 2 + 2 * (a + b) * q)) == 0, "Pachner identity H(q,a,b) + (a-b)^2 = -q^2 + 2(a+b)q")

x45, a2, b2, a3, b3, h2, h3 = symbols("x45 a2 b2 a3 b3 h2 h3")
e2 = 2 * (x45 * a2 + a2 * b2 + b2 * x45) - x45 ** 2 - a2 ** 2 - b2 ** 2 - h2
e3 = 2 * (x45 * a3 + a3 * b3 + b3 * x45) - x45 ** 2 - a3 ** 2 - b3 ** 2 - h3
lin = expand(e2 - e3)
check(lin.coeff(x45, 2) == 0 and expand(lin.coeff(x45, 1) - 2 * (a2 + b2 - a3 - b3)) == 0,
      "difference of two quadratics H_45i is linear in x45 with coefficient 2(S_2 - S_3)")

if FAILED:
    print("independent_derivative_check: FAILED", FAILED)
    sys.exit(1)
print("independent_derivative_check: ALL CHECKS PASSED")
