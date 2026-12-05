# Licence notice for the Marquette data files

Source: Fehring, R. J. (2012). *Menstrual Cycle Data* [Dataset]. Marquette University
e-Publications, Randomized Comparison of Two Internet-Supported Methods of Natural
Family Planning, No. 7. https://epublications.marquette.edu/data_nfp/7/

Licence: Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International
(CC BY-NC-ND 4.0), https://creativecommons.org/licenses/by-nc-nd/4.0/ , as stated in the
archive record. The material is provided by the licensor as-is, without warranties
(licence Section 5). Copyright remains with the original rights holders.

- `RawData.csv` is the author's copy of the archived file, shared unmodified except for
  the file name (licence Section 2(a)(1)(A): reproduce and share in whole).
- `FilteredData.csv` is a part of that file (Section 2(a)(1)(A): "in whole or in part"):
  every one of its 1,554 data lines is a verbatim line of `RawData.csv`, in the original
  order; whole women and duplicated rows were omitted by `scripts/filter_raw.py`, no value
  was changed, and the header differs only by the absence of the byte-order mark.

Both files are shared for non-commercial research purposes only. They are not covered by
any licence that applies to the code in this repository. For any commercial channel
(for example a publisher-hosted supplement), omit both files and regenerate the filtered
file from the archive with `python scripts/filter_raw.py <archived file> data/FilteredData.csv`.
