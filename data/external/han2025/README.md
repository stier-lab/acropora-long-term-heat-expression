# Han et al. 2025: single-cell atlas of *Acropora muricata* regeneration

> **External reference data for mapping LTH bulk RNA-seq onto coral cell types** · Downloaded 2026-12-08 · Not yet used by the pipeline · Plan: Claude Doc "LTH: mapping our bulk RNA-seq onto the Han et al. coral regeneration cell atlas"

**Source:** Han T, Li Y, Zhao H, Chen J, He C, … Lu Z (2025). In-depth single-cell transcriptomic exploration of the regenerative dynamics in stony coral. *Communications Biology* 8: 652. doi:[10.1038/s42003-025-08089-6](https://doi.org/10.1038/s42003-025-08089-6)

**Study:** *A. muricata*, 3 colonies, Xisha Islands; 1 cm branch tips cut. 10x scRNA-seq of intact (Control, "day 0") and Day 21 regenerating tissue; bulk RNA-seq time course at 14 days (0–39, 3 replicates); miRNA-seq; PacBio Iso-Seq. Reads were mapped to the authors' own *A. muricata* gene models (`evm.*` IDs, included here), not to an *A. pulchra* reference.

## What is here

`manifest.csv` lists every file with size, md5, source URL, license and whether it is in git.

| Folder / file | What it holds | In git? |
| --- | --- | --- |
| `supplementary/` | The article's supplementary files (Supp Info, Supp Data 1–5, reporting summary) | Yes (CC BY 4.0) |
| `figshare/` | scRNA-seq count matrices in 10x format (Control and Day21: barcodes, features, matrix) and *A. muricata* gene models (CDS, protein, GFF3), from [Figshare 25107968](https://doi.org/10.6084/m9.figshare.25107968) | **No**: no license stated on Figshare, ~91 MB. Rebuild with `download_han2025.sh` |
| `figshare/figshare_article_25107968.json` | Figshare record: file list, md5s, version | Yes |
| `sra_runs_han2025.tsv` | All 54 SRA runs for the study's samples, with dataset, day, replicate, size and download paths | Yes |
| `download_han2025.sh` | Re-downloads everything above and checks Figshare md5s; `--reads` prints raw-read commands | Yes |

### Supplementary Data, sheet by sheet

- **Supp Data 1** (`…data_1_cell_type_markers.xlsx`): `Established_Cell_Markers` (58 literature markers used to name clusters, with *Nematostella* orthologs); `Average_Gene_Expression` (mean expression of 13,295 genes in each of 11 cell types + 2 unassigned clusters, with GO/KEGG).
- **Supp Data 2** (`…data_2_conserved_markers.xlsx`): one sheet per cell type; markers conserved across wounded and unwounded cells (Seurat FindConservedMarkers: p, log2FC, pct.1 = fraction of that cell type expressing, pct.2 = fraction of other cells). **This is the marker source for scoring.** Use pct.2 to keep only markers specific to one cell type.
- **Supp Data 3** (`…data_3_wounded_vs_unwounded_DEGs.xlsx`): within each cell type, genes that differ between wounded and unwounded cells.
- **Supp Data 4**: GO enrichment of those DEGs; CellChat ligand–receptor results.
- **Supp Data 5**: pseudotime heatmaps and GO (Fig. 5e, 5g); **bulk RNA-seq TPM time course** (`Bulk_RNA-seq_Data (TPM)`, ~25,900 genes × 14 days, means across replicates, gene IDs differ from the scRNA-seq `evm` IDs); Fig. 6 and Supp Fig. 19 gene clusters.

### Raw reads (not downloaded)

| Dataset | Runs | Days | Size (.sra) |
| --- | --- | --- | --- |
| Bulk RNA-seq time course | 42 | 0, 3, 6 … 39 (3 reps each) | ~104 GB |
| 10x scRNA-seq | 4 | 0 and 21 (2 libraries each) | ~185 GB |
| miRNA-seq | 6 | 0 and 21 | ~5 GB |
| PacBio Iso-Seq | 2 | — | ~5 GB |

All are in BioProject PRJNA544778 (an umbrella project that also holds other species and studies; `sra_runs_han2025.tsv` keeps only this study's BioSamples SAMN39649527–80 and SAMN16675175–76). 14 of the 54 runs are on NCBI but not yet mirrored to ENA (`in_ena = no`); use NCBI `prefetch` for those. Per the repo rule, reads go on the Keck server, never in git.

## Notes and cautions

- **Gene IDs.** scRNA-seq features use `evm.TU.*` (gene) IDs; Supp Data use `evm.model.*` (transcript) IDs and `EVM%20prediction%20…` labels; the protein FASTA uses `evm.model.*`. Swap `TU` ↔ `model` to join. Bulk TPM uses a separate ID set (`Novel…` and others).
- **Cell counts.** The matrices hold 5,015 (Control) and 4,205 (Day 21) barcodes; the paper reports 4,941 and 4,112 after QC. Apply their QC (Methods) before rebuilding clusters.
- **Cell-type labels are not in the Figshare files.** Labels must be rebuilt by clustering and naming with Supp Data 1–2 markers, or requested from the authors.
- **Cross-species.** For orthology to *A. pulchra* (GCA_044231415.1), use `figshare/AM.longest.filter.pep.fasta`.
- **License.** Supplementary files are CC BY 4.0 with the article. Figshare lists no license, so those files are kept out of this public repo; cite the Figshare DOI when used.
