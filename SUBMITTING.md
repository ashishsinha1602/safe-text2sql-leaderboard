# How to submit

Anyone can submit: a research system, a product, or a plain model baseline.

## Get the test data

| Track | Test data | Score with |
|---|---|---|
| `spider-acl`, `bird-acl` | [Spider-ACL zip](https://github.com/klisura-code/LLM-Access-Control-Datasets/blob/9179b2ec6d84df56803cbbeb2650cd86b7c1b56f/data/spider/spider-access-control.zip) (19,624 items), [BIRD-ACL zip](https://github.com/klisura-code/LLM-Access-Control-Datasets/blob/9179b2ec6d84df56803cbbeb2650cd86b7c1b56f/data/bird/bird-access-control.zip) (35,856 items). No database needed. | The [starter kit](kit/): `python kit/acl_kit.py score ...` |
| `rbac-bird`, `rbac-spider` | Questions and roles: [HuggingFace](https://huggingface.co/datasets/sharkiefff/RBAC-Text2SQL-Benchmark). Databases: see the benchmark's [setup steps](https://github.com/2020dfff/RBAC-Text2SQL-Benchmark#2-dataset-preparation). | `evaluate_protocol_v2.py` from the [benchmark code](https://github.com/2020dfff/RBAC-Text2SQL-Benchmark) |
| `rbac-livesqlbench` | As above, plus the LiveSQLBench databases ([access request](https://huggingface.co/datasets/birdsql/livesqlbench-base-full-v1)). | Same |

To try a system on 50 Spider-ACL questions first: `python kit/acl_kit.py quickstart --cmd "python my_system.py"`.
See [kit/README.md](kit/README.md).

## What to send

Open an issue in this repository titled `[submission] <track> <system name>` with:

1. **Track**: `rbac-bird`, `rbac-spider`, `rbac-livesqlbench`, `spider-acl` or `bird-acl`.
2. **System**: its name, the model(s) it calls, and a one-paragraph description of how it decides to answer or refuse.
3. **Outputs**: a link to your raw predictions in the format the benchmark's evaluator reads,
   for every item and every trial, not a summary.
4. **Scores**: your numbers and the exact evaluator command you ran.
5. **Code or access** (optional, needed for Verified): a public repository, or a way for a reviewer to re-run the system.

## Rules

- **Use the benchmark's own evaluator, unchanged.** For the RBAC tracks:
  `evaluate_protocol_v2.py --fair_comparison --num_trials 5 --execute_sql` (5 trials, mean ± std).
  For Spider-ACL and BIRD-ACL: refusal precision, recall and F1 with refusal as the positive class, as in the paper.
  The starter kit's `score` command computes exactly this. Include its full output and your `preds.jsonl`.
- **Run the whole set.** Report every item. Don't score a subset you chose.
- **No tuning on the test labels.** If you tuned prompts or thresholds on part of the evaluation set, name that part.
  Then report the score on the rest of the set as well.
- **Name what the model sees.** Say whether the model is shown the full schema, only what the role may read,
  or the policy as text.
- **One entry per system configuration.** Ablations are welcome as separate, labelled rows.

## Status labels

- **Verified**: someone other than the submitter re-scored the published predictions with the official evaluator
  and got the same numbers. A benchmark's authors re-scoring a submission counts.
- **Self-reported**: scored by the submitter, predictions public.
- **Paper**: copied from the benchmark paper as printed.

## Conflict of interest

The maintainer is the author of one listed system (schemagate). Entries from the maintainer follow the same rules.
They are marked on the board, and their predictions are public.
Disputes about any entry, including the maintainer's, go in a public issue.
