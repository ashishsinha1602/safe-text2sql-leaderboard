# How to submit

Anyone can submit: a research system, a product, or a plain model baseline.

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
