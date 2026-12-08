# Heat, healing and regeneration: combined candidate guide

Prepared 1 December 2026; heat-review overlap updated 8 December 2026. For interpretation and annotation of the LTH expression results. These are literature candidates, not genes shown to respond in LTH. This synthesis follows preliminary expression results and should not be described as a preregistered test.

The question is whether heat and injury use some of the same cellular responses, and whether heat changes the response to injury. Shared genes alone cannot answer the second question. We also need candidates for rebuilding tissue and skeleton, even when they are absent from the heat shortlist.

## Files to use together

- [Full combined reference table](candidate_genes_reference.csv): 59 entries with evidence, sources, qualifications and proposed uses. Entries include genes, families and processes; this is **not 59 distinct genes**. Several entries cover the same genes.
- [Heat-review overlap audit](heat_wound_candidate_overlap.md): all 14 Molinari Table 1 entries, their heat directions and the distinction between the same named marker and a shared process.
- This guide: a working shortlist and the comparisons that would make it useful. No gene IDs, expression effects or module assignments have been inferred from names.

## Working shortlist

Here, “same named marker” means that studies use the same name. It does not establish that the corresponding genes in different species are equivalent. “Process overlap” means related biological work, sometimes performed by different genes. Up and down refer to the cited experiments, not a universal prediction.

| Candidate names to map | Heat evidence | Healing or regeneration evidence | What to ask in LTH |
|---|---|---|---|
| **NF-κB** | Up in the heat review's consistent-response panel | Up at day 4 after injury in the reef time course; at 24 h, down only under heat; lower in wounded cells at day 21 | The only shortlist gene with a direct heat-by-injury result. Does the wound effect at D1 differ between 31 and 28 °C, and in which direction at D10? |
| **c-Fos, c-Jun; AP-1** | AP-1 appears in the heat review; it does not identify a subunit | c-Fos responds after injury; c-Jun has prior heat-by-injury evidence | AP-1 is a protein complex, not one gene. Map Fos and Jun separately. Prioritize c-Jun for the Day 1 interaction, without assuming the earlier result repeats. |
| **TRAF6, TIR-1, ERK2, MEKK1, p38** | The factorial heat-and-injury study provides direct context | Immune and wound signaling, with gene-specific timing and directions | TRAF6 is a useful interaction candidate. Treat the other signaling genes separately rather than averaging them as though all should increase. |
| **CTL-2, millectin, C3, Bf, Tx60, apextrin** | Lectins and complement respond to heat; the review's C-type lectin decreases | Wound responses differ among members; CTL-2 and millectin do not move together | A shared immune/symbiosis process. Establish which lectin the heat marker represents before calling it the same gene. |
| **CuZn-SOD; catalase, peroxidasin, Cyba, AOS-LOX** | CuZn-SOD increases in review studies with sustained +3 °C exposures | Several oxidative-response genes respond to wounding; catalase has prior interaction evidence | CuZn-SOD is now a same named marker: higher in wounded epidermis at day 21 (Han), as with heat. SOD and catalase are not interchangeable. Catalase's interaction direction is inconsistent within Bonesso's text, so do not impose a directional prediction. |
| **ADAMTS, MMP, zinc metalloproteases** | MMP and Zn-MP increase in the review panel | Xu supports ADAMTS during early wound repair | These enzymes remodel the material around cells. MMP-24/25 fell in wounded cells at day 21 (Han), opposite to heat, and also mark mature calicoblasts. Resolve gene families before testing overlap; the broad Zn-MP label may duplicate a more specific annotation. |
| **FGF ligands, FGFRb, Sprouty; FGFR1/1a** | The review's FGFR response comes from brief, extreme heat | FGF signaling is prominent early after injury, with receptor-specific responses | FGFR1-A rose at first calcification in *Porites lobata* micro-fragments (Lock 2022), the same name as the review's FGFR1a; it is not established as Xu's FGFRb. Our first RNA sample may miss the earliest response. |
| **Wnt ligands, Wntless, beta-catenin, APC** | No direct overlap established with the 14-marker heat shortlist | Early wound-patterning candidates in Xu | Retain as regeneration candidates even without heat-marker status. Test whether heat changes their wound response; do not substitute an unverified Wnt3 label. |
| **Galaxin 2, SAARP2, mucin, USOMP genes; carbonic anhydrase 2; collagens** | Heat effects on these exact genes remain an LTH question | Wound/skeleton-building evidence in Xu and Han, with different timing and directions among genes | Main candidates for linking later regeneration to expression. Compare the wound effect at each temperature, especially Day 10. Do not predict that every skeletal gene increases. |
| **SLC26; SLC4 candidates** | SLC26 decreases in the review panel | No checked wound evidence establishes SLC26; Han's top marker of symbiont-hosting cells is a sulfate transporter-like gene of unchecked family; SLC4 naming also needs verification | An exploratory transport/calcification link. SLC26 and SLC4 are different families, not alternative names for one candidate. |
| **HSP70, HSP90, HSP40/DnaJ; protein-turnover and mitochondrial genes** | Broad stress candidates; HSP40 is in the review | Support varies by gene and study; chronic heat did not consistently induce the classic heat-shock genes in Bonesso | Useful context for general stress and energy demand. Absence of an HSP increase does not establish absence of heat stress. |

The first seven rows combine the [heat review](https://doi.org/10.1111/mec.17753) with the existing source-checked wound records: [van de Water's reef time course](https://doi.org/10.1111/mec.13257), [the factorial heat-and-injury experiment](https://doi.org/10.1007/s10750-015-2243-z), [Xu](https://doi.org/10.3389/fevo.2022.979278), [Bonesso](https://doi.org/10.7717/peerj.3719), [Han](https://doi.org/10.1038/s42003-025-08089-6) (including its Supplementary Data 3) and [Lock](https://doi.org/10.1002/ece3.9345). The full CSV retains evidence and qualifications for each source. Heat-review primary studies have not all been independently rechecked.

Of the **14 entries in the Molinari shortlist**, the audit (updated 8 December 2026) classifies five as same named wound markers (NF-κB, CuZn-SOD, FGFR1a, HSP40, AP-1), six as family/process overlap and three as no established overlap. The direction often depends on time since wounding: early fragmentation and injury responses mostly share heat's direction, while several of the same names are lower in wounded cells at day 21. This is a classification of that shortlist against our checked wound evidence, not an overlap count across the entire literature. It is not a statistical enrichment result. Six of the review entries come from one study at two sampling times; they are not independent confirmations.

Keep chorion peroxidase, “NADH” and “tyrosil-tRNA” in the full table for source resolution. The latter two are not adequate gene identifiers. Broad entries for cell adhesion, cytoskeleton, calcium handling, protein turnover and other processes also remain available, but need their source checks before being promoted to specific genes. Protein fluorescence and enzyme activity are not transcript measurements.

## What the analyses could distinguish

| Explanation | Pattern to look for | What it would and would not mean |
|---|---|---|
| Shared stress response | Heat and injury alter some of the same mapped genes in the same direction | Supports shared responses. It does not establish that heat changes healing or that these genes improve tolerance. |
| Heat changes the wound response | The wounded-versus-unwounded expression difference changes with temperature | Supports an interaction. For a gene normally induced by injury, a smaller increase under heat is consistent with suppression; reversed or amplified responses are also possible. |
| General reduction in growth or calcification | Skeleton-related expression is lower under heat in both wound states, with a similar wound effect | Consistent with a general heat effect rather than a wound-specific change. Expression alone cannot establish the cause of reduced calcification. |
| Different timing or cell composition | Responses shift among Days 1, 3 and 10, or track changes in cell-type marker expression | Could explain bulk expression without each cell changing its regulation. Three destructive sampling times cannot fully distinguish delay, cell loss and altered regulation. |

For each day, estimate four comparisons on the model's log2 expression scale:

- Wound effect at 28 °C: wounded minus unwounded at 28 °C.
- Wound effect at 31 °C: wounded minus unwounded at 31 °C.
- Heat effect in unwounded fragments: 31 minus 28 °C among unwounded fragments.
- **Heat-by-wound interaction: wound effect at 31 °C minus wound effect at 28 °C.**

If injury doubles expression at 28 °C but has no effect at 31 °C, the wound effects are +1 and 0 log2 units and the interaction is −1. That is a hypothetical illustration, not a result. A negative interaction does not always mean suppression: interpretation depends on the two wound effects.

A gene significant at one temperature but not the other is not, by itself, evidence of an interaction. Likewise, a significant Day 10 result and a nonsignificant Day 1 result do not establish a change between days without a direct comparison. Report effect sizes and uncertainty alongside multiple-testing-adjusted results.

## Fit with the expression pipeline

The methods snapshot identifies the Conn et al. *A. pulchra* assembly **GCA_044231415.1**, its reference annotations and transcript-to-gene aggregation. Start with those existing gene IDs. The [genome paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11985253/) is a resource for mapping candidates, not evidence that a candidate responds in this experiment.

- Build a mapping table with literature name, source, reference gene ID, annotation/sequence evidence, match confidence, and any one-to-many matches. Keep ambiguous and unmapped entries visible. Do not count several transcripts of one gene as independent candidates.
- Join mapped IDs to the full gene-level results for Days 1, 3 and 10 and to the co-expression modules (groups of genes whose expression varies together). Retain genes with unknown functions in the genome-wide analysis.
- For each gene, retain the four comparisons above, uncertainty, adjusted P values, expression level, module and mapping confidence. A likelihood-ratio test alone does not supply direction; use the corresponding signed contrasts.
- Separate same-direction overlap (both up or both down) from opposite-direction overlap. Use an explicitly defined common set of tested genes for each overlap test. Account for the several days, direction categories and gene sets tested. Candidate selection must not replace genome-wide testing.
- Ask which modules contain more mapped candidates than expected, using genes eligible for module assignment as the comparison set. Record candidate-set overlap and mapping coverage; do not treat duplicate literature names as additional evidence.
- Inspect cluster consistency and settle tank handling before treating interaction tests as definitive. Temperature was assigned to tanks; a genetic-cluster term does not by itself account for tank replication.

A useful eventual figure would show the two wound effects side by side for each well-mapped candidate, with an adjacent interaction estimate and uncertainty, split by day. A separate heat-versus-wound effect plot could show concordant and opposite responses, with selected candidates labeled. Neither plot should be filled with invented values while gene-level results are unavailable locally.

Day 1 can address early repair, although it misses earlier peaks; Day 3 adds a view of the developing tip; Day 10 is closest to the later rebuilding difference. These days count from wounding, after three days at the treatment temperature. There is no Day 15 RNA and no pre-heat RNA baseline. The RNA fragments are not the fragments followed to Day 15. Symbiont density can be matched to the same sampled fragment; later growth and regeneration can only be compared at the group level. Because symbiont loss may itself be caused by treatment, adjustment for it belongs in a clearly labeled sensitivity analysis, not automatically in the primary model.

The useful outcome is to distinguish **shared stress responses, heat-altered wound responses and general effects on skeleton building**. Even a convincing expression pattern would identify a mechanism to investigate, not establish causation or individual co-tolerance.
