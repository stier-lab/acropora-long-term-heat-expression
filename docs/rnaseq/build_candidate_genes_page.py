#!/usr/bin/env python3
"""Build docs/team_summary/LTH_candidate_genes.html from candidate_genes_reference.csv.

Run from the repo root:  python3 docs/rnaseq/build_candidate_genes_page.py
The CSV is the source of truth for the full gene list; the summary sections,
prediction sketches, timeline and the shortlist, comparisons and mapping workflow
(taken from combined_candidate_gene_guide.md) are written here. Rebuild after
editing any of them. The build stops if the CSV entry or overlap counts no longer
match the page text.
No dependencies beyond Python 3.
"""
import csv
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV = ROOT / "docs" / "rnaseq" / "candidate_genes_reference.csv"
OUT = ROOT / "docs" / "team_summary" / "LTH_candidate_genes.html"
UPDATED = "8 December 2026"

e = html.escape

# Gene sets: (name, genes, D1 prediction, D10 prediction)
SETS = [
    ("Early wound response",
     "c-Fos, c-Jun, JNK and ERK kinases, Toll-like receptors, NF-κB, TRAF6, lectins, complement",
     "Wounded differ from unwounded at both temperatures. Heat changed this little in <i>A. aspera</i>; c-Jun rose more under heat.",
     "A second rise is possible: c-Fos, ERK2 and TRAF6 rose again at day 10 in <i>A. aspera</i>."),
    ("Skeleton building",
     "Galaxin 2, Saarp2, mucin, Usomp, carbonic anhydrase 2, collagens, calicoblast markers",
     "Little change yet. These genes rose in mid-to-late regrowth in <i>A. muricata</i>.",
     "The key comparison: does the wound effect on these genes differ between 31 and 28 °C? Directions differed among these genes in earlier studies, so do not expect every one to rise."),
    ("Heat stress and energy",
     "Ribosomal and mitochondrial genes, antioxidant genes, heat shock proteins",
     "Differ between temperatures in wounded and unwounded fragments alike.",
     "Same. Chronic 32 °C did not raise HSP70 or HSP90 in <i>A. aspera</i>, so expect a weak heat shock signal."),
]

# Studies: (short name, url, one-line design, one-line finding)
STUDIES = [
    ("Xu et al. 2023", "https://doi.org/10.3389/fevo.2022.979278",
     "<i>A. millepora</i>, aquaria, 6 h to 10 days",
     "Wnt, FGF, ADAMTS, galaxin and c-Fos peak 6 h after wounding."),
    ("van de Water et al. 2015a", "https://doi.org/10.1111/mec.13257",
     "<i>A. aspera</i>, on the reef, 16 h to 10 days",
     "Immune genes respond in waves; c-Fos rises at days 4 and 10; c-Jun never changes."),
    ("van de Water et al. 2015b", "https://doi.org/10.1007/s10750-015-2243-z",
     "<i>A. aspera</i>, heat then wounding, 24 h",
     "Heat changes the wound response little; c-Jun rises more under heat. Two aquaria per temperature."),
    ("Bonesso et al. 2017", "https://doi.org/10.7717/peerj.3719",
     "<i>A. aspera</i>, tips removed, 26 vs 32 °C, 12 days",
     "Heat halves tip regrowth; HSP70 and HSP90 do not rise."),
    ("Han et al. 2025", "https://doi.org/10.1038/s42003-025-08089-6",
     "<i>A. muricata</i>, tips cut, to 39 days; single cells at day 21",
     "Skeleton-building genes rise in mid-to-late regrowth, which peaks at days 15–27."),
    ("Molinari et al. 2025", "https://doi.org/10.1111/mec.17753",
     "review of cnidarian stress-expression studies",
     "14 genes respond consistently to heat; seven of them across genera."),
]

CAUTIONS = [
    "Heat also cut growth in unwounded fragments (10.2% vs 16.0%), so heated versus ambient wounded fragments alone cannot show that heat blocks regrowth.",
    "Heated fragments lost most of their symbionts. Fewer symbiont-hosting cells can shift host expression without any gene changing its regulation, so check key results against each sample's symbiont density.",
    "Our D1 sample (24 h) may miss the earliest wound peak, which came at 6 h in <i>A. millepora</i>.",
    "The skeleton-building genes come from one single-cell study at day 21 in a slower-regenerating species.",
    "Fluorescent protein results in the wounding studies are protein, not RNA, so they do not predict our data.",
]


REVIEW_URL = "https://doi.org/10.1111/mec.17753"
REVIEW_GROUP = "Heat review candidate (Molinari 2025"
OVERLAP_ORDER = ("exact named marker", "family or pathway", "none established")
# CSV category -> wording used on the page and in combined_candidate_gene_guide.md
OVERLAP_LABEL = {"exact named marker": "same named marker",
                 "family or pathway": "family or process",
                 "none established": "no established overlap"}
EXPECTED_ENTRIES, EXPECTED_REVIEW = 59, 14
EXPECTED_OVERLAP = {"exact named marker": 5, "family or pathway": 6, "none established": 3}

# Where the heat review meets the wound list, in plain words. The per-gene detail is in the CSV.
REVIEW_OVERLAP = [
    "<b>Same named marker (5).</b> NF-κB, CuZn-SOD, FGFR1a, HSP40 and AP-1. NF-κB has the only direct heat-by-injury result: 24 h after injury it fell, significantly only in heated <i>A. aspera</i> (van de Water 2015b), the opposite sign to heat alone; injury raised it at day 4 (van de Water 2015a) and wounded cells had less at day 21 (Han 2025). CuZn-SOD rose in wounded epidermis at day 21 (Han), the same direction as heat. FGFR1-A rose in <i>Porites lobata</i> micro-fragments at first calcification (Lock 2022). HSP40 (DNAJB1) rose 24 h after micro-fragmentation (Lock) but was lower in wounded cells at day 21 (Han). Han names an AP-1-like gene, lower at day 21, without a subunit. A shared name does not establish that the genes in different species are equivalent.",
    "<b>Family or process (6).</b> C-type lectin: the review's lectin went down with heat; after injury CTL-2 went up and millectin went down, and millectin rose with heat but not injury in the factorial study. MMP-24 and MMP-25 and an astacin zinc metalloprotease were lower in wounded cells at day 21 (Han), opposite to heat; Xu's early ADAMTS genes rose. Cytochrome c oxidase, cytochrome b-c1 and NADH dehydrogenase subunits rose 24 h after micro-fragmentation (Lock), as with heat, but several were lower at day 21 (Han).",
    "<b>No established overlap (3).</b> SLC26, chorion peroxidase and tyrosil-tRNA. Han's strongest marker of symbiont-hosting cells is a sulfate transporter-like gene; if it is an SLC26, a heat decrease could reflect symbiont loss. SLC26 could also bear on calcification, but both links are hypotheses.",
]

# Prioritized shortlist from combined_candidate_gene_guide.md:
# (candidate names to map, heat evidence, healing or regeneration evidence, what to ask in LTH)
SHORTLIST = [
    ("NF-κB",
     "Up in the heat review's consistent-response panel.",
     "Up at day 4 after injury in the reef time course; at 24 h, down only under heat; lower in wounded cells at day 21.",
     "The only shortlist gene with a direct heat-by-injury result. Does the wound effect at D1 differ between 31 and 28 °C, and in which direction at D10?"),
    ("c-Fos, c-Jun; AP-1",
     "AP-1 appears in the heat review; it does not identify a subunit.",
     "c-Fos responds after injury; c-Jun has prior heat-by-injury evidence.",
     "AP-1 is a protein complex, not one gene. Map Fos and Jun separately. Prioritize c-Jun for the Day 1 interaction, without assuming the earlier result repeats."),
    ("TRAF6, TIR-1, ERK2, MEKK1, p38",
     "The factorial heat-and-injury study gives direct context.",
     "Immune and wound signaling, with timing and direction that differ by gene.",
     "TRAF6 is a useful interaction candidate. Treat the other signaling genes separately rather than averaging them as though all should increase."),
    ("CTL-2, millectin, C3, Bf, Tx60, apextrin",
     "Lectins and complement respond to heat; the review's C-type lectin decreases.",
     "Wound responses differ among members; CTL-2 and millectin do not move together.",
     "A shared immune and symbiosis process. Establish which lectin the heat marker represents before calling it the same gene."),
    ("CuZn-SOD; catalase, peroxidasin, Cyba, AOS-LOX",
     "CuZn-SOD increases in review studies with sustained +3 °C exposures.",
     "Several oxidative-response genes respond to wounding; catalase has prior interaction evidence.",
     "CuZn-SOD is now a same named marker: higher in wounded epidermis at day 21 (Han), as with heat. SOD and catalase are not interchangeable. Bonesso's text is inconsistent about the direction of catalase's interaction, so do not impose a directional prediction."),
    ("ADAMTS, MMP, zinc metalloproteases",
     "MMP and Zn-MP increase in the review panel.",
     "Xu supports ADAMTS during early wound repair.",
     "These enzymes remodel the material around cells. MMP-24/25 fell in wounded cells at day 21 (Han), opposite to heat, and also mark mature calicoblasts. Resolve gene families before testing overlap; the broad Zn-MP label may duplicate a more specific annotation."),
    ("FGF ligands, FGFRb, Sprouty; FGFR1/1a",
     "The review's FGFR response comes from brief, extreme heat.",
     "FGF signaling is prominent early after injury, with receptor-specific responses.",
     "FGFR1-A rose at first calcification in <i>Porites lobata</i> micro-fragments (Lock 2022), the same name as the review's FGFR1a; it is not established as Xu's FGFRb. Our first RNA sample may miss the earliest response."),
    ("Wnt ligands, Wntless, beta-catenin, APC",
     "No overlap established with the 14-entry heat shortlist.",
     "Early wound-patterning candidates in Xu.",
     "Keep as regeneration candidates even without heat-marker status. Test whether heat changes their wound response; do not substitute an unverified Wnt3 label."),
    ("Galaxin 2, SAARP2, mucin, USOMP genes; carbonic anhydrase 2; collagens",
     "Heat effects on these exact genes are still an LTH question.",
     "Wound and skeleton-building evidence in Xu and Han, with timing and direction that differ among genes.",
     "Main candidates for linking later regeneration to expression. Compare the wound effect at each temperature, especially at Day 10. Do not predict that every skeletal gene increases."),
    ("SLC26; SLC4 candidates",
     "SLC26 decreases in the review panel.",
     "No checked wound evidence for SLC26; Han's top marker of symbiont-hosting cells is a sulfate transporter-like gene of unchecked family. SLC4 naming also needs checking.",
     "An exploratory transport and calcification link. SLC26 and SLC4 are different families, not two names for one candidate."),
    ("HSP70, HSP90, HSP40/DnaJ; protein-turnover and mitochondrial genes",
     "Broad stress candidates; HSP40 is in the review.",
     "Support varies by gene and study; chronic heat did not consistently induce the classic heat shock genes in Bonesso.",
     "Context for general stress and energy demand. No HSP increase does not mean no heat stress."),
]

# What the analyses could distinguish: (explanation, pattern, what it would and would not mean)
EXPLAIN = [
    ("Shared stress response",
     "Heat and injury change some of the same mapped genes in the same direction.",
     "Supports shared responses. It does not show that heat changes healing or that these genes improve tolerance."),
    ("Heat changes the wound response",
     "The wounded-minus-unwounded difference changes with temperature.",
     "Supports an interaction. For a gene that injury normally raises, a smaller rise under heat fits suppression; reversed or larger responses are also possible."),
    ("General drop in growth or calcification",
     "Skeleton-related expression is lower under heat in both wound states, with a similar wound effect.",
     "Fits a general heat effect rather than a wound-specific change. Expression alone cannot show why calcification fell."),
    ("Different timing or cell make-up",
     "Responses shift among Days 1, 3 and 10, or track changes in cell-type marker genes.",
     "Could produce bulk expression changes without any cell changing its regulation. Three destructive sampling days cannot fully separate delay, cell loss and altered regulation."),
]

# From annotation to results; follows "Fit with the expression pipeline" in the guide.
WORKFLOW = [
    "Build a mapping table: literature name, source, reference gene ID, annotation or sequence evidence, match confidence, and any one-to-many matches. Keep ambiguous and unmapped entries visible. Several transcripts of one gene count as one candidate.",
    "Join the mapped IDs to the full gene-level results for Days 1, 3 and 10 and to the co-expression modules (groups of genes whose expression rises and falls together). Keep genes of unknown function in the genome-wide analysis.",
    "For each gene, keep the four comparisons above with their uncertainty, adjusted P values, expression level, module and mapping confidence. A likelihood-ratio test alone gives no direction; use the matching signed contrasts.",
    "Separate same-direction overlap (both up or both down) from opposite-direction overlap. Define the common set of tested genes for each overlap test, and account for the several days, direction categories and gene sets tested. Candidate lists do not replace genome-wide testing.",
    "Ask which modules hold more mapped candidates than expected, using genes eligible for module assignment as the comparison set. Report mapping coverage; duplicate literature names are not extra evidence.",
    "Check cluster consistency and settle how tanks enter the model before treating interaction tests as definitive. Temperature was assigned to whole tanks; a genetic-cluster term does not by itself account for tank replication.",
]

# What Days 1, 3 and 10 can and cannot show
DAYS = [
    "Days count from wounding, after three days at the treatment temperature. There is no pre-heat RNA baseline and no Day 15 RNA.",
    "Day 1 can address early repair but may miss earlier peaks (6 h in <i>A. millepora</i>). Day 3 adds a view of the developing tip. Day 10 is closest to the later difference in rebuilding.",
    "The RNA fragments were sampled destructively and are not the fragments followed to Day 15. Later growth and regeneration can be compared with expression only at the group level.",
    "Symbiont density can be matched to the same sampled fragment. Because heat itself may cause symbiont loss, adjusting for it belongs in a clearly labeled sensitivity analysis, not automatically in the main model.",
    "A gene significant at one temperature but not the other is not, by itself, evidence of an interaction. A significant Day 10 result and a nonsignificant Day 1 result do not show a change between days without a direct comparison.",
]


def review_rows(rows):
    """Table of the Molinari 2025 Table 1 genes, read from the CSV."""
    out = []
    for r in rows:
        if not r["candidate_group"].startswith(REVIEW_GROUP):
            continue
        d = re.match(r"Heat direction in review: ([^.]+)\.", r["key_evidence"])
        o = re.match(r"Wound overlap: ([^.(]+?)[.(]", r["caveat"])
        if not (d and o and o.group(1).strip() in OVERLAP_ORDER):
            raise ValueError(f"Review row lacks direction or overlap prefix: {r['gene_or_family']}")
        cross = "cross-genus" in r["candidate_group"]
        out.append((r["gene_or_family"], "yes" if cross else "no",
                    d.group(1), o.group(1).strip(),
                    re.sub(r"(\d) C\b", "\\1 °C", r["lth_use"])))
    return out


def interaction_svg(kind):
    """Small sketch of skeleton-gene expression: unwounded vs wounded at 28 and 31 C."""
    # x: unwounded=70, wounded=230; y grows downward (higher expression = smaller y)
    if kind == "block":
        amb = (140, 45)
        heat = (158, 146)
    else:
        amb = (140, 45)
        heat = (165, 70)
    return f"""<svg viewBox="0 0 300 210" role="img" aria-labelledby="t-{kind}">
  <title id="t-{kind}">{'Wounding raises skeleton genes at 28 °C but barely at 31 °C' if kind == 'block' else 'Wounding raises skeleton genes by the same amount at both temperatures; 31 °C is lower overall'}</title>
  <line x1="40" y1="20" x2="40" y2="175" class="ax"/>
  <line x1="40" y1="175" x2="280" y2="175" class="ax"/>
  <text x="70" y="196" class="tick" text-anchor="middle">Unwounded</text>
  <text x="230" y="196" class="tick" text-anchor="middle">Wounded</text>
  <text x="18" y="100" class="tick" text-anchor="middle" transform="rotate(-90 18 100)">Skeleton genes</text>
  <line x1="70" y1="{amb[0]}" x2="230" y2="{amb[1]}" class="l28"/>
  <circle cx="70" cy="{amb[0]}" r="5" class="p28"/><circle cx="230" cy="{amb[1]}" r="5" class="p28"/>
  <line x1="70" y1="{heat[0]}" x2="230" y2="{heat[1]}" class="l31"/>
  <circle cx="70" cy="{heat[0]}" r="5" class="p31"/><circle cx="230" cy="{heat[1]}" r="5" class="p31"/>
  <text x="238" y="{amb[1] + 4}" class="lab28">28 °C</text>
  <text x="238" y="{heat[1] + 4}" class="lab31">31 °C</text>
</svg>"""


def timeline_svg():
    """Days 0-15 on one axis: our phenotype, our samples, and when earlier studies saw responses."""
    x0, x1 = 170, 860
    def X(d):
        return x0 + (x1 - x0) * d / 15
    rows = []
    y = 34
    def row(label, body, sub=""):
        nonlocal y
        s = f'<text x="0" y="{y + 4}" class="rl">{label}</text>'
        if sub:
            s += f'<text x="0" y="{y + 19}" class="rs">{sub}</text>'
        s += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" class="guide"/>' + body
        rows.append(s)
        y += 46
    # Our phenotype
    row("Our corals", (
        f'<circle cx="{X(1)}" cy="34" r="6" class="both"/>'
        f'<text x="{X(1)}" y="20" class="ev" text-anchor="middle">wound covered</text>'
        f'<rect x="{X(6)}" y="29" width="{X(8) - X(6)}" height="10" rx="5" class="both"/>'
        f'<text x="{X(7)}" y="20" class="ev" text-anchor="middle">axial corallite</text>'
        f'<rect x="{X(12)}" y="29" width="{X(15) - X(12)}" height="10" rx="5" class="amb"/>'
        f'<text x="{X(15)}" y="20" class="ev" text-anchor="end">radial corallites: 12 of 12 at 28 °C, 4 of 12 at 31 °C</text>'))
    # Our samples
    marks = "".join(
        f'<line x1="{X(d)}" y1="{y - 9}" x2="{X(d)}" y2="{y + 9}" class="samp"/>'
        f'<text x="{X(d) + 6}" y="{y + 4}" class="sl">D{d}</text>' for d in (1, 3, 10))
    row("Our RNA samples", marks)
    row("Xu 2023", f'<circle cx="{X(0.25)}" cy="{y}" r="6" class="prior"/><text x="{X(0.25) + 12}" y="{y + 4}" class="ev">wound genes peak at 6 h</text>', "A. millepora")
    vw = "".join(f'<rect x="{X(a)}" y="{y - 5}" width="{X(b) - X(a)}" height="10" rx="5" class="prior"/>' for a, b in ((0.7, 2), (3.6, 4.4), (9.6, 10.4)))
    row("van de Water 2015a", vw + f'<text x="{X(5.2)}" y="{y + 4}" class="ev">immune genes in waves</text>', "A. aspera")
    row("Bonesso 2017", f'<rect x="{X(0)}" y="{y - 5}" width="{X(12) - X(0)}" height="10" rx="5" class="priorlight"/><text x="{X(12) + 8}" y="{y + 4}" class="ev">regrowth done at 26 °C</text>', "A. aspera")
    row("Han 2025", f'<rect x="{X(13)}" y="{y - 5}" width="{X(15) - X(13) + 6}" height="10" rx="5" class="prior"/><text x="{X(13) - 8}" y="{y + 4}" class="ev" text-anchor="end">regrowth peaks at days 15–27, past this axis</text>', "A. muricata")
    ticks = "".join(
        f'<line x1="{X(d)}" y1="{y - 18}" x2="{X(d)}" y2="{y - 12}" class="ax"/>'
        f'<text x="{X(d)}" y="{y}" class="tick" text-anchor="middle">{d}</text>' for d in (0, 1, 3, 5, 8, 10, 12, 15))
    axis = (f'<line x1="{x0}" y1="{y - 18}" x2="{x1}" y2="{y - 18}" class="ax"/>' + ticks +
            f'<text x="{(x0 + x1) / 2}" y="{y + 20}" class="tick" text-anchor="middle">Days after wounding</text>')
    h = y + 30
    return (f'<svg viewBox="0 0 900 {h}" role="img" aria-label="Timeline from day 0 to 15 comparing our coral milestones and RNA sampling days with when earlier studies saw gene responses">'
            + "".join(rows) + axis + "</svg>")


def gene_rows(rows):
    out = []
    for r in rows:
        checked = r.get("source_check", "")
        ok = checked and not checked.startswith("Not")
        out.append(
            "<tr data-text=\"{t}\"><td><b>{g}</b><span class=\"grp\">{c}</span></td>"
            "<td>{k}</td><td>{u}</td><td>{cav}</td><td class=\"src\">{s}</td></tr>".format(
                t=e(" ".join(v for k, v in r.items() if k != "source_check").lower()), g=e(r["gene_or_family"]), c=e(r["candidate_group"]),
                k=e(r["key_evidence"]), u=e(r["lth_use"]), cav=e(r["caveat"]), s=e(r["primary_sources"]),
                cls="chk" if ok else "nochk", chk="Checked against the paper" if ok else "Not rechecked"))
    return "\n".join(out)


def main():
    rows = list(csv.DictReader(open(CSV, newline="")))
    sets = "\n".join(
        f'<tr{" class=\"key\"" if n == "Skeleton building" else ""}><th scope="row">{n}<span class="grp">{g}</span></th><td>{d1}</td><td class="d10">{d10}</td></tr>'
        for n, g, d1, d10 in SETS)
    studies = "\n".join(
        f'<li><a href="{u}">{n}</a> <span class="dz">{d}.</span> {f}</li>' for n, u, d, f in STUDIES)
    cautions = "\n".join(f"<li>{c}</li>" for c in CAUTIONS)
    rev = review_rows(rows)
    counts = {k: sum(1 for r in rev if r[3] == k) for k in OVERLAP_ORDER}
    if len(rows) != EXPECTED_ENTRIES or len(rev) != EXPECTED_REVIEW or counts != EXPECTED_OVERLAP:
        raise ValueError(f"CSV no longer matches the page text: {len(rows)} entries, "
                         f"{len(rev)} review rows, overlap {counts}. Update the text and EXPECTED_* together.")
    review = "\n".join(
        f'<tr><th scope="row">{e(g)}</th><td>{c}</td><td>{e(d)}</td><td>{e(OVERLAP_LABEL[o])}</td><td>{e(u)}</td></tr>'
        for g, c, d, o, u in rev)
    overlap = "\n".join(f"<li>{x}</li>" for x in REVIEW_OVERLAP)
    shortlist = "\n".join(
        f'<tr><th scope="row">{e(n)}</th><td>{e(h)}</td><td>{e(w)}</td><td>{e(a)}</td></tr>'
        for n, h, w, a in SHORTLIST)
    explain = "\n".join(
        f'<tr><th scope="row">{x}</th><td>{p}</td><td>{m}</td></tr>' for x, p, m in EXPLAIN)
    workflow = "\n".join(f"<li>{x}</li>" for x in WORKFLOW)
    days = "\n".join(f"<li>{x}</li>" for x in DAYS)
    nchk = sum(1 for r in rows if r.get("source_check", "") and not r["source_check"].startswith("Not"))
    page = TEMPLATE.format(updated=UPDATED, sets=sets, studies=studies, cautions=cautions,
                           review=review, overlap=overlap, review_url=REVIEW_URL,
                           shortlist=shortlist, explain=explain, workflow=workflow, days=days,
                           n_same=counts["exact named marker"], n_family=counts["family or pathway"],
                           n_none=counts["none established"], n_review=len(rev),
                           genes=gene_rows(rows), n=len(rows), nchk=nchk,
                           block=interaction_svg("block"), stress=interaction_svg("stress"),
                           timeline=timeline_svg())
    OUT.write_text(page, encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} ({len(rows)} entries, {len(rev)} from the heat review; "
          f"overlap {counts['exact named marker']}/{counts['family or pathway']}/{counts['none established']})")


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>What earlier work predicts for our expression data</title>
<!-- Built by docs/rnaseq/build_candidate_genes_page.py from candidate_genes_reference.csv. Do not edit by hand. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&display=swap" rel="stylesheet">
<style>
  :root {{ --ink:#16233B; --sub:#55657A; --rule:#DCE2E8; --tint:#F3F6F8; --sand:#EFE9DD;
    --amb:#56B4E9; --amb-ink:#0B5A86; --heat:#D55E00; --heat-ink:#A84800; --prior:#7C8A9C;
    --serif:"Literata",Georgia,serif; --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif; }}
  * {{ box-sizing:border-box; }}
  html {{ font-size:17px; }}
  body {{ margin:0; background:#fff; color:var(--ink); font-family:var(--serif); line-height:1.65; -webkit-font-smoothing:antialiased; }}
  .col {{ max-width:42rem; margin:0 auto; padding:0 1.1rem; }}
  .wide {{ max-width:60rem; margin:0 auto; padding:0 1.1rem; }}
  header {{ padding-top:2.6rem; }}
  nav {{ font-family:var(--sans); font-size:0.9rem; display:flex; flex-wrap:wrap; gap:0.4rem 1.2rem; margin-bottom:2rem; }}
  nav.toc {{ margin:1.6rem 0 0; padding-top:0.9rem; border-top:1px solid var(--rule); font-size:0.86rem; }}
  nav.toc h2 {{ font-size:0.86rem; color:var(--sub); font-weight:600; margin:0; width:100%; }}
  nav.toc ul {{ list-style:none; padding:0; margin:0; display:flex; flex-wrap:wrap; gap:0.35rem 1.1rem; }}
  .files {{ font-family:var(--sans); font-size:0.9rem; margin:0.4rem 0 0; }}
  section[id], details[id] {{ scroll-margin-top:1rem; }}
  .eq {{ font-family:var(--sans); font-size:0.98rem; background:var(--tint); border-left:3px solid var(--ink); padding:0.8rem 1rem; margin:0 0 1rem; overflow-x:auto; }}
  ol.steps {{ padding-left:1.3rem; margin:0.6rem 0 0; }}
  ol.steps li {{ margin-bottom:0.55rem; }}
  .tscroll:focus-visible {{ outline:2px solid var(--amb-ink); outline-offset:3px; }}
  h1 {{ font-family:var(--sans); font-weight:700; font-size:2.25rem; line-height:1.12; letter-spacing:-0.018em; margin:0 0 0.9rem; }}
  h2 {{ font-family:var(--sans); font-size:1.2rem; font-weight:600; margin:0 0 0.4rem; }}
  section {{ margin-top:3.2rem; }}
  p {{ margin:0 0 1rem; }}
  .lead {{ font-size:1.16rem; line-height:1.55; }}
  .meta {{ font-family:var(--sans); color:var(--sub); font-size:0.88rem; }}
  .intro {{ color:var(--sub); font-size:0.98rem; }}
  a {{ color:var(--amb-ink); text-underline-offset:2px; }}
  a:hover {{ color:var(--ink); }}
  :focus-visible {{ outline:2px solid var(--amb-ink); outline-offset:3px; border-radius:2px; }}

  /* The one bold element: the D10 test drawn both ways */
  .test {{ margin-top:2.4rem; background:var(--sand); border-radius:6px; padding:1.8rem 1.6rem 1.4rem; }}
  .test h2 {{ font-size:1.35rem; }}
  .pair {{ display:grid; grid-template-columns:1fr 1fr; gap:1.6rem; margin-top:1rem; }}
  .pair figure {{ margin:0; }}
  .pair h3 {{ font-family:var(--sans); font-size:1.02rem; font-weight:600; margin:0 0 0.2rem; }}
  .pair figcaption {{ font-family:var(--sans); font-size:0.88rem; line-height:1.5; color:var(--ink); margin-top:0.2rem; }}
  .pair svg {{ width:100%; height:auto; display:block; }}
  svg .ax {{ stroke:var(--ink); stroke-width:1.2; }}
  svg .tick {{ font-family:var(--sans); font-size:12px; fill:var(--sub); }}
  svg .l28 {{ stroke:var(--amb); stroke-width:3.5; }}
  svg .l31 {{ stroke:var(--heat); stroke-width:3.5; stroke-dasharray:7 5; }}
  svg .p28 {{ fill:var(--amb); }} svg .p31 {{ fill:var(--heat); }}
  svg .lab28 {{ font-family:var(--sans); font-size:13px; font-weight:600; fill:var(--amb-ink); }}
  svg .lab31 {{ font-family:var(--sans); font-size:13px; font-weight:600; fill:var(--heat-ink); }}
  .test .why {{ font-family:var(--sans); font-size:0.9rem; color:var(--sub); margin:1.1rem 0 0; }}

  /* Timeline */
  .tl .scroll {{ overflow-x:auto; }}
  .tl svg {{ width:100%; min-width:760px; height:auto; display:block; margin-top:0.8rem; }}
  svg .rl {{ font-family:var(--sans); font-size:13.5px; font-weight:600; fill:var(--ink); }}
  svg .rs {{ font-family:var(--sans); font-size:11.5px; font-style:italic; fill:var(--sub); }}
  svg .guide {{ stroke:var(--rule); stroke-width:1; }}
  svg .ev {{ font-family:var(--sans); font-size:12px; fill:var(--sub); }}
  svg .both {{ fill:var(--ink); }} svg .amb {{ fill:var(--amb); }}
  svg .samp {{ stroke:var(--ink); stroke-width:3; }}
  svg .sl {{ font-family:var(--sans); font-size:12.5px; font-weight:600; fill:var(--ink); }}
  svg .prior {{ fill:var(--prior); }} svg .priorlight {{ fill:#C9D1DB; }}

  /* Predictions table */
  table {{ width:100%; border-collapse:collapse; font-family:var(--sans); font-size:0.9rem; line-height:1.48; }}
  th, td {{ padding:0.75rem 0.7rem 0.75rem 0; border-bottom:1px solid var(--rule); text-align:left; vertical-align:top; }}
  thead th {{ font-weight:600; font-size:0.85rem; color:var(--sub); border-bottom:1.5px solid var(--ink); }}
  tbody th {{ font-weight:600; width:30%; }}
  td.d10 {{ font-weight:500; }}
  tr.key td.d10 {{ color:var(--heat-ink); }}
  .grp {{ display:block; font-weight:400; color:var(--sub); font-size:0.8rem; margin-top:0.2rem; }}

  ul.plain {{ list-style:none; padding:0; margin:0.6rem 0 0; font-family:var(--sans); font-size:0.92rem; }}
  ul.plain li {{ padding:0.55rem 0; border-bottom:1px solid var(--rule); }}
  ul.plain a {{ font-weight:600; }}
  .dz {{ color:var(--sub); }}
  ul.cau {{ padding-left:1.1rem; margin:0.6rem 0 0; }}
  ul.cau li {{ margin-bottom:0.55rem; }}

  details {{ margin-top:3.2rem; border-top:1.5px solid var(--ink); padding-top:1rem; }}
  summary {{ font-family:var(--sans); font-weight:600; font-size:1.2rem; cursor:pointer; }}
  summary span {{ font-weight:400; font-size:0.88rem; color:var(--sub); margin-left:0.4rem; }}
  input[type=search] {{ font-family:var(--sans); font-size:0.95rem; width:100%; max-width:24rem; padding:0.5rem 0.7rem; border:1px solid var(--rule); border-radius:4px; margin:1rem 0 0.6rem; }}
  #genes {{ font-size:0.82rem; }}
  #genes thead th {{ position:sticky; top:0; background:#fff; }}
  td.src {{ color:var(--sub); font-size:0.78rem; }}
  .chk, .nochk {{ display:block; margin-top:0.3rem; font-weight:600; }}
  .chk {{ color:var(--amb-ink); }} .nochk {{ color:#8A94A3; font-weight:500; }}
  footer {{ font-family:var(--sans); font-size:0.84rem; color:var(--sub); margin:3rem auto 3rem; }}
  @media (max-width:700px) {{
    html {{ font-size:16px; }} h1 {{ font-size:1.75rem; }}
    .pair {{ grid-template-columns:1fr; }}
    .test {{ padding:1.3rem 1rem; }}
    tbody th {{ width:auto; }}
    .tscroll {{ overflow-x:auto; -webkit-overflow-scrolling:touch; }}
    .tscroll table {{ min-width:34rem; }}
    .tscroll table.widetab {{ min-width:46rem; }}
  }}
</style>
</head>
<body>
<header class="col">
  <nav aria-label="Site"><a href="../index.html">Project home</a><a href="LTH_results_summary.html">Results summary</a></nav>
  <h1>What earlier work predicts for our expression data</h1>
  <p class="lead">Wounded fragments healed at both temperatures, but radial corallites formed on 12 of 12 wounded fragments at 28 °C and only 4 of 12 at 31 °C. Earlier <i>Acropora</i> studies point to one useful comparison: whether wounding changes skeleton-building genes differently at the two temperatures, especially 10 days after wounding. A result would point to a mechanism worth testing; expression alone cannot show why regrowth stalled.</p>
  <p class="meta">RNA-seq from our long-term heating (LTH) experiment, sampled at days 1, 3 and 10. The genes here are literature candidates, not genes shown to respond in LTH. This list was assembled after preliminary expression results were seen, so it is not a preregistered test. Updated {updated}.</p>
  <p class="files"><a href="../rnaseq/candidate_genes_reference.csv" download>Download the full candidate table (CSV, {n} entries)</a> · <a href="../rnaseq/combined_candidate_gene_guide.md">Combined candidate guide (Markdown)</a></p>
  <nav class="toc" aria-labelledby="toc-h">
    <h2 id="toc-h">On this page</h2>
    <ul>
      <li><a href="#day10">Day 10 sketches</a></li>
      <li><a href="#contrasts">Four comparisons</a></li>
      <li><a href="#timeline">Timeline</a></li>
      <li><a href="#days">Days 1, 3 and 10</a></li>
      <li><a href="#shortlist">Shortlist</a></li>
      <li><a href="#review">Heat-review genes</a></li>
      <li><a href="#overlap">Overlap with wound genes</a></li>
      <li><a href="#explanations">What could be told apart</a></li>
      <li><a href="#workflow">Mapping to results</a></li>
      <li><a href="#cautions">Cautions</a></li>
      <li><a href="#sources">Sources</a></li>
      <li><a href="#full">Full list</a></li>
    </ul>
  </nav>
</header>

<div class="wide">
  <section class="test" id="day10" aria-labelledby="test-h">
    <h2 id="test-h">Two ways the day 10 data could look</h2>
    <p class="intro" style="margin:0">Sketches of expected patterns, not data.</p>
    <div class="pair">
      <figure>
        <h3>Heat changes the wound response</h3>
        {block}
        <figcaption>Wounding raises skeleton-building genes at 28 °C but barely at 31 °C. This would fit heat altering the wound response, and would be worth testing as a cause of the missing radial corallites. It would not prove that cause.</figcaption>
      </figure>
      <figure>
        <h3>Heat lowers expression overall</h3>
        {stress}
        <figcaption>Wounding raises these genes by the same amount at both temperatures, and heat lowers everything. This would fit a general heat effect, such as stress or low energy, rather than a wound-specific change. Expression alone cannot show which slowed regrowth.</figcaption>
      </figure>
    </div>
    <p class="why">Heat also cut growth in unwounded fragments (10.2% vs 16.0%), so the test is whether the lines diverge, not whether 31 °C sits lower.</p>
  </section>
</div>

<div class="col">
  <section id="contrasts" aria-labelledby="con-h">
    <h2 id="con-h">Four comparisons for each day</h2>
    <p>For each sampling day, estimate four signed comparisons on the model's log2 expression scale:</p>
    <ul class="cau">
      <li><b>Wound effect at 28 °C:</b> wounded minus unwounded at 28 °C.</li>
      <li><b>Wound effect at 31 °C:</b> wounded minus unwounded at 31 °C.</li>
      <li><b>Heat effect in unwounded fragments:</b> 31 minus 28 °C among unwounded fragments.</li>
      <li><b>Heat-by-wound interaction:</b> wound effect at 31 °C minus wound effect at 28 °C.</li>
    </ul>
    <p class="eq">Interaction = (wounded<sub>31</sub> − unwounded<sub>31</sub>) − (wounded<sub>28</sub> − unwounded<sub>28</sub>)</p>
    <p><b>Hypothetical example, not a result:</b> if injury doubles a gene's expression at 28 °C but has no effect at 31 °C, the wound effects are +1 and 0 log2 units, and the interaction is 0 − (+1) = −1. A negative interaction does not always mean suppression; what it means depends on the two wound effects. Report effect sizes and uncertainty alongside multiple-testing-adjusted results.</p>
  </section>
</div>

<div class="wide">
  <section class="tl" id="timeline" aria-labelledby="tl-h">
    <h2 id="tl-h">Our samples against earlier timelines</h2>
    <p class="intro">Our day 10 sample falls before radial corallites form and inside the second wave of wound genes seen in <i>A. aspera</i>. Han's skeleton genes peaked later, in a slower species.</p>
    <div class="scroll" tabindex="0" aria-label="Timeline, scrolls sideways on small screens">{timeline}</div>
  </section>
</div>

<div class="col">
  <section id="days" aria-labelledby="days-h">
    <h2 id="days-h">What Days 1, 3 and 10 can and cannot show</h2>
    <ul class="cau">
{days}
    </ul>
  </section>
</div>

<div class="wide">
  <section id="sets" aria-labelledby="sets-h">
    <h2 id="sets-h">What each gene set should do</h2>
    <div class="tscroll" role="region" aria-labelledby="sets-h" tabindex="0">
    <table>
      <thead><tr><th scope="col">Gene set</th><th scope="col">Day 1</th><th scope="col">Day 10</th></tr></thead>
      <tbody>
{sets}
      </tbody>
    </table>
    </div>
  </section>
</div>

<div class="wide">
  <section id="shortlist" aria-labelledby="short-h">
    <h2 id="short-h">Combined shortlist: heat, healing and regeneration</h2>
    <p class="intro">A working shortlist from the <a href="../rnaseq/combined_candidate_gene_guide.md">combined candidate guide</a>, in rough priority order. “Same named marker” means studies use the same name; it does not establish that the genes in different species are equivalent. “Process overlap” means related biological work, sometimes done by different genes. Up and down refer to the cited experiments, not a universal prediction. No gene IDs, expression effects or module assignments have been inferred from these names.</p>
    <div class="tscroll" role="region" aria-labelledby="short-h" tabindex="0">
    <table class="widetab">
      <thead><tr><th scope="col">Candidate names to map</th><th scope="col">Heat evidence</th><th scope="col">Healing or regeneration evidence</th><th scope="col">What to ask in LTH</th></tr></thead>
      <tbody>
{shortlist}
      </tbody>
    </table>
    </div>
    <p class="meta">Sources: the <a href="{review_url}">heat review</a> and the checked wound studies of <a href="https://doi.org/10.1111/mec.13257">van de Water (reef time course)</a>, <a href="https://doi.org/10.1007/s10750-015-2243-z">van de Water (heat and injury)</a>, <a href="https://doi.org/10.3389/fevo.2022.979278">Xu</a>, <a href="https://doi.org/10.7717/peerj.3719">Bonesso</a> and <a href="https://doi.org/10.1038/s42003-025-08089-6">Han</a>. The primary studies behind the heat review have not all been rechecked. Chorion peroxidase, “NADH” and “tyrosil-tRNA” stay in the full list for source checking; the last two do not identify a gene. Broad process entries (cell adhesion, cytoskeleton, calcium handling, protein turnover and others) need source checks before being narrowed to specific genes. Protein fluorescence and enzyme activity are not transcript measurements.</p>
  </section>
</div>

<div class="wide">
  <section id="review" aria-labelledby="rev-h">
    <h2 id="rev-h">Genes from a 2025 review of heat stress</h2>
    <p class="intro"><a href="{review_url}">Molinari, McDougall and Pitt (2025)</a> reviewed published expression studies of heat-stressed cnidarians. Their search ended in 2022. Of 56 genes, 14 responded the same way in at least two coral heat experiments (their Table 1). Seven held across at least two genera, and the authors proposed them as a biomarker panel. Most of the seven rest on two experiments, and FGFR1 only on one-hour exposures at +9 °C. The review counts up and down responses; that count is not a pooled effect size. This is a summary of other studies, not evidence about our corals, and the authors note these genes may mark general stress rather than heat alone.</p>
    <div class="tscroll" role="region" aria-labelledby="rev-h" tabindex="0">
    <table class="widetab">
      <thead><tr><th scope="col">Gene (review label)</th><th scope="col">Across genera</th><th scope="col">Heat direction</th><th scope="col">Overlap with wound genes</th><th scope="col">Use here</th></tr></thead>
      <tbody>
{review}
      </tbody>
    </table>
    </div>
    <p class="meta">Directions for the other seven were read from cell colour in the review's Table 1. Six of them (all but AP-1) come from a single study, Rosic et al. (2014) on <i>A. aspera</i> after 1 and 3 days at +6 °C, so they are one study, not two. Zn-MP has three experimental rows in Table 1 although the review's text describes two. Our days 1, 3 and 10 count from wounding; heating began 3 days earlier. Several labels (NADH, tyrosil-tRNA, cytochrome c oxidase) do not name a single gene and need annotation before use.</p>
  </section>
</div>

<div class="col">
  <section id="overlap" aria-labelledby="ovl-h">
    <h2 id="ovl-h">Where the heat genes meet the wound genes</h2>
    <p>Of the <b>{n_review} entries</b> in the review's shortlist, {n_same} is a same named marker, {n_family} overlap by family or process, and {n_none} have no established overlap. This sorts that one shortlist against the wound evidence we have checked. It is not an overlap count across the literature, not a statistical enrichment result, and not a count of the {n} entries in the full table, which are not {n} distinct genes. Six of the review entries come from one study at two sampling times, so they are not independent confirmations. Details: <a href="../rnaseq/heat_wound_candidate_overlap.md">heat-review overlap audit</a>.</p>
    <ul class="cau">
{overlap}
    </ul>
    <p>A gene that responds to both heat and wounding does not show how regeneration works. The test is the one above: on each sampling day, does the wound effect (wounded minus unwounded) differ between 31 and 28 °C? Comparing heated and ambient wounded fragments alone mixes the two. If the wound effect does change, heat acting on calcification in general, rather than on the regeneration program, is a competing explanation. There is no RNA from day 15, when radial corallites were scored.</p>
  </section>
</div>

<div class="wide">
  <section id="explanations" aria-labelledby="exp-h">
    <h2 id="exp-h">What the analyses could tell apart</h2>
    <div class="tscroll" role="region" aria-labelledby="exp-h" tabindex="0">
    <table>
      <thead><tr><th scope="col">Explanation</th><th scope="col">Pattern to look for</th><th scope="col">What it would and would not mean</th></tr></thead>
      <tbody>
{explain}
      </tbody>
    </table>
    </div>
  </section>
</div>

<div class="col">
  <section id="workflow" aria-labelledby="wf-h">
    <h2 id="wf-h">From the genome annotation to gene and module results</h2>
    <p>The methods snapshot for the expression pipeline names the Conn et al. <i>A. pulchra</i> assembly <b>GCA_044231415.1</b>, its reference annotations and transcript-to-gene aggregation. Start with those existing gene IDs. The <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11985253/">genome paper</a> is a resource for mapping candidates, not evidence that any candidate responds in this experiment. This page lists no mapped gene IDs.</p>
    <ol class="steps">
{workflow}
    </ol>
    <p>A useful later figure would show the two wound effects side by side for each well-mapped candidate, next to the interaction estimate and its uncertainty, split by day. No such plot should be drawn with placeholder values while gene-level results are not in this repository.</p>
  </section>

  <section id="cautions" aria-labelledby="cau-h">
    <h2 id="cau-h">Before reading too much into a result</h2>
    <ul class="cau">
{cautions}
    </ul>
  </section>

  <section id="sources" aria-labelledby="src-h">
    <h2 id="src-h">Sources</h2>
    <ul class="plain">
{studies}
    </ul>
  </section>
</div>

<div class="wide">
  <details id="full">
    <summary>Full candidate list<span>{n} entries</span></summary>
    <p class="meta" style="margin-top:1rem">Entries are genes, gene families and processes, so this is not {n} distinct genes; several entries cover the same genes. <a href="../rnaseq/candidate_genes_reference.csv" download>Download as CSV</a>.</p>
    <label for="q" class="meta" style="display:block;margin-top:1rem">Filter by gene, study or keyword</label>
    <input id="q" type="search" placeholder="galaxin, Han, heat, D10">
    <div class="tscroll" role="region" aria-label="Full candidate list" tabindex="0">
    <table id="genes" class="widetab">
      <thead><tr><th scope="col" style="width:16%">Gene or family</th><th scope="col" style="width:30%">Evidence</th><th scope="col" style="width:20%">Use here</th><th scope="col" style="width:18%">Caveat</th><th scope="col">Sources</th></tr></thead>
      <tbody>
{genes}
      </tbody>
    </table>
    </div>
  </details>
</div>

<footer class="col">Stier Lab, UC Santa Barbara, with the Bay Lab, UC Davis.</footer>
<script>
  (function() {{
    var q = document.getElementById('q'), rows = document.querySelectorAll('#genes tbody tr');
    q.addEventListener('input', function() {{
      var v = q.value.trim().toLowerCase();
      rows.forEach(function(r) {{ r.style.display = !v || r.getAttribute('data-text').indexOf(v) > -1 ? '' : 'none'; }});
    }});
    function openFull() {{ if (location.hash === '#full') document.getElementById('full').open = true; }}
    window.addEventListener('hashchange', openFull); openFull();
  }})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
