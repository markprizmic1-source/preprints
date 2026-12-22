---
title: "News from France after the Venetian embassy: a first partial decipherment of an informant's cipher report in the Sforza archive (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 113)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 22 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

A one-page letter in the Sforza "keys and ciphers" boxes of the Archivio di Stato di Milano (Carteggio Visconteo-Sforzesco, cart. 1598 no. 113; DECODE record 5587) opens and closes in clear Italian and carries 21 lines of cipher in between (about 840 signs). The writer, a servant of "Vostra Signoria", reports what a man of "questo mio Illustre Capitaneo" told him on his return from France, where he had gone with the Venetian ambassadors. The cipher is read here for the first time as far as we could find, but only in part.

The cipher is a homophonic substitution without word division. Two contemporary glosses over the first cipher words ("in franza"; "dice chel re … a bordeos") gave a crib, from which a quadgram solver found the key. The decode yields continuous Italian over most of the text: the King of France, back from Bordeaux; the King of Spain and Navarre; great fear for Italy and for the Duke of Milan, because "the said Duke would not withdraw from the enterprise of the Kingdom"; the Bastard of Orléans; troops to cross the mountains, Germans among them; the Dukes of Burgundy and Brittany; 50,000 men "and more, if more is needed for such an enterprise"; ducats sent to the Duke of Calabria and to "Signore Sigismondo"; Puglia.

The names point to 1461–1462, the time of Jean d'Anjou's war for the Kingdom of Naples, of Sigismondo Malatesta's alliance with the Angevins and of Francesco Sforza's support for King Ferrante. That dating is an inference. About two thirds of the cipher is read; the transcription is a first pass and the rest needs a second reading of the signs.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598 no. 113**: DECODE record 5587 (image IMG_R5587_I30682, 1,693 × 1,707 px). A full page. The clear opening (4 lines) reads:

> … che vostra S. habia avisatione de le cose digne che io sento, e maxime de quelle donde ha dependentia, come vero servitore che io le sono. Dico che novamente è venuto uno homo de questo mio Illustre Capitaneo, persona secreta e intendente, che andò in compagnia de li Magnifici Ambasatori de Venesia ///

Then 21 lines of cipher, with the clear words *maxime* (l. 4), *Sì che* (l. 17) and "ne aviso volintieri vostra S. aciò che la possi" (l. 20). The clear closing reads: "… haro ben caro, e ne prego vostra S. che questo aviso stia secreto in quella, lo quale è vero, come sono poi certificato per altra via. Data ut in litteris." It was therefore an enclosure to a dated letter.

Two contemporary glosses stand over the first cipher words: "in franza" over the group after "Venesia", and "dice chel re … a bordeos" (partly blotted) over the first cipher line.

DECODE gives no date, writer or decipherment (placeholder 1450; plaintext language Italian). The CypherSolver project places the leaf in its "sign family Z" of cart. 1598 (catalogue entry 2645), whose status on 22 December 2026 is "Nothing read", with R5587 among the records not covered. Searches on 22 December 2026 found no reading of R5587 in that repository (files, issues and pull requests), on Zenodo or on GitHub.

The DECODE images are not in the public domain and are not reproduced here.

# 2. The cipher and how it was read

The signs are Latin-looking forms (*to*, *6*, *9*, *3*, *π*, *ω*, *λ*, a Gamma, an H, a crossed R, a q with a tail, rings with and without bars, a *2*, *8* and others) written without word spaces. The first transcription distinguishes 37 forms in 842 signs.

1. **Crib.** The gloss "dice chel re … a bordeos" fixes eight values on the first line: *d, i, c, e, h, l, r, n*.
2. **Key.** With those values fixed, a quadgram hill-climbing solver with an Italian model converged on a key in which the common vowels have two to six signs each (Table 1). Without the crib it did not converge.
3. **Merged signs.** The first transcription proved to merge some similar signs: a *9* stands for *r* in most places but for *p* in *Spagna*; a ring with a tail stands for *u* in most places but for *g* in *Spagna* and *Bertagna*; a lambda stands for *i*, *e* or *a*; a Gamma for *c* and, before a ring, for *b*. The pair "1 + ring" is one sign, *b* (*Calabria*, *Borgogna*, *Bertagna*, *habiano*, *bisognerà*). The decode given here therefore lets seven labels take one of two or three values at each occurrence, the choice being made by an Italian 4-gram model (Viterbi decoding). Every reading that depends on such a choice should be checked on the image.

**Table 1. The key (first pass)**

| Value | Signs (transcription labels) | Value | Signs |
|---|---|---|---|
| a | `to`, `6` (b), `λ` (some) | e | `3`, `G`, `M`, `A`, `y`, `X`, `λ` (some) |
| i | q with a tail (4), `λ` | o | `2`, `ω` (w), `Y`, `F`, `x` |
| u / v | ring with tail (o), `8` | n | z-like sign with a ring (z) |
| r | `9` | d | `v` |
| c | Gamma (r) | h | `H` |
| l | crossed R | t | `π` (p) |
| s | barred ring (q) | p | `f`, `9` (some) |
| m | `T` | q | `7` |
| b | `1` + ring | g | `B`, ring with tail (some) |

# 3. Edition

Line numbers are those of the cipher lines. Word division, capitals and punctuation are added. `[..]` marks a group not read; `[x]` a supplied or corrected letter; `(?)` a doubtful reading; braces mark clear text.

> 1 dice che'l re, ch'era andato a Bordeos, se ne tornava\
> 2 a Le[..](?); perché il re de Spagna haveva interr[..] la cor-\
> 3 dia(?) de Navara; et paura [gra]ndissime [..] le cose\
> 4 de Italia, {maxime} contra [..] et le Duca de Milano,\
> 5 perché lo pre[f]ato Duca non voleva retrarsi da l'impre[sa]\
> 6 del Reame; et che [..] era aviato lo Bastard[o] de Orliens\
> 7 et le [..] de monte(?) per venire [..]\
> 8 mandate tute le sue gente [al] passare de' monti, tra\
> 9 quali saranno todeschi [..] mandati [..] el Duca de\
> 10 Bor[g]ogna; et che'l re haveva [..] tute le gente Ita-\
> 11 liane, le quale poi haveva asoldate lo Duca de Ber-\
> 12 ta[g]na; et dice che passeranno de le persone cinquan-\
> 13 ta milia, et più, se più bisognerà per tale impre[sa],\
> 14 a la quale ha posto l'animo(?); et che'l ha mandato al Duca\
> 15 de Calabria ducati [..], et al Signore Si[g]ismondo\
> 16 ducati [..], de li quali ne ha havuto ben [..] ducati\
> 17 [..]. {Sì che}, passando questi così grossi(?), parano [..]\
> 18 assai; ne posso credere che li vengano, che non\
> 19 habiano inteligentia cum qualche signoria de\
> 20 Italia. {Ne aviso volintieri vostra S. aciò che la possi} [..]\
> 21 [..] mentre [..] la Puglia.

Notes. 1: the group glossed "in franza", at the end of the clear opening, is not read from the signs in this transcription. 2: *Le[..]* is perhaps *Leone*; the verb after *haveva* begins *interr-*. 3: the cipher has *pa?ra ndissime*: *paura grandissime* with *gra* apparently left out. 5: *prefato* is written with the *p* sign. 6: the cipher decodes *le cuastar de de Orliens*, read as *lo Bastard[o] de Orliens*. 13–14: *impre[sa]* ends in a group not read. 15: *Sigismondo* is read from *siuesmondo*. 17, 21: the ends of these lines are not read.

# 4. Translation

"[He says] that the King, who had gone to Bordeaux, was returning to [..]; because the King of Spain had [interrupted?] the [con]cord of Navarre; and very great fear [..] the affairs of Italy, especially against [..] and the Duke of Milan, because the said Duke would not withdraw from the enterprise of the Kingdom; and that [..] the Bastard of Orléans had set out, and the [..] of the mountains(?) to come [..]; [that he has] ordered all his men to cross the mountains, among whom there will be Germans [..] sent [..] the Duke of Burgundy; and that the King had [..] all the Italian troops, whom the Duke of Brittany then hired; and he says that fifty thousand persons will cross, and more, if more is needed for such an enterprise, on which he has set his mind; and that he has sent the Duke of Calabria [..] ducats, and Lord Sigismondo [..] ducats, of which he has received a good [..] ducats [..]. So, these passing so large(?), they seem [..] a great deal; nor can I believe that they will come unless they have an understanding with some lordship of Italy. I gladly inform Your Lordship of this so that you may [..] [..] while [..] Puglia."

# 5. How much is read

Of the 21 cipher lines, about two thirds of the text decodes to Italian words that are read with confidence; lines 7, 17 and 21 and a number of single groups are not read. The values were found with a crib and a solver, not from a key sheet, and part of the decode depends on the per-occurrence choice described in §2. This is a working first reading.

# 6. Commentary

The writer serves "Vostra Signoria" and lives with an "Illustre Capitaneo", one of whose men had gone to France in the company of the Venetian ambassadors and has just returned. He passes on what the man says of the French court and asks that the news be kept secret.

**Date: a hypothesis.** The persons named fit the years 1461–1462:

- the Duke of Calabria, receiving money for an enterprise in Italy, and Puglia: Jean d'Anjou, Duke of Calabria, fought for the Kingdom of Naples against King Ferrante from 1459 to 1464, largely in Puglia;
- "Signore Sigismondo", also receiving money: Sigismondo Pandolfo Malatesta, who allied with the Angevin party against Pope Pius II and Ferrante in 1460–1463;
- "the said Duke [of Milan] would not withdraw from the enterprise of the Kingdom": Francesco Sforza's armed support for Ferrante, which France resented;
- the Bastard of Orléans (Jean de Dunois), the Duke of Burgundy (Philip the Good) and the Duke of Brittany (Francis II), all active under the new King Louis XI (from 1461);
- the King's journey to Bordeaux and the affairs of Navarre, which fit Louis XI's journey to the south-west in 1462 and his dealings with the kings of Aragon and Castile.

If this is right, the report dates from 1462, the "Illustre Capitaneo" may be Bartolomeo Colleoni, captain-general of Venice from 1455, and "Vostra Signoria" may be Francesco Sforza himself or one of his ministers. These are inferences; none is stated on the leaf.

# 7. Open questions

- A second, sign-by-sign transcription that separates the merged signs, then a fresh solver run and a full edition.
- The group glossed "in franza" and the unread lines 7, 17 and 21.
- The covering letter: the clear correspondence of 1462 between Milan and the Venetian mainland or the court of Colleoni.

# 8. Data

The data file holds the first-pass transcription (labels as in §2), the solver key, the table of candidate values used in the Viterbi decode, the decoding script and its output. The transcription was made by one reader from the DECODE image; no blind second transcription exists.

# Acknowledgements

The images are those of DECODE (de-crypt.org; B. Megyesi and the DECODE team), photographed from the holdings of the Archivio di Stato di Milano.

# References

- CypherSolver project, *CATALOGUE.md* (entry 2645) and *targets/sforza1598*, https://github.com/dbourdeau/cyphersolver (accessed 22 December 2026).
- M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114. Record 5587, https://de-crypt.org.
