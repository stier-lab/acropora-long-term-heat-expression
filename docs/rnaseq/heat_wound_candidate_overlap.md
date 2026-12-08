# Heat-review candidates and their overlap with wound genes

*Created: 2026-12-01*
*Last updated: 2026-12-08 (v3: rechecked against the regeneration literature; five same-named markers, six family or process, three none)*

This note records how the 14 genes in Table 1 of Molinari, McDougall & Pitt (2025, *Molecular Ecology*, <https://doi.org/10.1111/mec.17753>) were added to `candidate_genes_reference.csv`, and how each relates to the wound candidates in that table. The per-gene text lives in the CSV; this file keeps the definitions, the source audit and the overall pattern.

## What the review is

A synthesis of published cnidarian expression studies, not a primary experiment and not an LTH result. Its literature search ended in 2022. Of 56 genes, 14 responded the same way in at least two coral heat experiments (Table 1). Seven held across at least two genera; the authors call these a candidate biomarker panel (cBATS, Section 4.2). Of the seven, NF-κB rests on four experiments and Zn-MP on three Table 1 rows (see the audit notes); the other five rest on two. The review tallies the sign of each response (up or down); that tally is not a pooled effect size. The authors also say these immune and oxidative genes may mark general stress, not heat alone.

The other seven Table 1 genes are not independent replications. Six (chorion peroxidase, cytochrome c oxidase, cytochrome b, HSP40, NADH, tyrosil-tRNA) come from one study, Rosic et al. 2014 on *A. aspera*, sampled after 1 and 3 days at +6 °C. Only AP-1 rests on two studies.

Checked: Table 1 (p. 6) and Section 4.2 (p. 13) in the full text, 2026-12-01. Directions for the other seven were read visually from Table 1 cell colour (all red, up). The primary studies the review cites were not rechecked.

## How the rows were added

- One CSV row per Table 1 gene, in two groups: `Heat review candidate (Molinari 2025, cross-genus panel)` and `Heat review candidate (Molinari 2025, other Table 1 genes)`.
- The earlier single row "Cross-cnidarian biomarker panel" listed the same seven genes and was removed so they are not counted twice.
- Evidence tier C, the tier this CSV already gives review and meta-analysis rows. None is tier A.
- The broader rows that cite the review (immune signaling, FGF, ECM enzymes, redox, chaperones, energy, ion transport) keep their content; v3 added the new wound evidence to them and updated `source_check`.

## Overlap categories

- **Exact named marker**: a checked wound or regeneration study annotates a gene with the review's label or its standard synonym (for example DNAJB1 for HSP40). Annotation names are transferred across species, so this is not established orthology.
- **Family or pathway**: a checked wound study names a related gene, the same complex, or the same process, but not this label. Do not treat as the same locus without orthology mapping.
- **None established**: no checked wound study names this gene as wound-responsive.

## Sources checked for the v3 update (2026-12-08)

The regeneration review's PDF library (309 PDFs in `coral-regeneration-review/literature`, including all wound sources already in the CSV) was converted to text and searched for each of the 14 labels and their common synonyms. Papers with hits were read where the hit fell. Four sources changed or added overlap evidence:

- **van de Water et al. 2015, Hydrobiologia** (*A. aspera*, aquaria, factorial heat × injury, 24 h; doi:10.1007/s10750-015-2243-z). NF-κB fell after injury, significantly only at high temperature. Millectin and HL-2 rose with heat and did not change with injury; CTL-1 and CTL-2 were below detection.
- **Lock & Bentlage 2022, Ecology and Evolution** (*Porites lobata* micro-fragments, no heat treatment; doi:10.1002/ece3.9345). Sampled before cutting, 24 h after cutting, at the first signs of calcification along cut margins (about 3 weeks), at 2 months, and after outplanting; one fragment per colony per time. At 24 h: HSP70, HSP90 and DnaJ-like HSP40s up; ten NADH dehydrogenase, five cytochrome c oxidase and three cytochrome b-c1 subunits up; four growth factors and receptors down. FGFR1-A up at first calcification relative to 24 h.
- **Han et al. 2025, Communications Biology, Supplementary Data 3** (*A. muricata*, single-cell, wounded vs unwounded cells within each of 11 cell types, day 21; doi:10.1038/s42003-025-08089-6). Filtered at adjusted p < 0.05. The file is in `data/external/han2025/supplementary/`.
- **Bonesso et al. 2017, PeerJ** (*A. aspera*, heat × injury). HSP70 and HSP90 responded to temperature with no temperature × injury interaction; catalase showed an interaction at day 4. SOD is discussed but was not measured. Already in the CSV; rechecked.

## Overlap table

Directions: heat from the review; wound from the source and time named.

| Review label | Across genera | Heat (review) | Wound overlap | Wound evidence and direction |
|---|---|---|---|---|
| NF-κB | yes | up | exact named marker | Up at day 4 in situ (van de Water 2015 Mol Ecol). Down at 24 h, significant only under heat (van de Water 2015 Hydrobiologia: the only direct heat × injury result among the 14). NF-κB p105-like lower in wounded gastrodermis and calicoblasts at day 21 (Han) |
| CuZn-SOD | yes | up | exact named marker | SOD [Cu-Zn] 1 higher in wounded epidermis at day 21 (Han; log2FC 2.0). No heat × injury test |
| FGFR1 / FGFR1a | yes | up | exact named marker | FGFR1-A up at first calcification relative to 24 h after cutting (Lock). Xu's 6 h wound receptor is FGFRb, not FGFR1a |
| HSP40 | no | up | exact named marker | DnaJ-like HSP40s up 24 h after cutting (Lock). DNAJB1-like and dnaJ homolog 1-like lower in wounded epidermis, calicoblasts, gastrodermis and gland cells at day 21 (Han) |
| AP-1 | no | up | exact named marker (by label) | Han's "transcription factor AP-1-like" lower in wounded calicoblasts and epidermis at day 21, with c-Fos-like. Early: c-Fos up at 6 h (Xu), c-Jun up at 24 h and more under heat (van de Water 2015 Hydrobiologia). No source names the AP-1 subunit |
| C-type lectin | yes | down | family or pathway | After injury, CTL-2 up and millectin down (van de Water 2015 Mol Ecol). Millectin up with heat, unchanged by injury at 24 h (van de Water 2015 Hydrobiologia) |
| MMP | yes | up | family or pathway | MMP-24-like and MMP-25-like lower in wounded calicoblasts (MMP-25 log2FC −3.4), gastrodermis and epidermis at day 21 (Han); both mark calicoblasts. Xu: ADAMTS up at 6 h |
| Zn-MP | yes | up | family or pathway | Zinc metalloproteinase nas-6 (astacin) lower in wounded gastrodermis at day 21 (Han). Xu's ADAMTS are zinc metalloproteases, up at 6 h |
| Cytochrome c oxidase | no | up | family or pathway | Five subunits up 24 h after cutting (Lock). Subunits 5A, 6A, 6C, 7A lower in wounded gastrodermis at day 21 (Han) |
| Cytochrome b | no | up | family or pathway | Three cytochrome b-c1 subunits up at 24 h (Lock); subunit 7 lower at day 21 (Han). Complex III subunits, not mitochondrial cytochrome b itself |
| NADH | no | up | family or pathway | Ten NADH dehydrogenase subunits up 24 h after cutting (Lock). Label is not a gene name |
| SLC26 | yes | down | none established | Not wound-responsive in any checked study. Han's strongest marker of symbiont-hosting cells is a sulfate transporter-like gene (XP_044172513.1); its family is not checked |
| Chorion peroxidase | no | up | none established | Han: a peroxidase-like gene lower and peroxidasin higher in wounded epidermis at day 21; neither is identified as chorion peroxidase |
| Tyrosil-tRNA | no | up | none established | No mention in the 309-PDF library |

v2 (2026-12-01) counted 1 exact, 10 family or pathway and 3 none. The change comes from new wound sources, not from a change in the definitions: CuZn-SOD, HSP40 and AP-1 moved on Han's Supplementary Data 3, and FGFR1a moved on Lock.

## Where the heat genes meet the wound genes

- **The direction depends on time since wounding.** In the first day, injury or cutting moves most of these genes the same way heat does: HSP40, the mitochondrial subunits, c-Fos and c-Jun go up. In regenerating tissue at day 21, many of the same names are lower in wounded cells: NF-κB, HSP40, AP-1, MMP-24/25 and several cytochrome c oxidase subunits. CuZn-SOD (up) is the exception at day 21.
- **Only one gene has a direct test of heat × injury.** NF-κB fell 24 h after injury only in heated corals. That is an interaction, and it runs opposite to heat alone in the review. It comes from one study with two aquaria per temperature.
- **Some day-21 changes may track cell composition.** MMP-24 and MMP-25 mark mature calicoblasts in unwounded tissue, and wounded tissue had far fewer calicoblasts (19.5% vs 5.3% of cells). Their drop in wounded calicoblasts may reflect younger calicoblasts, not changed regulation in the same cells. Likewise, if the sulfate transporter-like symbiocyte marker is an SLC26, a heat decrease in SLC26 could mean fewer symbiont-hosting cells. Heated LTH fragments lost most of their symbionts.

## What the overlap means for LTH

A gene that responds to both heat and wounding does not show how regeneration works. For any of these genes, the test is the same as for the skeleton genes: on each sampling day (1, 3, 10), does the wound effect (wounded minus unwounded) differ between 31 and 28 °C? Heated wounded versus ambient wounded alone mixes the two effects, because heat also cut growth in unwounded fragments. A changed wound effect could also come from altered calcification, general stress or a shift in cell composition. There is no RNA from day 15, when radial corallites were scored.

From the timing pattern above: at D1, prior work predicts wound effects in the same direction as heat for HSP40 and the mitochondrial genes, and a lower NF-κB in heated wounded fragments. D10 is closer to Lock's first calcification than to Han's day 21, so no direction is predicted for D10.

Most review directions come from short or extreme exposures (FGFR1 only after 1 h at +9 °C; the six Rosic genes after 1 and 3 days at +6 °C). LTH is a sustained +3 °C difference (31 vs 28 °C); CuZn-SOD (+3 °C for 12 to 28 days) is the closest match. LTH days 1, 3 and 10 count from wounding, not from the start of heating: fragments had already been at 31 °C for 3 days when they were wounded. Do not match a review exposure length to an LTH sampling day.

## Source audit notes

- Table 1 labels the receptor FGFR1a; Section 4.2 says FGFR1.
- Section 4.2 places one NF-κB result in *A. millepora* after a 5-day, +5 °C exposure, but Table 1 lists no 5-day *A. millepora* experiment (the closest is 9 days at +5 °C). Check the primary study before quoting the duration.
- Zn-MP: Table 1 has three experimental rows (Császár et al. 2009 and 2010 in *A. millepora*; Poquita-Du et al. 2019 in *P. acuta*), while the Section 4.2 prose presents it as a two-experiment result. Qualify any count.
- NADH, tyrosil-tRNA, cytochrome c oxidase and cytochrome b do not name a single locus. Resolve each from the cited primary study before mapping to *A. pulchra*.
- Han Supplementary Data 3 tests individual cells from three colonies; the adjusted p values treat cells, not colonies, as replicates, so they overstate the evidence for a colony-level difference. Han's gene names are BLAST annotations to other species' proteins (for example, SOD [Cu-Zn] 1 annotated from a *Stylophora pistillata* protein).
- Lock 2022 sampled one fragment per colony per time point, with no heat treatment.
- The review PDF is not stored in this repo.
