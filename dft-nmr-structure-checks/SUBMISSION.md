# Submission notes (phaeocauline H DFT–NMR paper)

## Frank assessment
- **What it is:** a short correction-type paper. It does not overturn the structure: the constitution is confirmed.
- **New content:**
  - (a) the published stereodescriptors specify a strained diastereomer (+24 kcal/mol) that is inconsistent with the NMR data;
  - (b) the "unprecedented skeleton" claim conflicts with sanguisorbaol L (published two months earlier) and, per that paper, with pogocablenes A/B (2023);
  - (c) a validated, free, two-core DP4 workflow.
- **Main weaknesses a referee will raise:**
  1. Validation rests on one X-ray compound.
  2. A vs B at B3LYP uses one conformer.
  3. Gas phase, 6-31G*, unrefitted DP4 parameters.
  4. Point (a) is a labelling issue unless the drawing is also wrong, and we have not seen the drawing.
- **Realistic odds:**
  - Accepted somewhere as a Comment or Note after the fixes below: ~50 %.
  - As a full article in its current form: ~15 %.

## Do these first (in order)
1. **Look at Figure 1 of the ACS Omega paper** (open access). Is the drawn structure the low-energy bridgehead isomer (A/B) or the strained one?
   - Drawing low-energy, labels wrong → claim (a) becomes "descriptor error".
   - Drawing strained → the drawn structure is inconsistent with the data. That is a stronger claim.
   - Edit Sections 4 and 5 accordingly.
2. **Look up pogocablenes A and B** (Li et al., Phytochemistry 214 (2023) 113829). Confirm their carbon skeleton and state the precedent directly rather than via ref. [2].
3. **Email the corresponding author** of the ACS Omega paper with the findings, courteously, and give them a few weeks to respond. Many journals prefer, and some require, that a comment's authors contact the original authors first. A correction they issue themselves may be the best outcome.
4. **Strengthen the computations** (about 3–5 h of compute here):
   - full B3LYP Boltzmann averaging for A and B (~50 min);
   - a second validation compound (any recent X-ray-confirmed sesquiterpenoid with full NMR tables).
5. **Complete the "Use of AI tools" statement** per the journal's policy. ACS, Wiley and Elsevier all require disclosure.
6. **Post a preprint on ChemRxiv** (free; gives a citable DOI). Mirror it on Zenodo like your other records, if you prefer.

## Venue options (verify current author guidelines before choosing)
- **ACS Omega** (same journal as the original): check whether it accepts Comments/Correspondence on published articles. If it does, this is the natural home.
- **Magnetic Resonance in Chemistry** (Wiley): publishes computational NMR structure checks and short communications.
- **Journal of Natural Products** (ACS): Notes on structure reassignment. A higher bar: they would want the A/B question settled and more validation.

## Cover letter draft (edit after step 1)
> Dear Editor,
>
> Please consider our manuscript, "Phaeocauline H revisited by two-core DFT–NMR: the bicyclo[4.3.1]decanone constitution is supported, the stated configuration corresponds to a strained diastereomer, and the carbon skeleton has precedent," as a [Comment / Short Communication].
>
> Using GIAO chemical-shift calculations validated against an X-ray-defined compound, we find that the published constitution of phaeocauline H (ACS Omega 2026, 11, 42826) is well supported. However, the reported descriptors (4R,5R,10S) specify a bridgehead diastereomer 22–25 kcal/mol less stable than the alternative, and incompatible with the observed enone 13C shifts. We also note that the carbon skeleton, described as unprecedented, is identical to that of sanguisorbaol L reported two months earlier. All code and data are openly available.
>
> We contacted the original authors on [date]. [Summarize any reply.]
>
> Sincerely,
> Mark Vladimir Prizmic
