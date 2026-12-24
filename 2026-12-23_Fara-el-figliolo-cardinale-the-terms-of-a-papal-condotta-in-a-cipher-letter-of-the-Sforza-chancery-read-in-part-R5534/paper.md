---
title: "\"Farà el figliolo cardinale\": the terms of a papal condotta in a cipher letter of the Sforza chancery, read in part from the text alone (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 60; DECODE R5534)"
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

DECODE record R5534 is an unsigned and undated letter of two pages in which cipher and clear words alternate: 27 lines, 959 cipher signs without word division, 22 passages in clear, no key and no reading in the record. This paper finds the key from the text and reads the cipher in part.

The cipher gives one sign to a letter, with two to four signs for the common letters, and at least two word signs. Of the 64 sign forms, 57 have a value here. Of the 959 signs, 854 stand in words that are read (89.1%; 86.7% if 23 single signs that are wrong or superfluous inside read words are counted as unread).

The writer reports that "heri sera gionsero qua mes[e]re Rainero e Arimin[o] et Ugolino da Bologna" with what they have reported to the Pope. A captain, not named in what is read, "he in libertà" and content to come and serve; he "voleva che 'l Papa li lasese de provisione ad minus nonanta millia ducati l'anno"; they have settled at "ducati sesanta milia l'anno e la conduta per dui anni", with thirty thousand ducats before he leaves his quarters and ten thousand more when he has reached Cesena, for which he is to bring "setecento homene d'armi e balestreri cento a cavalo". Messer Rainero has given him hope that "'l Papa farà el figliolo cardinale" and will give state to him and his other sons. They wait at Ravenna for the Pope's last word. The Pope is also said to have resolved on "una bolla de privatione del regno" with "gravisime censure contra qualuncha li prestase favore".

**A partial reading by one reader, not checked by a second. What is not settled:** the writer, the captain and the king are not named in what is read, and there is no date. **That the Pope is Innocent VIII, the captain Roberto Sanseverino and the king Ferrante of Naples, in the autumn of 1485, is my inference** and has not been checked against the sources. **"Papa" is my reading of a word sign that is written like the word "qui"**; it rests on the sense of seven places. 105 signs are unread, most of them in lines 2, 4, 5 and 9. Much of the reading of doubtful signs rests on the sense of the word. I have found no earlier reading; print has not been searched.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598, no. 60**, in a box of undated and unassigned cipher pieces of the Sforza chancery. DECODE R5534, two images: page 1 with 20 lines, page 2 with 7 lines. Cipher and clear alternate inside the lines; the clear words are ordinary connecting matter ("ho potuto intendere, hano reportato e refferito", "et così essendo, deinde", "li ha resposto", "par prometta", "Item par che 'l dicto", "et con questo", "Similiter s'è sento") and the close: "De quello ne succederà ne avisarò la Ill.ma S. V." No image is reproduced here or in the data file.

# 2. Earlier work

Searched on 23 December 2026, before the first look at the images and again before this paper was written:

- DECODE: the record has no author, date, key or transcription.
- The CypherSolver repository (clone of that day, commit 4dd5b59): R5534 stands only in the open catalogue entry for the cart. 1598 letters. No target folder; searches of its issues and pull requests for R5534 give nothing.
- Zenodo: no record for "R5534".

**Not seen:** the dispatches of the Milanese envoys from Rome and the Romagna for 1485 (ASMi, Potenze Estere, Roma and Romagna), where the clear original or a decipherment of the time may lie; E. Pontieri and G. Paladino on the barons' war; the editions of Sanseverino's letters; a doctoral thesis on Roberto Sanseverino at the Università degli Studi di Milano (air.unimi.it/handle/2434/547212), whose chapter VIII covers 1485 to 1487; the loose key sheets of cart. 1591 and 1597. **A clear copy, a printed text or the key sheet would change the claim of this paper.**

# 3. The cipher and how it was found

**Transcription.** Every sign was given a label. Two pairs of signs that always stand together were taken as one sign each (`x4`, `gj`), as were two more (`o2`, `14`); where three small o stand in a row they are c + o or o + c and were divided by the sense.

**The break.** A simulated annealing search for a substitution with several signs to a letter, scored on a model of five-letter sequences of Italian with a term that holds the letter frequencies near those of Italian, ended at the same key in all four runs, and its decode had Italian in it: *ducati*, *milia l'anno*, *homene d'armi*, *cardinale*.

**By hand.** The sign written like the clear word "qui" stands seven times in the cipher where a person is the subject or object: "al [qui] che", "che 'l [qui] li lasese de provisione", "'l [qui] farà el figliolo cardinale", "l'ultima resolutione dal [qui]", "dicto [qui] se aderisca", "'l [qui] ... una bolla de privatione del regno". A power that hires a captain with seven hundred men-at-arms, makes a cardinal and deprives of a kingdom by bull is the Pope; I print PAPA. A second word sign gives *per*. The pair of slanting strokes before *ua* is q (*qua*, *di qua*, *queste*, *qualuncha*) and is not the upright pair, which is e. The infinity sign is p in most places and e in four (*mesere*, *e Arimino*, *e balestreri*, *et con*): two signs are probably under that label.

**The key.** `key.json` gives the value of each of the 64 labels; `DATA_README.md` explains the labels. In short: a `po` `-o` `s` `Ho` `X`; b `n`; c `o` `b-`; d `P` `L`; e `7` `ii` `+` `e` `oo_`; f `j` `To`; g `y` `lo` `l`; h `gj` `D`; i `S` `vo` `#`; l `4` `T` `hn` `14`; m `F+` `2` `v` `m`; n `h` `r` `b` `H` `B` `ho`; nn `hs`; o `=` `o2` `3`; p `oo`; q `q//`; r `9` `F` `x`; s `x4` `xo` `hc`; t `1` `d`; u, v `f` `8`. Word signs: `QUI` Papa, `p` per. Without a value: `a`, `E`, `W`, `O`, `c`, `bc` and one unclear sign.

**Weak points.** (1) The raised-letter signs `hs`, `hn`, `hc`, `ho` are four forms of h with a small letter above; I do not tell them apart safely. (2) 23 single signs inside read words do not fit their key value (printed in square brackets in `reading.txt`); they are slips of the writer or, more likely, of my transcription. (3) Several readings rest on sense alone: *qua* in lines 12 and 19, the four e of the infinity sign, *lasese* in line 7, *almene* in line 4. (4) Lines 2, 4, 5 and 9 were looked at a second time at 1.7 times magnification without finding a wrong label; they stay unread.

# 4. The text

Word division, capitals, accents and punctuation are mine; u and v are set by sense. Words in *italics* are in clear in the letter. [ ] encloses letters I supply or correct; [...] is a stretch not read. The line-for-line reading with every unread sign is `reading.txt`.

[...] heri sera gionsero qua mes[e]re Rainero e Arimin[o] et Ugolino da Bologna, venuti [...] per [...] *ho potuto intendere, hano reportato e refferito* al Papa che [...] dicono non vole per [...] *quelli loro* che diano licencia, almene che 'l [...] no' in loco *alchuno; et così essendo, deinde* [...] con l[...] *li ha resposto* che [...] lui he in libertà e [...] che l'è conten[to] venire a servire lo *[qui]; ma voleva* che 'l Papa li lasese de provisione ad minus nonanta millia ducati l'anno e lo conduce[...] per dui anni; e in tandem [...] concluso [...] li ducati sesanta milia l'anno e la conduta per dui anni, e [...] vole de presenti, prima se parti da li logiamenti, ducati trenta milia, et gionto a Cesena vole [...] siano dati dece milia; et con questi *par prometta* le condursi *suso* la impresa con setecento homene d'armi e balestreri cento a cavalo, *et del tributo se ne venete* al Papa. *Item par che 'l dicto* mesere Rainero *li habi dato* speranza che, diportandosi virilmente *como sempre ha* [...], 'l Papa farà el figliolo cardinale *et darà* a lui et a li altri [...] figlioli stato, per *modo* se haverano a contentare; *et con questo* conclusione sonno venuti di qua, et mesere [...] con lo compagno sopraesedeno a Ravena, insinno che per uno cavalaro haverano l'ultima resolutione dal Papa sopra le [pr]edicte cose, *alle qual par, per quanto sento,* dicto Papa se aderisca *assay. Similiter s'è sento* che 'l Papa deliberata [...] una bolla de privatione del regno contra lo [...] *più, et imponere* gravisime censure contra qualuncha li prestase favore [...] aiut[o]. *De quello ne succederà ne avisarò la Ill.ma S. V.*

*In English, as far as it is read.* [...] last evening there arrived here messer Rainero [...] and Ugolino of Bologna, who came [...] as far as I could learn, they have reported to the Pope that [...] He answered them that he is free and content to come and serve; but he wanted the Pope to leave him as provision at least ninety thousand ducats a year [...] for two years; and in the end [...] it was concluded at sixty thousand ducats a year and the contract for two years; and he wants at once, before he leaves his quarters, thirty thousand ducats, and when he has reached Cesena he wants ten thousand to be given him; and with these he seems to promise to come up for the enterprise with seven hundred men-at-arms and a hundred mounted crossbowmen [...]. Further, it seems that the said messer Rainero has given him hope that, if he bears himself manfully as he always has, the Pope will make his son a cardinal and will give state to him and to his other sons, so that they will have cause to be content. With this conclusion they have come here, and messer [...] and his companion are waiting at Ravenna until a rider brings them the Pope's last decision on these things, to which, from what I hear, the Pope leans strongly. It is also heard that the Pope has resolved [...] a bull depriving [...] of the kingdom, and to lay the gravest censures on anyone who should give him favour or aid. Of what follows I shall inform Your Most Illustrious Lordship.

Where the clear text has "servire lo qui", the word "qui" is the same sign in the middle of clear writing; it is printed [qui] above and stands for the Pope there too.

# 5. Date and persons: inference, not proof

- **The Pope and the kingdom.** A Pope who prepares "una bolla de privatione del regno" and censures against whoever helps its holder is at open war with a king who holds his kingdom of the Church. With a captain who is to march by Cesena while the envoys wait at Ravenna, this fits Innocent VIII and Ferrante of Naples in the barons' war, which began in the autumn of 1485.
- **The captain.** Roberto Sanseverino, then in the service of Venice, took service with the Holy See in 1485. One of his sons, Federico, was made a cardinal by Innocent VIII in the consistory of 9 March 1489. "'l Papa farà el figliolo cardinale" would be the first trace of that promise, **if the identification is right; no name of the captain is read in the letter.**
- **The envoys.** "Mes[e]re Rainero", "Arimin[o]" (a man from Rimini, or a second name of Rainero) and "Ugolino da Bologna" are the Pope's go-betweens; I have not identified them. A second "mesere" in line 20 is followed by six signs that are not *Rainero*.
- **The writer** addresses "la Ill.ma S. V." and writes from the place the envoys reached "heri sera" on their way from the captain to the Pope, with Ravenna behind them. He is not named. The piece lies in the Milanese chancery; as far as I know from general works, Milan stood with Ferrante in that war, so the news mattered there.
- **The date** would then be the autumn of 1485, before Sanseverino set out. **All of this section is inference from the content and from general reference works; none of it is checked against sources.**

# 6. What is open

- The first three signs of line 1; line 2 after *venuti*; lines 4, 5 and 9; single groups in lines 3, 6, 12, 17, 18, 20 and on page 2.
- The four raised-letter forms of h; the two values of the infinity sign.
- Whether *lasese* (line 7) is *lassasse* or a misread *desse*; whether *adrire* in line 4 is *aderire*.
- A second transcription by another reader.
- The names, the date, the key sheet, and whether a clear text survives.

# 7. Data

`transcription.txt` has every sign, line by line, with the clear passages in braces; `key.json` the value of each sign; `reading.txt` the reading line for line, with unread stretches in angle brackets and single wrong or superfluous signs in square brackets; `check.py` tests that the reading is exactly what the key gives for the transcription and recounts the numbers of this paper. Transcription and reading were made by one reader from the DECODE images on 23 December 2026 at 1.2 to 1.7 times magnification; the whole was read once, with second looks at lines 1, 2, 4, 5, 9 and 20.

# References

- DECODE database, record 5534: https://de-crypt.org/decrypt-web/RecordsView/5534
- Megyesi, B., et al. (2020). Decryption of historical manuscripts: the DECRYPT project. *Cryptologia* 44(6), 545–559.
- CypherSolver repository: https://github.com/dbourdeau/cyphersolver (clone of 23 December 2026, commit 4dd5b59); its Italian text files were the text for the letter model.
- For the general course of events only, not checked against sources: Wikipedia, "Roberto Sanseverino d'Aragona" (service of the Holy See, 1485), "Federico di Sanseverino" (cardinal in the consistory of 9 March 1489), "Pope Innocent VIII" (support of the barons' rising of 1485).
