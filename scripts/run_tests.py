"""Run every generated solution against the HumanEval+ tests.

Expected layout of outputs (one file per model answer, paste the WHOLE answer,
the script extracts the code itself):

    outputs/<model>/<version>/<task>__r<run>.md
    e.g. outputs/gpt-model-A/ambiguous/HumanEval_40__r1.md

<version> is one of: high, original, ambiguous, incomplete,
                     reviewed_ambiguous, reviewed_incomplete
.md, .txt and .py files are all accepted. If you do only one run, still name
the file ...__r1.md.

Usage:
    python scripts/run_tests.py
    python scripts/run_tests.py --model gpt-model-A     # only one model folder

Output: results/results.csv (one row per answer file)

How a solution is judged: for every HumanEval+ test input (usually ~1,000 per
task) the expected output is computed with the benchmark's reference solution
and compared with the generated function's output. 'passed_all' = 1 only if
every test passes. Each solution runs in a separate Python process with a time
limit, but it is still untrusted code: run this on your own machine or a VM,
never on a shared server.
"""
import argparse
import csv
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from common import ALL_VERSIONS, OUTPUTS, RESULTS, load_requirements, unslug

HARNESS = r'''
import copy, json, signal, sys
data = json.load(open(sys.argv[1], encoding="utf-8"))
res = {"tests_total": 0, "tests_passed": 0, "first_error": ""}
def out():
    print("__RESULT__" + json.dumps(res))
use_alarm = hasattr(signal, "SIGALRM")
class TO(Exception): pass
def handler(*_): raise TO()
if use_alarm: signal.signal(signal.SIGALRM, handler)
ref_ns, cand_ns = {}, {}
exec(data["reference"], ref_ns)
ref = ref_ns[data["entry_point"]]
try:
    exec(data["candidate"], cand_ns)
    cand = cand_ns[data["entry_point"]]
except Exception as e:
    res["first_error"] = "load: " + type(e).__name__ + ": " + str(e)[:200]
    res["tests_total"] = len(data["inputs"])
    out(); sys.exit(0)
n_timeouts = 0
for inp in data["inputs"]:
    if n_timeouts >= 3:   # stop early: the function is clearly hanging
        try: ref(*copy.deepcopy(inp)); res["tests_total"] += 1
        except Exception: pass
        continue
    try:
        expected = ref(*copy.deepcopy(inp))
    except Exception:
        continue   # input outside the task's valid domain; EvalPlus skips these too
    res["tests_total"] += 1
    try:
        if use_alarm: signal.alarm(3)
        got = cand(*copy.deepcopy(inp))
        if use_alarm: signal.alarm(0)
        if got == expected:
            res["tests_passed"] += 1
        elif not res["first_error"]:
            res["first_error"] = "wrong output for input %r: expected %r, got %r" % (inp, expected, got)
    except TO:
        n_timeouts += 1
        if not res["first_error"]: res["first_error"] = "timeout on input %r" % (inp,)
    except Exception as e:
        if use_alarm: signal.alarm(0)
        if not res["first_error"]:
            res["first_error"] = "%s: %s (input %r)" % (type(e).__name__, str(e)[:150], inp)
out()
'''

CODE_BLOCK = re.compile(r"```(?:python|py|Python)?[ \t]*\n(.*?)```", re.S)
ASSUMPTION = re.compile(r"#\s*ASSUMPTION", re.I)


def extract_code(text, entry_point):
    """Return the code block that defines the function (or None)."""
    blocks = CODE_BLOCK.findall(text)
    for b in blocks:
        if re.search(rf"def\s+{re.escape(entry_point)}\s*\(", b):
            return b
    if re.search(rf"def\s+{re.escape(entry_point)}\s*\(", text) and not blocks:
        return text  # answer is plain code without fences
    return None


def load_tasks():
    try:
        from evalplus.data import get_human_eval_plus
    except ImportError:
        sys.exit("Install EvalPlus first: pip install evalplus")
    return get_human_eval_plus()


def run_one(code, task, timeout):
    payload = {
        "entry_point": task["entry_point"],
        "reference": task["prompt"] + task["canonical_solution"],
        "candidate": "from typing import *\n" + code,
        "inputs": task["base_input"] + task["plus_input"],
    }
    with tempfile.TemporaryDirectory() as tmp:
        jp, hp = Path(tmp) / "task.json", Path(tmp) / "harness.py"
        jp.write_text(json.dumps(payload), encoding="utf-8")
        hp.write_text(HARNESS, encoding="utf-8")
        try:
            p = subprocess.run([sys.executable, str(hp), str(jp)], cwd=tmp,
                               capture_output=True, text=True, timeout=timeout,
                               stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return {"status": "timeout", "tests_passed": 0, "tests_total": len(payload["inputs"]),
                    "first_error": f"whole run exceeded {timeout}s"}
    m = re.search(r"__RESULT__(\{.*\})", p.stdout)
    if not m:
        return {"status": "error", "tests_passed": 0, "tests_total": len(payload["inputs"]),
                "first_error": (p.stderr or "no output")[-300:]}
    r = json.loads(m.group(1))
    r["status"] = "pass" if r["tests_total"] and r["tests_passed"] == r["tests_total"] else "fail"
    if r["first_error"].startswith("load:"):
        r["status"] = "error"
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", help="only test this model folder")
    ap.add_argument("--timeout", type=int, default=120, help="seconds per solution")
    a = ap.parse_args()

    tasks = load_tasks()
    reqs = load_requirements()
    files = sorted(f for f in OUTPUTS.glob("*/*/*") if f.suffix in (".md", ".txt", ".py"))
    if a.model:
        files = [f for f in files if f.parts[-3] == a.model]
    if not files:
        sys.exit("No answer files found under outputs/<model>/<version>/. See the README.")

    rows = []
    for i, f in enumerate(files, 1):
        model, version = f.parts[-3], f.parts[-2]
        stem = f.stem
        name, _, run = stem.partition("__r")
        task_id = unslug(name)
        if version not in ALL_VERSIONS or task_id not in reqs:
            print(f"skipping {f} (unknown version or task)")
            continue
        task = tasks[task_id]
        text = f.read_text(encoding="utf-8", errors="replace")
        n_assume = len(ASSUMPTION.findall(text))
        code = extract_code(text, task["entry_point"])
        if code is None:
            r = {"status": "no_code", "tests_passed": 0, "tests_total": 0,
                 "first_error": "no function definition found (model may have asked a question)"}
        else:
            r = run_one(code, task, a.timeout)
        tpr = r["tests_passed"] / r["tests_total"] if r["tests_total"] else 0.0
        rows.append({"model": model, "version": version, "task_id": task_id,
                     "run": run or "1", "status": r["status"],
                     "passed_all": int(r["status"] == "pass"),
                     "tests_passed": r["tests_passed"], "tests_total": r["tests_total"],
                     "test_pass_rate": round(tpr, 4), "n_assumptions": n_assume,
                     "first_error": r["first_error"][:300],
                     "file": str(f.relative_to(OUTPUTS.parent))})
        print(f"[{i}/{len(files)}] {model:>18} {version:>19} {task_id:>14} -> "
              f"{r['status']} ({r['tests_passed']}/{r['tests_total']})")

    RESULTS.mkdir(exist_ok=True)
    out = RESULTS / "results.csv"
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"\nSaved {len(rows)} rows to {out}")


if __name__ == "__main__":
    main()
