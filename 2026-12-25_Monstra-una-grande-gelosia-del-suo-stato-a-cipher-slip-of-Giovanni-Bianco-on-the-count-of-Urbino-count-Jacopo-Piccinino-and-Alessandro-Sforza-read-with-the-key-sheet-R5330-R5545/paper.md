---
title: "\"Monstra una grande gelosia del suo stato\": a cipher slip of Giovanni Bianco on the count of Urbino, count Jacopo Piccinino and Alessandro Sforza, read with a key sheet of the same archive (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 71; DECODE R5545; key sheet cart. 1597 no. 30, DECODE R5330)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 25 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

DECODE record 5545 is an undated slip of ten lines of cipher, closed in clear and signed "Idem servulus Jo. Blanchus". It lies in box 1598 of the Sforza archive in Milan and is listed everywhere as unread. This paper reports that its key is a sheet in the next box of the same archive: cart. 1597 no. 30 (DECODE R5330), a nineteenth-century archivist's table headed "Cifra di Antonio da Trezzo col Duca di Milano (1458-1460)". With that table the slip reads as connected Italian: a report to the Duke that the count of Urbino has little wish to advance, that the Duke's money may be spent in vain, and that squadrons of count Jacopo's company would change sides, but not to serve under the Pope or the count of Urbino.

**This is not a break of a cipher. The key existed; what is new is the match of the slip to its sheet and the reading of the slip.** No value was invented: every value used is a cell of the table.

**The reading is provisional.** Of 514 cipher signs, 477 are read (92.8%) and 37 are unsure; 26 of the 37 are in lines 5 to 7. The transcription was made before the key was found and uses one label for some signs that the key keeps apart: 163 of the 514 signs stand under such labels, and for them the value was chosen on a second look at the image, by the shape where it was clear and by the sense where it was not. One reader; no second reader; DECODE's image is small. The date and the setting are inferences, and print was not searched (section 6).

To my knowledge the slip has not been read or printed before, within the limits stated in section 6.

# 1. The slip

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 71 (pencil number 116); DECODE record 5545, one image. No image is reproduced here.

Ten lines of cipher written without word division, then, in clear (my reading, abbreviations expanded):

> ... vostra Signoria è sapientissima et sa quello ha ad fare; la prego et supplico che me perdoni, però dico più che non bisogna, perché tutto dico con fede et ad fin de bene. Dat. ut in litteris. Idem servulus Jo. Blanchus.

"Dat. ut in litteris" shows that the slip was an enclosure: its date and place were those of a covering letter, which is not with it. The signature is that of Giovanni Bianco, a man of the ducal chancery whose name stands on several key sheets of these years as the one who "extracted" other people's ciphers (DECODE R5362, 26 April 1462; R5393, 26 May 1469; Vienna, Österreichische Nationalbibliothek, Cod. 2398, leaf 22v), and who has a key of his own in the Vienna register (leaf 47, 31 August 1465; edited by fofr, 2026). That key of 1465 is not the key of this slip.

# 2. What was known, and what is owed

- **DECODE** lists R5545 as a cipher with no key and no decryption, and R5330 as a key with no letter attached to it.
- **CypherSolver** (D. Bourdeau and contributors) lists R5545 in its open catalogue entry 2645, "Sforza chancery letters in cipher, cart. 1598, sign family Z (38 records)", with nothing read, among letters in hands not matched to any other (commit e6ba6dd, 26 December 2026). Its notes on Antonio da Trezzo's slip of 8 September 1464 in Paris (`targets/trezzo1464`) say that one of the cart. 1597 sheets is Trezzo's, that those sheets are nineteenth-century reconstructions, and that the sheet was not tested for want of a DECODE login. The same notes record a *later* key for Trezzo, found by A. Beling in the Cremona register (Albertoni 97, f. 101v, "Zifra novissima cum Antonio de Trezo", 26 August 1460; DECODE R9981). That is another table, with its syllables on digits and 4-forms; it is not the key of this slip.
- **Print.** The same notes say that L. Cerioni, *La diplomazia sforzesca* (1970), prints a reconstructed cipher table for Antonio da Trezzo, and that F. Senatore's *Dispacci sforzeschi da Napoli* covers his dispatches of 1458-59. I have seen neither. **The key is therefore probably known in print as well as on the archive's sheet.**

What is new here: that R5330 is the key of R5545; the reading of the ten lines; and the notice that Bianco wrote in a table the archive files under Trezzo's name.

How the sheet was found: no blind attack worked on a text of this length (controls of the same size were not solved either), and neither chancery register (Vienna Cod. 2398; Cremona, Albertoni 97) holds the key. The key sheets of cart. 1597 on DECODE were then looked through one by one for a table with the slip's design, and R5330 is the one that reads it.

# 3. The key sheet

Cart. 1597 no. 30 (pencil 190; DECODE R5330) is not a sheet of the fifteenth century but an archivist's table of the nineteenth, with pencil notes "fino al 14 marzo 59" and "cambiata il 6 maggio 1459 con quella di Ant. da Pesaro". Its design, as I read it (the full list is in `key_sheet_R5330.md`):

- **Letters** are small signs, two to four for each letter (for example t: a caret and a v-form; s: a reversed c joined to a T or to a cross; o: three dots, two minims, two minims on a bar).
- **Syllables of vowel + consonant** are written with one base letter for each vowel and a mark for the consonant: **b** + mark = a + consonant (ab, ac, ad ... au), **a** + mark = e + consonant, **d** + mark = o + consonant, **c/ct** + mark = i + consonant, **g** + mark = u + consonant.
- **Words**: che, non, que, qua, perché, da, come, qui and a few more, each one sign.
- **Names**: 40 = Conte d'Urbino; p with a dash = Conte Jacopo; pp = Papa; and signs for the Signoria Vostra, Sua Maestà, the King of Aragon, the Venetians, the Florentines, Sigismondo, Astorre and others.
- **Nulls**: a group of o-forms and dots.

This is why attacks that took the a, b and d families for the alphabet failed: the families are the syllables, and the alphabet is the small signs between them.

# 4. The reading

Spelling as the key gives it; word division and punctuation are mine. Names in capitals are single name signs. Square brackets hold what is unsure. In three places I print a letter that the signs as transcribed do not give: "me(s)er" (lines 7 and 9), "Al(e)xandro" (line 7) and "(s)quadre" (line 6).

1. El CONTE D'URBINO me pare habia pocha voglia de passare più ultra, et monstra una grande gelosia del suo stato.
2. Et credo che quando bene gli acadesse la comodità de passare, lui gli meteria dele dificultà assai. Unde dubit-
3. o che [la SIGNORIA VOSTRA] non venga ad havere facto questa spesa indarno. Et se la Signoria vostra non cresce queste gente, [s ne]
4. per la via de mandarne [dele] altre con una quantità de fanti, o per la via de far[cie] avere el modo de fare
5. una compagnia apresso ad queste vostre gente, questo CONTE JACOPO [ogtegnir] aciò che [lu ola]. Intendo che alcun-
6. [i de] queste (s)quadre [...acesce i] che stano per queste castele, come el Parmesano, che fo altre volte [... al ig in]
7. [i od]el Signor me(s)er Al(e)xandro, et Tartagli[a con te d] vegnariano volunteri dal canto de qua, ma dicono che
8. non vogliono essere col PAPA né col CONTE D'URBINO, etiam se gli volessero donare una cità per uno. Et questo perché dal cant-
9. o de là si facta poche [s im as] stima dele gente de esso PAPA et CONTE D'URBINO. Intendo ancora che se'l prefato Signor me(s)er
10. Alexandro havesse el modo de sviare la magiore parte dela compagnia del CONTE JACOPO,

and the clear text of section 1 follows, in mid-sentence.

**In English, as a guide.** The count of Urbino seems to me to have little wish to go further, and shows great jealousy for his own state. I believe that even if the chance to cross came, he would make many difficulties about it. So I fear your Lordship will have spent this money in vain. If your Lordship does not increase these troops, either by sending more with a number of foot, or by giving [them] the means to raise a company beside these troops of yours, this count Jacopo [...]. I hear that some of these squadrons [...] quartered in these castles, such as the Parmesan who was formerly [...] of lord messer Alessandro, and Tartaglia [...], would gladly come over to this side; but they say they will not be with the Pope nor with the count of Urbino, even if each were given a city. And this because on the other side so little account is made of the troops of the Pope and the count of Urbino. I hear also that if the said lord messer Alessandro had the means to draw away the greater part of count Jacopo's company, ...

## Counts

| Line | Signs | Unsure |
|---|---|---|
| 1 | 51 | 0 |
| 2 | 54 | 0 |
| 3 | 56 | 3 |
| 4 | 52 | 5 |
| 5 | 53 | 9 |
| 6 | 52 | 10 |
| 7 | 54 | 7 |
| 8 | 51 | 0 |
| 9 | 51 | 3 |
| 10 | 40 | 0 |
| **All** | **514** | **37** |

- Read: 477 of 514 signs (92.8%). "Unsure" means that the value is on the sheet but the word it makes is not settled.
- 31 of the signs are word signs or name signs (che 9, que 7, qua 4, non 2, come 1; Conte d'Urbino 3, Conte Jacopo 2, Papa 2, Signoria Vostra 1) and one is a null.
- 88 labels are in use. 16 of them carry more than one value, because the transcription gave one label to signs that the key keeps apart (for example one label for a sign of u and a sign of n; one for signs of i, r, e and d). **163 of the 514 signs stand under these 16 labels.** `check_output.txt` lists them.

# 5. Date and setting (inference)

The slip has no date. The persons are Federico da Montefeltro, count of Urbino; Jacopo Piccinino ("conte Jacopo"); Alessandro Sforza, the Duke's brother; and the Pope, whose troops stand with Urbino's. The writer is near these troops and reports to the Duke on money the Duke is spending on them.

That company fits the campaign of 1460, when Alessandro Sforza and Federico da Montefeltro, with papal troops, followed Piccinino into the Abruzzi, better than any other year I know of. Against this, the archivist's notes on the key sheet give the table to 1458-59 and say it was changed on 6 May 1459, and the Cremona register has a new key for Trezzo of August 1460. I leave the date open between 1458 and 1461. Nothing here was checked against a printed narrative or against dated letters, and I do not build on it.

Why Bianco writes in a table filed under Trezzo's name is also open: the table may have served the southern front in general, or the archivist's heading may be his own inference.

# 6. Limits and checks

- **Transcription.** One reader, from DECODE's image on a screen (1861 by 1238 pixels; a text line is about 30 pixels high), in strips at 2.5 times. Marks above letters are the least sure part. Transcription v2 (524 labels) was made before the key was found. On the reading pass each label was looked at again with the table in hand: eleven labels proved to be the second half of the sign before them or not to be on the leaf (seven in "que", two in "iu", two others), and the name sign that ends line 10 was added, which gives 524 − 11 + 1 = 514 signs. A new transcription that separates the merged shapes without looking at the sense has not been made; when it is, the count can move by a few signs either way.
- **Lines 5 to 7** hold 26 of the 37 unsure signs. The words after "conte Jacopo" in line 5 and after "altre volte" in line 6 are not read.
- **The key sheet** was read by the same reader from DECODE's image, and it is itself a nineteenth-century reconstruction, not the chancery's sheet.
- **Print not searched.** Cerioni 1970 and Senatore's *Dispacci sforzeschi da Napoli* were not seen. The table may be printed there, and a dispatch that dates this slip may be printed there.
- **Other readings.** On 26 December 2026, between 03:34 and 03:40 UTC, I found none: CypherSolver at commit e6ba6dd (R5545 only in the open catalogue entry; R5330 not named as a key for it); its issues and pull requests for R5545 and R5330 (none), "Blanchus" and "Trezzo" (the Paris letters of 1466 and 1464 only); Zenodo for the record numbers, "Blanchus", "Antonio da Trezzo", "cart. 1598", "conte Jacopo", and Piccinino, Montefeltro and Alessandro Sforza with "cipher" (nothing by others); one web search. Earlier on 25 December the same record was also checked in four other public repositories of cipher readings and in the HCPortal AI Decipherment Register, with no hit.

# 7. What would settle the open points

The covering letter (same hand, pencil numbers near 116 in cart. 1598, or among the dated letters of the Sforza correspondence for the Marche and the Abruzzi), a better image of lines 5 to 7, and the printed Trezzo table. The same table should also be tried on other unread slips of the two boxes.

# Sources

- DECODE database, records 5545 and 5330: https://de-crypt.org/decrypt-web/RecordsView/5545 and https://de-crypt.org/decrypt-web/RecordsView/5330 (login needed for the images). B. Megyesi and others, "Decryption of historical manuscripts: the DECRYPT project", Cryptologia 44 (2020), 545-559.
- CypherSolver, https://github.com/dbourdeau/cyphersolver: `CATALOGUE.md` entry 2645; `targets/sforza1598/NOTES.md`; `targets/trezzo1464/NOTES.md` and `cremona_key_f101v.md` (A. Beling, 12 December 2026).
- Vienna, Österreichische Nationalbibliothek, Cod. 2398 (Francesco Tranchedino, "Furtivae litterarum notae"), leaves 22v and 47. fofr, "Deciphering Giovanni Bianco's 1466 Lyon cipher", Zenodo, 2026, https://doi.org/10.5281/zenodo.24317359.
- Not seen: L. Cerioni, *La diplomazia sforzesca nella seconda metà del Quattrocento e i suoi cifrari segreti*, Rome 1970; F. Senatore (ed.), *Dispacci sforzeschi da Napoli*, vol. II (1458-1459).

# Data

`transcription.txt` (v2, one label per sign), `signs.txt` (each label with its value), `key_sheet_R5330.md` (the table as read), `check.py` and its output accompany this paper. `python3 check.py` recounts every number above. Licence: CC BY 4.0.
