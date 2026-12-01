# Photo archive staging specification

*Created: 2026-12-01*
*Last updated: 2026-12-01*

Status: DRAFT, local specification only. No files have been copied, renamed or published. This is not a complete file manifest, and nothing here has been deposited on Zenodo or anywhere else.

This page sets the rules for building a staged copy of the LTH 2025 photographs for a future archive: which files go in, which stay out, and how a staged copy is named. Decisions come from Molly's confirmation of 2026-11-30 (Gmail message ID `1a22f1b3e8663e0f`) unless noted.

## Sources (read-only)

Lab NAS, `smb://stier-nas1.eemb.ucsb.edu/Stier_Lab`, under `Moorea 2025/Moorea 2025/LTH 2025/A. pulchra/`:

| Set | Folder | Last inventory |
|---|---|---|
| Color-card photos, main experiment | `Color Card Photos/` with date folders `05302025`, `06042025`, `06072025`, `06102025`, `06132025`, `06162025`, `06182025` | 687 files (NAS check of 2026-09-01 recorded in `data/metadata/source_inventory.csv`; example `06072025/06072025_161a.JPG`) |
| Microscope photos, 16-fragment experiment | `Ambient (28C)/` and `Heated (31C)/`, day folders `D0`–`D15`, `.tif` and `.vsi` | 1,026 files (NAS check of 2026-09-01 recorded in `data/metadata/source_inventory.csv`; example `Ambient (28C)/D0/apulchra_ambient_10_D0.tif`) |

The NAS was not mounted on 2026-12-01, so the counts above were not rechecked. Recount and list every file before staging.

## Rules for the staged copy

1. Never rename, move, edit or delete an original. Staging copies files; the NAS folders stay as they are.
2. Keep each file's extension exactly as it is, including case (`.JPG` stays `.JPG`; `.tif` and `.vsi` pairs both go in).
3. A staged file keeps its original name unless a correction below applies.
4. Write a mapping table, `original_path → staged_path`, with a SHA-256 checksum for each original and its copy, and for each renamed file the rule applied and its source. A copy whose checksum differs from its original fails.
5. If a corrected name would collide with an existing file name for the same coral and day, stop and resolve it by hand; do not overwrite.

## Day labels

| Set | Day 0 | Folder → day |
|---|---|---|
| Color cards | 4 June 2025 (wounding) | `05302025` = Day −5; `06042025` = Day 0; `06072025` = Day 3; `06102025` = Day 6; `06132025` = Day 9; `06162025` = Day 12; `06182025` = Day 14 |
| Microscope | 5 July 2025 (wounding) | `D0`–`D15` = 5–20 July 2025 |

The color data sheet labels 30 May as "Day −4"; that label is wrong (see `DATA_NOTES.md`). Use Day −5 in any staged metadata.

## Include

| What | Notes |
|---|---|
| All color-card photos of the 48 main-experiment fragments, seven dates | Taken with the fragment under water. |
| Color-card calibration shots (the card alone, with and without water) | Include and label as calibration images. They do not show that any white balancing was done. |
| All microscope photos, both temperatures, except the single GFP test image listed under Exclude, `D0`–`D15`, both magnifications (1.25× and 3.2×), `.tif` and `.vsi` | Scored at the microscope; the photos document each day. |

## Exclude

| What | Why |
|---|---|
| The single GFP image of heated coral 1, Day 0 | A test image. Later GFP/RFP notes were made by eye at the microscope, not from quantitative imaging, so there is no fluorescence image series to archive. |
| Tripod photos of the main-experiment fragments | Stopped early because the setup was too slow; the few that exist are scattered on the Olympus camera and are not useful as data. |
| Worm Hunt 2025, Pulchra top-view and other miscellaneous photo folders | Separate from this experiment. |

## File-name corrections (staged copies only)

| Original | Staged name | Reason |
|---|---|---|
| `Heated (31C)/D15/apulchra_heated_15_D15_3.2zoom.<ext>` | `apulchra_heated_5_D15_3.2zoom.<ext>` | The photo is heated coral 5. Heated corals are IDs 1–8 and ambient corals 9–16, so "heated 15" cannot be correct. |
| `Color Card Photos/05302025/05302025_226a.<ext>` and `05302025_226b.<ext>` | `05302025_126a.<ext>`, `05302025_126b.<ext>` | Fragment 126 (main experiment, heated, wounded, tank 5). Fragment 226 was a Day 1 RNA-seq fragment and was not in the color-card set. |
| Files ending `_3.2zoom1.<ext>` (ambient Day 5; heated coral 1, Day 13) | Same name with `_3.2zoom1` replaced by `_3.2zoom` | A regular 3.2× image, not a separate magnification. Rule 5 applies if a `_3.2zoom` file already exists for that coral and day. |

`<ext>` means the original extension, unchanged. Match exact names against the NAS listing before applying these rules.

## Metadata to carry with the archive

- Species: *Acropora* cf. *pulchra*; site: Tiahura public beach, Mo'orea (also called Hauru; external datasets keep their own "Hauru" names).
- Photographs, PAM and color cards: Molly Brzezinski and Michelle (surname to confirm).
- Microscope settings: as in `provenance/drive_methods/Experimental_Plan_Microscope_Photographs.txt`.
- Color-card copy stand: possibly a Kaiser RS2CP or similar. Not confirmed, so leave it out of archive metadata until it is.

## Still open

- A file-level listing and recount with the NAS mounted.
- Michelle's surname, and the copy-stand model.
- Where the staged copy will live, and whether and where it is deposited. Both need Adrian's decision.
