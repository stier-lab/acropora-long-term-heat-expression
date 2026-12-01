# Heat-review candidates and their overlap with wound genes

*Created: 2026-12-01*
*Last updated: 2026-12-01 (v2: Table 1 directions, Rosic and Zn-MP qualifications)*

This note records how the 14 genes in Table 1 of Molinari, McDougall & Pitt (2025, *Molecular Ecology*, <https://doi.org/10.1111/mec.17753>) were added to `candidate_genes_reference.csv`, and how each relates to the wound candidates already in that table. The per-gene text lives in the CSV; this file keeps the definitions and the source audit.

## What the review is

A synthesis of published cnidarian expression studies, not a primary experiment and not an LTH result. Its literature search ended in 2022. Of 56 genes, 14 responded the same way in at least two coral heat experiments (Table 1). Seven held across at least two genera; the authors call these a candidate biomarker panel (cBATS, Section 4.2). Of the seven, NF-κB rests on four experiments and Zn-MP on three Table 1 rows (see the audit notes); the other five rest on two. The review tallies the sign of each response (up or down); that tally is not a pooled effect size. The authors also say these immune and oxidative genes may mark general stress, not heat alone.

The other seven Table 1 genes are not independent replications. Six (chorion peroxidase, cytochrome c oxidase, cytochrome b, HSP40, NADH, tyrosil-tRNA) come from one study, Rosic et al. 2014 on *A. aspera*, sampled after 1 and 3 days at +6 °C. Only AP-1 rests on two studies.

Checked: Table 1 (p. 6) and Section 4.2 (p. 13) in the full text, 2026-12-01. Directions for the other seven were read visually from Table 1 cell colour (all red, up). The primary studies the review cites were not rechecked.

## How the rows were added

- One CSV row per Table 1 gene, in two groups: `Heat review candidate (Molinari 2025, cross-genus panel)` and `Heat review candidate (Molinari 2025, other Table 1 genes)`.
- The earlier single row "Cross-cnidarian biomarker panel" listed the same seven genes and was removed so they are not counted twice.
- Evidence tier C, the tier this CSV already gives review and meta-analysis rows. None is tier A.
- The broader rows that already cite the review (immune signaling, FGF, ECM enzymes, redox, lectins, ion transport) keep their content; only their `source_check` now records that the review was checked.
- Directions for the seven cross-genus genes are from Section 4.2 text. Directions for the other seven are shown only by cell colour in Table 1; all seven are red (up), read visually on 2026-12-01.

## Overlap categories

- **Exact named marker**: a checked wound study names the same gene.
- **Family or pathway**: a checked wound study names a related gene, the same complex, or the same process, but not this gene. Do not treat as the same locus without orthology mapping.
- **None established**: no checked wound study in the CSV names this gene or a close relative.

Overlap is judged only against wound evidence already checked in the CSV (Xu 2023; van de Water 2015 Mol Ecol and Hydrobiologia; Bonesso 2017; Han 2025).

| Review label | Across genera | Heat direction (review) | Evidence in review | Wound overlap | Wound row it touches |
|---|---|---|---|---|---|
| NF-κB | yes | up | 4 experiments, 2 genera | exact named marker | Innate immune signaling (up at day 4, van de Water 2015 Mol Ecol) |
| C-type lectin | yes | down | 2 experiments (1 h +9 °C; 15 d +4 °C) | family or pathway | Complement and lectin immunity (CTL-2 up, millectin down) |
| FGFR1 / FGFR1a | yes | up | 2 experiments, both 1 h at +9 °C | family or pathway | Early wound growth signal (Xu: FGFRb only) |
| CuZn-SOD | yes | up | 2 experiments (28 d and 12 d at +3 °C) | family or pathway | Oxidative wound response (catalase, peroxidasin, Cyba, AOS-LOX; not SOD) |
| MMP | yes | up | 2 experiments | family or pathway | ECM remodeling enzymes (Xu: ADAMTS, not MMP) |
| Zn-MP | yes | up | 3 Table 1 rows (Császár 2009, 2010; Poquita-Du 2019); prose implies 2 | family or pathway | ECM remodeling enzymes (ADAMTS are zinc metalloproteases; same genes not shown) |
| SLC26 | yes | down | 2 experiments, Porites and Stylophora; no Acropora | none established | (Ion and solute transport; calcification hypothesis only) |
| AP-1 | no | up | 2 studies | family or pathway | Immediate wound response (c-Fos, c-Jun); subunit not named |
| Chorion peroxidase | no | up | 1 study (Rosic 2014; 1 d and 3 d at +6 °C) | none established | (peroxidasin is a different peroxidase) |
| Cytochrome c oxidase | no | up | 1 study (Rosic 2014; 1 d and 3 d at +6 °C) | family or pathway | Energy metabolism (Han: down at day 21; subunit not named) |
| Cytochrome b | no | up | 1 study (Rosic 2014; 1 d and 3 d at +6 °C) | family or pathway | Energy metabolism (process only) |
| HSP40 | no | up | 1 study (Rosic 2014; 1 d and 3 d at +6 °C) | family or pathway | Heat shock chaperones HSP90/HSP40 (checked evidence is HSP90) |
| NADH | no | up | 1 study (Rosic 2014; 1 d and 3 d at +6 °C) | family or pathway | Energy metabolism (process only); not a gene name |
| Tyrosil-tRNA (Table 1 spelling) | no | up | 1 study (Rosic 2014; 1 d and 3 d at +6 °C) | none established | (label does not name a gene) |

## What the overlap means for LTH

A gene that responds to both heat and wounding does not show how regeneration works. For any of these genes, the test is the same as for the skeleton genes: on each sampling day (1, 3, 10), does the wound effect (wounded minus unwounded) differ between 31 and 28 °C? Heated wounded versus ambient wounded alone mixes the two effects, because heat also cut growth in unwounded fragments. A changed wound effect could also come from altered calcification or general stress. There is no RNA from day 15, when radial corallites were scored.

Most review directions come from short or extreme exposures (FGFR1 only after 1 h at +9 °C; the six Rosic genes after 1 and 3 days at +6 °C). LTH is a sustained +3 °C difference (31 vs 28 °C); CuZn-SOD (+3 °C for 12 to 28 days) is the closest match. LTH days 1, 3 and 10 count from wounding, not from the start of heating: fragments had already been at 31 °C for 3 days when they were wounded. Do not match a review exposure length to an LTH sampling day.

## Source audit notes

- Table 1 labels the receptor FGFR1a; Section 4.2 says FGFR1.
- Section 4.2 places one NF-κB result in *A. millepora* after a 5-day, +5 °C exposure, but Table 1 lists no 5-day *A. millepora* experiment (the closest is 9 days at +5 °C). Check the primary study before quoting the duration.
- Zn-MP: Table 1 has three experimental rows (Császár et al. 2009 and 2010 in *A. millepora*; Poquita-Du et al. 2019 in *P. acuta*), while the Section 4.2 prose presents it as a two-experiment result. Qualify any count.
- NADH, tyrosil-tRNA, cytochrome c oxidase and cytochrome b do not name a single locus. Resolve each from the cited primary study before mapping to *A. pulchra*.
- The review PDF is not stored in this repo.
