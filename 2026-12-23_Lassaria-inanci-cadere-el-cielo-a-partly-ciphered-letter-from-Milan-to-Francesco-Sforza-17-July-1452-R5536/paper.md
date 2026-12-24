---
title: "\"Lassaria inanci cadere el cielo\": a partly ciphered letter from Milan to Francesco Sforza, 17 July 1452, solved without a key (Archivio di Stato di Milano, Carteggio Sforzesco, cart. 1598, no. 62; DECODE R5536)"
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

DECODE record R5536 is a one-page letter in Italian to "Illustrissimo Signor mio", in which about half of the text is written in cipher between clear passages. The record gives it no date, writer or key. This paper reads the cipher without a key. The date line, itself in cipher, is "Ex Mediolani 17 iulii 1452", and the signature is "Antonius".

The cipher runs hold 884 signs. I take 103 of them for nulls and 30 for padding. Of the 751 signs that carry text, 738 have a reading (98.3%); 44 of those readings are marked doubtful, and 13 signs are not read.

The writer speaks for an office in Milan that buys arms and munitions and pays couriers and garrisons. He tells the duke that it has no means left, that it stands in danger of "qualche scandalo, vergogna et dano per impotentia", and that the lords of the Consiglio Secreto, to whom he has turned, see the same danger and are waiting for the duke's answer on two expedients. A decision is needed before August. He adds that he would "sooner let the sky fall than touch one imperiale" of certain funds without the duke's order.

I have found no earlier reading of this letter. The duke's chancery must have deciphered it in 1452, and a decipherment of that time may survive that I have not seen. Which Antonio wrote it is not established here.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598, no. 62.** The DECODE record R5536 ("Carteggio_Sforzesco_scat._n.1598_62") has one image of the page.

- The page has 45 lines. It opens in clear: "Illustrissimo Signor mio, post omnes humiles recom[mendationes]. Accadendone ogni dì diverse spese ...".
- Cipher and clear text alternate, often in the middle of a sentence. Cipher stands in 36 of the 45 lines, in 27 runs between clear passages (a run may cross a line end).
- Inside the cipher the writer often sets a slanting stroke between groups of signs (87 strokes). Most of them fall between words.
- The last text line is in cipher except for the figures "1452". Below it, a row of cipher signs stands at the left and a second at the right, where a signature would be.
- A slip pasted at the left margin carries a clear note in another direction; it is not part of this reading.

Cart. 1598 is a box of undated and unassigned cipher pieces of the Sforza chancery. No image of the letter is reproduced here or in the data file.

# 2. Earlier work

**Catalogues and repositories.** I searched these on 23 December 2026:

- DECODE: the record has no author, date, key or transcription.
- The CypherSolver repository (fresh clone of that day): R5536 is named in the catalogue entry for the cart. 1598 letters and as a candidate in a test of a Roman key, which did not fit. There is no target folder, issue or pull request for it.
- Zenodo: no record for "R5536".
- The web: I found no edition or discussion of a letter of this date and content.

**The key register.** The Sforza chancery's register of cipher keys (Cremona, Biblioteca Statale, ms. Albertoni 97; DECODE R2853; Cerioni 1970) holds the keys of 1451–53 on ff. 35v–50r. In an earlier pass I compared the sign stock of this letter with every sheet of those leaves and found none that fits. The closest in appearance, f. 40v, gives no Italian when applied. The key was therefore rebuilt from the letter.

**What I have not seen.** The printed Sforza correspondence for the summer of 1452; the registers of ducal missives for July 1452, where the duke's answer may stand; any decipherment of the time among the Milan papers. A printed text of this letter would change the claim of this paper, and I have not been able to rule one out beyond the searches above.

# 3. How it was read

**Transcription.** Every cipher run was transcribed sign by sign from the image, with the clear words on either side. Each sign got a label by its shape. The first pass gave 885 signs under 75 labels. One reader made it, at about 2.3 times magnification.

**Solving.** The transcription was given to a simulated-annealing search for a homophonic substitution with nulls. The search scores a trial decipherment with a letter 5-gram model of Italian, adds a term that keeps the letter frequencies near those of the language, and charges a fixed cost for every sign it treats as a null. The model was built from about 1.29 million letters of Italian texts of the fifteenth and sixteenth centuries, taken from the CypherSolver repository.

- With a null cost of 3.0, twelve restarts of 3 million steps gave no Italian: the search made nulls of about half the signs.
- With a null cost of 7.0, two of twelve restarts of 4 million steps reached scores of −2234 and −2239, against −2444 to −2493 for the rest. Both gave Italian words in every run: "provisionati del castelo", "subsidio", "credito", "scandalo vergogna", "impotentia", "secreto", "almanco ad nostra posta", "potera provedere", "removere", "succedere", "iulii".

**Checking against the letter.** The clear text is the control. Each cipher run has to continue the clear sentence before it and lead into the one after it, and it does: "noy dessemo uno memoriale al Sp. | *messer Matheo da Pesaro* | et de questo et de parechie altre cose"; "et stando noy | *sul periculo de qualche scandalo, vergogna et dano per impotentia* | se siamo retrorsi ad questi M. S. | *del consiglio secreto*".

**Second pass.** With the values in hand I read the runs again on the image (860 of the 884 signs, 97.3%). This pass split look-alike signs that the first pass had put under one label, found the nulls and the word signs, and removed one sign counted twice. The search was not used to choose any reading in the second pass.

# 4. The cipher

The data file `table.tsv` lists the 76 labels with a description of each sign, its value and its number of uses.

- **Letters.** 45 labels stand for letters. The common letters have several signs each: e has 6, i 6, a 4, o 3, u 3; most consonants have one or two. One sign stands for *qu*, and the Latin letters "a c" written together stand for *ch*. u and v are not distinguished.
- **Nulls.** 26 labels (103 signs) are nulls. Nearly all are signs with a small raised o, a ring or a dot above them. They often come in pairs, at the end of a word or in the middle of one: "Matheo · · da Pesaro", "Medi · · olani", "u · n · o · dì".
- **Padding.** Four runs of plain vowel signs (26 signs) make no word: "a a a e e e" at the end of a run in line 13, three such signs in line 19, seven in line 43, and the ten signs at the lower left of the page. I take them for padding. Two pairs "e e" in lines 37 and 38 are counted with them, which makes 30.
- **Word signs.** Four labels stand for words or syllables: *per* (8 times, as in "per-iculo"), *con* (3, as in "con-siglio"), a sign I read as *S. V.* (4 times; doubtful), and signs for *et* (7) and *non* (2) that are set at each place. The figures 1 and 7 in the date line stand for themselves.
- **One label, three signs.** My label `x-` covers three signs that I did not keep apart in the first pass: a reversed c with a bar (l, 32 times), an x with a long arm (i, 4) and an x with a tail (ss, 8). Their values were set at each place in the second pass.

I did not find this key in the register (§ 2).

# 5. The text

Clear text is in roman; cipher is in **bold**. [..] marks signs not read; (?) marks a doubtful reading; · marks nothing (nulls are left out). Spelling is as written, with u and v set by sense and word division added. The clear text is from a working transcription made at the same magnification; it was not collated letter by letter, and "..." marks clear words I did not make out.

> Illustrissimo Signor mio, post omnes humiles recom. Accadendone ogni dì diverse spese, come sono ... zarabotane(?), lance da pe et da cavallo, balestre, verettoni, monitione et molte altre spese, se non fosse seno li dinari per vetture de cavallari, **per provisionati del castelo [..]** et altre spese necessarie accadeno alla giornata, cossì dal **canto de la S. V.(?) [..]n Alexandrina et Terdo[..]nse**, pò imaginare et esser certa la S. V. Lassamo stare provisionati, salariati; de qui **sono contestabeli** et altre persone **ch[e] [..] gli po dare uno(?) a(?) dinaro [..]**; ne bisogna ogni dì **recaptare**, quali come se possano trovare et havere, maxime se non se tole de quelli **ad chi sono ass(?)ignati per credito**, et etiam non se possendo havere de terra alcuna **subsidio de al[..]ni(?)**, et fuore **de le assignatione non se pò** ne vole per comandamento della S. V. Pò credere la S. V. come debiamo stare. Et per sapere che fare et potere remediare, accadendo delle cose che se **i sogni modo(?)**, bisognano **recaptare per stato de la S. V.(?) et defesa de le terre**, noy dessemo uno memoriale al Sp. **messer Matheo da Pesaro**, et de questo et de parechie altre cose, quale notificasse alla S. V., poy subito de tutto ne advisasse et respondesse; del quale non havemo may havuta resposta. Credemo bene sia successo per brevità del tempo, per lo quale a luy è stato necessario andare prestissimo dove li ha comandato la S. V., per la quale casone non ne ha possuto respondere. Pur, strengendone **la necessità, [..] non havendo nui el modo più che habiamo dicto**, né havendo resposta dalla S. V. né da veruno, et stando noy **sul periculo de qualch[e] scandalo, vergogna et dano per impotentia**, se siamo retrorsi ad questi M. S. **del consiglio secreto [..]** et na[rr]ate(?) tutte le conditione **nostre e(?) necessità**, per vedere sel se potesse trovare qualche modo o via che se potessemo **valere de qualch[e] per supplire a le cose predicte**; loro dolendossene grandemente et respondendone che questo medesimo pensiero hanno facti parechi dì et septimane sono, et che cognosseno venire ad **uno grande peri[c]ulo uno dì**, sel non se tene modo **a la necessità S. V.(?); casi posson[o] accadere uno dì o** de havere **al manco ad nostra posta** ... sey, octo o fine ad diecemilia ducati; ne hanno dicto per questa casone haverene scripto alla S. V. parechi dì fa, et maxime de dui partiti, et che ancora la S. V. non li ha resposto, et che ne stano de **mala voglia, cognoscendo el periculo ne pò succedere**, et non sano anche loro come remediare per altra via che per quelle doe hano scripto alla S. V. I. S. mio, circa questa parte adviso la S. V. che, preso(?) el partito de **essi(?) signori del consiglio**, sel non se gli piglia partito inanci che **intrino li cinqui(?) mesi, cioè agosto**, non se poteria poy pigliare partito **ad veruno(?) [..] pensiero loro [..]**. Pochi dì ze sono, che, come vede la S. V., non ze sono più che uno dì in mezo; tra el mandare et advisa[..]mo la S. V. et havere la resposta, dubito passarà tanti dì che poy non se haverà tempo da **p[o]terli far suso provisione**; pur, havendo tempo al manco septe dì, **se poterà provedere**. Sichè la S. V. pò respondere come li pare et piace; pur voglio, tutto per mio debito, **stato et bene de la S. V.(?), et removere et obviare ad scandalo et caso potesse succedere**, stando sempre cum la febre in corpo per timore et dubio d'esso, advisarne la S. V., supplicandoli humilmente se digni respondere et bene et cum bono pensiero, advisandola ch'io lassaria inanci **cadere e[l](?) cielo che tocasse uno imperiale de li oppici(?)** per cosa del mondo, sel non recresesse la S. V., come per questo lì comanda et repplica; a la quale ... me recomando. **Ex Mediolani 17 iulii** 1452.
>
> **Antonius**

Line by line and sign by sign, the reading is in `transcription.tsv`; `decode.py` prints it.

# 6. What the letter says

*In summary, and with the doubts of § 7.* Costs fall due every day: arms, crossbows, bolts and munitions, couriers' hire, the pay of the castle garrison, and other costs on the side of Alessandria and Tortona. There are constables and others here to whom he can give nothing. Money has to be raised daily, and it is hard to find unless it is taken from funds already assigned to others on credit; no town gives a subsidy, and outside the assignments nothing can be had without the duke's order. To learn what to do, the office gave a memorandum to messer Matheo da Pesaro for the duke, and has had no answer, no doubt because Matheo had to leave in haste where the duke sent him.

Pressed by need, without means, and "standing in danger of some scandal, shame and harm through want of means", the writer has gone to the lords of the Consiglio Secreto and laid the whole position before them. They answered that they have had the same thought for weeks, that they see a great danger coming one day if the need is not met, that six, eight or even ten thousand ducats are wanted, and that they wrote to the duke days ago about two expedients and are still without an answer.

The writer's own advice follows. Unless a decision is taken before the five months that begin with August, none can be taken later; only a few days are left, and by the time a letter goes and the answer returns there may be no time to act, though seven days would do. He writes all this "for my duty", for the duke's state and good and to prevent scandal, "always with fever in my body for fear of it". He would sooner let the sky fall than touch one imperiale of certain funds without the duke's command.

**Setting.** In July 1452 Francesco Sforza was in the field in the war with Venice that had opened in May, while the Consiglio Secreto sat in Milan. The letter shows the money side of that summer from inside an office in Milan. The "five months, that is August" may be the last five months of the year, for which revenues were assigned; I offer that only as a suggestion.

**The writer.** The signature gives only "Antonius". He holds or guards money, buys munitions, pays couriers and garrisons, and has access to the Consiglio Secreto. I have not identified him.

# 7. Limits

- **One reader.** The transcription and the reading are one reader's work from one image. No second reader has checked them.
- **Not all runs were seen twice.** 24 signs in short runs (lines 29, 31, 36 and 38) were read once only.
- **Doubtful readings (44 signs).** They are flagged in the data: the first letter of "provisionati" in line 3; "uno a dinaro" in line 7; "al[..]ni" in line 10; "i sogni" in line 12; "essi" in line 32; "cinqui" in line 33; "veruno" in line 34; "oppici" in line 43; the value S. V. for one word sign (4 times); and a few single signs.
- **Not read (13 signs).** Among them a sign after "castelo" in line 3, one inside "Terdo[..]nse", two after "ch[e]" in line 6 and two after "secreto" in line 21.
- **Nulls by sense.** A sign was taken for a null when it never gave a letter that made a word. A few of the 26 null labels occur once or twice only, and some of them may be letters I have not recognised.
- **The clear text** in § 5 is a working transcription, with gaps.
- **No key sheet.** The values rest on the letter alone. If the key is found, some single values may change.
- **Meaning of "first".** The duke's chancery read this letter in 1452. "First" here can only mean that I found no reading of it in the catalogues, repositories and web sources named in § 2.

# 8. Counts

All numbers are recounted from the data by `check.py`.

| | signs |
|---|---|
| cipher signs in 36 lines | 884 |
| letters, by the value in the table | 674 |
| letters or groups, by a value set at that place | 33 |
| second sign of the pair "a c" = ch | 5 |
| word signs (per 8, et 7, S. V. 4, con 3, non 2, the figures 1 and 7) | 26 |
| nulls | 103 |
| padding | 30 |
| not read | 13 |
| signs that carry text (all but nulls and padding) | 751 |
| of these, read | 738 (98.3%) |
| of these, read and not marked doubtful | 694 (92.4%) |

Labels: 76 (45 letters, 26 nulls, 4 word signs, 1 for a sign under a blot). Strokes between groups: 87.

# 9. Data

The data file holds `transcription.tsv` (every sign, stroke and clear passage in order, with label, value, the source of the value, and flags for "seen twice" and "doubtful"), `table.tsv`, `decode.py`, `check.py`, their outputs and a README. No image is included. Licence: CC BY 4.0.

# Acknowledgements

The image is in the DECODE database of the DECRYPT project (Megyesi et al. 2020); the letter belongs to the Archivio di Stato di Milano. The Italian texts for the letter model come from the CypherSolver repository (github.com/dbourdeau/cyphersolver) and its contributors.

# References

- Cerioni, L. (1970). *La diplomazia sforzesca nella seconda metà del Quattrocento e i suoi cifrari segreti*. 2 vols. Rome: Il Centro di Ricerca.
- CypherSolver. Repository of historical cipher targets, keys and readings. https://github.com/dbourdeau/cyphersolver (clone of 23 December 2026).
- DECODE. Database of historical ciphers and keys, record R5536. https://de-crypt.org/decrypt-web/RecordsView/5536
- Megyesi, B., Esslinger, B., Fornés, A., Kopal, N., Láng, B., Lasry, G., de Leeuw, K., Pettersson, E., Wacker, A., & Waldispühl, M. (2020). Decryption of historical manuscripts: the DECRYPT project. *Cryptologia*, 44(6), 545–559.
