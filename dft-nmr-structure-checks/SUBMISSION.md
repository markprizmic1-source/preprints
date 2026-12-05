# Submission notes (phaeocauline H DFT–NMR paper)

## v6 (5 Dec, late night): second round of three independent reviews + verification pass
- Title: "A structure-only test for strained bridgehead configurations: correction of phaeocauline H and a screen of LOTUS natural-product records". Supporting Information added (supporting_information.pdf).
- Phaeocauline H: all 6 alternative skeletons passing the enone filter scored (PBE 13C MAE 3.8–5.3 vs 1.6–1.8 reported); pulegone/C-11 reinterpreted (scaling artefact; unscaled C-11 within 1.6 ppm); A/B ranking robust to carbonyl handling (86–89%) but 66% on sp3 only; H-3 shift favours A; NOE recomputed with shift-identified protons; C-2/C-3 assignment confirmed by unscaled shifts; ECD of A computed (same signs, so ECD does not decide C-4). C-4 now explicitly tentative.
- Screen: provenance corrected (retrieval order, not QID order); 'testable' defined once (fully specified ring system + embeddable inversion); ordered sample 55/831 (6.6%), random 24/290 (8.3%), 2.4% of eligible (1.5–3.6); missed-flag audit 0/222; 43 error records re-run (+1 flag); configuration retention checked for all 74 flags; controls: 3 flagged records are exact single-bridgehead epimers of established structures.
- References renumbered in citation order; abbreviations defined; funding/competing interests and affiliation added.
- Odds (v6): full article ~65–70%; Note ~80%.
- Still not done: pre-specified X-ray control set (COD unreachable from this environment), full 14,273 screen, CREST/DFT geometries, CAM-B3LYP ECD, all-proton 1H scoring (needs the full 1H table from ref. 1).

## v5 (5 Dec night)
- Random sample of 1,000 eligible records (full protocol): 2.4 % flagged (1.5–3.6 %), consistent with the QID-ordered 1.8 %.
- Pulegone enone check: B3LYP/6-31G* scaled beta-carbon error +7.7 ppm, C=O −5.7 → the C-11 (+7.2) / C-8 (−3.9) deviations of isomer B are method error; strained isomer −20.7.
- GFN2-xTB on 5 more tier-A flags (59–86 kcal/mol): 16/16 tier-A confirmed.
- Figure 2 redrawn with full numbering and isomer A.
- Still not done: X-ray control set, full 14,273 screen, CREST/DFT geometries, CAM-B3LYP ECD.
- Odds (v5): full article ~65 %; Note ~80 %.

## v4 (5 Dec evening): revised after three independent reviews
- Reviews: comp-chem referee (major revision), cheminformatics referee (minor-to-major), editor/literature (major revision, mainly framing + refs).
- Done: reframed title/abstract; 12 new verified refs + DOIs; r^-6 NOE with both C-2/C-3 assignments (the NOE argument against the published isomer depends on the authors' assignment; energy + C-11 carry it); leave-one-carbon-out (B 74–91 %); all reweighting variants reported; ECD claim softened to sign agreement; Table label fix; controls (12 established structures pass); convergence pass (4 weak flags dropped, 1 added → 54); PubChem cross-check bug fixed (47/54 have a plausible isomer); 157 non-embeddable given energies; ingenol-derivative records shown to be a non-ingenol stereoisomer; screen figure added.
- Not done (say so if asked): CREST / DFT-optimized geometries, CAM-B3LYP ECD, enone validation compounds, PCM shieldings; pre-specified X-ray control set (COD/CSD) and a random 1,000-record sample.
- Odds (v4): full article ~60 %; Note ~80 %. Best targets: J. Cheminform. or J. Chem. Inf. Model. (screen-led), J. Nat. Prod. (revision-led).

## Frank assessment (updated 5 Dec, v3)
- **v3 change:** the paper is now an article, not a Note. The phaeocauline H revision is the case study; the new second result is a database screen (LOTUS, 3,085 bridged records, 54 impossible configurations, 1.8 %; GFN2-confirmed; all propagated to PubChem).
- **Odds (v3):** accepted somewhere as a full article ~55 %; as a Note/Comment ~75 %. Best fits: J. Chem. Inf. Model. (application note) or J. Cheminform. for the screen-led framing; J. Nat. Prod. for the revision-led framing. Main referee asks to expect: screen all 14,273 (not a sample), sample-check flagged records against the original papers by hand, and a false-positive estimate.
- **Cheapest next upgrade:** finish the full 14,273 screen (~6–8 h on 2 cores) and hand-check ~10 flagged papers.

## Earlier assessment (3 Dec)
- **What it is:** a short correction-type paper. The constitution is confirmed; the configuration is revised.
- **New content:**
  - (a) the published descriptors (4R,5R,10S) specify a strained diastereomer (+24 kcal/mol). It does not fit the enone shifts and cannot produce the reported H-3/H-9 NOE (4.7–5.5 Å);
  - (b) a revised configuration, (4R,5S,10S): NOE geometry, B3LYP ¹³C and TD-DFT ECD agree on it, and it differs from the published label only at C-5;
  - (c) the "unprecedented skeleton" claim conflicts with sanguisorbaol L (two months earlier) and, per that paper, with pogocablenes A/B (2023);
  - (d) a free two-core workflow, validated on three X-ray compounds from two groups. It comes with an honest negative result: ¹H and combined DP4 probabilities were unreliable in this gas-phase workflow (paralemnanoid B: 98.6 % for the wrong epimer).
- **Main weaknesses a referee will raise:**
  1. **C-4 rests on ¹³C plus NOE.** ¹H favors the other epimer (A). We discount ¹H because it failed 2 of 3 validations. Still, ¹³C was only 74 % on one validation compound, and n = 3.
  2. **ECD is TDA-B3LYP/6-31G* in the gas phase** (no diffuse functions). It now covers the two main conformers of B (97 % of the population), and both give the same signs. The computed n→π* band is weak relative to experiment.
  3. **No solvent model for the shieldings** (PySCF has no PCM–NMR). A referee may ask for PCM-B3LYP or mPW1PW91/6-311+G(2d,p) shieldings, i.e. standard DP4+. ORCA (free for academic, non-commercial use; registration required) could do this on a laptop in a day or two.
  4. **Claim (a) is a labelling issue if the drawing is right.** We have not seen the drawing; see step 1.
- **Realistic odds** (updated 3 Dec):
  - Accepted somewhere as a Comment or Note: ~70 % (up from ~60 % after the Figure 1 check and solvent tests).
  - As a full article in its current form: ~25 %.
  - The configurational story is now concrete and multi-pronged. The ¹H failure is disclosed and explained, which helps credibility but invites requests for solvent-model shieldings.

## Status (5 Dec 2026)
- **Preprint posted:** ChemRxiv, doi:10.26434/chemrxiv.15013290/v1 (3 Dec 2026). Linked to ORCID 0009-0005-7729-3029 via Crossref.
- **Figure 1 of the original paper checked (done):** read by standard wedge conventions, the published drawing encodes the same strained (4R,5R,10S) isomer as the descriptors; flipping only the C-5–C-1 bond gives the revised (4R,5S,10S). See Section "The published drawing" and `code/fig1_drawing.py`.
- **Pogocablenes (done, partly):** Li et al. (Phytochemistry 2023) confirm a bicyclo[4.3.1]decane core; exact carbon-graph identity still rests on the sanguisorbaol paper.
- **Robustness added:** solvent-corrected conformer weights (B3LYP + ALPB); larger-basis shieldings and diffuse-basis ECD (see paper).

## Still to do (Mark)
1. Email the corresponding author with the DOI (template below). Many journals want this before a Comment.
2. Post the revised PDF as ChemRxiv version 2 (it still carries the AI-use statement ChemRxiv requires).
3. Submit through ChemRxiv's Direct Journal Transfer (ACS Omega if it takes Comments, else J. Nat. Prod. Note) or to Magnetic Resonance in Chemistry. Include the AI-use statement at submission.

## Venue options (verify current author guidelines before choosing)
- **ACS Omega** (same journal as the original): check whether it accepts Comments/Correspondence on published articles. If it does, this is the natural home.
- **Magnetic Resonance in Chemistry** (Wiley): publishes computational NMR structure checks and short communications.
- **Journal of Natural Products** (ACS): Notes on structure reassignment. A higher bar: expect requests for solvent-model shieldings and more ECD conformers.

## Cover letter draft (edit after step 1)
> Dear Editor,
>
> Please consider our manuscript, "Phaeocauline H revisited: computational NMR, NOE geometry and ECD support the bicyclo[4.3.1]decanone constitution and revise the configuration from (4R,5R,10S) to (4R,5S,10S); the carbon skeleton has precedent," as a [Comment / Short Communication].
>
> We validated GIAO chemical-shift calculations against three X-ray-defined compounds. With them, we find that the published constitution of phaeocauline H (ACS Omega 2026, 11, 42826) is well supported. However, the reported descriptors (4R,5R,10S) specify a bridgehead diastereomer 22–25 kcal/mol less stable than the alternative. That diastereomer is incompatible with the enone ¹³C shifts and cannot produce the reported H-3/H-9 NOE. The published NOE contacts, the ¹³C shifts and TD-DFT ECD instead agree on (4R,5S,10S), which differs from the published label only at C-5. We also note that the carbon skeleton, described as unprecedented, is identical to that of sanguisorbaol L reported two months earlier. All code and data are openly available.
>
> We contacted the original authors on [date]. [Summarize any reply.]
>
> Sincerely,
> Mark Vladimir Prizmic

## Email to the corresponding author (template for step 3; fill in after step 1)
> Subject: Phaeocauline H (ACS Omega 2026, 11, 42826): a question about the C-5 descriptor
>
> Dear Dr. [name],
>
> I read your paper on phaeocaulines H and I with interest. While reproducing the phaeocauline H assignment computationally, I found something that may be a labelling issue, and I wanted to raise it with you before posting anything.
>
> In my calculations, the published descriptors (4R,5R,10S) correspond to a bridgehead diastereomer about 24 kcal/mol less stable than the alternative. In that diastereomer the enone is twisted out of conjugation, and H-3 and H-9 are too far apart (4.7–5.5 Å) for the reported NOE. The alternative (4R,5S,10S) fits the 13C data, places all three reported NOE contacts within 2.6 Å, and reproduces the signs of both Cotton effects in TD-DFT ECD. [If step 1 shows the drawing is the low-energy isomer: "Your Figure 1 appears to show this isomer, so the issue may be confined to the descriptor at C-5."]
>
> I also noticed that the carbon skeleton appears to be the same as that of sanguisorbaol L (Nat. Prod. Bioprospect. 2026, 16, 63).
>
> All of my inputs and results are public at https://github.com/markprizmic1-source/preprints/tree/main/dft-nmr-structure-checks. I would be grateful for your view, and I am happy to share anything else that helps. If you agree, a correction from your side may be the simplest route.
>
> With best regards,
> Mark Vladimir Prizmic
