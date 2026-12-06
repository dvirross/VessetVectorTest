# Biometrical Journal: scan of public review material (2026-12-06)

Three web-research agents searched in parallel: (1) GitHub and other code hosts, (2) official
and editorial sources, (3) first-hand author accounts and review sites. About 150 searches and
fetches in total. No login, paywall or Cloudflare check was bypassed. The agents' full notes
are kept in the session scratchpad. They were not committed, because they contain
search-engine snippets of copyrighted pages.

## 1. What exists and what does not

- **No published BJ review histories.** BJ is single-blind and shows no sign of taking part
  in Wiley's Transparent Peer Review. No BJ article was found with a peer-review history or
  a Publons/Web of Science review record. This is an indirect conclusion: the live Wiley
  pages returned 403.
- **No response-to-reviewer letters in public repositories.** GitHub has about 17
  repositories that mention BJ, and all of them are code supplements.
- **One verbatim BJ referee report** was found, for submission bimj-201500110 (2015,
  multivariate-t mixed models). It was posted as course material at Charles University:
  https://www2.karlin.mff.cuni.cz/~komarek/vyuka/2022_23/nmst551/posudky/Ref-bimj-00110.pdf
  It is a single report, not a sample.
- **Reproducible Research (RR) editor material** is plentiful and first-hand:
  - the "Checklist for Code and Data Supplements" (2022-05-24 and 2024-08-23 versions, read
    in full);
  - Hornung's 2023 talk (RR editor since 2022);
  - Hothorn's 2012 slides (RR editor 2008–2011).
- **Journal facts (snippets of the annual editorials by Alfò & Böhning):**
  - overall rejection rates of 50% (2017), about 59% (2018) and about 64% (2019);
  - Case Studies were about 1% of submissions (3–5 a year);
  - "Immediate reject" is the co-editor's own decision.
- **Timing:** SciRev has only 2 reports. They give a first round of about 3–5 months and
  about 6.5 months in total.

## 2. The editorial gate: Case Study fit

Current author guidelines (search snippets; the page itself returned 403):

> "Articles merely describing the analysis of one particular life science data set – without
> methodological advancement – are generally not suitable." Case studies are welcome if they
> have novel aspects, "e.g. a recent data set of interest and consolidating or advancing recent
> methodologic approaches". "A case study applying standard methodology to study data with
> standard design would not be appropriate."

The 2020 Instructions for Authors (read in full) put it more softly ("of less interest"). They
also state that extensive simulation work belongs in the online Supporting Information.

| Expectation | Where the manuscript stands | Gap / option |
|---|---|---|
| Not "one particular data set" | Two cohorts (Marquette and Utah), the second openly deposited and recent (2023) | Lead with the replication more visibly in the cover letter (author choice) |
| Not "standard methodology + standard design" | Clustered sequences; integer counts that are structurally dependent; three nulls compared; calibration simulated | The cover letter could say in the guideline's own words why the design is not standard and how it "consolidates recent methodologic approaches" (author choice) |
| Novel aspect stated | Cover letter: "The problem" / "What the paper does"; Introduction ¶3–4 | Adequate; optional sharpening as above |
| Extensive simulation in SI | Simulation tables are in the main text (§4.5, Tables 4–5) | Optional: move the detailed tables to the SI to approach 4,500 words (6,371 Introduction–Conclusion words on 2026-11-17, a few hundred more after the 2026-12-05/06 additions) |

## 3. Referee themes (one BJ report plus proxies; indicative only)

| Theme | Evidence | Manuscript |
|---|---|---|
| Novelty checked against named prior work | BJ 2015 report; Biometrics guidelines (proxy) | Covered: no novelty claim for D_M (PERMANOVA/energy lineage cited); prior work by the author disclosed (g15/g16, 2026-12-06) |
| A simulation study showing the procedure works | BJ 2015 report; BJ discussion papers on neutral simulation design | Covered: size, power, truncation (§4.5); negative AR(1); heterogeneity benchmark (SI S8) |
| Unequal follow-up between subjects | BJ 2015 report ("a classical error") | Covered: truncation, leave-one-out, equal weighting, long-follow-up share |
| Fit of the time-series/exchangeability assumption to the data | BJ 2015 report (AR(1) with irregular visits) | Covered: H_W wording rules; SI S6, S7, S9; Limitations |
| Careful p-value and multiplicity language | BJ discussion papers (Wellek 2017 and discussants) | Covered: two-sided p, Holm, "primary" rather than "confirmatory", non-rejection wording |
| Language quality | BJ 2015 report | Not assessed here |

## 4. The RR editor's check (applied at revision, after conditional acceptance)

| Checklist item (2022/2024) | Repository status | Gap |
|---|---|---|
| Code reproduces every figure, table and number, including the SI | `run_all.sh`, `postprocess.py`, notebook, README exhibit map | Run a fresh-clone test before submission (`bj-rr-editor-sim`) |
| Master script | `run_all.sh` | none |
| Output files named after the paper's figure/table numbers | Files are `fig1`…`fig10`, `figA1`, `figE*`; paper numbering differs (fig5 = Figure S4, fig8 = Figure S1, figE2/E5 = S2/S3) | **Gap**: in the ZIP, copy or rename to the final numbers, or make the README map the first thing a reader sees |
| README as .txt, HTML or PDF, with versions, run order, provenance, licences | `README.md` only | **Gap**: ship `README.pdf` or `README.txt` in the ZIP |
| Seeds fixed; Monte Carlo error shown not to change conclusions | Seeds centralised; MC SE (block k); five-seed runs | none |
| Intermediate results for long runs | `results/*.npz` cached replicates | none |
| No absolute paths, no dead code | No absolute paths found in `scripts/` | Dead-code sweep at ZIP time |
| Data open, synthetic, or given privately to the RR editors | Marquette files omitted from the ZIP (licence); archive link + `filter_raw.py` | **Gap**: decide between (a) offering the RR editors a private copy, stated in the cover letter, and (b) adding a synthetic Marquette-shaped file. (a) is simpler and keeps the CC BY-NC-ND reading |
| GitHub only with the commit named in the paper | Zenodo DOI outstanding | Already on the pre-submission list |
| Related work uploaded as "Supplementary material for review only" (current guidelines; the 2020 wording differed) | Cover letter uses the same words | Select that designation at upload |
| Co-author tests on another machine | Single author | Fresh-clone test as a substitute |

## 5. Items not read (blocked) that the author could obtain

| Item | Why useful | URL / DOI |
|---|---|---|
| BJ author guidelines page (current) | Exact Case Study row and word count | https://onlinelibrary.wiley.com/page/journal/15214036/homepage/forauthors.html |
| Hothorn, Held & Friede 2009, "Biometrical Journal and reproducible research" | Founding RR editorial | doi:10.1002/bimj.200900154 |
| Hofner, Schmid & Edler 2016, RR review and guidelines for BJ | What fails at the RR check | doi:10.1002/bimj.201500156 |
| Annual editorials 2017/2018/2019 | Case Study numbers, desk-rejection process | doi:10.1002/bimj.201800047, 10.1002/bimj.201900069, 10.1002/bimj.202000074 |
| Southampton ePrints PDF (possibly a Böhning editorial) | Editor's view of scope | https://eprints.soton.ac.uk/422213/1/Dankmar.pdf |

## 6. Verified from documents supplied by the author (2026-12-06)

The author downloaded the blocked items. They were read in full and not committed
(copyright): the current BJ author-guidelines page, Hothorn, Held & Friede 2009, Hofner,
Schmid & Edler 2016, and the annual editorials for 2017, 2018 and 2019. The Southampton
PDF is a preprint of the 2017 editorial.

**Author guidelines (current page):**
- **Article type.** The scope text quoted in Section 2 is confirmed verbatim. The Case
  Study row reads: "detailed presentation of a particular analysis within a real-world
  context". The recommended word count is 4,500, as a recommendation rather than a maximum.
  The abstract is unstructured. A Data Availability Statement and an **IRB statement** are
  required. The manuscript has both: its Ethics Statement cites the approval of the
  original trial by the Marquette IRB.
- **Overlap.** "Manuscripts are accepted for consideration with the understanding that they
  are not identical or similar to papers already published … In such a case, the
  manuscript will be rejected." Closely related work must be made clear "in both the cover
  letter and the manuscript". Both are now done (g16, 2026-12-06). The journal runs
  iThenticate CrossCheck for overlapping text. Text reused from the dissertation or the
  B.D.D. article would be flagged, but both are in Hebrew, so verbatim overlap is unlikely.
- **Cover-letter statements required:**
  - author concurrence;
  - funding;
  - concurrence of persons cited;
  - not under consideration elsewhere and not to be published elsewhere within one year;
  - ethics approval and consent;
  - conflicts of interest;
  - related unpublished work uploaded for review only.

  All are present in `paper/cover_letter.tex`.
- **Data, the new and important point.** "It is mandatory that results reported in the
  manuscript coincide with results produced by the software code submitted. If submission
  or publication of a data set is not possible due to privacy regulations, authors are
  expected to submit a simulated or anonymized version … **Case study data are generally
  expected to be published in their original form.**" The exception named is privacy. The
  Marquette constraint is a licence (CC BY-NC-ND), not privacy. The current plan to omit
  the Marquette files from the ZIP therefore needs an explicit justification. Options
  (author decision):
  - (a) state in the cover letter and README that the data are already published in
    original form in the Marquette archive, give the link and `filter_raw.py`, and offer
    the RR editors a private copy;
  - (b) include `RawData.csv` in the ZIP, accepting the non-commercial-licence question of
    publisher hosting;
  - (c) ask the Marquette archive for permission to host the files as Supporting
    Information.
- **Upload format.** For LaTeX, upload the PDF as the main document plus "LaTeX source
  files". The ZIP goes in at revision as "Data and Software". The checklist is mandatory.
  A manuscript can be sent back if the English is poor.

**What the RR check finds (Hofner et al. 2016: 56 accepted papers, March 2014 to February 2015):**
- **Frequency of problems.** At some stage, the code could not be run in 67.9% of cases, and
  the results were not fully reproduced in 91.1%.
- **Effect on results.** In more than 95% of cases, neither the data analyses nor the
  simulation results had to be corrected as a consequence of the check.
- **Rounds and time.** The check took on average two RR revisions; 28.6% needed more than
  two. The median was 46 days from provisional acceptance.
- **Most frequent issues:**
  - missing README: 80.4%;
  - not all tables or figures reproduced: 51.8%;
  - missing data or code: 44.6%;
  - code and paper difficult to match: 41.1%;
  - poor documentation: 41.1%;
  - no seed: 25.0%;
  - absolute paths: 17.9%;
  - too many files or difficult file names: 10.7%.
- **README contents expected:** the files provided, the prerequisites, how to run the
  code, **an e-mail address for questions and bug reports**, and the tested hardware and
  software configuration. Code should also run in a fresh environment, without
  intermediate results present only on the author's machine.
- **Effect on acceptance.** Code checks "usually do not affect the acceptance of the
  manuscript". Reviewers may still count available code "as a huge plus".

**Journal statistics (annual editorials):**

| Year | Submissions | Case Studies | Rejection rate | Immediate rejects |
|---|---|---|---|---|
| 2017 | 328 | 3 | 50% | 3 |
| 2018 | 390 | 5 | about 59% | 12 (3.1%) |
| 2019 | 400 | 5 | about 64% | 11 (2.8%) |

- Median time to first decision was 48–50 days in 2015–2017. The editors keep it lowest for
  "papers with evident problems in the requirements … explicitly mentioned in the scope
  and aims". This replaces the SciRev estimate (n = 2) as the better guide.
- "Reject" (as opposed to "Immediate reject") may follow an assessment by an Associate
  Editor without a standard review.

**Additional repository gaps from these documents:**
- (i) The README has no contact e-mail and no tested-configuration line.
- (ii) The data route above.

## 7. Bottom line

The scan finds no evidence of reviewer demands that the manuscript does not already meet on
substance. The two practical risks it confirms are:

1. **Editorial fit**, decided by the co-editor, possibly without review.
2. **The RR check at revision.** Its concrete gaps (README format, file names, data route)
   are cheap to close.

No change to the manuscript or the repository was made on the basis of this scan.
