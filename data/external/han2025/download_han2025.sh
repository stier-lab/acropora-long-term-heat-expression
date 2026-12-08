#!/usr/bin/env bash
# Re-download Han et al. 2025 public data into this folder and verify checksums.
# Usage: bash data/external/han2025/download_han2025.sh            (processed data only, ~91 MB)
#        bash data/external/han2025/download_han2025.sh --reads    (also prints raw-read download commands; ~300 GB, not run)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p supplementary figshare

# 1. Figshare scRNA-seq matrices and A. muricata gene models (doi:10.6084/m9.figshare.25107968)
curl -sfL https://api.figshare.com/v2/articles/25107968 -o figshare/figshare_article_25107968.json
python3 - <<'PY'
import json, subprocess, hashlib
d = json.load(open("figshare/figshare_article_25107968.json"))
for f in d["files"]:
    p = "figshare/" + f["name"]
    subprocess.run(["curl", "-sfL", "-o", p, f["download_url"]], check=True)
    ok = hashlib.md5(open(p, "rb").read()).hexdigest() == f["computed_md5"]
    print(("OK   " if ok else "FAIL ") + p)
    if not ok: raise SystemExit("md5 mismatch: " + p)
PY

# 2. Article supplementary files (CC BY 4.0)
B='https://static-content.springer.com/esm/art%3A10.1038%2Fs42003-025-08089-6/MediaObjects/42003_2025_8089_'
get() { curl -sfL -o "supplementary/$2" "${B}$1"; echo "OK   supplementary/$2"; }
get MOESM1_ESM.pdf  han2025_supplementary_information.pdf
get MOESM2_ESM.pdf  han2025_description_of_additional_supplementary_files.pdf
get MOESM3_ESM.xlsx han2025_supplementary_data_1_cell_type_markers.xlsx
get MOESM4_ESM.xlsx han2025_supplementary_data_2_conserved_markers.xlsx
get MOESM5_ESM.xlsx han2025_supplementary_data_3_wounded_vs_unwounded_DEGs.xlsx
get MOESM6_ESM.xlsx han2025_supplementary_data_4_GO_and_CellChat.xlsx
get MOESM7_ESM.xlsx han2025_supplementary_data_5_pseudotime_and_bulk_timecourse.xlsx
get MOESM8_ESM.pdf  han2025_reporting_summary.pdf

# 3. Raw reads: not downloaded by default (see sra_runs_han2025.tsv). Store on the Keck server, never in git.
if [[ "${1:-}" == "--reads" ]]; then
  echo "# Raw reads (~300 GB). Run on the Keck server with sra-tools:"
  awk -F'\t' 'NR>1{print "prefetch " $4 " && fasterq-dump --split-files " $4 "   # " $1 " day " $2 " rep " $3}' sra_runs_han2025.tsv
fi
