# SPDX-License-Identifier: MIT
"""Negative controls for the replay gate.

usage: negative_controls.py PACKAGE_ROOT WORK_DIR   (WORK_DIR must not exist)

1. Comparator controls: copies of results/ with one deliberate change each must be rejected by tools/compare_outputs.py:
   (a) a per-shared-edge match count in homotopy.json changed from 2 to 3;
   (b) the line "1,072 pairs agree on one designated edge" in certificate.txt changed to 1,073;
   (c) "2 with equal first derivatives" changed to "3 ..." in independent_derivative_check.txt;
   (d) a "min_false_gap" in homotopy.json doubled (beyond the relative tolerance 1e-3);
   (e) a "max_residual" in homotopy_check.txt raised to 1e-39 (above the threshold 1e-40).
   A copy in which only the environment fields ("python", "numpy", "mpmath") were changed and the separation and gap
   diagnostics were moved by a relative 1e-5 must be accepted.
2. Script control: code/certificate.py with the expected count 1072 replaced by 1073 must exit 1 under python -O.
Exit 0 if every control behaves as stated, 1 otherwise. No assert statements.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

root, work = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
work.mkdir(parents=True)
res = root / "results"
cmp_tool = root / "tools" / "compare_outputs.py"
py = sys.executable
bad = []


def copy(name):
    d = work / name
    shutil.copytree(res, d)
    return d


def compare(d):
    return subprocess.run([py, "-I", "-B", "-O", str(cmp_tool), str(res), str(d)], capture_output=True, text=True).returncode


def edit_text(p, old, new):
    s = p.read_text()
    if s.count(old) < 1:
        bad.append(f"control text not found in {p.name}: {old!r}")
        return
    p.write_text(s.replace(old, new, 1))


def edit_json(p, fn):
    d = json.loads(p.read_text())
    fn(d)
    p.write_text(json.dumps(d, indent=1, sort_keys=True))


d = copy("a")
edit_json(d / "homotopy.json", lambda o: o["records"][1]["per_shared_edge"]["01"].__setitem__("matches", 3))
d = copy("b")
edit_text(d / "certificate.txt", "1,072 pairs agree on one designated edge", "1,073 pairs agree on one designated edge")
d = copy("c")
edit_text(d / "independent_derivative_check.txt", "1072 equal edge values at centre; 2 with", "1072 equal edge values at centre; 3 with")
d = copy("d")
edit_json(d / "homotopy.json", lambda o: o["records"][1].__setitem__("min_false_gap", str(2 * float(o["records"][1]["min_false_gap"]))))
d = copy("e")
lines = (d / "homotopy_check.txt").read_text().splitlines()
rec = json.loads(lines[0]); rec["max_residual"] = "1e-39"; lines[0] = json.dumps(rec)
(d / "homotopy_check.txt").write_text("\n".join(lines) + "\n")
for x in "abcde":
    same_bytes = all((work / x / p.name).read_bytes() == p.read_bytes() for p in res.iterdir() if p.is_file())
    if same_bytes:
        bad.append(f"perturbation {x} did not change a file")
    elif compare(work / x) == 0:
        bad.append(f"comparator accepted perturbation {x}")
    else:
        print(f"perturbation {x}: rejected")

ENV = {"python": "9.9.9", "numpy": "9.9.9", "mpmath": "9.9.9"}
JIT = {"min_separation_left", "min_separation_right", "min_false_gap"}


def jitter(o):
    if isinstance(o, dict):
        return {k: (ENV[k] if k in ENV else repr(float(v) * (1 + 1e-5)) if k in JIT else jitter(v)) for k, v in o.items()}
    if isinstance(o, list):
        return [jitter(v) for v in o]
    return o


d = copy("ok")
(d / "homotopy.json").write_text(json.dumps(jitter(json.loads((d / "homotopy.json").read_text())), indent=1))
out = []
for line in (d / "homotopy_check.txt").read_text().splitlines():
    try:
        out.append(json.dumps(jitter(json.loads(line))))
    except ValueError:
        out.append(line)
(d / "homotopy_check.txt").write_text("\n".join(out) + "\n")
if compare(d) != 0:
    bad.append("comparator rejected an environment-only and within-tolerance change")
else:
    print("environment-only and within-tolerance change: accepted")

neg = work / "neg"
shutil.copytree(root / "code", neg / "code")
p = neg / "code" / "certificate.py"
s = p.read_text()
old = "check(edge == 1072,"
if s.count(old) != 1:
    bad.append("certificate.py control text not found")
else:
    p.write_text(s.replace(old, "check(edge == 1073,"))
    r = subprocess.run([py, "-I", "-B", "-O", "code/certificate.py"], cwd=neg, capture_output=True, text=True)
    (neg / "out.txt").write_text(r.stdout)
    if r.returncode != 1 or "certificate: FAILED" not in r.stdout:
        bad.append(f"certificate.py with a wrong expected count exited {r.returncode}")
    else:
        print("certificate.py with expected 1073: exit 1 under -O (certificate: FAILED)")

if bad:
    print("FAIL", "; ".join(bad))
    sys.exit(1)
print("PASS negative controls fired (5 rejected, within-tolerance accepted, wrong expected count exits 1)")
