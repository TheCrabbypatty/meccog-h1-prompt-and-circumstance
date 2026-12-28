# Stage 3 Prompt — Boundary Calls, Citation Chase, and Batch 1 Extraction (4 Papers)

- **Date:** 2026-12-23
- **Model and version:** Gemini Neon High (Antigravity desktop model label; underlying checkpoint not exposed)
- **Role:** Human prompt to Antigravity agent

## Prompt (verbatim)

```text
Antigravity Stage 3 prompt, MecCog H1
Boundary calls approved:
Keep Xian 2018 (30375977) as Class 3 mechanistic tension, flag no direct pH probe.
Exclude 41933339, 25561733, 36055242, 34928329: NHE6-only without APOE comparison is not H1 evidence.
Exclude 34919811: V-ATPase proteomics without pH measurement is not H1 evidence.
Verify and promote if direct pH confirmed: 37777962 Lee 2023 Cell Reports and 42636814 Mesentier-Louro 2026 Cell Stem Cell. Open publisher/PMC full text in browser, record exact panel, probe, direction, cell type.
Accuracy over volume: 13 strong papers is acceptable, do not pad to 15 with indirect papers.
Before extraction, one quick citation chase: forward citations of 32517777, 35031484, 34617884. Screen only direct pH measurement APOE4 vs APOE3, include/unsure/exclude with reasons. Stop if no new direct includes.
Then Stage 3 extraction, first batch only, 4 papers: 29946028, 40845853, 32517777, 41103078. These cover supporting, opposite human, no-effect, lysosomal alkalinization.
Use official submission_template.xlsx, save as h1-submission.xlsx, never overwrite template.
One row per finding, 19 columns, no empty cells, literal N/A where needed.
Exact quote, panel, stats with provenance codes, directness, strength, cell system precisely.
Verify every quote in full text, browser check PMC6048470 Fig 3 for Prasad.
Run validate_submission.py, report errors verbatim, fix format only, never invent data to pass.
Show me extracted rows summary and validator output. Wait for approval before extracting remaining papers.
```
