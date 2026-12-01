# RNA-seq

*Last updated: 2026-12-01*

144 margin libraries (Days 1, 3 and 10; both temperatures and wound states; patches A, C and D) are being processed at UC Davis by Rachael Bay and Shreya.

## Status (2026-12-01, team email thread read through 2026-11-30)

- Preliminary expression results were shown to the team on 2026-11-17. No count matrix or gene lists have been delivered to this repo, and no expression model has been fitted here. When counts arrive, they go in `data/raw/sequencing/`.
- The current proposal is a separate model at each sampling day: expression ~ wounding × temperature + host cluster, fitted at Days 1, 3 and 10, with PCA within host clusters, a revised co-expression network and gene annotation. Shreya proposed it (2026-11-23); Molly supports per-day wounding × heat tests at Days 1 and 10, plus Day 3 (2026-11-21). No final decision has been recorded. This replaces the full three-way model as the default; see Section 0 of the plan.
- Still unresolved: temperature was applied to whole tanks, and adding host cluster to the model does not deal with that. How tanks enter the model, and which terms the design can estimate, are open.
- Molly asked whether heat alters calcification or the regeneration program itself; that is an open question for the analysis, not a result.
- Candidate genes are hypotheses to test, not findings. Pathway suggestions from an unpublished ICRS poster are unverified and are not in the candidate table.

| Need | File |
|---|---|
| Analysis plan (anchors set 2026-11-12; current proposal 2026-12-01) | `expression_integration_analysis_plan.md` |
| Candidate genes from the literature | `candidate_genes_reference.csv` |
| Candidate-gene web page (built from the CSV) | [`LTH_candidate_genes.html`](https://stier-lab.github.io/acropora-long-term-heat-expression/team_summary/LTH_candidate_genes.html); rebuild with `python3 docs/rnaseq/build_candidate_genes_page.py` |
| Per-library covariates: treatment, tank, day, symbiont density, host cluster, symbiont read shares | `output/tables/43_final_snp_rnaseq_covariates.csv` |
| Notes on the genetic and symbiont data | `docs/DATA_NOTES.md` |

The expression samples are destructively sampled fragments, not the 48 fragments followed to Day 15, and they come from before any fragment budded. Expression can test group differences (heat, wounding, patch), but it can't be matched to an individual fragment's regrowth. The only phenotype measured on the same fragment as a library is symbiont density from that fragment's biopsy. Day 15 responses (growth, color, regeneration stages) link to expression only at the group level.
