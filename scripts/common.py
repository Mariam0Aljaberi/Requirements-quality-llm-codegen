"""Shared helpers for the requirements-quality study scripts."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PROMPTS = ROOT / "prompts"
OUTPUTS = ROOT / "outputs"
RESULTS = ROOT / "results"

BASE_VERSIONS = ["high", "original", "ambiguous", "incomplete"]
REVIEWED_VERSIONS = ["reviewed_ambiguous", "reviewed_incomplete"]
ALL_VERSIONS = BASE_VERSIONS + REVIEWED_VERSIONS


def slug(task_id: str) -> str:
    """'HumanEval/40' -> 'HumanEval_40' (safe as a file name)."""
    return task_id.replace("/", "_")


def unslug(name: str) -> str:
    """'HumanEval_40' -> 'HumanEval/40'."""
    head, _, num = name.rpartition("_")
    return f"{head}/{num}"


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_requirements():
    """Return {task_id: row} from data/requirements.csv."""
    return {r["task_id"]: r for r in read_csv(DATA / "requirements.csv")}


def load_reviewed():
    """Return {(task_id, 'reviewed_ambiguous'|'reviewed_incomplete'): requirement}
    from data/review_log.csv.

    Only rows with a decision are used:
      accept / edit -> the text in final_requirement
      reject        -> the original defective requirement (no change)
    Rows without a decision are skipped, and a warning is printed."""
    out, missing = {}, []
    path = DATA / "review_log.csv"
    if not path.exists():
        return out
    reqs = load_requirements()
    for r in read_csv(path):
        decision = (r.get("decision") or "").strip().lower()
        version = r["defect_version"].strip()
        key = (r["task_id"].strip(), "reviewed_" + version)
        if decision == "reject":
            out[key] = reqs[key[0]]["req_" + version]
        elif decision in ("accept", "edit"):
            text = (r.get("final_requirement") or "").strip()
            if text:
                out[key] = text
            else:
                missing.append(f"{key[0]} {version} (decision '{decision}' but final_requirement is empty)")
        else:
            missing.append(f"{key[0]} {version} (no decision)")
    if missing:
        print("WARNING - these review rows are not used yet:")
        for m in missing:
            print("   ", m)
    return out


def requirement_text(task_id, version, reqs=None, reviewed=None):
    reqs = reqs or load_requirements()
    if version in BASE_VERSIONS:
        return reqs[task_id]["req_" + version]
    reviewed = reviewed if reviewed is not None else load_reviewed()
    return reviewed.get((task_id, version))


def fill(template_name, **kw):
    text = (PROMPTS / template_name).read_text(encoding="utf-8")
    for k, v in kw.items():
        text = text.replace("{" + k + "}", v)
    return text
