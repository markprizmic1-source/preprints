---
title: "“Potrà proponere ancora il castellano di Milano”: a cipher note to the nuncio in Spain on the place of Gian Andrea Doria, about February 1572 (DECODE R113)"
author: 'Mark Vladimir Prizmic`\\`{=latex}`\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029'
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---


## Summary

A short cipher in the Vatican Archives (Segreteria di Stato, Spagna 6/II, f. 623r; DECODE record 113) is read with the key George Lasry recovered in 2020 for the same correspondence. It tells the nuncio in Spain whom he may propose to Philip II, in the Pope's name, for the post of Gian Andrea Doria.

## The text

> Oltra quelle tre che io nominai in la mia precedente, cioè don Ernando di Toledo, il marchese Santa Croce, per proporli a Re in nome di N[ostro] S[ignore] nel luogo del signor Gioan Andrea Doria, potrà proponere ancora il castel[l]ano di Milano.

*Besides those three whom I named in my last, that is Don Hernando de Toledo [and] the Marquis of Santa Cruz, to be proposed to the King in the name of Our Lord [the Pope] in the place of Signor Giovanni Andrea Doria, you may also propose the castellan of Milan.*

Only two men are named after "tre". The figures 1 7 6 give *tre*; 7 1 6 would give *due*, so the clerk may have changed two figures round.

## How it reads

Each figure stands for two letters and the sense decides between them: 4 *a, l*; 8 *b, c*; 7 *d, r*; 6 *e, n*; 3 *f, g*; 2 *i, m*; 5 *o, s*; 9 *p, z*; 1 *u, t*. 0 is a null. Groups and dotted figures stand for words: 7090 *quelle*, 2090 *che*, 502 *per*, 3010 *Re*, 1010 *Nostro Signore*, 4040 *Milano*, dotted 1 with 8 *ancora*. `r113_check.py` spells the reading back into the figures. All 41 words fit and use 209 of the 218 figures. The last nine (3 7 0 8 3 7 8 3 9) give no words and are probably filler.

## Date and place

DECODE lists a "cleartext" with this record. It is not a decipherment: it is the address leaf of the letter before it (f. 622v), to the nuncio in Madrid, docketed 9 February and 7 March 1572. The cipher was probably an enclosure of that time. That is an inference from its place in the volume.

## Earlier work and limits

The letter values are Lasry's (2020). Word groups were added by the CypherSolver project for letters of Cardinal Alessandrino of 1568. The figures come from the DECODE transcription signed "Midas" (2016), which I compared with the image and found the same. On 29 December 2026 I found no reading in DECODE, Zenodo, GitHub, the AI Decipherment Register or by web search. The machine-read text of L. Serrano's *La Liga de Lepanto* (1918–19) has nothing. **Not seen:** Serrano's *Correspondencia diplomática entre España y la Santa Sede durante el pontificado de S. Pío V*, vol. IV (1914), which covers these months and may print a clear copy. The claim is therefore only that no earlier reading was found.

## Sources

1. Archivio Apostolico Vaticano, Segr. di Stato, Spagna 6/II, f. 623r; DECODE record 113, <https://de-crypt.org/decrypt-web/RecordsView/113>. No image is reproduced.
2. G. Lasry, key S6, 2020, filed with the DECODE record.
3. CypherSolver (D. Bourdeau and contributors), target `alessandrino1568`, commit b493608d, <https://github.com/dbourdeau/cyphersolver>.
