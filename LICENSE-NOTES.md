# Data Sources, Attribution, and License Notes

Recorded: 2026-12-23

This repository documents a reproducible literature search, screening, and extraction pipeline for **MecCog Challenge Hypothesis H1**. No full-text articles or copyrighted publisher PDFs are redistributed in this repository; only bibliographic metadata, search logs, short verbatim verification quotes, and structured finding summaries are stored.

## 1. PubMed / NCBI E-utilities

- **Source:** National Center for Biotechnology Information (NCBI) PubMed via E-utilities (`esearch`, `esummary`, `efetch`, `elink`).
- **Terms & Disclaimer:**
  - https://pubmed.ncbi.nlm.nih.gov/disclaimer/
  - https://www.ncbi.nlm.nih.gov/home/about/policies/
- **Local notice file:** `.licenses/pubmed_database_LICENSE.txt`

## 2. Europe PMC

- **Source:** Europe PMC REST API (`search`, `citations`, open-access full-text XML retrieval).
- **Terms & Policies:**
  - https://europepmc.org/
  - https://europepmc.org/Copyright
- **Local notice file:** `.licenses/literature_search_europepmc_LICENSE.txt`

## 3. Individual Article Licenses & Reuse

- Each primary paper cited in `h1-submission.xlsx` and `screening-log.csv` carries its own publisher or Creative Commons license (e.g., CC-BY for Open Access eLife, Molecular Neurodegeneration, Stem Cell Reports, JBC, Autophagy, and Molecular Neurobiology articles; publisher terms for PMC free-to-read PNAS and Cell Stem Cell articles).
- Always check the individual license of any retrieved paper before redistributing figures or full-text content.
- `h1-submission.xlsx` is listed in `.gitignore` by default because its `Method` sheet holds the team leader's contact email (required for portal submission; MecCog organizers strip contact fields via `strip_contact.py` before publishing Entries) and must reference the public Method repository's `HEAD` `Commit SHA` (which cannot be embedded inside the same git commit). Do not commit raw personal contact details to a public repository.
