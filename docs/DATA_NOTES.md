# Data notes

Facts about the data that came from Molly and collaborators and that the code alone doesn't show. Updated 2026-12-01.

Sources for the 2026-12-01 additions: Molly's emails of 2026-11-30 (Gmail message IDs `1a22f6d20c63f869`, instrument and pH; `1a22f1b3e8663e0f`, scoring, photos and file names) and the team email thread read through 2026-11-30 (RNA-seq status).

## Source sheets (Google Drive, read-only; exported to `data/raw/`)

| Data | Sheet ID |
|---|---|
| Main-experiment morphology scores | `1_6CCmYHGpocI7q9XDzaJHya5NaR-SqArgd24aOSpuoM` |
| Microscope-experiment scores | `1rB5VFJqQov0ZXsPjRKnjwVDOtiPxgbfMMDm9l_9Y-Q4` |
| Fragment metadata | `1_Tdh7oQlCiH_g3TfWPqHoj76gEJ1Lr09hTBMuyVMuUI` |
| YSI daily log | `11MrOICcoIp-lOJ9HiHcB9xWzf-_MgeMLQbt79Bmbb84` |

## Scoring and labels

- **How fragments were scored.** The 48 main-experiment fragments were scored for morphology every day, live in their tanks. The 16 microscope-experiment fragments were scored at the microscope. Molly confirmed both on 2026-11-30.
- **Why there is a separate microscope experiment.** The plan was to photograph the main fragments daily on a tripod, but that setup was too slow. The tripod photos were stopped and the 16-fragment microscope cohort replaced them as the close-up record of healing. The few tripod photos that exist are scattered on the Olympus camera and are not used.
- **October 16 corrections (Molly).** Field-sheet corrections to tip presence, tip extension and pigment. The earlier exports are kept as `data/raw/*/data_before_2026-10-16.csv`.
- **Fragment 119 is wounded** (Molly, October 19). `correct_wound_labels()` in `code/00_setup.R` applies this to every data set.
- **Budding can be scored before tip extension** (Molly's note on fragment 115). Stages are not forced into a strict order.
- **Pigment over the wound** was scored only on Days 3, 4, 9, 12 and 15 for wounded fragments. Other days are missing, not absent.
- **Fragments 115 and 121 are unresolved.** 121 has budding on Day 15 with no tip recorded that day; 115 budded on Day 14, before extension on Day 15. The color-card photos don't settle either. Still to ask Molly which observation supports 121's Day 15 budding. Without both fragments, budding is 11/11 ambient vs 3/11 heated, so the result doesn't depend on them.
- **Color baseline is Day −5, not Day −4.** The color sheet labels the 30 May 2025 readings "Day −4", but Day 0 is 4 June, so 30 May is Day −5. Molly confirmed the photo dates (30 May; Days 0, 3, 6, 9, 12, 14). The raw sheet is unchanged; since 2026-12-01 `01_clean_data.R` recomputes color day from the date and stops if any other date and day disagree. Only the baseline point in `03_color_trajectory` moved. The models use Days 0–14, so no statistic changed.
- **PAM baseline date: open.** Molly's note says PAM was taken on the color-card days, which would include 30 May. The PAM file has no 30 May readings; its first readings are 3 June (Day −1), which the gene-expression plan calls the pre-wound PAM. Day −1 stays as recorded until a 30 May PAM set turns up.
- **Day 4:** every fragment was dipped to treat Acropora-eating flatworms, and all polyps were retracted that day.

## Water

- The handheld meter was a YSI Professional Series ProQuatro multiparameter meter. pH is on the NBS scale (Molly, 2026-11-30).
- YSI temperature was recorded in °F (converted to °C), oxygen in mg/L and % saturation, salinity unitless.
- No YSI readings on June 4 or 7. Readings were taken between late morning and evening.
- Molly recovered the late-study Apex temperature logs on September 10, 2026; all eight tanks are covered through Day 15.

## Genetics and symbionts (Rachael Bay, October 12, 2026)

- Host clusters in `FINAL_LTH_genoclusters_syms.csv` are final. All 48 patch C samples are one cluster; A and D each span several.
- Symbiont typing is rough: reads mapped to four reference genomes. Group A is *Symbiodinium*; the other letters are Rachael's reference labels and haven't been confirmed as genera. Read shares are not cell fractions.
- Every sequencing label contains "wound", even for unwounded controls. Take wound status from the metadata, never from file names.
- The `total.ab` column is undocumented, so it isn't used.
- No Day 15 genotypes. Preliminary expression results were shown to the team on 2026-11-17, but as of the thread read through 2026-11-30 no count matrix or gene lists have been delivered to this repo. Current plan and status: `docs/rnaseq/README.md`.

## Collection site

- The fragments came from Tiahura public beach, Mo'orea. Hauru is the same place; external colony datasets that use "Hauru" (such as Trinity's table below) keep their own names.

## External context (Trinity Conn, August 10, 2026, forwarded by Molly)

- Trinity recommends calling the Mo'orea animal *Acropora* cf. *pulchra* until the taxonomy is settled.
- Her preliminary Hauru colony table is in `data/external/`. Patch C sits 10.5 m from colony `Apul-115`, but Hauru clones span thickets, so identity needs a SNP comparison against her whole-genome data. Don't assign her ED50 values to our patches before that.

## Photographs (lab NAS, `smb://stier-nas1.eemb.ucsb.edu/Stier_Lab`)

- Color-card photos: `Moorea 2025/Moorea 2025/LTH 2025/A. pulchra/Color Card Photos/` (date folders 05302025 to 06182025).
- Microscope photos: `Moorea 2025/Moorea 2025/LTH 2025/A. pulchra/Ambient (28C)/` and `Heated (31C)/`, day folders D0–D15 (.tif and .vsi). These are the separate 16-fragment experiment, so they can't verify main-experiment scores.
- Color-card photos were taken with the fragment under water. Shots of the card alone, with and without water, are calibration images; they do not mean white balancing was done.
- Fluorescence: one GFP image (heated coral 1, Day 0) was a test. Later GFP/RFP notes were made by eye at the microscope, not from quantitative imaging.
- Photographs, PAM and color cards: Molly Brzezinski and Michelle (surname to confirm).
- Which files go into a photo archive, and the file-name corrections Molly confirmed, are in [`PHOTO_ARCHIVE_STAGING.md`](PHOTO_ARCHIVE_STAGING.md).
