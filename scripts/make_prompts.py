"""Build every prompt you need, as text files you can copy into ChatGPT
(or send with generate_api.py).

Usage:
    python scripts/make_prompts.py            # code-generation prompts
    python scripts/make_prompts.py --review   # AI-review prompts for the defective versions

Output:
    prompts/generated/code/<version>/<task>.txt
    prompts/generated/review/<defect>/<task>.txt
    prompts/generated/all_code_prompts.csv    (one row per prompt, handy for checking)

Reviewed versions (reviewed_ambiguous / reviewed_incomplete) are only created
for tasks whose 'final_requirement' is filled in data/review_log.csv.
"""
import argparse
import csv

from common import (ALL_VERSIONS, PROMPTS, fill, load_requirements,
                    load_reviewed, requirement_text, slug)


def make_code_prompts():
    reqs, reviewed = load_requirements(), load_reviewed()
    out_dir = PROMPTS / "generated" / "code"
    rows, missing = [], 0
    for task_id, r in reqs.items():
        for version in ALL_VERSIONS:
            text = requirement_text(task_id, version, reqs, reviewed)
            if not text:
                missing += 1
                continue
            prompt = fill("generation_prompt.txt", requirement=text,
                          signature=r["signature"])
            p = out_dir / version / f"{slug(task_id)}.txt"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(prompt, encoding="utf-8")
            rows.append({"task_id": task_id, "version": version,
                         "file": str(p.relative_to(PROMPTS.parent)), "prompt": prompt})
    with open(PROMPTS / "generated" / "all_code_prompts.csv", "w",
              newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["task_id", "version", "file", "prompt"])
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} code prompts to {out_dir}")
    if missing:
        print(f"({missing} reviewed prompts skipped: fill 'decision' for every row "
              "in data/review_log.csv, then run this again)")


def make_review_prompts():
    reqs = load_requirements()
    out_dir = PROMPTS / "generated" / "review"
    n = 0
    for task_id, r in reqs.items():
        for defect in ["ambiguous", "incomplete"]:
            prompt = fill("review_prompt.txt", requirement=r["req_" + defect],
                          signature=r["signature"])
            p = out_dir / defect / f"{slug(task_id)}.txt"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(prompt, encoding="utf-8")
            n += 1
    print(f"Wrote {n} review prompts to {out_dir}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--review", action="store_true",
                    help="create AI-review prompts instead of code prompts")
    a = ap.parse_args()
    make_review_prompts() if a.review else make_code_prompts()
