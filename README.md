# Requirements quality and LLM-generated code

Replication package for a study of 15 HumanEval+ tasks. Each task is specified in four requirement versions, plus two versions produced after an AI-assisted review of the defective texts. Two models from the same family each answer every prompt three times. Answers are executed against the HumanEval+ tests.

This folder already contains the prompts, the model answers, the review log, and the result tables from the recorded run. Reproducing the tables does not need an API key. Generating new answers does.

## Recorded run

| Item | Value |
|---|---|
| Date | 21 November 2026 |
| Access | OpenAI API, `chat.completions` |
| MODEL_A | `gpt-4.1` |
| MODEL_B | `gpt-4.1-mini` |
| AI reviewer | `gpt-4.1` |
| Temperature | 0.0 (accepted by both models; `--no-temperature` was not used) |
| Human reviewer | Mariam ALJ, in `data/review_log.csv` |
| Answers | 15 tasks × 6 versions × 2 models × 3 runs = 540 |
| Tests | HumanEval+ via EvalPlus 0.3.1 (release v0.1.10) |

The same record is in `notes_models.txt`. Model replies in `outputs/` were saved as returned and were not edited.

The reviewer decided the eight rows for HumanEval/40, HumanEval/66, HumanEval/67, and HumanEval/75 (ambiguous and incomplete). The other 22 review rows were completed by an assistant from the defective requirement and the AI review only. The high-quality and original requirements were not opened for those 22 rows. `minutes_spent` was left blank.

## Requirement versions

| Version | Meaning |
|---|---|
| `high` | Complete, unambiguous requirement, written with "shall" statements |
| `original` | HumanEval+ description with the input/output examples removed |
| `ambiguous` | The high version with one phrase made ambiguous |
| `incomplete` | The high version with one needed piece of information removed |
| `reviewed_ambiguous` | Ambiguous text after the review decision in `data/review_log.csv` |
| `reviewed_incomplete` | Incomplete text after that same review |

## Layout

```
data/requirements.csv          15 tasks and the four authored requirement texts
data/review_log.csv            review decisions and the approved requirement text
data/review_ai_outputs/        replies of the AI reviewer (gpt-4.1)
prompts/generation_prompt.txt  code-generation prompt, shared by every version
prompts/review_prompt.txt      AI-review prompt
prompts/generated/             prompts sent to the models
outputs/<model>/<version>/    model answers, named <task>__r<run>.md
results/results.csv            one test row per answer (540 rows)
results/summary_by_version.csv pass@1, test pass rate, assumption rate
results/comparisons.csv        paired comparisons and Wilcoxon tests
results/recovery.csv           how far review closed the gap back to `high`
results/pass_rate_chart.png    pass@1 figure
results/summary.md             the tables in one file
scripts/                       prompt builder, generator, tests, analysis
```

An answer file looks like `outputs/gpt-4.1/ambiguous/HumanEval_40__r1.md`.

## Reproduce the tables

Python 3.11 or newer. From this folder:

```bash
python -m pip install -r requirements.txt
python scripts/run_tests.py
python scripts/analyze.py
```

`run_tests.py` should finish with `Saved 540 rows`. The first run downloads HumanEval+ from the EvalPlus release (about 1 MB, once). Each answer is checked against the benchmark reference on the HumanEval+ inputs. Generated code runs in a separate process on your own machine.

`analyze.py` rewrites the files in `results/`. Pass@1 is the share of answers that pass every test. Several runs of the same task are averaged before the paired tests. With 15 tasks the Wilcoxon p-values are exploratory. Holm adjustment is applied separately to the RQ1+RQ2 comparisons and to the RQ3 comparisons. The recovery ratio is `(pass@1 reviewed − pass@1 defective) / (pass@1 high − pass@1 defective)`.

## Generate answers again

Set a key for the current terminal only. Do not commit the key.

```bash
# Windows
set OPENAI_API_KEY=sk-...

# macOS or Linux
export OPENAI_API_KEY=sk-...
```

```bash
python scripts/make_prompts.py
python scripts/generate_api.py --model gpt-4.1 --versions high original ambiguous incomplete reviewed_ambiguous reviewed_incomplete --runs 3
python scripts/generate_api.py --model gpt-4.1-mini --versions high original ambiguous incomplete reviewed_ambiguous reviewed_incomplete --runs 3
python scripts/run_tests.py
python scripts/analyze.py
```

`make_prompts.py` should print `Wrote 90 code prompts` and no `not used yet` warning. Existing answer files are skipped, so a rerun continues where it stopped. If a model rejects `temperature`, add `--no-temperature` and record that in `notes_models.txt`.

To rebuild only the review prompts and the AI reviews:

```bash
python scripts/make_prompts.py --review
python scripts/generate_api.py --model gpt-4.1 --review
```

## Review log

`data/review_log.csv` has one row per defective requirement. `decision` is `accept`, `edit`, or `reject`. `final_requirement` is the text approved for the reviewed code prompts. A `reject` decision keeps the defective text. Rows with no decision are not used, and `make_prompts.py` warns about them.

## Test row

| Column | Meaning |
|---|---|
| `status` | `pass`, `fail`, `error`, `timeout`, or `no_code` |
| `passed_all` | 1 only when every test passes |
| `tests_passed`, `tests_total`, `test_pass_rate` | partial correctness |
| `n_assumptions` | number of `# ASSUMPTION:` comments in the answer |
| `first_error` | first failing input, for qualitative examples |
