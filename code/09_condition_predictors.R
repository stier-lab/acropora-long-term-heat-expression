# 09_condition_predictors.R
# Exploratory (added 2026-12-08; not part of run_all.R).
# Among heated wounded fragments, which measures go with forming radial
# corallites by Day 15? Also: does coral condition track the delay to radial
# corallites within each temperature?
#
# Inputs: data/processed/{pam,color,symbiont_chl,buoyant_weight,worm}_clean.rds,
#         output/tables/14_event_intervals.csv (from 04_regeneration.R)
# Outputs: output/tables/09_heated_predictors.csv
#          output/tables/09_condition_delay_kendall.csv
#
# n = 12 heated wounded fragments (4 formed radial corallites by Day 15).
# AUC: probability that a randomly chosen former scores higher (in the stated
# direction) than a randomly chosen non-former; 0.5 = no information.
# Within-patch difference: values centred on the patch mean, patches C and D
# only (no patch A fragment formed radial corallites), formers minus
# non-formers, in SD units of all 12 heated fragments.
# Source patch and condition are confounded: patch C kept the highest Fv/Fm
# and colour and formed 3 of its 4. Treat every result as exploratory.

suppressPackageStartupMessages(library(dplyr))
suppressPackageStartupMessages(library(tidyr))

pam <- readRDS("data/processed/pam_clean.rds")
col <- readRDS("data/processed/color_clean.rds")
sym <- readRDS("data/processed/symbiont_chl_clean.rds")
bw  <- readRDS("data/processed/buoyant_weight_clean.rds")
wrm <- readRDS("data/processed/worm_clean.rds")
ev  <- read.csv("output/tables/14_event_intervals.csv")

wide <- function(d, val, prefix) {
  d |>
    group_by(id, day) |>
    summarise(v = mean(.data[[val]], na.rm = TRUE), .groups = "drop") |>
    mutate(day = paste0(prefix, "_D", day)) |>
    pivot_wider(names_from = day, values_from = v)
}

bud <- ev |>
  filter(trait == "new_corallites_on_tip") |>
  transmute(id, treatment, tank, thicket, budded = event, bud_day = event_day)

f <- bud |>
  inner_join(wide(pam, "fv_fm", "fv"), by = "id") |>
  inner_join(wide(col, "color_num", "col"), by = "id") |>
  mutate(fv_drop_D0_D9 = fv_D0 - fv_D9, col_drop_D0_D9 = col_D0 - col_D9,
         fv_drop_D0_D14 = fv_D0 - fv_D14, col_drop_D0_D14 = col_D0 - col_D14,
         delay = ifelse(budded == 1, bud_day, 16))  # not formed by D15 ranks last

s15 <- sym |> filter(biopsy_day == 15) |>
  transmute(id, log_sym_D15 = log10(cells_per_cm2))
worms <- wrm |> group_by(id) |> summarise(flatworm_any = max(present), .groups = "drop")

X <- f |>
  left_join(s15, by = "id") |>
  left_join(bw |> select(id, pct_growth), by = "id") |>
  left_join(worms, by = "id") |>
  mutate(patch_score = c(a = 0, d = 1, c = 2)[thicket])

H <- X |> filter(treatment == "31C")

auc <- function(y, x) {  # Mann-Whitney AUC, ties count half
  pos <- x[y == 1]; neg <- x[y == 0]
  mean(outer(pos, neg, ">") + 0.5 * outer(pos, neg, "=="))
}

preds <- tribble(
  ~label, ~var, ~sign,
  "Before wounding: Fv/Fm Day -1", "fv_D-1", 1,
  "Before wounding: color Day -5", "col_D-5", 1,
  "Fv/Fm Day 0", "fv_D0", 1,
  "Early decline: Fv/Fm drop Day 0-9", "fv_drop_D0_D9", -1,
  "Early decline: color drop Day 0-9", "col_drop_D0_D9", -1,
  "Fv/Fm Day 9", "fv_D9", 1,
  "Color Day 9", "col_D9", 1,
  "Fv/Fm Day 14", "fv_D14", 1,
  "Color Day 14", "col_D14", 1,
  "Symbiont density Day 15 (log)", "log_sym_D15", 1,
  "Growth Day 0-15 (%)", "pct_growth", 1,
  "Flatworms ever seen", "flatworm_any", -1,
  "Source patch (A<D<C)", "patch_score", 1
)

res <- lapply(seq_len(nrow(preds)), function(i) {
  v <- preds$var[i]; s <- preds$sign[i]
  hh <- H[!is.na(H[[v]]), ]
  x <- hh[[v]]; y <- hh$budded
  cd <- hh[hh$thicket %in% c("c", "d"), ]
  cd$wp <- cd[[v]] - ave(cd[[v]], cd$thicket)
  wp <- mean(cd$wp[cd$budded == 1]) - mean(cd$wp[cd$budded == 0])
  vary <- length(unique(x)) > 1
  data.frame(
    predictor = preds$label[i],
    formed_mean = round(mean(x[y == 1]), 3),
    not_formed_mean = round(mean(x[y == 0]), 3),
    AUC = if (vary) round(auc(y, s * x), 2) else NA,
    MW_p = if (vary) round(suppressWarnings(wilcox.test(x[y == 1], x[y == 0], exact = !anyDuplicated(x)))$p.value, 3) else NA,
    kendall_tau_vs_delay = if (vary) round(suppressWarnings(cor.test(x, hh$delay, method = "kendall"))$estimate, 2) else NA,
    within_patch_diff_SD = if (sd(x) > 0) round(wp / sd(x), 2) else NA
  )
})
tab <- do.call(rbind, res)
write.csv(tab, "output/tables/09_heated_predictors.csv", row.names = FALSE)
print(tab, row.names = FALSE)

# Condition vs delay within each temperature
kt <- expand.grid(treatment = c("28C", "31C"),
                  measure = c("fv_D9", "fv_D14", "fv_drop_D0_D14", "col_D9", "col_D14", "col_drop_D0_D14"),
                  stringsAsFactors = FALSE)
kt <- do.call(rbind, lapply(seq_len(nrow(kt)), function(i) {
  s <- f[f$treatment == kt$treatment[i], ]
  x <- s[[kt$measure[i]]]
  if (length(unique(x)) < 2) return(data.frame(kt[i, ], tau = NA, p = NA, n = nrow(s)))
  ct <- suppressWarnings(cor.test(x, s$delay, method = "kendall", exact = FALSE))
  data.frame(kt[i, ], tau = round(unname(ct$estimate), 2), p = round(ct$p.value, 3), n = nrow(s))
}))
write.csv(kt, "output/tables/09_condition_delay_kendall.csv", row.names = FALSE)
print(kt, row.names = FALSE)
