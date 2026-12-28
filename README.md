# Method

MecCog Step 1 submission.

- **Team:** Prompt and Circumstance (solo team)
- **Team leader:** Patrick Chen
- **Hypothesis:** In some types of non-Alzheimer's, non-aged human brain cells, for example astrocytes, APOE4 causes reduced endosome pH compared with APOE3.
- **Submission date:** 2026-12-28

---

## 1. Who did the work

**`both`** — a solo human team (Patrick Chen, sole human team member and team leader) working with one AI coding/research agent (Antigravity).

- **Human (Patrick Chen):** selected hypothesis H1, designed the query set and pipeline rules, reviewed candidate lists at each gate, made all inclusion/exclusion boundary calls, opened primary papers in a browser including manual full-text verification of paywalled/anti-bot-blocked publisher text ([PMID 37777962](https://pubmed.ncbi.nlm.nih.gov/37777962/)), reviewed and approved Batch 1 (`P1`–`P4`) and Batch 2 (`P5`–`P11`) extractions, and owns all team/contact metadata and final submission upload.
- **Agent (Antigravity):** executed PubMed E-utilities and Europe PMC REST API searches, archived raw query outputs, performed PMID/DOI/normalized-title deduplication, drafted screening rationales in `screening-log.csv`, retrieved Open Access / PMC full texts and figure images, drafted structured rows in `h1-submission.xlsx`, ran programmatic exact-substring quote checks and visual figure inspections, ran `official/validate_submission.py` (standard and `--strict`), and drafted this Method README and repository layout.

## 2. Model and version

- **2026-12-23 search, screening, extraction, and initial Method draft (`prompts/01`–`05`):** `Gemini Neon High` — run locally on macOS via the Antigravity desktop agent environment *(exact model selection label shown in Antigravity; the underlying model checkpoint version string is not exposed by the UI, so none is invented)*.
- **2026-12-28 audit, repository packaging, and Method finalization (`prompts/06`–`07`):** `Gemini Carbon High` — run locally on macOS via the Antigravity desktop agent environment *(exact model selection label shown in Antigravity; the underlying model checkpoint version string is not exposed by the UI, so none is invented)*.

## 3. How papers were found

All searches were executed on **2026-12-23** across **PubMed (NCBI E-utilities)** and **Europe PMC (REST API)**, logged with dates and hit counts in `queries/`, and never overwritten. Google Scholar was not programmatically scraped.

### Stage 1 — Core PubMed queries (`Q1`–`Q3`, 2026-12-23)

| Query ID | Source | Query string | Raw hits |
| :--- | :--- | :--- | ---: |
| `Q1` | PubMed | `(APOE4 OR ApoE4 OR "apolipoprotein E4") AND (endosome OR endosomal) AND (pH OR acidification OR hyperacidification)` | 49 |
| `Q2` | PubMed | `(APOE4 OR ApoE4) AND (NHE6 OR SLC9A6) AND (endosome OR astrocyte*)` | 7 |
| `Q3` | PubMed | `(APOE4 OR ApoE4) AND ("endolysosomal pH" OR "lysosomal pH" OR "endosomal pH")` | 6 |

- Stage 1 total: 62 raw hits → **51 unique PMIDs** (11 duplicate hits removed; see `queries/2026-12-23_pubmed_Q1_to_Q3_dedup_log.json`).

### Stage 2 — Expanded PubMed (`Q4`–`Q10`), seed forward citations, and Europe PMC sweeps (2026-12-23)

| Query ID | Source | Query / scope | Raw hits |
| :--- | :--- | :--- | ---: |
| `Q4` | PubMed | `(APOE3 OR ApoE3) AND (APOE4 OR ApoE4) AND astrocyte* AND (pH OR acidification)` | 192 |
| `Q5` | PubMed | `(APOE4 OR ApoE4) AND (HDAC4 OR "histone deacetylase") AND (NHE6 OR endosomal)` | 2 |
| `Q6` | PubMed | `(APOE4 OR ApoE4) AND LRP1 AND (trafficking OR recycling) AND (pH OR endosome*)` | 4 |
| `Q7` | PubMed | `(APOE4 OR ApoE4) AND (microglia OR neuron* OR "iPSC" OR organoid) AND (endosomal OR lysosomal) AND pH` | 73 |
| `Q8` | PubMed | `(APOE4 OR ApoE4) AND (V-ATPase OR ATP6V OR "proton pump") AND endosome*` | 2 |
| `Q9` | PubMed | `("endosomal pH" OR "endosome acidification") AND Alzheimer* AND (APOE OR ApoE)` | 4 |
| `Q10` | PubMed | `(NHE6 OR SLC9A6) AND (Alzheimer* OR astrocyte*) AND pH` | 20 |
| `PubMed_CitedIn_29946028` | PubMed ELink | Forward citations of Prasad & Rao 2018 (`PMID 29946028`) | 119 |
| `EuropePMC_CitedIn_29946028` | Europe PMC | Forward citations of `PMID 29946028` | 166 |
| `EuropePMC_iPSC_AstroMicro_pH_2019_2026` | Europe PMC | 2019–2026 human iPSC astrocyte/microglia endolysosomal pH & APOE4 search | 351 |
| `EuropePMC_Preprints_2019_2026` | Europe PMC (preprints) | 2019–2026 bioRxiv/medRxiv APOE4 endolysosomal pH preprints | 14 |
| `EuropePMC_Direct_pH_Probes_2018_2026` | Europe PMC (full-text) | 2018–2026 direct pH-probe sweep (LysoSensor, pHrodo, Oregon Green, BCECF, FITC-transferrin + APOE4) | 78 |

- Stage 2 total: 1,025 raw hits → **708 new unique candidates** (676 unique PMIDs + 32 unique non-PMID records after removing preprint-to-published duplicates such as `PMID 37873080` → `PMID 41103078`; see `queries/2026-12-23_stage2_dedup_log.json`). Cumulative screened: 759 records.

### Stage 3 — Quick forward citation chase of key pH papers (2026-12-23)

| Seed PMID | PubMed ELink (`citedin`) | Europe PMC (`citations`) |
| :--- | ---: | ---: |
| `32517777` (Larramona-Arcas et al. 2020) | 42 | 53 |
| `35031484` (Machlovi et al. 2022) | 54 | 68 |
| `34617884` (Pohlkamp et al. 2021) | 29 | 41 |

- Stage 3 total: 287 raw citation hits → **118 new unique records** (107 unique PMIDs + 11 unique non-PMID preprints after removing 9 preprints matching published PMIDs, including `PPR1117800` = `PMID 41292846`).
- **Zero-yield stop rule:** The only primary APOE4+lysosome hit from the citation chase ([PMID 41292846](https://pubmed.ncbi.nlm.nih.gov/41292846/), `PMC12642224`) had zero direct pH measurements upon full-text verification and was excluded. Citation chasing yielded **0 new direct APOE4-vs-APOE3 pH includes** and was stopped (`queries/2026-12-23_stage3_cit_chase_dedup_log.json`).
- **Final corpus screened (`screening-log.csv`):** **877 unique records** → **11 `include`** (`P1`–`P11`), **0 `unsure`**, **866 `exclude`**.

## 4. How full text was obtained

Full text was fetched in strict route order:
1. **PMC Open Access / Europe PMC BioC XML API** (`40845853`, `32517777`, `41103078`, `35031484`, `40675218`, `42274838`, `34617884`, `30375977`, plus excluded full-text checks including `29861287`, `41292846`).
2. **PMC public web full text and CDN figure images** for free-to-read PMC articles outside the CC-BY BioC subset (`29946028` / `PMC6048470`, `29567836` / `PMC5936830`, `42636814` / `PMC13528747`), plus PMC CDN figure images for visual verification of panels and significance stars (`PMC6048470` Fig 3, `PMC7285605` Fig 4, `PMC12758178` Fig 1 & 5, `PMC13528747` Fig 5, `PMC13260029` Fig 4, `PMC8547963` Fig 2, 4, 5, `PMC6261251` Fig 4 & 5, `PMC12357307` Fig 4, `PMC8934202` Fig 1).
3. **Publisher DOI / human browser check** when no PMC/Europe PMC full text existed.

- **Access coverage:** **11 / 11 (100%)** of included papers were verified in full text with direct visual inspection of key figures.
- **Automated access blocks:**
  - **[PMID 37777962](https://pubmed.ncbi.nlm.nih.gov/37777962/) (Lee et al. 2023, *Cell Reports*, DOI `10.1016/j.celrep.2023.113183`):** No PMCID or Europe PMC OA version existed; `cell.com` returned `HTTP 403` with a Cloudflare anti-bot challenge (`cf-mitigated: challenge`, `tdm-reservation: 1`). Automated retrieval stopped without bypassing the challenge; the human team leader verified the full text directly in a browser on 2026-12-23 and excluded it (details in Section 6).
  - **[PMID 35031484](https://pubmed.ncbi.nlm.nih.gov/35031484/) (`PMC8934202`, Machlovi et al. 2022):** Main text and main figures were retrieved cleanly, but the PMC supplementary `.docx` link (`NIHMS1773242-supplement-1.docx`, containing Figure S3) returned an HTML interstitial rather than a downloadable archive. Rather than guessing numerical statistics, Figure S3 exact P values and sample sizes were recorded as `N/A` with provenance `not_found_in_source`.

## 5. What a human checked

- **Screening & boundary gates:** Patrick Chen reviewed Stage 1 top candidates, directed Stage 2 search expansion and 8-paper full-text verification, issued all Stage 3 boundary calls (retaining Xian 2018 `30375977` as Class 3 mechanistic tension; excluding NHE6-only and V-ATPase-proteomics-only papers), and performed the manual browser full-text check of Lee et al. 2023 (`37777962`).
- **Extraction & source-paper review:** Patrick Chen opened primary source papers directly in a browser (including Lee et al. 2023, `37777962`, and source inspection during extraction review) and reviewed and approved Batch 1 (`P1`–`P4`, 12 findings) and Batch 2 (`P5`–`P11`, 16 findings) rows, forensic provenance calls, and validator logs.
- **Automated + visual verification:** Every `Finding quote` (`28 / 28`, 100%) passed a programmatic exact-substring check (`EXACT_MATCH`) against the downloaded full text before writing `h1-submission.xlsx`, and all key quantitative panels (bar values, significance stars, and sample sizes printed on plots) were visually inspected from PMC figure images.

## 6. Anything else

### Screening rules and boundary calls
- **Accuracy over volume:** We stopped at **11 strong papers (28 findings)** rather than padding toward 15–25 with indirect papers.
- **Contradictory, opposite-direction, and no-effect findings retained:** `P2` (Bell et al. 2025, opposite-direction *higher* endosomal pH in non-AD, non-aged human iPSC brain endothelial cells), `P3` (Larramona-Arcas et al. 2020, near-null / +0.14 pH alkaline shift in the *same* Holtzman mouse astrocyte lines as `P1`), `P4` (Krogsaeter et al. 2025, +1.56 pH neuronal lysosomal alkalinization), `P6` (Mesentier-Louro et al. 2026, lower LysoTracker signal in human iPSC APOE4/4 astrocytes), `P7` (Gomez-Ramos et al. 2025, no-effect at 18 DIV and lower LysoTracker signal at 25–26 DIV), `P8` (Babu et al. 2026, lower LysoTracker signal in Holtzman mouse astrocytes), and `P9`/`P10` (Pohlkamp 2021; Xian 2018, mechanistic tension where NHE6 loss/acidification *rescues* ApoE4 recycling/LTP defects).
- **Deliberate exclusions:**
  - **NHE6-only studies without APOE4 vs APOE3 comparison** excluded as non-H1 evidence: [41933339](https://pubmed.ncbi.nlm.nih.gov/41933339/), [25561733](https://pubmed.ncbi.nlm.nih.gov/25561733/), [36055242](https://pubmed.ncbi.nlm.nih.gov/36055242/), [34928329](https://pubmed.ncbi.nlm.nih.gov/34928329/).
  - **V-ATPase proteomics without direct pH measurement** excluded: [34919811](https://pubmed.ncbi.nlm.nih.gov/34919811/).
  - **Trafficking, recycling, endosomal enlargement, or proteolysis alone** (without pH/acidity probe or direct pH-regulator test) excluded (e.g., `29861287`, `16298992`, `41292846`, and Stage 1 trafficking-only candidates).
  - **Retained exception:** [Xian et al. 2018 (PMID 30375977, `P10`)](https://pubmed.ncbi.nlm.nih.gov/30375977/) was retained as Class 3 mechanistic tension (NHE6 shRNA and bafilomycin-reversible EMD87580 rescue of ApoE4 receptor trapping) and is explicitly flagged **no direct pH probe** in every finding description and experimental system cell.

### Extraction, provenance, and validation discipline
- Built from an untouched copy of `official/submission_template.xlsx` (`h1-submission.xlsx`); one row per finding across all 19 required columns, zero empty finding cells, literal `N/A` paired strictly with valid provenance codes.
- Effect sizes reported in pH units (e.g., `-0.84 pH`, `+0.14 pH`, `+1.56 pH`) are recorded as `qualitative` (`printed_in_text`) in the `Effect size` column (to comply with validator syntax without fabricating `%` or fold-change conversions) with exact numeric pH values stated in `Finding description` and `Finding summary`. P values were never estimated from figures.
- Both standard and `--strict` runs of `official/validate_submission.py` (logged verbatim in `validator-log.txt` on 2026-12-23 and 2026-12-28) returned **0 errors and 0 suggestions on the `Submission` sheet** across all 11 papers and 28 findings. Following the 2026-12-28 audit update (`Team`, `Team leader`, `Team leader email`, `Who did the work = both`, and `Model and version` populated locally in `h1-submission.xlsx`), the only remaining `validate_submission.py` error prior to publication is `Method URL` (plus `Commit SHA` once a public git repository URL is entered).

### Forensic notes
1. **`P4` ([PMID 41103078](https://pubmed.ncbi.nlm.nih.gov/41103078/), Krogsaeter et al. 2025 *Autophagy*):** Visual inspection of Fig 1E (`**`), Fig 1A (`****`), and Fig 5D (`****`) revealed a publisher typesetting swap in the published Fig 1 and Fig 5 captions (`*p < .05, ****p < .01, *p < .0001`, omitting `**`). Rather than guessing the intended star-to-P mapping, P values for `P4.F1`–`P4.F3` were conservatively recorded as `N/A` with provenance `ambiguous_panel` and documented in each description.
2. **`P8` ([PMID 42274838](https://pubmed.ncbi.nlm.nih.gov/42274838/), Babu et al. 2026 *Mol Neurobiol*):** The Fig 4 legend includes an inverted subheading sentence (`"APOE4 cells' lysosomal pH is lower compared to APOE3 cells"`), whereas visual inspection of the Fig 4D bar plot (`APOE3 ~100 AU` vs `APOE4 ~28 AU`, `*p < 0.05`), the Results text (`"higher lysotracker signal"` in APOE3), and Discussion (`"APOE4 cells exhibited impaired lysosomal acidity"`) all confirm *lower* LysoTracker signal / impaired lysosomal acidity (higher pH) in APOE4 astrocytes.
3. **`P5` ([PMID 35031484](https://pubmed.ncbi.nlm.nih.gov/35031484/), Machlovi et al. 2022 *Neurobiol Dis*):** Baseline lysosomal acidification (`P5.F1`) and post-myelin lack of further acidification (`P5.F2`) by LysoSensor Green DND-189 are reported in main text citing `Figure S3`, whose supplementary `.docx` could not be downloaded cleanly from PMC; P value and sample size are therefore recorded as `N/A` (`not_found_in_source`), while main-text Fig 1f LysoTracker gMFI (`d=6.1`, `p = 0.01`, `n = 4`) is extracted with its CD68 lysosomal-mass confound (`P5.F3`).
4. **Excluded [PMID 37777962](https://pubmed.ncbi.nlm.nih.gov/37777962/) (Lee et al. 2023 *Cell Reports*):** Blocked by Cloudflare on automated fetch; excluded after human browser verification on 2026-12-23 confirming no direct endosomal/lysosomal pH measurement (LysoTracker intensity, cathepsin B activity, and increased lysosomal size only) and an AD patient-derived iPSC astrocyte primary model (age 87 donor), not non-AD, non-aged human brain cells.

### Key scientific limitations of the evidence base
- **Species and model gap:** The foundational evidence supporting H1 (`P1`, Prasad & Rao 2018) comes from immortalized mouse astrocytes with knock-in of human APOE3/APOE4 (and aged AD patient fibroblasts), rather than non-AD, non-aged primary human brain cells.
- **No human iPSC astrocyte replication of early endosomal hyperacidification:** Across 877 screened records through December 2026, no paper directly replicates APOE4-induced early endosomal hyperacidification in non-AD, non-aged human iPSC-derived astrocytes. The two non-AD, non-aged human iPSC brain-cell studies with direct endosomal pH or acidotropic dye readouts (`P2` Bell et al. 2025 brain endothelial cells, ratiometric Tf-pHrodo/Tf-AF647; `P6` Mesentier-Louro et al. 2026 astrocytes, LysoTracker DeepRed) both report the **opposite direction** (higher pH / lower acidic signal in APOE4).
- **Compartment divergence and probe caveats:** Multiple studies report lysosomal alkalinization or reduced acidotropic dye signal in APOE4 (`P1.F2`, `P3.F1`, `P4.F1`, `P6.F1`, `P7.F1`, `P8.F1`), and single-wavelength LysoTracker measurements (`P5.F3`, `P6.F1`, `P7`, `P8`) can be confounded by organelle abundance (e.g., CD68 or LAMP1 changes).

---

## Code and prompts

- `README.md` — this 6-section Method README (`official/method_README_template.md` format).
- `.gitignore` — excludes `.DS_Store`, Python caches, and `h1-submission.xlsx` by default (protecting `Team leader email` from public commits and avoiding self-referential `Commit SHA` hashing).
- `h1-submission.xlsx` — local validated Step 1 workbook (11 papers `P1`–`P11`, 28 findings; `Method` sheet populated except `Method URL` and `Commit SHA` pending public repo push).
- `screening-log.csv` — complete screening log of all 877 deduplicated candidates with inclusion/exclusion decisions and reasons.
- `validator-log.txt` — dated verbatim standard and `--strict` outputs from `official/validate_submission.py` (2026-12-23 and 2026-12-28).
- `queries/` — dated raw search results, deduplication logs, and citation-chase archives (`2026-12-23_*`, `raw_stage2_2026-12-23/`, `raw_stage3_2026-12-23/`).
- `prompts/` — exact prompts used across all stages (`01_stage1_initial_search.md` through `07_publish_and_finalize_2026-12-28.md`).
- `src/` — reproducible helper scripts:
  - `src/build_h1_submission.py` — generates `h1-submission.xlsx` from `official/submission_template.xlsx` with optional programmatic exact-substring quote verification (`--fulltext-dir`).
  - `src/verify_screening_counts.py` — audits `screening-log.csv` totals against `queries/*dedup_log*.json`.
  - `src/run_validation.sh` — runs `official/validate_submission.py` in both standard and `--strict` modes.
- `LICENSE-NOTES.md` and `.licenses/` — attribution and terms-of-use notices for PubMed (NCBI E-utilities) and Europe PMC.
- `official/` — untouched MecCog template, example, validator, and README template.
