# Stage 1 Prompt — Initial PubMed Search (Q1–Q3) and Candidate Screening

- **Date:** 2026-12-23
- **Model and version:** Gemini Neon High (Antigravity desktop model label; underlying checkpoint not exposed)
- **Role:** Human prompt to Antigravity agent

## Prompt (verbatim from `antigravity-first-prompt.md`)

```text
You are building a reproducible literature extraction pipeline for MecCog Challenge H1: In some types of non-Alzheimer's, non-aged human brain cells, APOE4 causes reduced endosome pH compared with APOE3.

Rules: accuracy over volume, keep contradictory findings, never fabricate quotes, DOI, PMID, stats, or figure panels. Every extracted finding must be verified against full text. Flag paywalled or abstract-only papers, do not extract panel detail from abstracts. Submission type is agent collab, record exact model version.

Stage 1 only today: read README.md, pubmed-search-queries.md, extraction-checklist.md, pipeline-design.md in this folder. Run PubMed queries Q1 to Q3 via NCBI E-utilities, save raw results, deduplicate by PMID, produce candidate list with title, year, PMID, DOI if present, abstract. Screen each as include, exclude, or unsure with one-line reason in screening-log.csv. Do not extract findings yet. Show me counts and top 15 candidates for my approval before Stage 2.
```
