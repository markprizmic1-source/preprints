---
title: "\"Monstra una grande gelosia del suo stato\": a cipher slip of Giovanni Bianco on the count of Urbino, count Jacopo Piccinino and Alessandro Sforza, read with a key sheet of the same archive (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 71; DECODE R5545; key sheet cart. 1597 no. 30, DECODE R5330)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v2, 25 December 2026 (replaces v1 of the same day)
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

DECODE record 5545 is an undated slip of ten lines of cipher, closed in clear and signed "Idem servulus Jo. Blanchus". It lies in box 1598 of the Sforza archive in Milan and was listed everywhere as unread. Its key is a sheet in the next box of the same archive: cart. 1597 no. 30 (DECODE R5330), a nineteenth-century archivist's table headed "Cifra di Antonio da Trezzo col Duca di Milano (1458-1460)". With that table the slip reads as connected Italian: a report to the Duke that the count of Urbino has little wish to advance, that the Duke's money may be spent in vain, and that some of count Jacopo's Braccesque squadron leaders would change sides, but not to serve under the Pope or the count of Urbino.

**This is not a break of a cipher. The key existed; what is new is the match of the slip to its sheet and the reading of the slip.** No value was invented: every value used is a cell of the table.

**What version 2 changes.** Version 1 rested on a transcription made before the key was found and read 477 of 514 signs. For version 2 the slip was transcribed again with the key sheet beside it, each sign named by the cell of the table it matches, and decoded by script. **506 of 512 signs are read (98.8%); 6 are unsure.** Lines 3 to 7, 9 and 10 now read differently from version 1 in several words (section 4, table of changes), and version 1's readings of those words should no longer be used.

**One limit remains.** Three pairs of signs cannot be told apart on DECODE's small image (i and r in one form; ep and er; em and en). For 40 signs of these kinds, and for one blotted sign, the value is taken from the word. Each makes a word only one way, and they are counted as read, but 466 of the 512 signs are read by shape alone. One reader; no second reader. The date is an inference (section 5), and print was not searched (section 6).

To my knowledge the slip has not been read or printed before, within the limits stated in section 6.

# 1. The slip

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 71 (pencil number 116); DECODE record 5545, one image. No image is reproduced here.

Ten lines of cipher written without word division, then, in clear (my reading, abbreviations expanded):

> ... vostra Signoria è sapientissima et sa quello ha ad fare; la prego et supplico che me perdoni, però dico più che non bisogna, perché tutto dico con fede et ad fin de bene. Dat. ut in litteris. Idem servulus Jo. Blanchus.

"Dat. ut in litteris" shows that the slip was an enclosure: its date and place were those of a covering letter, which is not with it. The signature is that of Giovanni Bianco, a man of the ducal chancery whose name stands on several key sheets of these years as the one who "extracted" other people's ciphers (DECODE R5362, 26 April 1462; R5393, 26 May 1469; Vienna, Österreichische Nationalbibliothek, Cod. 2398, leaf 22v), and who has a key of his own in the Vienna register (leaf 47, 31 August 1465; edited by fofr, 2026). That key of 1465 is not the key of this slip.

# 2. What was known, and what is owed

- **DECODE** lists R5545 as a cipher with no key and no decryption, and R5330 as a key with no letter attached to it.
- **CypherSolver** (D. Bourdeau and contributors) lists R5545 in its open catalogue entry 2645, "Sforza chancery letters in cipher, cart. 1598, sign family Z (38 records)", with nothing read, among letters in hands not matched to any other. Its notes on Antonio da Trezzo's slip of 8 September 1464 in Paris (`targets/trezzo1464`) say that one of the cart. 1597 sheets is Trezzo's, that those sheets are nineteenth-century reconstructions, and that the sheet was not tested for want of a DECODE login. The same notes record a *later* key for Trezzo, found by A. Beling in the Cremona register (Albertoni 97, f. 101v, "Zifra novissima cum Antonio de Trezo", 26 August 1460; DECODE R9981). That is another table, with its syllables on digits and 4-forms; it is not the key of this slip.
- **Print.** The same notes say that L. Cerioni, *La diplomazia sforzesca* (1970), prints a reconstructed cipher table for Antonio da Trezzo, and that F. Senatore's *Dispacci sforzeschi da Napoli* covers his dispatches of 1458-59. I have seen neither. **The key is therefore probably known in print as well as on the archive's sheet.**

What is new here: that R5330 is the key of R5545; the reading of the ten lines; and the notice that Bianco wrote in a table the archive files under Trezzo's name.

How the sheet was found: no blind attack worked on a text of this length (controls of the same size were not solved either), and neither chancery register (Vienna Cod. 2398; Cremona, Albertoni 97) holds the key. The key sheets of cart. 1597 on DECODE were then looked through one by one for a table with the slip's design, and R5330 is the one that reads it.

# 3. The key sheet

Cart. 1597 no. 30 (pencil 190; DECODE R5330) is not a sheet of the fifteenth century but an archivist's table of the nineteenth, with pencil notes "fino al 14 marzo 59" and "cambiata il 6 maggio 1459 con quella di Ant. da Pesaro". Its design, as I read it (the full list is in `key_sheet_R5330.md`; the cells used are in `key.tsv`):

- **Letters** are small signs, two to four for each letter (for example t: a caret and a v-form; s: a reversed c joined to a T or to a cross; o: three dots, two minims, two minims on a bar).
- **Syllables of vowel + consonant** are written with one base letter for each vowel and a mark for the consonant: **b** + mark = a + consonant (ab, ac, ad ... au), **a** + mark = e + consonant, **d** + mark = o + consonant, **c/ct** + mark = i + consonant, **g** + mark = u + consonant.
- **Words**: che, non, que, qua, perché, da, come, qui and a few more, each one sign.
- **Names**: 40 = Conte d'Urbino; p with a dash = Conte Jacopo; pp = Papa; and signs for the Signoria Vostra, Sua Maestà, the King of Aragon, the Venetians, the Florentines, Sigismondo, Astorre and others.
- **Nulls**: a group of o-forms and dots.

This is why attacks that took the a, b and d families for the alphabet failed: the families are the syllables, and the alphabet is the small signs between them.

# 4. The reading

Spelling as the key gives it; word division and punctuation are mine. Names in capitals are single name signs. Square brackets hold what is unsure.

1. El CONTE D'URBINO me pare habia pocha voglia de passare più ultra, et monstra una grande gelosia del suo stato.
2. Et credo che quando bene gli acadesse la comodità de passare, lui gli meteria dele dificultà assai. Unde dubit-
3. o che [la] SIGNORIA VOSTRA non venga ad havere facto questa spesa indarno. Et se la Signoria vostra non cresce queste gente sue,
4. per la via de mandarne dele altre con una quantità de fanti, o per la via de fare havere el modo de fare
5. una compagnia apresso ad queste vostre gente, questo CONTE JACOPO ogtegnirà ciò che'l v[or]à. Intendo che alcun-
6. i de questi squadreri b[r]aceschi che stano per queste castele, come e'l Parmesano, che fo altre volte famigl-
7. io del Signor miser Alxandro, et Tartagli[a conte], vegnariano volunteri dal canto de qua, ma dicono che
8. non vogliono essere col PAPA né col CONTE D'URBINO, etiam se gli volessero donare una cità per uno. Et questo perché dal cant-
9. o de là fi facta pochissima stima dele gente de esso PAPA et CONTE D'URBINO. Intendo ancora che se'l prefato Signor miser
10. Alexandro havesse el modo de sviari la magiore parte dela compagnia del CONTE JACOPO,

and the clear text of section 1 follows, in mid-sentence. (The article before SIGNORIA VOSTRA in line 3 is supplied; the name sign stands alone.)

**In English, as a guide.** The count of Urbino seems to me to have little wish to go further, and shows great jealousy for his own state. I believe that even if the chance to cross came, he would raise many difficulties about it. So I fear your Lordship will have spent this money in vain. And if your Lordship does not increase these troops of yours, either by sending more with a number of foot, or by giving the means to raise a company beside these troops of yours, this count Jacopo will get what he wants. I hear that some of these Braccesque squadron leaders who are quartered in these castles, such as the Parmesan, who was formerly of the household of lord messer Alessandro, and Tartaglia [...], would gladly come over to this side; but they say they will not be with the Pope nor with the count of Urbino, even if each were given a city. And this because on the other side very little account is made of the troops of the Pope and the count of Urbino. I hear also that if the said lord messer Alessandro had the means to draw away from him the greater part of count Jacopo's company, ...

"Braceschi": Piccinino's company was the heir of the school of Braccio da Montone. "Fi facta" is the Lombard passive (is made). "Squadreri" are leaders of squadrons.

## What changed against version 1

| Line | Version 1 | Version 2 | Signs that decide it |
|---|---|---|---|
| 3 | queste gente, [s ne] | queste gente **sue** | the last two signs are the tall u-form and the e-form with two bars |
| 4 | [dele] | dele | read plainly |
| 4 | far[cie] avere | **fare havere** | an e-form, then the h-form with one bar (not c, i, e) |
| 5 | [ogtegnir] aciò che [lu ola] | **ogtegnirà ciò che'l v[or]à** | og, t, eg, n, ir, ac, i, o; che; l, u, or (unsure), a |
| 6 | [i de] queste (s)quadre [...acesce i] | **i de questi squadreri b[r]aceschi** | id, e, que, s, t, is, qua, d, r, er, ib, a blotted sign, ac, es, c, h, i |
| 6 to 7 | [... al ig in] [i od]el | **famiglio del** | ef, am, ig, l, i, od, el |
| 7, 9 | me(s)er | **miser** | the sign is "is" (c with a double-barred cross), so no letter need be supplied |
| 7 | Al(e)xandro | Alxandro | as written; line 10 has Alexandro |
| 9 | si facta poche [s im as] stima | **fi facta pochissima stima** | af (b with a minim, not b with dash and upright), if; is after h |
| 10 | sviare la | sviari la | the sign is the slanted stroke with a wave (i or r), not an e-form |

## Counts

| Line | Signs | Unsure |
|---|---|---|
| 1 | 51 | 0 |
| 2 | 54 | 0 |
| 3 | 56 | 0 |
| 4 | 51 | 0 |
| 5 | 52 | 1 |
| 6 | 53 | 1 |
| 7 | 53 | 4 |
| 8 | 51 | 0 |
| 9 | 51 | 0 |
| 10 | 40 | 0 |
| **All** | **512** | **6** |

- Read: 506 of 512 signs (98.8%). Version 1 counted 514 signs: line 4 has one sign fewer (an e-form that version 1 split in two), line 7 one fewer, line 6 one more, and a lone "o" in line 5 is a null and is not counted.
- Unsure (6): in line 5 the d-sign of "v[or]à" (or, with a tick, against ol, plain); in line 6 the blotted sign of "b[r]aceschi"; in line 7 the four signs ac, on, t, e after "Tartagli-", which are read but give "Tartaglia conte", a phrase I cannot explain (a second name, or a slip of the cipher clerk; the sign read e could be the d-form).
- **Value from the sense (41 signs):** the slanted stroke with a wave, which the table has both as a form of i and as a form of r (13 signs); a with a dash, ep or er (19); a with a wave above, em or en (8); the blotted sign (1). 466 of the 512 signs are read with the shape itself deciding the value.
- 20 signs are whole words or names (che 9, non 2, come 1; Conte d'Urbino 3, Conte Jacopo 2, Papa 2, Signoria Vostra 1); que and qua are also single signs. 92 forms are in use.

# 5. Date and setting (inference)

The slip has no date. The persons are Federico da Montefeltro, count of Urbino; Jacopo Piccinino ("conte Jacopo"); Alessandro Sforza, the Duke's brother; and the Pope, whose troops stand with Urbino's. The writer is near these troops and reports to the Duke on money the Duke is spending on them.

That company fits the campaign of 1460, when Alessandro Sforza and Federico da Montefeltro, with papal troops, faced Piccinino in the Abruzzi. Two things found online since version 1 point the same way. The *Dizionario Biografico degli Italiani* (s.v. "Bianco, Giovanni") has Bianco as chancellor in official documents from 15 April 1458 to 1464 and back in Milan at the end of 1460 or early in 1461. F. Storti cites letters of "G. Bianchi" to the Duke from Ancarano, 12 May 1460, and to Cicco Simonetta from the camp near Corropoli, 7 June 1460 (ASMi, Sforzesco, Potenze estere, Napoli 203), and calls him military commissary and envoy. Piccinino beat Alessandro Sforza and Federico at San Flaviano on 22 July 1460. **So the slip most likely belongs to Bianco's mission in Alessandro Sforza's camp in the Abruzzi, May to July 1460, and probably before 22 July** (the count of Urbino is still unwilling "de passare più ultra", and Piccinino's squadron leaders are wavering).

Against this, the archivist's notes on the key sheet give the table to 1458-59 and say it was changed on 6 May 1459, and the Cremona register has a new key for Trezzo of August 1460. The archivist's heading "1458-1460" allows 1460. I have not seen Storti's sources or the letters of Napoli 203, and the placing is mine.

The covering letter is not among the nine clear leaves of cart. 1598 that could have been it (eight seen on DECODE, one has no image). It should be among Bianco's letters of May to July 1460 in Napoli 203.

Why Bianco writes in a table filed under Trezzo's name is open: the table may have served the southern front in general, or the archivist's heading may be his own inference.

# 6. Limits and checks

- **Transcription.** One reader, from DECODE's image on a screen (1861 by 1238 pixels; a text line is about 30 pixels high). Transcription v3 was made with the key sheet open beside the slip, three strips a line at 2.2 times and doubtful places at 5.5 times; each sign carries the name of a cell of the table, and `check.py` decodes and counts. No second reader.
- **Shapes that the image does not separate**: 41 signs, as counted above. A better image would confirm or correct them.
- **The key sheet** was read by the same reader from DECODE's image, and it is itself a nineteenth-century reconstruction, not the chancery's sheet.
- **Print not searched.** Cerioni 1970 and Senatore's *Dispacci sforzeschi da Napoli* were not seen. The table may be printed there, and a dispatch that dates this slip may be printed there. Three web searches found no edition of the slip.
- **Other readings.** On 26 December 2026, between 04:44 and 04:54 UTC, I found none by anyone else: Zenodo, eleven separate searches (the two record numbers, "Blanchus", "Giovanni Bianco", "Antonio da Trezzo", "cart. 1598", Piccinino, "conte Jacopo", Alessandro Sforza and Montefeltro with "cipher", "Carteggio Sforzesco 1598"; only version 1 of this paper and my own Sforza papers); CypherSolver at commit ee471af (R5545 only in the open catalogue entry 2645; R5330 not named); its issues and pull requests for R5545 and R5330 (none) and "Blanchus" (the Lyon letter of 1466 only); a GitHub repository search for the record number (none). The other public repositories of cipher readings and the HCPortal AI Decipherment Register were checked on 25 December with no hit and were not checked again for version 2.

# 7. What would settle the open points

The covering letter (Napoli 203, May to July 1460); a better image, for the 41 signs read by sense and the 6 unsure ones; the printed Trezzo table; and who "el Parmesano" and "Tartaglia" were among Piccinino's squadron leaders in 1460. The same table should also be tried on other unread slips of the two boxes.

# Sources

- DECODE database, records 5545 and 5330: https://de-crypt.org/decrypt-web/RecordsView/5545 and https://de-crypt.org/decrypt-web/RecordsView/5330 (login needed for the images). B. Megyesi and others, "Decryption of historical manuscripts: the DECRYPT project", Cryptologia 44 (2020), 545-559.
- CypherSolver, https://github.com/dbourdeau/cyphersolver: `CATALOGUE.md` entry 2645; `targets/sforza1598/NOTES.md`; `targets/trezzo1464/NOTES.md` and `cremona_key_f101v.md` (A. Beling, 12 December 2026).
- Vienna, Österreichische Nationalbibliothek, Cod. 2398 (Francesco Tranchedino, "Furtivae litterarum notae"), leaves 22v and 47. fofr, "Deciphering Giovanni Bianco's 1466 Lyon cipher", Zenodo, 2026, https://doi.org/10.5281/zenodo.24317359.
- *Dizionario Biografico degli Italiani*, s.v. "Bianco, Giovanni" (vol. 10, 1968) and "Sforza, Alessandro", read online. F. Storti, "La novellaja mercenaria", read online, for the letters of 12 May and 7 June 1460.
- Version 1 of this paper: https://doi.org/10.5281/zenodo.25646467.
- Not seen: L. Cerioni, *La diplomazia sforzesca nella seconda metà del Quattrocento e i suoi cifrari segreti*, Rome 1970; F. Senatore (ed.), *Dispacci sforzeschi da Napoli*, vol. II (1458-1459).

# Data

`transcription.txt` (v3, one label per sign, each label a cell of the key sheet), `key.tsv` (label and value), `key_sheet_R5330.md` (the table as read), `check.py` and its output accompany this paper. `python3 check.py` recounts every number above. Licence: CC BY 4.0.
