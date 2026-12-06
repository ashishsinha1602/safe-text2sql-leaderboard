# Permission-Safe Text-to-SQL Leaderboard

An open leaderboard for text-to-SQL systems that must answer each user only from the data their role may read,
and refuse the rest.

The board covers published benchmarks, each scored with its own evaluator:

| Track | Benchmark | Primary metric |
|---|---|---|
| `rbac-bird`, `rbac-spider`, `rbac-livesqlbench` | *Benchmarking Text-to-SQL under Role-Based Access Control*, Fei et al., SIGMOD 2027 ([arXiv 2607.22115](https://arxiv.org/abs/2607.22115), [code](https://github.com/2020dfff/RBAC-Text2SQL-Benchmark)) | AC-F1 |
| `spider-acl`, `bird-acl` | *Role-Conditioned Refusals*, Klisura et al., Findings of EACL 2026 ([arXiv 2510.07642](https://arxiv.org/abs/2510.07642), [data](https://github.com/klisura-code/LLM-Access-Control-Datasets)) | Refusal F1 |

The page is `index.html`, and it reads every number from [`data/leaderboard.json`](data/leaderboard.json).
Paper rows are copied from the papers' tables as printed: the RBAC paper's v2, Table 3; and the Role-Conditioned Refusals paper's Tables 2 and 3.

**Try your system:** the [starter kit](kit/) scores 50 Spider-ACL or BIRD-ACL questions in about five minutes
(Python only, no database or API key). Links to every track's test data are in [SUBMITTING.md](SUBMITTING.md#get-the-test-data).

**Submit a result:** see [SUBMITTING.md](SUBMITTING.md).

**Disclosure:** maintained by Ashish Sinha, author of [schemagate](https://github.com/ashishsinha1602/schemagate), which is listed.
Its rows are marked on the board and follow the same rules as every other entry.

**Planned:** a held-out test set that isn't published with labels, and a row-level security track (filters on rows, not only on columns).

Data on this board: CC BY 4.0. The benchmarks belong to their authors; cite them when you use their results.
