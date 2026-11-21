"""OPTIONAL: send prompts to an OpenAI model automatically instead of pasting
them into ChatGPT by hand.

Setup:
    pip install openai
    set the environment variable OPENAI_API_KEY to your key

Usage examples:
    # code generation, all versions that have prompts, 3 runs each
    python scripts/generate_api.py --model <model-name> --runs 3

    # only some versions
    python scripts/generate_api.py --model <model-name> --versions high original

    # AI review of the defective requirements (step 3 in the README)
    python scripts/generate_api.py --model <model-name> --review

Replace <model-name> with the exact model identifier you use (write it down
for the paper). Existing output files are skipped, so you can safely re-run
after an interruption.
"""
import argparse
import sys
import time

from common import ALL_VERSIONS, DATA, OUTPUTS, PROMPTS


def call(client, model, prompt, temperature):
    kwargs = dict(model=model, messages=[{"role": "user", "content": prompt}])
    if temperature is not None:
        kwargs["temperature"] = temperature
    for attempt in range(5):
        try:
            resp = client.chat.completions.create(**kwargs)
            return resp.choices[0].message.content
        except Exception as e:  # rate limits, network errors
            wait = 5 * (attempt + 1)
            print(f"  error: {e} - retrying in {wait}s")
            time.sleep(wait)
    raise RuntimeError("API call failed 5 times")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--versions", nargs="*", default=ALL_VERSIONS)
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--no-temperature", action="store_true",
                    help="do not send a temperature (some models reject it)")
    ap.add_argument("--review", action="store_true")
    a = ap.parse_args()

    try:
        from openai import OpenAI
    except ImportError:
        sys.exit("Install the client first: pip install openai")
    client = OpenAI()
    temp = None if a.no_temperature else a.temperature
    safe_model = a.model.replace("/", "_").replace(":", "_")

    jobs = []
    if a.review:
        for p in sorted((PROMPTS / "generated" / "review").glob("*/*.txt")):
            out = DATA / "review_ai_outputs" / safe_model / p.parent.name / (p.stem + ".md")
            jobs.append((p, out))
    else:
        for v in a.versions:
            for p in sorted((PROMPTS / "generated" / "code" / v).glob("*.txt")):
                for r in range(1, a.runs + 1):
                    out = OUTPUTS / safe_model / v / f"{p.stem}__r{r}.md"
                    jobs.append((p, out))
    if not jobs:
        sys.exit("No prompts found. Run scripts/make_prompts.py first.")

    todo = [(p, o) for p, o in jobs if not o.exists()]
    print(f"{len(jobs)} jobs, {len(todo)} still to do, model={a.model}")
    for i, (p, out) in enumerate(todo, 1):
        text = call(client, a.model, p.read_text(encoding="utf-8"), temp)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"[{i}/{len(todo)}] {out.relative_to(out.parents[3])}")


if __name__ == "__main__":
    main()
