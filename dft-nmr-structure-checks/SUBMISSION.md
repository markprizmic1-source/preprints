# Submission notes (phaeocauline H DFT–NMR paper)

## Frank assessment (updated 3 Dec)
- **What it is:** a short correction-type paper. The constitution is confirmed; the configuration is revised.
- **New content:**
  - (a) the published descriptors (4R,5R,10S) specify a strained diastereomer (+24 kcal/mol). It does not fit the enone shifts and cannot produce the reported H-3/H-9 NOE (4.7–5.5 Å);
  - (b) a revised configuration, (4R,5S,10S): NOE geometry, B3LYP ¹³C and TD-DFT ECD agree on it, and it differs from the published label only at C-5;
  - (c) the "unprecedented skeleton" claim conflicts with sanguisorbaol L (two months earlier) and, per that paper, with pogocablenes A/B (2023);
  - (d) a free two-core workflow, validated on three X-ray compounds from two groups. It comes with an honest negative result: ¹H and combined DP4 probabilities were unreliable in this gas-phase workflow (paralemnanoid B: 98.6 % for the wrong epimer).
- **Main weaknesses a referee will raise:**
  1. **C-4 rests on ¹³C plus NOE.** ¹H favors the other epimer (A). We discount ¹H because it failed 2 of 3 validations. Still, ¹³C was only 74 % on one validation compound, and n = 3.
  2. **ECD uses one conformer of B** (76 % of the population), in the gas phase, with TDA/6-31G* (no diffuse functions). The n→π* sign is robust; the 236 nm region is less certain.
  3. **No solvent model for the shieldings** (PySCF has no PCM–NMR). A referee may ask for PCM-B3LYP or mPW1PW91/6-311+G(2d,p) shieldings, i.e. standard DP4+. ORCA is free for academics and could do this on a laptop in about a day.
  4. **Claim (a) is a labelling issue if the drawing is right.** We have not seen the drawing; see step 1.
- **Realistic odds** (updated 3 Dec):
  - Accepted somewhere as a Comment or Note after steps 1–3 below: ~60 %.
  - As a full article in its current form: ~25 %.
  - The configurational story is now concrete and multi-pronged. The ¹H failure is disclosed and explained, which helps credibility but invites requests for solvent-model shieldings.

## Do these first (in order)
1. **Look at Figure 1 of the ACS Omega paper** (open access). Which bridgehead isomer is drawn?
   - **The low-energy B (or A) isomer is drawn, so only the labels are wrong.** Claim (a) becomes a descriptor error; the configurational revision is then C-4 only if A is drawn, or none if B is drawn.
   - **The strained isomer is drawn.** The drawn structure is inconsistent with the data. That is a stronger claim.
   - Edit Sections 4–5 and the title accordingly.
2. **Look up pogocablenes A and B** (Li et al., Phytochemistry 214 (2023) 113829). Confirm their carbon skeleton and cite the precedent directly rather than via ref. [2].
3. **Email the corresponding author** of the ACS Omega paper with the findings, courteously, and give them a few weeks to respond. Many journals prefer, and some require, that a comment's authors contact the original authors first. A correction they issue themselves may be the best outcome.
4. Optional, if a referee asks: PCM shieldings in ORCA for A and B and the three validation compounds; a second ECD conformer of B.
5. **Post a preprint on ChemRxiv** (free; gives a citable DOI). Mirror it on Zenodo like your other records, if you prefer.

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
