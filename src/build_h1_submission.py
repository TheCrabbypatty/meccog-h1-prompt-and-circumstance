#!/usr/bin/env python3
"""Reproducible builder for MecCog H1 h1-submission.xlsx from official/submission_template.xlsx.

Usage:
    python3 src/build_h1_submission.py
    python3 src/build_h1_submission.py --fulltext-dir /path/to/fulltexts
"""

import argparse
import json
from pathlib import Path
from typing import Optional
import openpyxl

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = REPO_ROOT / "official" / "submission_template.xlsx"
DEFAULT_OUT = REPO_ROOT / "h1-submission.xlsx"

HYPOTHESIS = (
    "In some types of non-Alzheimer's, non-aged human brain cells, "
    "for example astrocytes, APOE4 causes reduced endosome pH compared with APOE3."
)

PAPERS = [
    {
        "paper_id": "P1",
        "doi": "10.1073/pnas.1801612115",
        "source_type": "PubMed published",
        "pmid": "29946028",
        "findings": [
            {
                "id": "P1.F1",
                "desc": "In humanized mouse astrocytes expressing human APOE4 versus APOE3, calibrated ratiometric transferrin-FITC / Alexa Fluor 633-transferrin measurements show early/recycling endosomal pH is strongly reduced by ~0.84 pH units (from 6.21 in ApoE3 to 5.37 in ApoE4 astrocytes, printed on Fig 3B bars).",
                "quote": "Endosomal pH in ApoE4 astrocytes was strongly reduced by ∼0.84 pH unit, relative to ApoE3",
                "summary": "(APOE3 -> APOE4) -> (reduced early/recycling endosomal pH in astrocytes, 6.21 -> 5.37)",
                "relevance": "0.90",
                "system": "Immortalized mouse astrocytes from ApoEKO mice with knock-in of human APOE3 or APOE4 (Holtzman lab); ratiometric transferrin-FITC / Alexa Fluor 633-transferrin endosomal pH assay. Caveat: immortalized humanized mouse astrocytes, not primary non-aged human brain cells.",
                "location": "Fig 3B",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "0.0037",
                "pval_prov": "printed_in_text",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "1",
                "dstrength": "2 strong"
            },
            {
                "id": "P1.F2",
                "desc": "In the same humanized APOE4 versus APOE3 mouse astrocytes, calibrated ratiometric lysosomal pH measured with pHrodo-green-dextran / Alexa Fluor 647-dextran is elevated (more alkaline) by >1 pH unit (from 4.08 in ApoE3 to 5.20 in ApoE4, printed on Fig 3C bars), opposite in direction to endosomal acidification.",
                "quote": "Lysosomal pH was elevated by >1 pH unit in ApoE4 astrocytes",
                "summary": "(APOE3 -> APOE4) -> (elevated lysosomal pH in astrocytes, 4.08 -> 5.20; opposite direction to endosomal pH)",
                "relevance": "0.75",
                "system": "Immortalized mouse astrocytes from ApoEKO mice with knock-in of human APOE3 or APOE4 (Holtzman lab); ratiometric pHrodo-green-Dextran / Alexa Fluor 647-Dextran lysosomal pH assay. Caveat: measures lysosomal rather than early endosomal compartment; humanized mouse astrocytes.",
                "location": "Fig 3C",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "0.0009",
                "pval_prov": "printed_in_text",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            },
            {
                "id": "P1.F3",
                "desc": "Compartment-specificity control: ratiometric BCECF cytoplasmic pH shows no significant difference between ApoE3 (7.19) and ApoE4 (7.01) astrocytes (bars printed on Fig 3D), indicating that APOE4-associated acidification is restricted to endosomes rather than global cytosolic acidification.",
                "quote": "Cytoplasmic pH showed no significant (NS) differences between ApoE3 and ApoE4 astrocytes",
                "summary": "(APOE3 -> APOE4) -> (no significant change in astrocytic cytoplasmic pH, 7.19 vs 7.01)",
                "relevance": "0.50",
                "system": "Immortalized mouse astrocytes from ApoEKO mice with knock-in of human APOE3 or APOE4 (Holtzman lab); ratiometric BCECF cytoplasmic pH assay. Caveat: cytosolic specificity control in humanized mouse astrocytes, not endosomal pH.",
                "location": "Fig 3D",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "0.2904",
                "pval_prov": "printed_in_text",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "5",
                "dstrength": "4 weak"
            },
            {
                "id": "P1.F4",
                "desc": "Western blot densitometry shows protein abundance of the endosomal Na+/H+ proton-leak exchanger NHE6 is reduced by ~45% in ApoE4 astrocytes compared with ApoE3 astrocytes, providing a candidate mechanism for endosomal hyperacidification.",
                "quote": "NHE6 protein was concomitantly decreased by ∼45% in ApoE4 astrocytes, compared with ApoE3",
                "summary": "(APOE3 -> APOE4) -> (45% lower endosomal proton-leak exchanger NHE6 protein in astrocytes)",
                "relevance": "0.70",
                "system": "Immortalized mouse astrocytes from ApoEKO mice with knock-in of human APOE3 or APOE4 (Holtzman lab); Western blot densitometry of monomeric and dimeric NHE6 normalized to beta-actin. Caveat: measures NHE6 transporter abundance rather than endosomal pH directly; mouse astrocytes.",
                "location": "Fig 4C",
                "effect": "45%",
                "effect_prov": "printed_in_text",
                "pval": "0.0009",
                "pval_prov": "printed_in_text",
                "n": "4",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            },
            {
                "id": "P1.F5",
                "desc": "Broad-spectrum HDAC inhibition with trichostatin A (TSA, 5 uM for 12 h), which restores NHE6 expression in ApoE4 astrocytes, significantly elevates hyperacidic endosomal pH relative to DMSO vehicle without affecting lysosomal pH (SI Fig S8F).",
                "quote": "HDAC inhibition by TSA treatment (5 μM for 12 h) corrected hyperacidic endosomal pH in ApoE4 astrocytes, relative to DMSO treatment",
                "summary": "(HDAC inhibition by TSA in APOE4 astrocytes -> restored NHE6) -> (elevated/normalized endosomal pH)",
                "relevance": "0.65",
                "system": "Immortalized humanized APOE4 mouse astrocytes treated with 5 uM TSA vs DMSO vehicle for 12 h; ratiometric transferrin-FITC / Alexa Fluor 633-transferrin endosomal pH assay. Caveat: pharmacological rescue within APOE4 astrocytes rather than direct APOE4 vs APOE3 contrast.",
                "location": "Fig 5D",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "0.0014",
                "pval_prov": "printed_in_text",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "2",
                "dstrength": "3 moderate"
            }
        ]
    },
    {
        "paper_id": "P2",
        "doi": "10.1016/j.stemcr.2025.102607",
        "source_type": "PubMed published",
        "pmid": "40845853",
        "findings": [
            {
                "id": "P2.F1",
                "desc": "In two independent CRISPR isogenic pairs of non-AD, non-aged human iPSC-derived brain endothelial cells (iCE-BECs), live-cell ratiometric Transferrin-pHrodo Red / Transferrin-Alexa Fluor 647 imaging shows a significantly lower fluorescence ratio per endosome in APOE4/4 versus APOE3/3 cells, indicating a higher (less acidic) endosomal pH — opposite in direction to H1.",
                "quote": "We found that ApoE4 iCE-BECs had increased signal for each of the Tf-fluorescent conjugates but a lower fluorescence ratio (Figures 5E and 5F). This result points to a higher uptake of Tf and to a higher endosomal pH (i.e., less acidic) in ApoE4 iCE-BECs.",
                "summary": "(APOE3/3 -> APOE4/4) -> (higher / less acidic endosomal pH in human iPSC brain endothelial cells; contradicts acidification in this cell type)",
                "relevance": "0.95",
                "system": "Non-AD, non-aged human iPSC-derived brain endothelial cells (iCE-BECs, day 14), two CRISPR isogenic pairs (Bioni037-A APOE3/3 vs Bioni037-A4 APOE4/4; Alstem iPS26 APOE3/3 vs Alstem iPS16 APOE4/4); live-cell ratiometric 25 ug/mL Tf-pHrodo Red / Tf-AlexaFluor647 (10 min; two-way ANOVA, 30 cells/exp/pair). Caveat: brain endothelial cells rather than astrocytes; uncalibrated ratio rather than absolute pH units.",
                "location": "Fig 5E-F",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.01",
                "pval_prov": "printed_in_text",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "1",
                "dstrength": "1 very strong"
            },
            {
                "id": "P2.F2",
                "desc": "Downstream functional consequence of elevated endosomal pH: live-cell FerroOrange imaging reveals a significantly reduced cytosolic labile Fe2+ pool in APOE4/4 versus isogenic APOE3/3 human iCE-BECs across both pairs (orthogonally confirmed with Calcein-AM in Fig S6B-D), consistent with impaired acid-dependent ferric iron release from transferrin.",
                "quote": "With this method, we found that ApoE4 iCE-BECs had a reduced labile iron pool compared to ApoE3 cells",
                "summary": "(APOE3/3 -> APOE4/4) -> (reduced cytosolic labile Fe2+ pool in human iCE-BECs, consistent with less acidic endosomes)",
                "relevance": "0.60",
                "system": "Non-AD, non-aged human iPSC-derived brain endothelial cells (iCE-BECs, day 14), two CRISPR isogenic pairs (Bioni037 and Alstem); live-cell FerroOrange Fe2+ fluorescence normalized to CytoTrace Green cell area (two-way ANOVA, 40 images/exp from both pairs). Caveat: downstream iron readout rather than direct pH measurement.",
                "location": "Fig 7A-B",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.001",
                "pval_prov": "printed_in_text",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            }
        ]
    },
    {
        "paper_id": "P3",
        "doi": "10.1186/s13024-020-00382-8",
        "source_type": "PubMed published",
        "pmid": "32517777",
        "findings": [
            {
                "id": "P3.F1",
                "desc": "Using calibrated ratiometric LysoSensor Yellow/Blue DND-160 fluorometry in the same Holtzman lab humanized mouse astrocyte lines used by Prasad & Rao (2018), acidic-organelle/lysosomal pH is nearly unchanged with a minimal but statistically significant +0.14 pH unit shift toward more alkaline in APOE4 (~4.66) versus APOE3 (~4.52) astrocytes, showing no net acidification of acidic stores.",
                "quote": "We found that both APOE3 and APOE4 astrocytes had standard lysosomal-related pH, with a minimal but significant difference of 0.14 pH units between genotypes, APOE4 lysosomes being more alkaline (Fig. 4g).",
                "summary": "(APOE3 -> APOE4) -> (minimal +0.14 pH unit alkaline shift in astrocytic acidic-organelle/lysosomal pH; no net acidification)",
                "relevance": "0.85",
                "system": "Immortalized mouse astrocytes expressing human APOE3 or APOE4 (Holtzman lab, advanced DMEM + 10% FBS, passages <=10); ratiometric LysoSensor Yellow/Blue DND-160 (2 uM, ex 340/390 nm, em 535 nm, monensin/nigericin pH 4.0-6.0 standard curve; unpaired parametric t-test, *** on Fig 4g). Caveat: probes bulk acidic organelles/lysosomes rather than isolated early endosomes; mouse astrocytes.",
                "location": "Fig 4g",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.001",
                "pval_prov": "visual_only",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "2 strong"
            },
            {
                "id": "P3.F2",
                "desc": "Western blot quantification normalized to beta-actin shows significantly higher protein expression of the V-ATPase H+ pump subunit V0D1 in APOE4 versus APOE3 astrocytes (* on Fig 4f), which the authors reconcile with non-acidified organelle pH via compensatory H+/Ca2+ antiporter (CAX) proton efflux.",
                "quote": "Indeed, the expression of V-ATPase subunit V0D1, which is highly expressed in astrocytes, was higher in APOE4 cells than in APOE3 cells (Fig. 4f).",
                "summary": "(APOE3 -> APOE4) -> (increased V-ATPase V0D1 subunit protein in astrocytes despite non-acidified luminal pH)",
                "relevance": "0.55",
                "system": "Immortalized mouse astrocytes expressing human APOE3 or APOE4 (Holtzman lab, passages <=10); Western blot of V-ATPase subunit V0D1 normalized to beta-actin (unpaired parametric t-test, * on Fig 4f). Caveat: measures proton pump subunit abundance rather than direct pH; mouse astrocytes.",
                "location": "Fig 4f",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.05",
                "pval_prov": "visual_only",
                "n": "4",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "4 weak"
            }
        ]
    },
    {
        "paper_id": "P4",
        "doi": "10.1080/15548627.2025.2576613",
        "source_type": "PubMed published",
        "pmid": "41103078",
        "findings": [
            {
                "id": "P4.F1",
                "desc": "Calibrated ratiometric Oregon Green 488-70 kDa dextran confocal pH imaging shows dramatic lysosomal alkalinization in HsAPOE4 Neuro-2a neuronal cells (pH = 5.86) compared with HsAPOE3 (pH = 4.30; +1.56 pH units) and parental HsAPOE-/- controls (pH = 4.58). Note: Fig 1E plots ** between HsAPOE3 and HsAPOE4, but the published Fig 1 caption contains a typesetting swap (*p < .05, ****p < .01, *p < .0001), leaving the exact P threshold for ** ambiguous.",
                "quote": "We found that HsAPOE4-expressing cells exhibit dramatic lysosomal alkalinization (pH = 5.86) compared to HsAPOE3 (pH = 4.30) cells (Figure 1C–E)",
                "summary": "(HsAPOE3 -> HsAPOE4) -> (dramatic lysosomal alkalinization in neuronal cells, pH 4.30 -> 5.86)",
                "relevance": "0.80",
                "system": "Murine male Neuro-2a neuroblastoma cells stably expressing full-length human APOE3 or APOE4 genomic locus (endogenous mouse Apoe intact; passages 5-10); overnight pulse / 1 h chase Oregon Green 488-70 kDa dextran (488/458 nm ratiometric confocal, pH 3.60-7.50 clamp). Caveat: lysosomal compartment rather than early endosomes; murine neuroblastoma line rather than primary human brain cells.",
                "location": "Fig 1C-E",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "N/A",
                "pval_prov": "ambiguous_panel",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            },
            {
                "id": "P4.F2",
                "desc": "Live-cell LysoTracker staining of acidic endolysosomal compartments is significantly reduced in HsAPOE4 versus HsAPOE3 Neuro-2a neuronal cells without a decrease in LAMP1-positive lysosomal density (Fig S1B-C), corroborating endolysosomal alkalinization. Note: Fig 1A plots **** between HsAPOE3 and HsAPOE4 DMSO, but the published Fig 1 caption misprints *p < .05, ****p < .01, *p < .0001, making P threshold ambiguous.",
                "quote": "We found that the LysoTracker intensity was significantly reduced in HsAPOE4-expressing cells (Figure 1A,B), suggesting either endolysosomal alkalinization or a reduction in endolysosomal density.",
                "summary": "(HsAPOE3 -> HsAPOE4) -> (reduced LysoTracker acidic endolysosomal signal in neuronal cells without LAMP1 density loss)",
                "relevance": "0.70",
                "system": "Murine male Neuro-2a neuroblastoma cells stably expressing full-length human APOE3 or APOE4 genomic locus (passages 5-10); live-cell LysoTracker confocal imaging with BafA1 control and LAMP1 density control (Fig S1B-C). Caveat: single-wavelength acidotropic dye in murine neuroblastoma cells; bulk acidic endolysosomes.",
                "location": "Fig 1A-B",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "N/A",
                "pval_prov": "ambiguous_panel",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            },
            {
                "id": "P4.F3",
                "desc": "Knockdown of the trafficking protein TMED5 (which accumulates in HsAPOE4 lysosomes in Neuro-2a cells, human isogenic iPSC neurons Fig 6B-C, and human AD brains Fig 6F-G) significantly re-acidifies HsAPOE4 lysosomes by Oregon Green ratiometric pH imaging without altering lysosomal density. Note: Fig 5D plots ****, but the published Fig 5 caption misprints *p < .05, ****p < .01, *p < .0001, making P threshold ambiguous.",
                "quote": "We confirmed by lysosomal Oregon-green pH measurements that knockdown of TMED5 significantly enhanced lysosomal acidification in HsAPOE4 Neuro-2a cells, while not impacting the lysosomal density (Figure 5C–E).",
                "summary": "(siTmed5 in HsAPOE4 neuronal cells) -> (re-acidified lysosomal pH without changing lysosomal density)",
                "relevance": "0.55",
                "system": "HsAPOE4-expressing murine Neuro-2a cells transfected with Tmed5 siRNA vs scrambled siRNA; ratiometric Oregon Green 488-70 kDa dextran lysosomal pH and density imaging. Caveat: downstream mediator knockdown within HsAPOE4 murine neuronal line; lysosomal compartment rather than early endosomes.",
                "location": "Fig 5C-E",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "N/A",
                "pval_prov": "ambiguous_panel",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "4",
                "dstrength": "4 weak"
            }
        ]
    },
    {
        "paper_id": "P5",
        "doi": "10.1016/j.nbd.2022.105615",
        "source_type": "PubMed published",
        "pmid": "35031484",
        "findings": [
            {
                "id": "P5.F1",
                "desc": "In primary microglia isolated from postnatal humanized APOE4/4 versus APOE3/3 targeted-replacement mice (non-AD, non-aged), LysoSensor Green DND-189 flow cytometry calibrated with pHrodo Green AM shows lysosomes are significantly more acidic at baseline in APOE4 than in APOE3 microglia. Exact numeric pH, P value, and N reside in unretrieved supplementary Figure S3 docx.",
                "quote": "We then further used LysoSensor dye to measure the pH of lysosomes, which were significantly more acidic in E4 microglia when compared to E3 microglia (Figure S3).",
                "summary": "(APOE3/3 -> APOE4/4) -> (more acidic baseline lysosomal pH in primary humanized mouse microglia)",
                "relevance": "0.80",
                "system": "Primary microglia cultured from neonatal humanized APOE3/3 and APOE4/4 targeted-replacement mice (non-AD, non-aged); 2 uM LysoSensor Green DND-189 (10 min) flow cytometry on live DAPI-negative cells calibrated with pHrodo Green AM. Caveat: primary mouse microglia (not human brain cells); lysosomal rather than isolated early endosomal pH; exact Fig S3 statistics in supplement.",
                "location": "Fig S3",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "N/A",
                "pval_prov": "not_found_in_source",
                "n": "N/A",
                "n_prov": "not_found_in_source",
                "dclass": "3",
                "dstrength": "2 strong"
            },
            {
                "id": "P5.F2",
                "desc": "Following 3 h myelin-debris challenge, APOE3 microglia significantly acidify their lysosomes, whereas APOE4 microglia show no further acidification and instead a slight non-significant increase (alkalinization) in lysosomal pH by LysoSensor dye (contradictory/context-dependent caveat under lipid load).",
                "quote": "E4 microglia did not exhibit further acidification following myelin challenge but rather a slight (albeit not significant) increase of their lysosomal pH (Figure S3).",
                "summary": "(APOE4/4 microglia + myelin challenge) -> (no further lysosomal acidification; slight non-significant pH increase)",
                "relevance": "0.65",
                "system": "Primary microglia from neonatal humanized APOE3/3 and APOE4/4 targeted-replacement mice challenged for 3 h with myelin fragments; 2 uM LysoSensor Green DND-189 flow cytometry. Caveat: mouse microglia; post-challenge lysosomal pH rather than baseline early endosomal pH; exact Fig S3 statistics in supplement.",
                "location": "Fig S3",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "N/A",
                "pval_prov": "not_found_in_source",
                "n": "N/A",
                "n_prov": "not_found_in_source",
                "dclass": "3",
                "dstrength": "3 moderate"
            },
            {
                "id": "P5.F3",
                "desc": "At baseline, APOE4 primary mouse microglia exhibit significantly higher LysoTracker Red DND-99 geometric mean fluorescence intensity (gMFI) than APOE3 microglia (Cohen's d = 6.1, adj. p = 0.01, n = 4), accompanied by elevated CD68 immunostaining (Fig 1g, p = 0.0007, d = 4.6), indicating increased acidic lysosomal mass (confounded with lysosome abundance rather than pure luminal pH).",
                "quote": "These increased levels of endosomal markers were accompanied by a significant increase in lysosomal mass as quantified by LysoTracker flow cytometry",
                "summary": "(APOE3/3 -> APOE4/4) -> (increased LysoTracker acidic lysosomal signal/mass in primary mouse microglia, d=6.1)",
                "relevance": "0.65",
                "system": "Primary microglia from neonatal humanized APOE3/3 and APOE4/4 targeted-replacement mice; 100 nM LysoTracker Red DND-99 (30 min) flow cytometry on live DAPI-negative cells (one-way ANOVA + Tukey's post-hoc). Caveat: single-wavelength acidotropic dye confounded by higher CD68 lysosomal mass (Fig 1g); mouse microglia.",
                "location": "Fig 1f",
                "effect": "d=6.1",
                "effect_prov": "printed_in_text",
                "pval": "0.01",
                "pval_prov": "printed_in_text",
                "n": "4",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            }
        ]
    },
    {
        "paper_id": "P6",
        "doi": "10.1016/j.stem.2026.08.001",
        "source_type": "PubMed published",
        "pmid": "42636814",
        "findings": [
            {
                "id": "P6.F1",
                "desc": "In non-AD, non-aged CRISPR isogenic human iPSC-derived astrocytes, visual inspection of Fig 5d shows significantly lower baseline LysoTracker DeepRed mean fluorescence intensity (normalized to Hoechst area and APOE3/3) in vehicle-treated APOE4/4 (~0.70) compared with APOE3/3 (1.00) astrocytes (*, p < 0.05; rescued by MβCD, p = 0.044; replicated in Donor #2 Fig S5d) — opposite in direction to hyperacidification. Caveat: no calibrated ratiometric pH probe in study; single-wavelength LysoTracker is also confounded by reduced LAMP1 immunoreactivity (Fig S4d, p = 0.0002 / 0.0001).",
                "quote": "d. Representative images of LysoTracker (magenta) in astrocytes treated with 2HβCD or MβCD. LysoTracker mean intensity was normalized by Hoechst (blue) area and APOE3/3.",
                "summary": "(APOE3/3 -> APOE4/4) -> (lower LysoTracker acidic lysosomal signal in non-AD non-aged human iPSC astrocytes; opposite to hyperacidification)",
                "relevance": "0.80",
                "system": "Non-AD, non-aged CRISPR isogenic human iPSC-derived astrocyte monocultures (APOE3/3 vs APOE4/4; Donor #1 in Fig 5d, replicated in Donor #2 Fig S5d); live-cell LysoTracker DeepRed normalized to Hoechst nuclear area (2-way ANOVA + Sidak test, * on APOE3/3 Vehicle vs APOE4/4 Vehicle bar). Caveat: single-wavelength acidotropic dye (no calibrated ratiometric pH probe) and reduced LAMP1 mass (Fig S4d).",
                "location": "Fig 5d",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.05",
                "pval_prov": "visual_only",
                "n": "5-6",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            },
            {
                "id": "P6.F2",
                "desc": "In the same non-AD, non-aged isogenic human iPSC-derived astrocytes across two donor pairs, APOE4/4 astrocytes show significantly reduced lysosomal proteolytic capacity by DQ-BSA Green flow cytometry (Donor #1 p = 0.0032; Donor #2 p < 0.0001; persists after dextran normalization in Fig S4e, p = 0.0098), consistent with impaired lysosomal function rather than hyperacidic activation. No direct pH probe in this assay.",
                "quote": "APOE4/4 astrocytes showed significantly reduced lysosomal DQ-BSA signal compared to isogenic control APOE3/3 astrocytes across two isogenic donor pairs (Donor #1: p= 0.0032; Donor #2: p < 0.0001, Figure 4d), indicating decreased lysosomal proteolytic activity.",
                "summary": "(APOE3/3 -> APOE4/4) -> (reduced lysosomal DQ-BSA proteolytic activity in human iPSC astrocytes)",
                "relevance": "0.55",
                "system": "Non-AD, non-aged CRISPR isogenic human iPSC-derived astrocyte monocultures from two independent donors (APOE3/3 vs APOE4/4); 24 h DQ-BSA Green MFI by flow cytometry on DAPI-negative cells (two-tailed unpaired t-test). Caveat: no direct pH probe; measures lysosomal proteolytic cleavage.",
                "location": "Fig 4d",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "0.0032",
                "pval_prov": "printed_in_text",
                "n": "3-4",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "4 weak"
            }
        ]
    },
    {
        "paper_id": "P7",
        "doi": "10.1016/j.jbc.2025.110479",
        "source_type": "PubMed published",
        "pmid": "40675218",
        "findings": [
            {
                "id": "P7.F1",
                "desc": "After prolonged time-in-culture/aging (25-26 DIV), primary humanized APOE4 mouse cortical/hippocampal neurons exhibit a 35.6% lower total LysoTracker Red DND-99 spot intensity per neuronal cell body compared with APOE3 neurons without any change in LAMP1+ vesicle number or size (Fig 4B-E), indicating reduced acidification of degradative compartments — opposite in direction to H1.",
                "quote": "Remarkedly, similar to the DQ BSA results, we detected a 19.8% lower number of LysoTracker positive vesicles (p = 0.011) and a 35.6% lower total LysoTracker intensity per neuronal cell body (p = 0.0059) in ApoE4 compared to ApoE3 neurons (Fig. 4, I–K), supporting the scenario that ApoE4 neurons, after longer time in culture, have lower number of active degradative compartments.",
                "summary": "(APOE3 -> APOE4, 25-26 DIV aged mouse neurons) -> (35.6% lower LysoTracker acidic compartment intensity without LAMP1 loss)",
                "relevance": "0.75",
                "system": "Primary mixed cortical/hippocampal brain cultures from humanized APOE3 and APOE4 targeted-replacement mouse embryos aged in vitro to 25-26 DIV (synapsin I-GFP gated neurons); live-cell LysoTracker Red DND-99 (10-15 min, Operetta CLS high-content imaging; Kruskal-Wallis + Dunn's post-hoc, N = 6 embryos). Caveat: aged-in-culture primary mouse neurons (not non-aged human cells); single-wavelength acidotropic dye (no calibrated ratiometric endosomal pH probe).",
                "location": "Fig 4I-J",
                "effect": "35.6%",
                "effect_prov": "printed_in_text",
                "pval": "0.0059",
                "pval_prov": "printed_in_text",
                "n": "6",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            },
            {
                "id": "P7.F2",
                "desc": "In the same aged-in-culture (25-26 DIV) primary humanized APOE4 versus APOE3 mouse neurons, the number of acidic LysoTracker-positive vesicles per neuronal cell body is reduced by 19.8% (p = 0.011, N = 6 embryos), paralleling a 20% reduction in DQ-BSA-positive degradative compartments (Fig 4H, p = 0.0195).",
                "quote": "we detected a 19.8% lower number of LysoTracker positive vesicles (p = 0.011) and a 35.6% lower total LysoTracker intensity per neuronal cell body (p = 0.0059) in ApoE4 compared to ApoE3 neurons",
                "summary": "(APOE3 -> APOE4, 25-26 DIV aged mouse neurons) -> (19.8% fewer LysoTracker-positive acidic vesicles per cell body)",
                "relevance": "0.70",
                "system": "Primary mixed cortical/hippocampal brain cultures from humanized APOE3 and APOE4 targeted-replacement mouse embryos aged in vitro to 25-26 DIV (synapsin I-GFP gated neurons); live-cell LysoTracker Red DND-99 spot count per cell body (one-way ANOVA + Tukey's post-hoc, N = 6 embryos). Caveat: aged-in-culture mouse neurons; single-wavelength LysoTracker dye rather than calibrated ratiometric endosomal pH probe.",
                "location": "Fig 4I,K",
                "effect": "19.8%",
                "effect_prov": "printed_in_text",
                "pval": "0.011",
                "pval_prov": "printed_in_text",
                "n": "6",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            },
            {
                "id": "P7.F3",
                "desc": "No-effect finding at non-aged mature stage (18 DIV): primary humanized APOE4, APOE3, and APOE KO mouse neurons show no significant differences in lysosomal DQ-BSA proteolytic degradation in cell bodies (p = 0.582) or dendrites (p = 0.219; nor in EEA1 early endosome number/size, Fig 1C-F), showing endolysosomal impairment emerges only with culture aging. No direct pH probe at 18 DIV.",
                "quote": "When we compared our ApoE groups at 18 DIV there were no differences in the total intensities of DQ BSA in dendrites or cell bodies between ApoE KO, ApoE3, and ApoE4 neurons after 8 h (Fig. 2, G and H).",
                "summary": "(APOE3 -> APOE4, non-aged 18 DIV mouse neurons) -> (no difference in lysosomal DQ-BSA degradation or EEA1 endosomes)",
                "relevance": "0.55",
                "system": "Primary mixed cortical/hippocampal brain cultures from humanized APOE3, APOE4, and APOE KO mouse embryos at mature non-aged 18 DIV; 8 h DQ-BSA proteolysis integrated density (one-way ANOVA p = 0.582 cell body, Kruskal-Wallis p = 0.219 dendrites; N = 4 embryos). Caveat: no direct pH probe at 18 DIV; mouse neurons.",
                "location": "Fig 2G-H",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "0.582",
                "pval_prov": "printed_in_text",
                "n": "4",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "4 weak"
            }
        ]
    },
    {
        "paper_id": "P8",
        "doi": "10.1007/s12035-026-05996-5",
        "source_type": "PubMed published",
        "pmid": "42274838",
        "findings": [
            {
                "id": "P8.F1",
                "desc": "In immortalized humanized mouse astrocytes expressing human APOE4 versus APOE3 (Holtzman/Morikawa lines), flow cytometry with 60 nM LysoTracker Deep Red (30 min) shows significantly lower LysoTracker mean fluorescence in APOE4 (~28 AU) compared with APOE3 (~100 AU) astrocytes (visually verified on Fig 4D, *p < 0.05, ratio paired t-test, n = 3), indicating impaired lysosomal acidity (higher/less acidic lysosomal pH) in APOE4 astrocytes — opposite to hyperacidification. Note: Fig 4 legend contains an inverted subheading ('APOE4 cells' lysosomal pH is lower') contradicted by the Fig 4D bar plot, Results text, and Discussion ('APOE4 cells exhibited impaired lysosomal acidity').",
                "quote": "Moreover, APOE3-expressing astrocytes showed higher lysosomal activity as indicated by higher lysotracker signal compared to APOE4-expressing cells",
                "summary": "(APOE3 -> APOE4) -> (lower LysoTracker signal / impaired lysosomal acidity in immortalized humanized mouse astrocytes)",
                "relevance": "0.75",
                "system": "Immortalized mouse astrocytes expressing human APOE3 or APOE4 (Morikawa/Holtzman lines); 60 nM LysoTracker Deep Red (30 min, 37 C) mean fluorescence by FACScan flow cytometry (ratio paired t-test, n = 3). Caveat: single-wavelength acidotropic dye (no calibrated ratiometric pH probe); measures lysosomal acidity rather than isolated early endosomes; immortalized mouse astrocytes.",
                "location": "Fig 4D",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.05",
                "pval_prov": "printed_in_text",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "3 moderate"
            }
        ]
    },
    {
        "paper_id": "P9",
        "doi": "10.7554/eLife.72034",
        "source_type": "PubMed published",
        "pmid": "34617884",
        "findings": [
            {
                "id": "P9.F1",
                "desc": "Direct ratiometric vesicular pH validation of NHE6 ablation: in mouse embryonic fibroblasts from germline Slc9a6- (NHE6 KO) versus wildtype littermates transduced with Vamp3-pHluorin2, genetic loss of NHE6 significantly lowers vesicular pH and reduces the fraction of vesicles with pH > 6.4 (**p < 0.01, Student's t-test, n = 28 Slc9a6- vs n = 32 WT vesicles). No APOE genotype contrast in this pH assay.",
                "quote": "We found a significantly reduced number of vesicles with pH 6.4 and above in Slc9a6- fibroblasts when compared to control (Figure 2D–F).",
                "summary": "(Slc9a6/NHE6 genetic knockout) -> (lower/more acidic Vamp3-pHluorin2 endosomal vesicular pH in mouse fibroblasts)",
                "relevance": "0.60",
                "system": "Mouse embryonic fibroblasts (MEFs) from germline Slc9a6- (NHE6 KO) vs wildtype littermates transduced with Vamp3-pHluorin2 lentivirus (405/488 nm ratiometric confocal, monensin pH clamp; Student's t-test, n = 28 KO vs 32 WT vesicles). Caveat: perturbs NHE6 without APOE4 vs APOE3 comparison; mouse fibroblasts, not human brain cells.",
                "location": "Fig 2E-F",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.01",
                "pval_prov": "printed_in_text",
                "n": "28-32",
                "n_prov": "printed_in_text",
                "dclass": "2",
                "dstrength": "4 weak"
            },
            {
                "id": "P9.F2",
                "desc": "Mechanistic tension with H1 (no direct pH probe in neurons): genetic NHE6 knockout (Slc9a6-), which acidifies early endosomes, completely rescues ApoE4-impaired surface recycling of Apoer2 (Fig 4C) and glutamate receptor subunits GluN2B, GluA1, and GluA2/3 (Fig 4D-F) in Reelin-stimulated primary mouse cortical neurons (***p < 0.005 for E4+R loss in Slc9a6+, abolished in Slc9a6-, n = 3). Implies ApoE4 traps receptors at normal ~6.4-6.5 endosomal pH near its isoelectric point, rescued by further acidification.",
                "quote": "Apoer2 recycling was completely restored in Slc9a6- neurons treated with ApoE4 (Figure 4C).",
                "summary": "(Slc9a6/NHE6 KO -> endosomal acidification) -> (rescues ApoE4-impaired Apoer2/GluN2B/GluA1/GluA2/3 recycling in neurons; mechanistic tension)",
                "relevance": "0.70",
                "system": "Primary cortical neurons from wildtype (Slc9a6+) and germline NHE6-null (Slc9a6-) mouse embryos treated with recombinant human ApoE3 or ApoE4 (5 ug/mL, 30 min) + Reelin (2 ug/mL, 30 min); cell-surface biotinylation Western blot (one-way ANOVA + Dunnett's post-hoc, n = 3). Caveat: NO direct pH probe in neuronal assay; indirect receptor recycling readout in mouse neurons.",
                "location": "Fig 4C-F",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.005",
                "pval_prov": "visual_only",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "4 weak"
            },
            {
                "id": "P9.F3",
                "desc": "Mechanistic tension in vivo (no direct pH probe): conditional postnatal NHE6 deletion (Slc9a6fl;CAG-CreERT2, tamoxifen at 6-8 wk) abolishes ApoE4-mediated resistance to Reelin-enhanced hippocampal LTP in 3-month-old humanized ApoeAPOE4 mice (*p < 0.05 at 1-60, 1-20, 21-40 min on Fig 5H; n = 29 Control, n = 49 Reelin slices on Fig 5D), opposite to hyperacidification driving ApoE4 synaptic defects.",
                "quote": "This resistance was abolished when NHE6 was genetically disrupted in ApoeAPOE4 mice: Reelin application enhanced LTP (Figure 5D and H)",
                "summary": "(Conditional postnatal NHE6 KO in ApoeAPOE4 mice) -> (restores Reelin-enhanced hippocampal LTP; mechanistic tension)",
                "relevance": "0.60",
                "system": "Acute hippocampal slices from 3-month-old humanized ApoeAPOE4;Slc9a6fl;CAG-CreERT2 mice (tamoxifen at 6-8 wk) vs ApoeAPOE4;Slc9a6fl controls; extracellular fEPSP LTP recordings +/- Reelin (Student's t-test; n = 29 Control, n = 49 Reelin slices on Fig 5D). Caveat: NO direct pH probe; synaptic plasticity readout in mice.",
                "location": "Fig 5D,H",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.05",
                "pval_prov": "visual_only",
                "n": "29-49",
                "n_prov": "visual_only",
                "dclass": "3",
                "dstrength": "4 weak"
            }
        ]
    },
    {
        "paper_id": "P10",
        "doi": "10.7554/eLife.40048",
        "source_type": "PubMed published",
        "pmid": "30375977",
        "findings": [
            {
                "id": "P10.F1",
                "desc": "Class 3 mechanistic tension (FLAGGED: NO direct pH probe): in primary rat cortical neurons treated with human ApoE4 + Reelin, pharmacological NHE inhibition (3 uM EMD87580) restores Apoer2 surface recycling, and co-treatment with the V-ATPase proton-pump inhibitor bafilomycin (50-100 nM) dose-dependently blocks this rescue (** at 50 nM, *** at 100 nM on Fig 4G, n = 3), implying that further endosomal acidification (not alkalinization) resolves ApoE4 receptor trapping.",
                "quote": "Bafilomycin, a proton pump inhibitor, counteracts the effect of EMD87580 on Apoer2 recycling in a dose-dependent manner.",
                "summary": "(EMD87580 NHE inhibition rescues ApoE4 recycling block; reversed by V-ATPase inhibitor bafilomycin) -> (pH-dependent mechanistic tension; no direct pH probe)",
                "relevance": "0.65",
                "system": "Primary rat cortical neurons pre-treated with 3 uM EMD87580 +/- 5-100 nM bafilomycin (1 h) then incubated with recombinant human ApoE4 (5 ug/mL) and Reelin; cell-surface biotinylation Western blot for Apoer2 (one-way ANOVA + Dunnett's post-hoc, n = 3). Caveat: NO direct pH probe anywhere in study; rat primary neurons; pharmacological trafficking readout.",
                "location": "Fig 4F-G",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.001",
                "pval_prov": "visual_only",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "4 weak"
            },
            {
                "id": "P10.F2",
                "desc": "Class 3 mechanistic tension (FLAGGED: NO direct pH probe): lentiviral shRNA knockdown of early endosomal NHE6 (3 independent constructs, >=90% knockdown), but not NHE1, 5, 7, 8, or 9, completely restores surface Apoer2 recycling in ApoE4-treated primary rat cortical neurons (ApoE4 reduction ***p < 0.001 under control/other shRNAs, abolished by shNHE6a/b/c, n = 3), contrasting with H1's model that NHE6 loss causes ApoE4 endosomal pathology.",
                "quote": "shRNA knockdown of NHE6, but not other NHEs (NHE1, 5, 7, 8, 9) restores ApoE4-impaired Apoer2 recycling.",
                "summary": "(shRNA knockdown of NHE6, not NHE1/5/7/8/9) -> (restores ApoE4-blocked Apoer2 recycling in rat neurons; mechanistic tension, no direct pH probe)",
                "relevance": "0.65",
                "system": "Primary rat cortical neurons transduced with lentiviral shRNAs targeting NHE1, 5, 6 (a, b, c), 7, 8, or 9, treated with ApoE4-conditioned media + Reelin; surface biotinylation Western blot for Apoer2 (Student's t-test, n = 3). Caveat: NO direct pH probe; indirect receptor recycling readout in rat neurons.",
                "location": "Fig 5A-D",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.001",
                "pval_prov": "visual_only",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "3",
                "dstrength": "4 weak"
            }
        ]
    },
    {
        "paper_id": "P11",
        "doi": "10.1074/jbc.RA118.002025",
        "source_type": "PubMed published",
        "pmid": "29567836",
        "findings": [
            {
                "id": "P11.F1",
                "desc": "Upstream transcriptional mechanism for NHE6-regulated endosomal pH: ectopic FLAG-CREB1 expression in human HEK293 cells significantly elevates NHE6 transcript (p < 0.0001, Fig 7B) and alkalinizes ratiometric FITC-transferrin/AF633-transferrin endosomal pH from 5.9 ± 0.03 to 6.12 ± 0.05 (p = 0.0075, n = 3), whereas nonphosphorylatable CREB1 S133A has no effect (p = 0.916). No APOE4 vs APOE3 comparison in this pH experiment.",
                "quote": "Expression of CREB1 in HEK293 cells significantly elevated NHE6 transcript (Fig. 7B), resulting in alkalization of endosomal pH from 5.9 ± 0.03 to 6.12 ± 0.05 (Fig. 7C).",
                "summary": "(CREB1 activation -> increased NHE6) -> (alkalinized endosomal pH 5.90 -> 6.12 in human HEK293 cells; no APOE genotype contrast)",
                "relevance": "0.55",
                "system": "Human HEK293 cells transfected with FLAG-CREB1 or S133A mutant; flow cytometry ratiometric endosomal pH with 75 ug/mL FITC-transferrin + 25 ug/mL Alexa Fluor 633-transferrin (1 h, ~10,000 cells, 4-point nigericin/valinomycin clamp; Student's t-test, n = 3). Caveat: non-brain HEK293 line; perturbs CREB1 rather than APOE4 vs APOE3.",
                "location": "Fig 7B-C",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "0.0075",
                "pval_prov": "printed_in_text",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "2",
                "dstrength": "4 weak"
            },
            {
                "id": "P11.F2",
                "desc": "Pharmacological CREB activation with the PDE4 inhibitor rolipram (1.25-10 uM) dose-dependently increases NHE6 mRNA in humanized mouse APOE4 astrocytes (p < 0.0001, n = 3; and restores Aβ uptake in Fig 8F-H, ~2.66x, p < 0.0001), while CREB inhibitor KG501 reduces NHE6 mRNA in APOE3 astrocytes (Fig 8B, p < 0.0001). FLAGGED: no direct endosomal pH probe in Fig 8 astrocyte experiments.",
                "quote": "Here, we demonstrate a dose-dependent increase in NHE6 transcript levels with rolipram treatment (1.25–10 μm) in apoE4 astrocytes (Fig. 8D).",
                "summary": "(Rolipram CREB activation in APOE4 astrocytes) -> (dose-dependent increase in NHE6 mRNA; no direct pH probe in Fig 8)",
                "relevance": "0.50",
                "system": "Immortalized mouse astrocytes with knock-in of human APOE4 (Holtzman lab) treated with 1.25-10 uM rolipram; TaqMan qRT-PCR of NHE6 normalized to GAPDH (Student's t-test, n = 3). Caveat: NO direct endosomal pH measurement in Fig 8; pharmacological perturbation within APOE4 mouse astrocytes.",
                "location": "Fig 8D",
                "effect": "qualitative",
                "effect_prov": "printed_in_text",
                "pval": "<0.0001",
                "pval_prov": "printed_in_text",
                "n": "3",
                "n_prov": "printed_in_text",
                "dclass": "4",
                "dstrength": "4 weak"
            }
        ]
    }
]


PMID_TO_PMCID = {
    "29946028": "PMC6048470",
    "40845853": "PMC12447338",
    "32517777": "PMC7285605",
    "41103078": "PMC12758178",
    "35031484": "PMC8934202",
    "42636814": "PMC13528747",
    "40675218": "PMC12357307",
    "42274838": "PMC13260029",
    "34617884": "PMC8547963",
    "30375977": "PMC6261251",
    "29567836": "PMC5936830",
}


def _load_fulltext_candidate(src: Path) -> Optional[str]:
    if src.suffix == ".txt":
        return src.read_text(encoding="utf-8")
    if src.suffix == ".json":
        obj = json.loads(src.read_text(encoding="utf-8"))
        if isinstance(obj, dict) and isinstance(obj.get("full_text"), str):
            return obj["full_text"]
    return None


def verify_quotes(fulltext_dir: Path) -> None:
    for p in PAPERS:
        pmid = p["pmid"]
        pmcid = PMID_TO_PMCID.get(pmid, "")
        raw_candidates = (
            list(fulltext_dir.rglob(f"*{pmid}*.json"))
            + list(fulltext_dir.rglob(f"*{pmid}*.txt"))
            + (list(fulltext_dir.rglob(f"*{pmcid}*.txt")) + list(fulltext_dir.rglob(f"*{pmcid}*.json")) if pmcid else [])
        )
        src = None
        text = None
        for cand in sorted(raw_candidates):
            loaded = _load_fulltext_candidate(cand)
            if loaded:
                src = cand
                text = loaded
                break
        if src is None or text is None:
            raise FileNotFoundError(f"No cached full text found for PMID {pmid} ({pmcid}) in {fulltext_dir}")
        for f in p["findings"]:
            fid = f["id"]
            if f["quote"] not in text:
                raise ValueError(f"Quote mismatch for {fid} (PMID {pmid})")
            print(f"EXACT_MATCH: {fid} (PMID {pmid}) <- {src.name}")


def build_workbook(out_path: Path, method_overrides: Optional[dict] = None) -> None:
    # Preserve existing non-empty Method sheet cells if rebuilding in place
    existing_method = {}
    if out_path.exists():
        try:
            old_wb = openpyxl.load_workbook(out_path)
            if "Method" in old_wb.sheetnames:
                old_m = old_wb["Method"]
                for r in range(1, 8):
                    v = old_m.cell(r, 2).value
                    if v is not None and str(v).strip():
                        existing_method[r] = v
        except Exception:
            pass

    wb = openpyxl.load_workbook(TEMPLATE_PATH)
    ws = wb["Submission"]
    ws.cell(2, 1, HYPOTHESIS)
    for c in range(2, 20):
        ws.cell(2, c, None)

    row_idx = 3
    total_findings = 0
    for p in PAPERS:
        ws.cell(row_idx, 1, None)
        ws.cell(row_idx, 2, p["doi"])
        ws.cell(row_idx, 3, p["source_type"])
        ws.cell(row_idx, 4, p["pmid"])
        ws.cell(row_idx, 5, p["paper_id"])
        for c in range(6, 20):
            ws.cell(row_idx, c, None)
        row_idx += 1

        for f in p["findings"]:
            ws.cell(row_idx, 1, None)
            ws.cell(row_idx, 2, None)
            ws.cell(row_idx, 3, None)
            ws.cell(row_idx, 4, None)
            ws.cell(row_idx, 5, f["id"])
            ws.cell(row_idx, 6, f["desc"])
            ws.cell(row_idx, 7, f["quote"])
            ws.cell(row_idx, 8, f["summary"])
            ws.cell(row_idx, 9, float(f["relevance"]))
            ws.cell(row_idx, 10, f["system"])
            ws.cell(row_idx, 11, f["location"])
            ws.cell(row_idx, 12, f["effect"])
            ws.cell(row_idx, 13, f["effect_prov"])
            ws.cell(row_idx, 14, f["pval"])
            ws.cell(row_idx, 15, f["pval_prov"])
            ws.cell(row_idx, 16, f["n"])
            ws.cell(row_idx, 17, f["n_prov"])
            ws.cell(row_idx, 18, int(f["dclass"]))
            ws.cell(row_idx, 19, f["dstrength"])
            row_idx += 1
            total_findings += 1

    ws_m = wb["Method"]
    defaults = {1: "Prompt and Circumstance", 6: "both"}
    for r, v in defaults.items():
        ws_m.cell(r, 2, v)
    for r, v in existing_method.items():
        ws_m.cell(r, 2, v)
    if method_overrides:
        for r, v in method_overrides.items():
            if v is not None:
                ws_m.cell(r, 2, v)

    wb.save(out_path)
    print(f"Wrote {out_path}: {len(PAPERS)} papers, {total_findings} findings ({row_idx - 3} rows).")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build MecCog H1 submission spreadsheet.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--fulltext-dir", type=Path, default=None, help="Optional directory containing cached full texts for quote verification.")
    parser.add_argument("--team", type=str, default=None)
    parser.add_argument("--leader", type=str, default=None)
    parser.add_argument("--email", type=str, default=None)
    parser.add_argument("--method-url", type=str, default=None)
    parser.add_argument("--commit-sha", type=str, default=None)
    parser.add_argument("--who", type=str, default=None)
    parser.add_argument("--model", type=str, default=None)
    args = parser.parse_args()
    if args.fulltext_dir is not None:
        verify_quotes(args.fulltext_dir)
    overrides = {
        1: args.team,
        2: args.leader,
        3: args.email,
        4: args.method_url,
        5: args.commit_sha,
        6: args.who,
        7: args.model,
    }
    build_workbook(args.out, method_overrides=overrides)


if __name__ == "__main__":
    main()
