# Graduate Career Opportunity Recommender

This project investigates transparent ranking of career opportunities for graduate-student profiles using structured attributes. The current implementation uses synthetic scenarios and fixed arithmetic rather than a trained model.

## Research question
For fixed synthetic graduate-student scenarios, does combining skill coverage, academic-field compatibility and stated career preferences improve Precision@3 and NDCG@3 over skill-only ranking?

Additional compatibility attributes may improve ordering in some cases, but improvement is not assumed across every profile or metric. The experiment measures diagnostic ranking behavior, not placement outcomes or real student utility.

## Completed milestone work

### Week 1 - Research foundation
- Created 6 fictional graduate profiles, 12 fictional opportunities and all 72 graded pairs.
- Recorded per-pair rationale and fixed input hashes before scoring.
- Executed 9 input-integrity checks and saved descriptive tables.
- Prepared `docs/step_2/week_1/research_foundation.pdf`.

### Week 2 - Method and baseline
- Implemented a skill-coverage reference and a fixed structured score: 0.60 skills + 0.25 academic field + 0.15 preferences.
- Used identical candidates, opportunity-ID tie-breaking, K=3 and fixed relevance grades for both methods.
- Executed 14 known-example method tests and 13 input/numerical checks; all passed.
- Saved score components, complete rankings, per-profile/macro metrics, failure cases and repeatability evidence.
- Prepared `docs/step_2/week_2/method_and_baseline.pdf`.

| Method | Macro Precision@3 | Macro NDCG@3 |
|---|---:|---:|
| Skill only | 0.833333 | 0.839573 |
| Structured score | 0.833333 | 0.939481 |

Average NDCG@3 improves by 0.099908 while Precision@3 is unchanged. S01 gains a relevant top-three result, whereas S02 loses one. S05 retains an irrelevant finance opportunity despite a domain mismatch. These failures and the author-defined nature of the labels limit any claim of general effectiveness.

## Reproduce the work
Use Python 3.12 with a dedicated environment. Run these separate commands from the repository root:
```bash
python -m pip install -r src/requirements.txt
python src/prepare_inputs.py
python src/run_foundation.py
python -m unittest discover -s src -p 'test_*.py' -v
python src/run_comparison.py
python src/build_reports.py
```
Alternatively open `src/career_opportunity_recommender.ipynb` from the root or src folder, select the environment containing these packages and run all cells. Jupyter/ipykernel can be installed separately for the notebook interface. The notebook includes the actual input construction and scoring/evaluation code, not only links to scripts.

No API credentials, live student records or external dataset downloads are required. Generation is deterministic and recreates the fixed input files. The comparison verifies their hashes; changing inputs requires an explicitly revised manifest and documented design change. Generated output files are overwritten on rerun. Repeated comparison runs produced identical ranking/metric CSVs.

## Repository structure
- `src/`: input generator, reusable method, two experiment entry points, tests, fixed protocol, executed notebook, dependencies and report generator.
- `data/synthetic/`: profile/opportunity JSON, relevance grades with rationales, and input manifest.
- `results/week_1/`: descriptive tables, validation checks and foundation execution record.
- `results/week_2/`: full scores/rankings, metrics, top-three cases, tests, plot and repeatability evidence.
- `docs/step_2/week_1/`: required foundation PDF and editable Markdown.
- `docs/step_2/week_2/`: required method/baseline PDF and editable Markdown.
- `docs/references/`: supplied bibliography and selected-paper record.

## Interpretation and next work
The data are author-constructed and the judgments are not independent. Although grades were specified before scoring, they share concepts with the scoring rule; apparent improvements may partly reflect scenario design. There is no train/test split, learned weight, parameter tuning or statistical superiority claim. Soft preferences are not eligibility guarantees or universal requirements.

The selected Jobindex paper concerns candidate recommendations for recruiters. It provides related context; this code neither reproduces that system nor measures recruiter interaction. Future work will expand scenarios, strengthen independent relevance judgments, separate development and evaluation before tuning, and examine hard versus soft constraints. The final combined submission remains pending.

## Maintenance: validation and readability
Input validation now rejects empty datasets, malformed collection fields, missing identifiers and invalid values with field-specific messages. Empty student skill lists remain supported. The matching method and experiment scripts use expanded statements, descriptive names and short function explanations; the notebook includes the same updated code.

The current suite contains 28 tests: the 14 original method tests and 14 input-validation regression tests. Both script entry points and the notebook completed successfully. All 11 existing result CSVs, including scores, rankings and metrics, were byte-identical to the original milestone outputs. The milestone reports retain their original experimental record.

## Week 3 preliminary evidence

The component-removal analysis compares the full structured score with the skill-only reference and two conditions that remove either academic-field compatibility or preferences. It measures how each term contributes to ranking on the existing benchmark.

Run `python src/run_week3_evidence.py` from the repository root to recreate the tables in `results/week_3/`. The script uses only the Python standard library. The notebook also includes a runnable Week 3 section with the recorded results and observations.

- [Preliminary evidence report](docs/step_2/week_3/preliminary_evidence.pdf)
- [Editable report](docs/step_2/week_3/preliminary_evidence.md)

## Step 3 ranking diagnostics

The frozen rankings are compared at K=1, 3 and 5. Structured NDCG is higher at all three cutoffs; precision and recall improve at K=5, while macro recall decreases at K=3. See [progress report](docs/step_3/progress_report.md) and [cutoff summary](results/step_3/cutoff_summary.csv). The new audit and regression tests are committed; Python execution remains pending.

### Cutoff validation review

Independent JavaScript recomputation verified 144 ranking records, 12 ranking groups, six cross-method label checks and all saved cutoff and baseline metric rows within 1e-8. Python execution remains pending. See [validation review](docs/step_3/validation_execution_review.md) and [validation evidence](results/step_3/cutoff_validation_review.csv).

## Expanded benchmark

The expanded diagnostic benchmark contains six additional fictional graduate profiles, twelve opportunities and 72 graded pairs with rationales. Structural validation confirmed complete unique pair coverage and valid grades. The separate manifest freezes input hashes and the original scoring protocol before evaluation. Independent relevance review, Python regression execution and expanded ranking experiments remain pending.

See [benchmark design](docs/step_3/expanded_benchmark_design.md) and [manifest](data/step_3_expanded/manifest.json).

## Final research evidence and closure

This section supersedes earlier pending-status notes. The expanded benchmark was evaluated independently in JavaScript using the original scoring rules and fixed weights. The reusable Python evaluator is available, but fresh Python execution and runtime fingerprint verification remain unconfirmed.

| Method | Expanded Precision@3 | Expanded NDCG@3 |
|---|---:|---:|
| Skill only | 0.944444 | 0.858621 |
| Structured | 0.944444 | 1.000000 |

Structured NDCG@3 improves for three profiles and ties for three. At K=5, macro precision increases from 0.800000 to 0.833333 and recall from 0.966667 to 1.000000. Perfect NDCG is relative to author-assigned synthetic judgments, not evidence of perfect real-world recommendations. Independent relevance review and development weight sensitivity remain incomplete.

## Research appendix references

- **A — Reproduction:** Run the original commands above and `python src/run_step3_expanded.py` from the repository root in a separate checkout. The expanded evaluator verifies input fingerprints and writes profile-level metrics. Fresh execution is pending.
- **B — Data:** `data/synthetic/` and `data/step_3_expanded/` contain profiles, opportunities, relevance judgments and manifests. Each contains six profiles, twelve opportunities and 72 graded pairs.
- **C — Configuration:** `src/protocol.json` and the expanded manifest document fixed weights, cutoffs and deterministic tie-breaking.
- **D — Results:** `results/week_2/`, `results/week_3/`, `results/step_3/` and [expanded independent metrics](results/step_3_expanded/independent_metrics.csv).
- **E — Validation:** Historical tests and validation records, plus [cutoff validation review](docs/step_3/validation_execution_review.md). Fresh Python regression execution remains pending.
- **F — Code:** `src/career_methods.py`, `src/run_comparison.py`, `src/run_week3_evidence.py`, and `src/run_step3_expanded.py`.
- **G — Milestones:** `docs/step_2/`, `docs/step_3/` and Git commit history.

See the [final repository summary](docs/step_3/repository_update_summary.md). Development is closed within the documented evidence scope; original results and weights are preserved.
