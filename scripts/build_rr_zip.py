"""Assemble the Reproducible Research ZIP for Biometrical Journal ("Data and Software").

    python scripts/build_rr_zip.py [OUT.zip]        (default: dist/VessetVectorTest_RR.zip)

What goes in: code, cached results, notebooks, the run script, the licence, README as .txt
and .html (the BJ checklist accepts .txt, HTML or PDF), and copies of every paper figure
named after its number in the article (figures_by_paper_number/Figure_1.pdf ... Figure_S4.pdf).

What stays out: the cycle data of both cohorts. Both are already published in original form
under non-commercial licences (Marquette archive, CC BY-NC-ND 4.0; Utah deposit, CC BY-NC),
so they are not re-hosted by the publisher. The README says how to download them and the
cover letter offers the Reproducible Research editors a private copy. Also left out: legacy
files (sim_results.npz, strat_full_118.pkl), the manuscript sources and review reports.
"""
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# paper figure number -> generated file stem (paper/figures/<stem>.pdf/.png)
FIGURES = {
    "1": "fig1_cycle_distribution", "2": "fig2_consort_flow", "3": "fig3_null_distributions",
    "4": "fig4_zscores", "5": "fig6_stratified_comparison", "6": "fig7_dm_nulldist",
    "7": "fig9_joint_3panels", "8": "fig10_power", "9": "figA1_heaping_diagnostic",
    "S1": "fig8_chisq_heatmap", "S2": "figE2_null_distributions", "S3": "figE5_comparison_z",
    "S4": "fig5_cdfs",
}

INCLUDE_DIRS = ["scripts", "results", "notebooks", "external_replication", "paper/figures"]
INCLUDE_FILES = ["run_all.sh", "requirements.txt", "LICENSE", "data/LICENSE-Marquette-data.md"]
EXCLUDE_FILES = {
    "data/RawData.csv", "data/FilteredData.csv",
    "external_replication/data/sequences.csv", "external_replication/data/women.csv",
}
EXCLUDE_PARTS = {"__pycache__", ".ipynb_checkpoints", "raw"}  # 'raw' = Utah raw deposit folder


def wanted(rel: Path) -> bool:
    s = rel.as_posix()
    if s in EXCLUDE_FILES or any(p in EXCLUDE_PARTS for p in rel.parts):
        return False
    return not s.endswith((".pyc", ".aux", ".log"))


def main(out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html", "-s",
                           "--metadata", "title=VessetVectorTest: README"],
                          input=readme, capture_output=True, text=True, check=True).stdout
    missing = [s for s in FIGURES.values() for ext in ("pdf", "png")
               if not (ROOT / "paper/figures" / f"{s}.{ext}").exists()]
    if missing:
        sys.exit(f"missing figure files: {missing}")
    n = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("README.txt", readme)
        z.writestr("README.html", html)
        for f in INCLUDE_FILES:
            z.write(ROOT / f, f); n += 1
        for d in INCLUDE_DIRS:
            for p in sorted((ROOT / d).rglob("*")):
                rel = p.relative_to(ROOT)
                if p.is_file() and wanted(rel):
                    z.write(p, rel.as_posix()); n += 1
        for num, stem in FIGURES.items():
            for ext in ("pdf", "png"):
                z.write(ROOT / "paper/figures" / f"{stem}.{ext}",
                        f"figures_by_paper_number/Figure_{num}.{ext}"); n += 1
        names = set(z.namelist())
    leaked = [x for x in names if x.endswith(("RawData.csv", "FilteredData.csv", "CrMcyclelength_share.csv",
                                              "sequences.csv", "women.csv", "hive_download.zip"))]
    assert not leaked, leaked
    print(f"wrote {out} ({n + 2} files, {out.stat().st_size / 1e6:.1f} MB); no cycle-data files included")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / "VessetVectorTest_RR.zip")
