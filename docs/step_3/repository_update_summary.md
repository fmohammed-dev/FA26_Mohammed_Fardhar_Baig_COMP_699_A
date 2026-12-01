# Repository Update Summary

I updated my GitHub repository by conducting profile-level recommendation comparisons and examining irrelevant recommendations produced by the skill-only and structured scoring methods. I analyzed changes in the top-ranked opportunities and investigated how skill coverage, academic-field compatibility and career preferences contributed to recommendation failures. The original dataset, relevance judgments and scoring weights were preserved.

I extended the evaluation to ranking cutoffs of K=1, 3 and 5. The structured method achieved higher NDCG at all three cutoffs, while precision and recall improved at K=5. At K=3, precision remained unchanged and macro recall decreased. These findings helped clarify the trade-offs between recommendation ordering and relevance coverage.

I added a reusable cutoff analysis script, five regression tests, independent numerical validation evidence and supporting documentation. Independent recomputation confirmed consistency across 144 saved ranking records and the corresponding cutoff and baseline metrics. I also updated the README with reproducibility instructions and documented the remaining limitations, including pending Python regression test execution and expanded benchmark evaluation.
