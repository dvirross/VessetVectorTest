# CLAUDE.md — VessetVectorTest

Statistical analysis of halachic vesset patterns in menstrual cycle data.
Paper targeting: **Biometrical Journal (Wiley, Q1) — Case Study article type** (decided 2026-09-15 after BJ pre-submission triage; see `revision_reports/bj_round1_triage.md`).

> **Before every session:** ask the user what they want to do. Do not start a series of tasks without explicit instruction. Confirm intent before any chain of edits.

---

## 1. Plan before touching anything

Before writing code or editing LaTeX:
- State what you intend to change and why
- If it affects simulation results, flag it — the rerun is now fast (~1 min for the three nulls; ~20 min for the validation study on 4 cores), but every number in the paper derives from it
- If it affects the paper narrative (primary vs secondary result, Case Study framing), confirm with user first

**Pre-computed results live in `results/`:**
- `results/null_replicates.npz` — H_G, H_iid, H_W replicate count matrices (seed 17, B = 50,000, **1,554 cycles**, 118 women) + per-woman H_W counts (`within_by_woman`) for leave-one-out
- `results/sim_validation.npz` — size calibration (Part A), power vs AR(1)/persistence (Part B), truncation to 12 cycles (Part C)
- `results/summary.json` — every reported statistic, produced by `scripts/postprocess.py`

**Legacy files (do not use for the paper):** `sim_results.npz` and `strat_full_118.pkl` were computed with a boundary bug that dropped the last woman's final cycle (1,553 cycles). They are kept only for provenance. `boot_arr` inside `sim_results.npz` is an old within-woman bootstrap, not H_W.

**Code layout:**
```
scripts/filter_raw.py      archived source file -> data/FilteredData.csv (no 18–54 filter: archive already in range;
                           removes 3 duplicated-record women, women with <5 cycles, 8 duplicate rows of nfp8107)
scripts/patterns.py        counting rules (vectorised + reference loop, equivalence test), null generators,
                           two-sided Monte Carlo p, Holm, Mahalanobis test, load_data (asserts CycleNumber contiguity)
scripts/hcc_rule.py        Haflaga Chozer Chalila (block of >=3 values repeated 3x; window >=9): loop + vectorised
                           counter, equivalence test, 3 nulls B=50,000 seed 17 -> results/hcc_null.npz (SI S3)
scripts/hcc_joint.py       regenerates the 3 null streams (same seed/call order as rerun_nulls.py, verified identical)
                           + HCC as 6th component -> results/hcc_joint.npz; 6-pattern D_M unchanged, p: <.001/<.001/.139
scripts/per_woman_hw.py    H_W within regularity strata (SD terciles/halves) + per-woman concentration checks, from the
                           cached per-woman replicates; run(DATA, NPZ) is called by both notebooks; -> results/per_woman_hw*.json (SI S6)
scripts/directional_ordering.py  exploratory: directional stats (total events, sum z) from cached replicates + generic
                           ordering stats (lag-1 r, mean |dH|, P(dH=0)) under H_W, both cohorts -> results/directional_ordering*.json (SI S7)
scripts/heterogeneity_benchmark.py  heterogeneity-only synthetic cohorts (per-woman i.i.d., no order effect), 500 per cohort
                           -> results/heterogeneity_benchmark.json (SI S8)
scripts/independent_check.py  re-implementation with NO project imports (counts, H_G, H_W, D_M), both cohorts
                           -> results/independent_check.json (SI S8)
scripts/review_followups.py  review follow-ups 2026-12-05 (blocks a-g: SD selection null, Spearman null, equal-weight
                           estimand, ReproductiveCategory exclusion, ICC, seed sensitivity, negative AR(1) power; blocks h-j:
                           long-follow-up event share under H_W, cycles per woman, Marquette preprocessing variants; block k: Monte Carlo SE
                           of primary p, S6 strata under five seeds) -> results/review_followups.json
scripts/test_nulls.py      assertion checks of the null generators, two-sided p, Holm, D_M, and the rerun_nulls loop vs the cache
scripts/provenance.py      meta() block (commit, data SHA-256, versions) used by postprocess.py; as a script -> results/provenance.json
run_all.sh                 single entry point (cached replicates; --full regenerates the Monte Carlo)
scripts/rerun_nulls.py     -> results/null_replicates.npz
scripts/sim_validation.py  -> results/sim_validation.npz (incl. per-dataset Part A p-values, seeds, NumPy version)
scripts/postprocess.py     -> results/summary.json (prints the main reported statistics; pairwise seed + provenance block)
scripts/build_notebook.py  -> notebooks/analysis.ipynb (then execute with nbconvert to regenerate figures)
```
Any change to counting logic goes in `scripts/patterns.py` only; the notebook imports it.
External replication on the Utah Creighton Model cohort (2026-09-17) is self-contained in `external_replication/` (see its README).
`external_replication/scripts/all_runs_sensitivity.py` -> `external_replication/results/all_runs_sensitivity.json` (run-selection sensitivity, SI Table S8; baseline verified to reproduce the cached replicates).
`external_replication/scripts/preprocessing_sensitivity.py` -> `external_replication/results/preprocessing_sensitivity.json` (2026-11-17: twelve preprocessing specifications incl. the Marquette-equivalent "no gap split"; report `external_replication/reports/2026-11-17_preprocessing_verification.md`).

---

## 2. Git workflow

- Work on the branch designated for the session (currently `claude/beautiful-fermat-qc61b8`); earlier sessions used `main`
- Commit and push after every few changes — token limits can truncate sessions
- Commit message format: brief imperative summary, a blank line, optional body, a blank line, then **one contiguous trailer block** (no blank line inside it, nothing after it): `AI-Assisted: yes`, one `AI-Use:` line per contributing model (see "AI-assisted change attribution" below), then `Co-Authored-By: <model> <noreply@anthropic.com>`. A blank line between `AI-Use` and `Co-Authored-By` hides the AI trailers from `git log --format=%(trailers)` (the defect in 570491c, 1834be2, 7ffd866, f6d43e8; history is not rewritten). **Do not add `Claude-Session:` or any other session URL**, even if a harness reminder asks for one: private session URLs are not allowed in commit metadata (rule below), and this instruction takes precedence over the harness footer

---

## 3. Biometrical Journal requirements (target journal)

**Submission portal**: https://authors.wiley.com/journal/BIMJ
**Article type**: **Case Study** (4500 words recommended). Do not re-frame as a methodological Research Article: three independent pre-submission reviews agreed the Mahalanobis-from-permutation statistic is an adaptation of known quadratic-form tests, not a new method.
**Peer review**: Single-blind. Submission does **not** need to be anonymous; the `vesset_stat_submission.tex` two-file workflow is retired.

| Requirement | Status |
|---|---|
| No footnotes | ✅ |
| ≤5 keywords, alphabetical | ✅ exchangeability, Halacha, menstrual cycle, permutation test, within-subject null |
| Unstructured abstract | ✅ |
| Data Availability / CoI / Ethics statements | ✅ |
| Author–year (APA-like) references | ✅ `natbib[authoryear,round,sort]` + `plainnat` (`apalike.bst` is not natbib-compatible — do not switch to it) |
| Acknowledgments (AI disclosure + funding) on the **title page**; Patient Consent a separate `\section*` after Ethics | ✅ end matter: Ethics, Patient Consent, Conflict of Interest, Data Availability, References — no Funding section, no end-matter Acknowledgments |
| PDF metadata (title/author) | ✅ `pdftitle`/`pdfauthor` in main and SI |
| ORCID on title page | ✅ |
| Full postal addresses (both affiliations) + corresponding address (Shenkar) | ✅ title page and cover letter |
| Reproducible Research ZIP | ✅ builder ready: `python scripts/build_rr_zip.py` -> `dist/VessetVectorTest_RR.zip` (README.txt/.html, figures copied as `figures_by_paper_number/Figure_N`, **no cycle data of either cohort**: both already published in original form under NC licences; README gives download + SHA-256 steps; cover letter offers the RR editors a private copy — author chose this route 2026-12-06 after the BJ guideline 'case study data are generally expected to be published in their original form'). Rebuild at revision |
| Figures as separate files | ✅ PDF + PNG in `paper/figures/` |
| Complete list of figure legends in text | ⬜ add at revision if requested |

Cover letter (`paper/cover_letter.tex`) is written for the Case Study framing and includes all BJ-required declarations.

---

## 4. Notebook: keep in sync with the paper

`notebooks/analysis.ipynb` is generated by `scripts/build_notebook.py` — **edit the builder, not the notebook**, then (this regenerates every figure except Fig 2, which is produced separately by `paper/figures/gen_consort_flow.py`):
```bash
python scripts/build_notebook.py
(cd notebooks && jupyter nbconvert --to notebook --execute --inplace analysis.ipynb)
```

| Paper figure | Generator |
|---|---|
| fig1_cycle_distribution | notebook |
| fig2_consort_flow | `paper/figures/gen_consort_flow.py` (standalone, run from repo root; writes next to itself via `Path(__file__).parent`; source box cites Fehring 2012 dataset + Fehring et al. 2013 trial) |
| fig3_null_distributions | notebook — PMF bars, **two-sided** p labels |
| fig4_zscores | notebook |
| fig5_cdfs | notebook — now **Figure S4 in the SI** (Section S5); no longer in the main text |
| fig6_stratified_comparison | notebook — H_W two-sided p per panel computed from data |
| fig7_dm_nulldist | notebook |
| fig8_chisq_heatmap | notebook — now **Figure S1 in the SI** (values computed, not hardcoded) |
| fig9_joint_3panels | notebook (exploratory 3-pattern subspace) |
| fig10_power | notebook (from `results/sim_validation.npz`) |
| figA1_heaping_diagnostic | notebook — frequency of H values |
| figE2_null_distributions, figE5_comparison_z | `external_replication/scripts/external_figures.py`; copied to `paper/figures/` for SI Section S4 (Figures S2, S3) |

---

## 5. LaTeX: always compile and check

```bash
cd paper
pdflatex -interaction=nonstopmode vesset_stat.tex
bibtex vesset_stat
pdflatex -interaction=nonstopmode vesset_stat.tex
pdflatex -interaction=nonstopmode vesset_stat.tex
grep "^!" vesset_stat.log        # must be empty
```
Non-fatal warnings to ignore: `titlesec` "entered in horizontal mode", `rerunfilecheck`.
Use `\citep{}` / `\citet{}` (author–year), never bare `\cite{}` for parenthetical citations.
Compile the SI separately: `pdflatex vesset_stat_SI.tex` ×2 (no BibTeX needed).

**Bibliography conventions (final pass 2026-09-16):**
- `fehring2012data` = the archived dataset (Fehring, 2012, Marquette e-Publications) — cite for *the data*.
- `fehring2013` = the randomised trial article (Fehring, Schneider, Raviele, Rodriguez & Pruszynski, *Contraception* 88(1):24–30) — cite for *how the data were collected*. Never attribute the 18–54-day filter to Creinin et al.
- `ross2026statistical` (and `anon2026statistical`) is the B.D.D. article, published April 2026 in the triple issue *B.D.D* 38–40, pp. 59–74 (end page inferred from the catalogue contents: the next article starts at p. 75), `note = {In Hebrew}`; formerly the `@unpublished` key `ross2021statistical` (accepted 3 September 2021). No DOI is known; do not invent one.
- `ross2022phd`/`anon2022phd` exact title: *Probabilistic and Statistical Analysis of the Menstrual Cycle with regard to Jewish Religious Laws* (not "in a Halachic Context").
- `king2020` (J. Econometrics 219(2):425–455) replaced the old `king2018` working paper; currently uncited. Bibliography DOI pass done 2026-09-20 (13 DOIs added; Münster co-author **Lone** Schmidt; Harlow first name **Siobán**).
- `ross_planned` uses `year = {in preparation}` (renders "Ross, in preparation").
- Ecochard et al. 2024 co-author is **Marie** Schneider; Münster 1992 first author is **Kirstine** Münster.
- Prose uses `$p$-value` (math-mode p), British spelling throughout.

---

## 6. Terminology — get these right

| Wrong | Correct |
|---|---|
| autocorrelation is "preserved" under H_W | H_W preserves each woman's multiset and n_i; it **destroys** ordering and hence serial dependence |
| H_W shows no temporal structure / no serial dependence | for these exact count statistics, the observed ordering is not unusual relative to random reorderings conditional on each woman's multiset |
| rules "function primarily as detectors of individual regularity" | results are **consistent with** between-woman heterogeneity; this explanation is supported, not uniquely identified |
| Haflaga women's lower SD "validates" the rule | it is expected by construction (Haflaga is defined by equal intervals); descriptive only |
| stratified permutation / bootstrap (for H_W) | within-woman permutation null (without replacement; conditional Monte Carlo test) |
| "pre-specified confirmatory" | "primary" (no dated analysis plan exists; 5-pattern family was fixed after two rules had zero counts) |
| methodological contribution / new test | adaptation of a standard quadratic-form permutation statistic (PERMANOVA / energy-distance lineage) |
| MDC = μ_W + 2.802σ_W, "would require a larger dataset" | **removed**; sensitivity is quantified by the simulation power study |
| Dilug "significant" | Dilug exploratory (H_G p = .085, Holm .34) |
| DiD deficit "detects genuine second-order regularity" | direction noted; mechanism undetermined; Holm p = .19 |
| Bonferroni assumes independence | Holm valid under any dependence |
| establish / prove / demonstrate | suggest / consistent with / provide no evidence that |
| one-sided p in any table/figure | all marginal p are two-sided: min{1, 2·min((b⁺+1)/(B+1), (b⁻+1)/(B+1))} |
| Week-Dilug "= 30" | Week-Dilug anchors are **all** H ≡ 2 (mod 7) = {23, 30, 37, …} (one-weekday progression; `WEEK_DILUG_ANCHORS` in `patterns.py`). H = 30 is the dominant anchor in practice (all 18 Marquette events; 40 of 42 Utah events) — say so, but never define the rule by 30 alone |
| "haflaga value(s)" for the quantity H_k | **interval(s)** H_k = L_k + 1 (defined once in §2.1 as the halachic *haflaga*; "haflaga convention" for the +1 shift is fine). Capitalised **Haflaga** = the pattern (three equal intervals) only |

---

## 7. Current numbers (seed 17, B = 50,000, 1,554 cycles; **Week-Dilug anchors {7n+2}**, 2026-09-22) — from `results/summary.json`

**H_W (within-woman) — primary:**

| Pattern | Obs | μ_W | σ_W | z | p (two-sided) | Holm |
|---|---|---|---|---|---|---|
| Haflaga | 26 | 31.84 | 4.68 | −1.25 | .254 | 1 |
| Dilug | 61 | 67.04 | 7.38 | −0.82 | .460 | 1 |
| Week | 32 | 33.79 | 3.88 | −0.46 | .749 | 1 |
| Week-Dilug | 18 | 21.46 | 3.30 | −1.05 | .370 | 1 |
| Dilug-in-Dilug | 27 | 39.12 | 5.84 | −2.07 | .038 | .192 |
| Joint 5-pattern | D_M = 2.97, p = .115 (split-batch 2.99, .107); LOO range .051–.207 |

**H_G (global permutation):** Haflaga z = 4.50, two-sided p = .0002 (4 of 50,000 ≥ 26), Holm .001; Dilug z = 1.84, p = .085 (Holm .34); Week p = .265; Week-Dilug z = 0.42, p = .774; DiD p = 1.0. Joint D_M = 5.07, p < .001 (7 exceed). H_iid: joint D_M = 4.87 (16 exceed); Week p = .373; Week-Dilug p = .817.
**3-pattern exploratory:** D_M = 4.50 / 4.39 / 2.72 (p = .059 under H_W).
**Pairwise (rate Spearman):** Haflaga×DiD r = .27, p_perm = .004, Holm .038; Haflaga×Week-Dilug r = .23, p = .011, Holm .102; binary check χ² = 9.99 (Holm .042), 7.26 (Holm .118).
**SD comparison:** Haflaga women n = 20, 1.54 (0.59) vs no-pattern n = 35, 3.17 (1.75); U = 133, Welch t = −5.05 df 45.5, CI [−2.29, −0.98], d = −1.13.
**Influence:** 11 women with ≥ 20 cycles hold 20% of cycles and 35% of Haflaga events.
**Validation study:** see `results/sim_validation.npz` and Section 4.6 of the paper.

---

## 8. Self-citations — keep them low

- `ross2022phd` ≤ 5 occurrences; `ross2026statistical` ≤ 2. Describe methods inline rather than citing the thesis.

---

## 9. Key file paths

```
data/RawData.csv               author's copy of the Marquette archive file (1,665 cycles, 159 women, 80 columns)
data/FilteredData.csv          1,554 cycles, 118 women; CycleNumber contiguous within every woman
results/                       cached Monte Carlo output (see §1)
scripts/                       all analysis code (see §1)
paper/vesset_stat.tex          manuscript (Case Study framing, author–year refs)
paper/vesset_stat_SI.tex       Supporting Information (exploratory pairwise analysis; compile separately)
paper/references.bib           bibliography
paper/cover_letter.tex         BJ cover letter + declarations
paper/supplementary_for_review/  Ross_2022_PhD_dissertation_Hebrew.pdf, Ross_2026_BDD_38-40_article_Hebrew.pdf (author's copy of the article published in B.D.D 38–40, 2026, pp. 59–74; review only)
paper/figures/                 figures as PDF + PNG
notebooks/analysis.ipynb       generated notebook; produces fig1, fig3–fig10 and figA1 (Fig 2 comes from paper/figures/gen_consort_flow.py)
revision_reports/              SMMR rounds 1–3; bj_round1_*.md; bj_round2_triage.md; bj_round2_changelog.md; bj_reviewer_scan.md (public BJ review material, 2026-12-06)
external_replication/          Utah Creighton Model replication (self-contained: data, scripts, results, reports); do not edit from the paper side
```

Raw Marquette archive (not reachable from the remote sandbox): https://epublications.marquette.edu/data_nfp/7/ — the author's copy is `data/RawData.csv` (also in https://github.com/dvirross/PhD with the original `Filtering.ipynb`); `scripts/filter_raw.py` reproduces the filtered file from it. **Provenance wording (2026-09-16):** never say an 18–54-day inclusion criterion was applied by us — the archive already lies in that range; say the script exists.

---

## 10. Status log (dated entries, 2026-09-16 to 2026-12-05)

Responded to three AI pre-submission reviews (statistical, journal-fit, literature). Key changes: Case Study reframing and new title; H_W/autocorrelation misstatement corrected; MDC section removed and replaced by simulation validation (size, power, truncation, LOO); Algorithm 1 and Fig 3 made two-sided; Table 2 one-sided values corrected; boundary bug fixed and all nulls rerun on 1,554 cycles; literature on permutation for clustered data and menstrual variability added; claims softened. Full list in `revision_reports/bj_round1_changelog.md`. **Round 2 (targeted):** fourfold→2.3-fold; age statement corrected (trial eligibility 18–42; analysed sample 99/118 with age, 21–43, M 31.8 SD 5.4); 7→5 wording made truthful (no degeneracy claim); size wording 'at/below nominal'; power statements DGP-specific; pairwise analysis moved to SI with follow-up-stratified robustness; abstract opens with the statistical problem; Edgington/Good cited; reproducibility boundary + SHA-256 in DAS. Verdict: READY TO SUBMIT (`bj_round2_changelog.md`). **Final editorial pass (2026-09-16):** bibliography corrected (Fehring 2012 dataset vs Fehring et al. 2013 trial, 5 authors + correct title; Marie Schneider; Kirstine Münster; Ross in preparation); dataset provenance made consistent in Author Note, §2.3, §3.1, Fig 2 (script + caption), Ethics, DAS, SI, cover letter, README; Creinin attribution of the filter removed; Funding and Patient Consent statements added; exact title with "Jewish" everywhere incl. PDF metadata; `natbib sort`; `$p$-value` typography; cover letter's duplicate declarations page removed; `gen_consort_flow.py` now writes `fig2_consort_flow.*`. All three PDFs compile with 0 errors/0 overfull/0 undefined. **Final compliance passes (2026-09-16):** AI disclosure finalised with model names and moved, together with the funding statement, to the title-page Acknowledgments; AI-assisted-code sentence lives in §3.2 (Pattern Detection); `fehring2012data` note reduced to `Dataset (.sav/.csv)`; `gen_consort_flow.py` made portable; DAS says the notebook and the Fig 2 script together produce all figures. Literature-search caveat in §1 replaced by a reference to a documented search (author's dissertation-era search + 12 logged web queries, 2026-09-16, none found): log in `revision_reports/literature_search_log.md`, summary in SI Section S2. Keep "we are not aware of"; do not claim absence. **External replication incorporated (2026-09-20):** Utah Creighton Model cohort (Stanford & Najmabadi 2023, doi:10.7278/S50d-4gxs-s4hj; Najmabadi et al. 2020) — 270 women, 2,139 cycles; counts (41, 76, 35, 42, 41); D_M 10.04 / 9.56 / 1.22 (p .916) [values after the 2026-09-22 Week-Dilug implementation correction; at incorporation they were (…40…), 9.99 / 9.53 / 1.20]; Haflaga z +8.33 (H_G), +1.13 (H_W); decomposition gap 6.28 vs 6.76, residual −1.79 vs +1.57. Added: one abstract sentence, §3.6 (Methods), §4.6 + Table (Results), a decomposition paragraph in §5.1, shared limitations in Scope, Ethics + DAS sentences, bib entries `stanford2023data`/`najmabadi2020`, cover-letter sentence; SI Section S4 (Tables S4–S11, Figures S2–S3) and Section S5 (former Fig 5 = Figure S4). Fig 5 removed from the main text. No Fehring number changed; `scripts/patterns.py` and `external_replication/` untouched. **Week-Dilug implementation correction (2026-09-22):** not a change of definition — the code had implemented only the anchor H = 30, which did not match the rule's actual definition (all one-weekday-progression anchors {7n+2}; k-weekday progressions would collapse the rule into a two-cycle Haflaga); noticed late and corrected. Marquette observed counts unchanged (all 18 events at 30); Utah Week-Dilug 40 → 42 (2 events at 37). All nulls, validation, HCC joint, per-woman checks and the Utah pipeline rerun; every dependent number updated (Marquette joint D_M 5.07/4.87/2.97, p_W .115; Utah 10.04/9.56/1.22, p_W .916). `external_replication/reports/*.md` carry a superseded-numbers note. **Per-woman checks (2026-09-22):** H_W holds within regularity terciles in both cohorts (all joint p ≥ .20 except Marquette above-median half p = .047, driven by a Dilug *deficit*, Holm .033, not replicated in Utah); women with most events are those H_W expects (Spearman .61 / .70); concentration statistics at null (top-6 share p .11 / .74; Gini p .55 / .74). §4.2, §4.6, §5.1 sentences; SI Section S6 (Tables S12–S13); notebook cells added to both notebooks.

**Directional, ordering and run-selection analyses (2026-11-15, branch `claude/directional-ordering-allruns`):** all exploratory/post hoc. (A) Under H_W the Marquette total is 164 vs 193.2 (z −2.68, two-sided p .008; sum-z −5.65, p .008; all five below mean in 3.0% of replicates) — a deficit, opposite to the rules' presupposition; Utah 235 vs 228.7 (p .61). (B) Generic ordering under H_W: Marquette null (lag-1 r p .85, mean |dH| p .58, P(dH=0) p .23); Utah lag-1 r .008 vs −.134 (Holm .011), mean |dH| 3.38 vs 3.58 (Holm .004; .017 in women with all L 18–54), P(dH=0) p .43 — real serial structure that does not produce vesset events. (C) Utah run selection (answers the 2026-11-01 audit): all runs ≥5 within-run D_M 1.11 p .943; within-woman pooled 1.19 p .923; all runs ≥3 1.43 p .843; H_G p < .001 throughout. Paper (shortened 2026-11-15 to ≈60 net words): one sentence each in §4.2, §4.6, §5.1; SI Table S8 (new; later SI tables renumbered, main-text decomposition ref now Table S11) and Section S7 (Tables S15–S16). Overleaf zip rebuilt 2026-11-17; notebook cells added 2026-11-17 (main notebook 5c = S7, 5d = S8 incl. the independent re-implementation run live and the cached benchmark; replication notebook 10c = run-selection Table S8, 10d = S7 Utah, 10e = S8 Utah rows). Figures re-rendered by the new matplotlib (3.11) differ only in font anti-aliasing and were restored from the previous commit; the figure files in git remain the 2026-09-22 renders.

**Replication reframed (2026-11-15):** the global contrast is expected in ANY cohort with between-woman heterogeneity (benchmark: 500/500 synthetic heterogeneity-only cohorts reject H_G in each cohort; H_W rejected 7.2% Marquette, 5.2% Utah; observed Haflaga z_G Utah 8.33 vs benchmark median 8.15, Marquette 4.50 vs 6.41). What replicates non-trivially is the H_W non-rejection. Independent re-implementation: Marquette 5.08/2.98 (p .115), Utah 10.00/1.21 (p .917). Abstract sentence and §3.6 opening rewritten (net +2 words); SI Section S8 (Table S17). Do not describe the Utah recurrence of the global excess as independent evidence.

**2026-11-17 (merge + pending edits):** branches `claude/directional-ordering-allruns` and `audit/utah-preprocessing-2026-11-01` merged into `main`. Haflaga Chozer Chalila moved out of §3.1: Dataset keeps only the design facts (zero observed; family data-informed; "primary" not "confirmatory"), §3.4 carries the method sentence, and the numbers (null means, P(≥1), p = 1, six-component D_M and joint p, Holm 1) form the closing paragraph of §4.3 (Joint Tests); Background and Scope cross-references point to §4.3. §5.2: "two rules" → "the one further interval-computable rule"; the post hoc total-event deficit and the generic ordering statistics restored to the exploratory list (dropped by the 2026-11-15 shortening). Introduction, end of paragraph 3: one sentence pre-empting the "trivial" objection (pooled nulls are the hitherto-used reference, incl. `ross2022phd`; the question is whether heterogeneity accounts for the whole excess; points to SI S8). `ross2022phd` now at its cap of 5. Container was reset: TeX Live reinstalled via apt; Python packages live in a scratchpad venv (system `python3` is 3.11 with broken dist-packages; use `python3 -m venv`).

**Preprocessing verification (2026-11-17):** two independent audits (Marquette pipeline; Utah re-derived from the raw deposit with pandas only) + 12-spec sensitivity, report `external_replication/reports/2026-11-17_preprocessing_verification.md`. Key facts: the Marquette archive has **no cycle dates**, so its "consecutive" rests on the archive's CycleNumber (0 skipped numbers; 5 women whose archived MeanCycleLength does not match the released rows); Utah gaps are whole missing cycles (185/186 with number jumps); the deposit is already filtered upstream (416/581 women start at cycle_number > 1); the gap rule alone excludes 28 women (169 cycles), the conception exclusion 16 more; terminal recorded cycles are longer/more dispersed (unverifiable). Across all 15 specifications (incl. Table S8) H_W D_M 1.11–2.11, p .485–.94, min Holm ≥ .68; H_G p < .001 throughout. The Marquette-equivalent treatment (ignore gaps, recorded lengths) moves the result most (2.11, p .485) and still leaves it null. Paper unchanged; adding two rows to SI Table S8 is an author option. **SI S4.7 added (2026-11-17):** the Utah deposit has dates, so the 11 date-dependent rules could in principle be evaluated there (Hebrew-calendar conversion; nulls carry over by permuting intervals with the first onset fixed), subject to no time of day (onah), the sunset boundary and the gaps; left to future work, not part of this paper. Scope sentence in the main text now says dates are absent from the *Marquette* archive and points to S4.7.

**Editorial pass §3.2–§6 (2026-11-17), applying the author's correction patterns to the unread part of the paper:** results moved out of Methods (bootstrap null mean 54.5 → §4.2; condition-number range deleted from §3.4, which had read 4.4–5.4 against the true 4.6/4.4/5.2 in §4.3; S8 result reworded as motivation in §3.6); mechanism before numbers in the §4.2 shift paragraph; redundancies cut (§3.4 pairwise clause, §4.2 joint-test repeat, §4.3 Holm sentence, §4.5 verbatim power repeat); labels added to bare numbers (terciles; top-6 share; ρ = 0 vs q = 0); over-precise words softened (indistinguishable, always, certain, exactly, nearly identical, 'real', 'below about 1.6' → 'averaging about 1.5'); §5.1 decomposition now uses the §3.4 symbols $\bar S_j^{(m)}, \sigma_j^{(m)}$ with cohort labels; §5.3 Week sentence gives 31 of 32 events at H = 29 and uses the H convention; Week-Dilug never defined by 30 alone (§5.3, §5.7); §6 'first formal test' → 'we are not aware of an earlier'. **max-T statistic** (largest |z_j| vs its own Monte Carlo distribution) now computed in `postprocess.py` (`maxT`, `p_maxT` per null: 4.50/.0003, 4.39/.0003, 2.07/.1738) and quoted in §5.4. Author's read-through had reached the end of §3.1; three optional redundancies (§4.2 null-question restatement, §5.3 '4 of 50,000', §5.4 'Haflaga dominates') were left as is.

**Skills-review fixes (2026-12-05, branch `claude/beautiful-fermat-qc61b8`):** 41 accepted issue groups from the 30-skill review (log: research-agents `skills-scouting/evaluation/findings-log.csv`, rows vesset-20261204-*) applied; deferred g12/g14/g15/g16 and rejected g26 not applied. Numbers: six-component H_W D_M 2.97; decomposition gaps 6.29/6.75, Utah DiD residual −0.09; SI .0038; Utah ρ=0 size .028/.048; Utah no-pattern SD 4.63 (4.51); per-woman p<.05 expected 1.18 (13 cannot reach .05; Utah 1.44/114). New numbers (`results/review_followups.json`): SD gap null −1.52 [−1.99, −1.02], p .64; Spearman null .69 (p .13) / .65 (p .19); equal-weight D_M 2.76 p .179 (Utah 0.90 p .977), total deficit p .021; ReproductiveCategory exclusion D_M 2.99 p .111; ICC .49 / .44 (replaces the unsupported Dasharathy 0.3–0.5 citation); seeds 101/202/303/20261204 LOO min .049–.052, DiD<.05 in 110–114; negative AR(1) joint power .26 (ρ −.25), .88 (ρ −.5). Text: post-replication Week/Week-Dilug code corrections and preprocessing deviations disclosed in §3.6 (no longer "fixed before any pattern was counted"); halves in §4.2; 17 Utah specifications in SI S4.3; 17 rule types: first rewritten from the dissertation (p. 28: 4 date/time + 6 body + 7 interval), then restored the same day to the paper's original 11/6 split after Shulchan Arukh YD 189:8 (Lemberg 1888, via Sefaria) showed dilug chozer chalila is defined on month dates: 11 = 5 date/time + 6 body; 6 interval-computable (Dilug asc/desc as one type, repeating rule in interval form = HCC); Week-Dilug one-weekday restriction attributed to the dissertation's scope, dispute noted; Shulchan Arukh YD 189 pinpoints verified in the text: Haflaga 189:2, Dilug 189:5, Week 189:6, repeating rule 189:8, onah 189:13 (Week-Dilug and DiD not explicit there); "rules presuppose" readings qualified, §5.6 traditional-understanding sentence removed; cohort comparisons by difference (§4.6, §5.1, incl. 3.4 of 3.8 units); cover letter replication sentence reframed; onset-day definitions (§3.6); §5.2 why H_G is primary; H_I described as with-replacement H_G (Table 1); Haflaga⊂Week containment (6 of 32) in §2.2 and SI S1; Ecochard lag 3 only in NA data, Utah overlap disclosed; S7 r1 qualified; power wording joint vs Holm; persistence DGM with replacement; onset-shift bias; Holm 1979 and Westfall & Young 1993 cited; Fig A1 caption (H=29 is the mode); AI disclosure adds Claude Opus 5.5 and analysis/drafting roles plus influence statement (author to confirm); equivalence test and independent re-implementation scope stated; DAS: CC BY-NC-ND 4.0, licence notice, run_all.sh, no "every reported number"; Utah consent sentence; requirements pinned (openpyxl dropped). Fig A1 re-rendered from the notebook on 2026-12-05 (matplotlib 3.11); other figures kept at their 2026-09-22 renders.

**Repository fixes from the 2026-12-05 severity triage (33 author-accepted items):** code: `scripts/test_nulls.py` (28 assertion checks incl. first 300 rerun_nulls replicates vs cache; in `run_all.sh`), `scripts/provenance.py` (`results/provenance.json`; `summary.json` gains `provenance` + `pairwise_seed`, otherwise unchanged), patterns.py self-test runs from any cwd, pairwise Holm from unrounded p (no stored value changed), seeds centralised/CLI-optional in postprocess/sim_validation/heterogeneity_benchmark (values unchanged), sim_validation.py now stores per-dataset Part A p-values, seeds and versions ; the cached `results/sim_validation.npz` keeps every original array unchanged and gains the new keys (a full rerun was bit-identical except `cond` in the last ULP, so the original arrays were retained), Utah `analysis_engine` stores Monte Carlo p unrounded (Utah `summary.json` and `sensitivity_L18-54.json` regenerated from the cache: only p digits changed; `comparison.*`, figures and the replication notebook not regenerated), all_runs_sensitivity asserts the cache reproduction. New numbers (`results/review_followups.json`): `h_long_followup_share` (11 women ≥ 20 cycles hold 34.6% of Haflaga events vs 27.2% under H_W, two-sided p .257; Week-Dilug 11.1% vs 16.7%), `i_cycles_per_woman` (Marquette median 12, IQR 11–13; Utah 7, 6–10), `j_marquette_preprocessing` (B = 50,000, seed 17, baseline reproduces the cache exactly; four variants H_W D_M 2.69–3.11, p .084–.204, min Holm ≥ .119; the MeanCycleLength variant drops **4** analysed women — the 5th of the report's five is not in the analysed sample). Notebook builder: Fig 1 excess kurtosis + KDE on 18–54; Fig 3 p_G/p_iid; one x label 'Count'; Fig 6 KDE bandwidth 1 count; p labels without leading zero; Fig S1 drawn from `summary.json`; 'prepared for submission'. Figures re-rendered 2026-12-05 (matplotlib 3.11): content changes fig1, fig3, fig5 (S4), fig6, fig7, fig9 (p labels); fig8, fig4, fig10 and figA1.pdf differ only in rendering. Paper (2026-12-05, 69 accepted wording items + r104/r108/r114): non-rejections no longer worded as agreement; notation (Algorithm 1 $I$, Week indices $w$/$s$); HCC exceedance rise 1,230 (H_W); Utah 185 of 186 gaps; E[r1] = −1/n_i; power tables rounded half up; seeds and software versions stated; Derry & Derry (2010) cited; Fig 2 caption/box; median 12 (IQR 11–13) cycles per woman; four Marquette preprocessing variants (D_M 2.69–3.11, p .084–.204); long-follow-up Haflaga share 35% vs 27% under H_W (p .26). Follow-up the same day (author): r14 (§5.2 robustness list adds equal weighting and max-T, both post hoc), r98 ('at least one Haflaga event'), r137 (Utah truncation removes only 30 of 2,139 cycles) applied; new block k in `review_followups.py` (`k_mcse_and_strata_by_seed`): Monte Carlo SE of primary p (.0014 at joint H_W .115, .0012 at DiD .038, quoted in §3.4) and S6 stratum joint p under five seeds (less regular half .046–.051, quoted in SI); r161 not applied (author: no ethics approval needed for secondary analysis of published data; the existing Ethics sentence stays). Docs: README exhibit map + SI compile step; §2 trailer rule (no session URLs; one trailer block); historical banners on `revision_reports/` (not the literature log); external_replication README/report wording (.485, superseded values, Fable 5.1 audit caveat, committed raw deposit); '3.7% with another seed' removed.

**Deferred items g12/g14/g15/g16 applied (2026-12-06, author approved after reading the uploaded Fehring 2013 article, grant application and final report; uploads not committed):** g12 Limitations (Coding and measurement): daily online charting transcribed by research assistants, so numbered cycles presumably consecutive but unverifiable without dates; Utah 6.8% gap pairs (186/2,743), no-split treatment still null (SI S4.3). g14 §3.1: archive is an undocumented subset of the trial (581 randomised couples; about 360 analysed women, >2,600 cycles). g15: Intro and Conclusion now acknowledge the dissertation's pooled multinomial test (Conclusion: "earlier within-woman (conditional) randomisation test"); SI S2 says the dissertation meets the criterion. g16: §3.1 discloses prior analyses of the same archive (dissertation; B.D.D. with an earlier filter, 121 women/1,566 cycles); cover letter "closely related work" rewritten. No new citation (`ross2022phd` still 5). New block l in `review_followups.py` (`l_long_cycle_check`, not cited in the paper): Marquette cycle/own-median ratio max 1.66, 7 cycles ≥ 1.4, none ≥ 1.7; only 39 of 118 women have median ≤ 27, so a doubled cycle would fit the 18–54 range only for them.

**Long-cycle check in the paper (2026-12-06, author request):** §5.7 Limitations sentence after the g12 text (max ratio to the woman's own median 1.66, none ≥ 1.7; 2 of 7 cycles ≥ 1.4 with luteal ≥ 19; 54-day cap hides doubling for most women) and new SI Section S9 (luteal recorded in 1,420 cycles, M 13.3 SD 2.6; L = ovulation day + luteal in 1,407; 42 cycles/19 women with luteal ≥ 19; nfp8324 luteal ≥ 20 in 8 of 11 charted cycles; 39 of 118 women with median ≤ 27). Source: block l of `review_followups.py`. Post hoc.

**BJ review scan and follow-ups (2026-12-06):** `revision_reports/bj_reviewer_scan.md` (three web agents + author-supplied BJ guidelines page, Hothorn 2009, Hofner 2016, annual editorials 2017–2019; uploads not committed). Author decisions: data route (a) (no data in the RR ZIP; private copy offered); README gains RR-package section (figure map to article numbers, data download/verification, tested configuration, contact e-mail); `scripts/build_rr_zip.py` + `dist/` in .gitignore; cover letter 'Why a Case Study' rewritten in the guideline's terms (non-standard design; consolidation; second cohort) and its novelty sentence corrected to 'within-woman (conditional) randomisation test' (consistent with g15); cover-letter data paragraph states the ZIP data route.

**Outstanding (author decisions):**
- [x] Code licence: MIT (`LICENSE`, 2026-12-05; data files excluded and keep their own licences)
- [x] Marquette data under CC BY-NC-ND 4.0 (2026-12-05, author: act on the licence, do not ask the provider): `RawData.csv` is a verbatim copy, `FilteredData.csv` a verbatim partial copy (every line identical, original order, only the BOM differs), so both may be shared non-commercially with attribution (§2(a)(1)(A)); notice in `data/LICENSE-Marquette-data.md`; omit both from any publisher-hosted ZIP
- [x] Revised AI-use wording confirmed by the author (2026-12-05)
- [ ] **Before submission:** tagged GitHub release archived on Zenodo (DOI); cite that version in the DAS
- [x] `fehring2006` (Fehring, Schneider & Raviele; JOGNN 35(3):376–384; DOI 10.1111/j.1552-6909.2006.00051.x; PMID 16700687) and `schmalenberger2021` (10 authors as listed; Psychoneuroendocrinology 123:104895; DOI 10.1016/j.psyneuen.2020.104895; PMID 33113391) verified via web search snippets (Crossref/PubMed themselves are blocked from the sandbox)
- [x] Zero-count rule evaluated (2026-09-17): only **one** further rule is interval-computable — *Haflaga Chozer Chalila* (Dilug Chozer Chalila depends on calendar dates → 17 rules = 11 date-dependent + 6 interval-computable). Observed 0; null mean 0.0003 (H_G), 0.0004 (H_iid), 0.028 (H_W); P(≥1) = 0.03%, 0.04%, 2.8%; two-sided p = 1. 6-component joint test on paired replicates: D_M unchanged (5.07/4.87/2.97), p .0005/.0007/.139 (vs .0002/.0003/.115). Reported in §3.1 and SI Section S3 (Tables S2–S3); conclusions unaffected
- [x] Trial eligibility confirmed (dissertation p. 22 + ClinicalTrials.gov NCT00843336): women 18–42 years, cycle lengths 21–42 days, no hormonal contraception in prior 3 months; NCT number now cited in §3.1 and Fig 2
- [x] Patient Consent wording now cites the Marquette archive record: "anonymized for dissemination", "data reuse was agreed to by subjects in the consent form" (data_nfp/7 "Rights, Permissions, & Privacy" field, confirmed verbatim by the author on 2026-09-16). This is reported in the Patient Consent Statement only — do **not** restore the quotation to the `fehring2012data` bib note, which stays `note = {Dataset (.sav/.csv)}`
- [ ] Word count: 6,371 Introduction–Conclusion words on 2026-11-17 (floats and displayed maths excluded; +273 since 2026-09-22: Intro 'why H_G' sentence, HCC move, S4.7/Scope, editorial pass). BJ's 4,500 is a **recommended** word count shared by Research Articles and Case Studies (Review 8,000; Short Communication 2,000), not a stated maximum; a 2026-11-17 web survey found every located BJ Case Study 2019–2025 with a page range runs 12–19 journal pages, i.e. an estimated 5,300–9,000 main-text words (Senn 2019 61(2):379–390; Zapf 2021 63(4):699–711; Kim 2021 63(7):1493–1506; Rücker 2021 63(2):447–461; van den Heuvel 2020 62(1):34–52), and Research Articles 10–19 pages. Estimates from page counts, no full text reachable (Wiley, Crossref, PMC blocked). Conclusion: the manuscript sits inside the published range; further cuts are an author choice, not a compliance need
- [x] Raw→filtered pipeline recovered: `data/RawData.csv` (author's copy of the archive, 1,665 cycles/159 women) + `scripts/Filtering_original.ipynb` (from https://github.com/dvirross/PhD) + `scripts/filter_raw.py` (re-implementation; verified identical output). Dissertation and the B.D.D. article (accepted version; published 2026 in vol. 38–40) are in `paper/supplementary_for_review/` (Hebrew; upload as "supplementary material for review only")

## AI-assisted change attribution

Record AI use in the final Git commit so later reviews can identify which tools and model versions contributed to each change. Add these Git trailers at the end of every commit containing AI-assisted work, in the same contiguous trailer block as `Co-Authored-By` (no blank line between them; see §2):

```
AI-Assisted: yes
AI-Use: <tool or interface> | <exact model name and version> | <role and scope of contribution>
```

Repeat `AI-Use` once for each model that contributed. Use the model name and version shown in the interface or API; do not infer it or use a generic label such as “Claude” or “GPT” by itself. If the model identifier was not exposed, write `unknown (not exposed)` and do not claim greater precision. Describe the contribution narrowly (for example: literature search, proof exploration, statistical analysis, coding, testing, drafting, editing, translation, or review) so the record does not imply that a model did the entire change. For a commit with no AI assistance, use `AI-Assisted: no`.

Preserve these trailers when commits are squashed or rebased. Do not put prompts, private session URLs, unpublished sensitive data, personal data, or credentials in commit metadata.

For manuscripts and research reports, prepare any AI-use disclosure from these records and the project’s usage notes, then follow the target journal’s disclosure rules. State the exact tool and model versions and the actual contribution where requested; distinguish research or analysis assistance from coding, writing, editing, translation, and review. Do not infer use that the records do not support. Human authors remain responsible for checking claims, citations, calculations, and the final text.

For this manuscript, reconcile the commit-level records with the journal’s current AI disclosure requirements before submission. Report only models and roles supported by the records; do not use a generic Claude attribution when the exact model is available.
