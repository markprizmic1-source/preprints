---
title: "\"Per aprire el paso\": an informer's note on Pisa, Venice and a bastion under Bibola, written half in a cipher of digits (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 80; DECODE R5554)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 23 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

DECODE record R5554 is an unsigned and undated note in Italian of 21 lines, in which 61 words are written in digits and the letters d and b among clear words. The record gives it no key and no reading. This paper finds the key from the note itself and reads it.

The cipher has one sign for each letter, but the signs are of two lengths: seven are a single character (5 = a, d = e, b = d, 0 = c, 3 = f, 2 = b, 8 = g) and twelve are a pair of digits (18 = i, 36 = o, 63 = u, 23 = l, 27 = m, 32 = n, 41 = p, 45 = q, 49 = r, 54 = s, 59 = t, 19 = h). A run of digits has to be cut by sense. Of the 235 signs in the cipher words, 233 are read (99.1%); 10 of the 61 cipher words carry a doubt mark.

The writer is an informer. A man come from Pisa says that the proveditore returns there with 700 foot and 200 horse "per aprire el paso de venire da le tere del duca [de] Ferara in qua liberamente". A decision is awaited from Venice about a captaincy. A bastion is ordered under Bibola, so that "le gente de vostra S. non pasano". A man is expected from Parma, coming from Venice, and the note describes him so that he can be known on the road. The writer needs couriers and money, and excuses himself: he is "mal pratico" and cannot write more.

**A reading by one reader, not checked by a second. What is not settled:** the date, the writer and the person addressed are not named. The contents point to the war for Pisa and, set beside Sanudo's *Diarii*, to 1498, most likely October; that is my inference and is not proved here. The clear words are pale and small, and 17 of the 30 clear passages are marked doubtful or partly unread. I have found no earlier reading of the note; of the printed sources for those years only Sanudo's *Diarii* (vols. 1–2) has been searched, by a few words.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598, no. 80.** DECODE record R5554 has one image of the page. Cart. 1598 is a box of undated and unassigned cipher pieces of the Sforza chancery.

- One page, six short paragraphs, 21 lines of writing in a small, quick hand. No salutation, date or signature; the last line is "Ho bisogno de cavalari et de dinari. A V. S. me raco[mando]".
- Cipher words stand among clear words, with spaces between words. Short cipher words are often set between two points (". d .", ". 5 .").
- Four cipher groups and one clear word are struck through by the writer, and three marks are written above the line (lines 3, 9 and 10).

No image of the note is reproduced here or in the data file.

# 2. Earlier work

Searched on 23 December 2026, and again before release the same evening:

- DECODE: the record has no author, date, key or transcription.
- The CypherSolver repository (clone of that day): R5554 is named only in the open catalogue entry for the cart. 1598 letters. There is no target folder, and a search of its issues and pull requests for "R5554" gives nothing.
- Zenodo: no record for "R5554".
- The web: two searches for a bastion under Bibola in these years found nothing.

- Sanudo's *Diarii*, vols. 1 and 2 (1496 to September 1499), in the scanned text at the Internet Archive: searched for Bibola in its spellings, for a bastion near the Malaspina places, and for the pass of the Duke of Ferrara together with Pisa. Bibola stands once (vol. 1, col. 807, October 1497); the pass several times in 1498 (see section 5). None of these places is about this note.

**Not seen:** the other printed sources for 1496–1499; the ASMi series for Lunigiana, Pisa and Venice; any note of the chancery on this piece. A printed text or a mention of this note would change the claim of this paper.

# 3. The cipher and how it was found

**First tests.** Taken as one sign per character, the cipher words have only twelve different characters, too few for Italian, and a search for a simple substitution on them gives no words. Taken as pairs of digits with d and b alone, the words do not come out even.

**The break.** The same group stands twice with a different ending: `0 5 63 5 23 18` and `0 5 63 5 23 36`. With 18 and 36 as the endings -i and -o this is *cavali*, *cavalo*. That gives a = 5 as a single sign and u = 63 as a pair. Then `63 d 32 63 59 36` is *venuto*, `63 d 32 18 49 d` *venire*, `b 63 0 5` *duca*, `49 18 59 36 49 32 5` *ritorna*, and `41 49 36 63 d b 18 59 36 49 d` *proveditore*. The remaining letters follow from *setecento fanti e cavali ducento*, *per aprire*, *Ferara*, *gente*, *Parma*, *Bibola*.

| plain | sign | | plain | sign | | plain | sign |
|---|---|---|---|---|---|---|---|
| a | 5 | | g | 8 | | p | 41 |
| b | 2 | | h | 19 | | q | 45 |
| c | 0 | | i | 18 | | r | 49 |
| d | b | | l | 23 | | s | 54 |
| e | d | | m | 27 | | t | 59 |
| f | 3 | | n | 32 | | u, v | 63 |
| | | | o | 36 | | | |

No letter has two signs, and there are no nulls or word signs. The key is not fully safe to read: 5 is *a* but also the first digit of 54 and 59, and 3 is *f* but also stands in 32, 36, 23 and 63. Each run was cut so that it gives a word; all 61 cipher words are exactly what the key gives for the signs as cut (`check.py`).

**Control.** The clear words are the control: every cipher word has to fit between them. "e dice che'l | *proveditore* | gli ha dito che'l | *ritorna a Pisa*"; "| *per aprire* | el paso | *de venire da le tere* | del | *duca Ferara* | in qua liberamente"; "| *per che le gente* | de vostra S. | *non pasano*".

# 4. The text

Cipher words are in italics; clear words are upright. u and v are set by sense. (?) marks a doubt; […] is not read.

1. Am. *è venuto da Pisa*, e dice che'l *proveditore* gli ha dito che'l *ritorna a Pisa a deseseto*(?) *de que[s]to*, et che'l *li* dam(?) *setecento fanti e cavali ducento*, et de victuaglia(?) bastanza, *per aprire* el paso *de venire da le tere* del *duca Ferara* in qua liberamente, et cossì ha ordinato.
2. Se aspecta la conclusion(?) *da Venecha* del Capitaniato *per patre*(?).
3. Como sia el vero la ordine(?) per fare *uno bas[t]iono* soto *Bibola* in uno loco dove per dire *a la n[.]fara*(?), *per che le gente* de vostra S. *non pasano*; et li […] sta in bon proposito et […] bon partito per amore […].
4. Per freza(?) et per essere mal pratico non poso scrivere più; la S. V. nota qui de poco(?).
5. Am. *me a dito* […] *de* venir *de Parma uno* che vene *da Venecha*, che porta la conclusion(?) del mar. *è, e omo de età* […] *ani, [.]agro*; *a* le brazali(?), zipone e calze bianche, bareta rossa; *a cavalo*, anche(?) per una mula.
6. Ho bisogno de cavalari et de dinari. A V. S. me raco[mando].

**In English, as far as it is read.** (1) A[mico?] has come from Pisa and says that the proveditore told him he returns to Pisa on the seventeenth(?) of this month, and that he is given seven hundred foot and two hundred horse, and victuals enough, to open the pass so that men can come freely from the lands of the Duke of Ferrara to these parts; and so he has ordered. (2) The decision(?) from Venice about the captaincy is awaited. (3) It is true that there is an order to make a bastion under Bibola, at a place called […], so that Your Lordship's men may not pass. (4) In haste(?), and being little practised, I cannot write more. (5) A[mico?] has told me that a man is to come from Parma, who comes from Venice and carries the decision(?) of the Mar[quis?]: a man of […] years, thin(?), with arm-pieces(?), doublet and white hose and a red cap, on horseback or else on a mule. (6) I need couriers and money. I commend myself to Your Lordship.

# 5. What the note is about, and what is open

**Inference, not proof.** Bibola is a village and castle above Aulla, in the Lunigiana. A proveditore who "returns to Pisa" with troops is a Venetian officer, and Venice kept troops in Pisa from 1496 until 1499. Sanudo, under October 1497, calls "Bybula" a castle of the Malaspina "ch'è al passo dove passa le nostre zente che di qui a Pisa vano", which the Florentines had just tried to seize (*Diarii* 1, col. 807). So the pass of the note is the road by which Venice sent men to Pisa, and a bastion under Bibola would close or guard it. Sanudo also has the pass through the Duke of Ferrara's lands. In April 1498 Venice asks the duke for "il passo" for stradiots who are to go by the Garfagnana to Pisa, and in May they arrive that way (*Diarii* 1, about cols. 943–945 and 955). On 13 October 1498, with the Marquis of Mantua in Venice to take up his command, the Signoria writes to Ferrara to "dimandar ... passo al ducha per passar per il suo le nostre zente et ditto marchexe si mandava a Pisa, et vituarie", and a proveditore is named to go with him (*Diarii* 2, cols. 33–34).

The note has the same three things together: a proveditore going to Pisa with men and victuals, the pass from the Duke of Ferrara's lands, and a "Capitaniato" on which Venice has yet to decide. **I therefore place it in 1498, and October 1498 fits best** (the "seventeenth of this month" would then be 17 October). This is an inference from one chronicle. I have not found the bastion under Bibola or the man from Parma in a dated source, and I do not know on which side the writer stood; the bastion is meant to stop "le gente de vostra S.", so the person addressed had men who wished to pass, or to stop others passing, in the Lunigiana.

**Open points.**

- *deseseto*: I take it for the seventeenth, but the word ends in o.
- *que[s]to*: the s is supplied; a small sign is written above the word.
- *Venecha*: I read 0 19 5, with the same 19 as in *che* (0 19 d), and take the word for Venice (Venecia). If the sign is a badly made 18, the word is *Venecia* outright.
- *patre*, *a la n[.]fara* and *[.]agro* (probably *magro*, but the first sign looks like 23).
- "Am." at the head of paragraphs 1 and 5 is an abbreviation I have not resolved (Amico?). "del mar." in paragraph 5 may be "del tuto", and the "d" between points after it may be a clear "d." and not the cipher e.
- The clear words in lines 12–15 and parts of lines 3, 4, 9, 16 and 18.
- Who wrote the note, to whom, and how it came into this box.

# 6. Data

`transcription.tsv` holds every cipher word with its signs as cut and every clear passage, line by line; `key.tsv` the nineteen signs; `decode.py` prints the text from the two files; `check.py` recounts the numbers given here. Transcription and reading were made by one reader from the DECODE image at 1.8 to 3.5 times magnification, in one sitting with one checking pass.

# References

- DECODE database, record 5554: https://de-crypt.org/decrypt-web/RecordsView/5554
- Megyesi, B., et al. (2020). Decryption of historical manuscripts: the DECRYPT project. *Cryptologia* 44(6), 545–559.
- CypherSolver repository: https://github.com/dbourdeau/cyphersolver (clone of 23 December 2026).
- Sanuto, M. *I diarii*, vol. 1, ed. F. Stefani (Venice, 1879), cols. 807, about 943–945 and 955; vol. 2 (Venice, 1879), cols. 33–34. Scans: https://archive.org/details/idiariidimarinos01sanu and https://archive.org/details/idiariidimarinos02sanu
