#!/usr/bin/env bash
# Single entry point for the Marquette analysis (the Utah replication has its own
# steps in external_replication/README.md).
#   ./run_all.sh          reproduce every reported number from the cached replicates
#   ./run_all.sh --full   also regenerate all Monte Carlo output (about 1 hour on 4 cores)
set -euo pipefail
cd "$(dirname "$0")"
PY=${PYTHON:-python}
$PY scripts/filter_raw.py data/RawData.csv          # verifies data/FilteredData.csv
$PY scripts/patterns.py data/FilteredData.csv       # counting-code equivalence test, observed counts
$PY scripts/test_nulls.py                           # null generators, inference helpers, driver vs cached replicates
if [[ "${1:-}" == "--full" ]]; then
  $PY scripts/rerun_nulls.py 50000 17
  $PY scripts/sim_validation.py
  $PY scripts/hcc_rule.py 50000 17
  $PY scripts/hcc_joint.py 50000 17
  $PY scripts/heterogeneity_benchmark.py
  $PY scripts/review_followups.py                   # all blocks incl. seed sensitivity, negative AR(1) power, preprocessing variants
fi
$PY scripts/postprocess.py                          # -> results/summary.json
$PY scripts/per_woman_hw.py                         # -> results/per_woman_hw.json (SI S6)
$PY scripts/directional_ordering.py                 # -> results/directional_ordering*.json (SI S7)
$PY -I scripts/independent_check.py                 # -> results/independent_check.json (SI S8)
if [[ "${1:-}" != "--full" ]]; then
  $PY scripts/review_followups.py a b c d e h i     # quick blocks -> results/review_followups.json
fi
$PY scripts/build_notebook.py
(cd notebooks && jupyter nbconvert --to notebook --execute --inplace analysis.ipynb)
$PY paper/figures/gen_consort_flow.py
$PY scripts/provenance.py                           # -> results/provenance.json (hashes, commit, versions)
