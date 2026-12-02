# SPDX-License-Identifier: MIT
"""Compare recorded outputs with a fresh run.

usage: compare_outputs.py RECORDED_RESULTS_DIR FRESH_RESULTS_DIR

Policy (also in README.md, ENVIRONMENT.txt and REPLAY_RECEIPT.md):
- certificate.txt and independent_derivative_check.txt (exact rational and SymPy checks): byte-identical.
- homotopy.json and homotopy_check.txt (numerical homotopy check): parsed as JSON (homotopy_check.txt line by line;
  lines that are not JSON must be identical). The interpreter/environment fields "python", "numpy" and "mpmath" are
  removed. The float diagnostics are compared with a declared tolerance, because their last digits depend on the
  platform's floating-point path tracking:
    "max_residual": both values must be below 1e-40 (the script's own acceptance threshold);
    "min_separation_left", "min_separation_right", "min_false_gap": relative difference at most 1e-3.
  Everything else (cases, failures, seeds, kinds, numbers of shared vertices, pairs_total, real and positive solution
  counts, and every per-shared-edge match count) must be equal exactly.
- interpreter.txt records the environment of the recorded run and is not compared.
Exit 0 if every recorded file matches, 1 otherwise. Uses no assert statements, so it is valid under python -O.
"""
import json
import sys
from pathlib import Path

DROP = {"python", "numpy", "mpmath"}
REL = {"min_separation_left", "min_separation_right", "min_false_gap"}
RESIDUAL_MAX = 1e-40
REL_TOL = 1e-3
SKIP = {"interpreter.txt"}
NUMERIC = {"homotopy.json", "homotopy_check.txt"}


def same(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        ka = {k for k in a if k not in DROP}
        kb = {k for k in b if k not in DROP}
        if ka != kb:
            return [f"{path}: keys differ {sorted(ka ^ kb)}"]
        out = []
        for k in sorted(ka):
            if k == "max_residual":
                if not (float(a[k]) < RESIDUAL_MAX and float(b[k]) < RESIDUAL_MAX):
                    out.append(f"{path}/{k}: residual {a[k]} / {b[k]} not below {RESIDUAL_MAX}")
            elif k in REL:
                x, y = float(a[k]), float(b[k])
                if abs(x - y) > REL_TOL * max(abs(x), abs(y)):
                    out.append(f"{path}/{k}: {a[k]} vs {b[k]} beyond relative tolerance {REL_TOL}")
            else:
                out += same(a[k], b[k], f"{path}/{k}")
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [f"{path}: lengths differ"]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += same(x, y, f"{path}[{i}]")
        return out
    return [] if (type(a) is type(b) and a == b) else [f"{path}: {a!r} vs {b!r}"]


def lines(p):
    out = []
    for line in p.read_text().splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            out.append(line)
    return out


def compare(rec, new):
    if rec.name == "homotopy.json":
        return same(json.loads(rec.read_text()), json.loads(new.read_text()))
    if rec.name == "homotopy_check.txt":
        return same(lines(rec), lines(new))
    return [] if rec.read_bytes() == new.read_bytes() else ["bytes differ"]


def main():
    rec, new = Path(sys.argv[1]), Path(sys.argv[2])
    names = sorted(p.name for p in rec.iterdir() if p.is_file() and p.name not in SKIP)
    bad = []
    for n in names:
        q = new / n
        if not q.is_file():
            bad.append(f"{n}: missing in fresh run")
            continue
        try:
            diffs = compare(rec / n, q)
        except ValueError as e:
            diffs = [f"unreadable ({e})"]
        print(f"{n}: {'equal under the policy' if not diffs else 'DIFFERS ' + '; '.join(diffs[:5])}")
        if diffs:
            bad.append(f"{n}: differs")
    if bad:
        print("FAIL", "; ".join(bad))
        sys.exit(1)
    print(f"PASS {len(names)} files equal under the policy")


if __name__ == "__main__":
    main()
