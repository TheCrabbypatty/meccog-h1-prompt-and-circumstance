# Stage 2 Prompt — Search Expansion (Q4–Q10, Citations, Europe PMC) and Full-Text Verification

- **Date:** 2026-12-23
- **Model and version:** Gemini Neon High (Antigravity desktop model label; underlying checkpoint not exposed)
- **Role:** Human prompt to Antigravity agent

## Prompt (verbatim)

```text
Antigravity Stage 2 prompt, MecCog H1
Stage 1 approved with changes. Do not extract findings yet.
Expand search first: run Q4 to Q10 from pubmed-search-queries.md, forward citations of PMID 29946028, and Europe PMC / bioRxiv search for 2019-2026 human iPSC astrocyte/microglia endolysosomal pH APOE4 papers. Deduplicate against existing 51 PMIDs, log queries, dates, hit counts, save raw results.
Screen new candidates include / unsure / exclude with one-line reasons in screening-log.csv. Accuracy over volume, keep contradictory and no-effect papers.
Full-text verify only these from Stage 1: includes 1-4 (29946028, 29567836, 30375977, 34617884), unsure 5-7 (40675218, 40845853, 29861287), and borderline 9 (16298992). For each, answer: was endosomal or endolysosomal pH directly measured, APOE4 vs APOE3 comparison present, cell type and species, human non-AD non-aged or not, directness class candidate, open access full text route. Quote only short verification snippets with panel references, no extraction rows yet.
Demote unsure 8, 10-15 to exclude unless full text shows direct pH measurement. Trafficking, recycling, enlargement, or degradation alone is not H1 evidence.
Report: new unique candidates, new includes, verified table for 8 papers above, updated total include count toward 15-25 target, and whether search expansion is sufficient. Wait for my approval before extraction.
```
