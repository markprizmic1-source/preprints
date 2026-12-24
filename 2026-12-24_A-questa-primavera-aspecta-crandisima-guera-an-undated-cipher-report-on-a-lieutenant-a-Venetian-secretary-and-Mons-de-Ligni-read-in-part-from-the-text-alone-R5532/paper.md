---
title: "\"A questa primavera aspecta crandisima guera\": an undated cipher report on a lieutenant, a Venetian secretary and Mons. de Ligni, read in part from the text alone (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 58; DECODE R5532)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 24 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

DECODE record R5532 is a cipher letter on three images: 129 lines without word division, with no key and no reading in the record. It opens in clear, "Spectabilis tanquam frater honorande", and breaks off in the middle of a sentence. This paper recovers a working key from the cipher text alone, without a key sheet, and reads the letter in part.

The cipher writes a letter as a unit of a base letter and a closing sign, with about three units to a letter (60 common unit types for 19 letters). It has four common nulls, which make up 584 of the 4,550 cipher units, three Latin null words (*sicut*, *quid*, *nihil*), fourteen Latin code words (*languet*, *fugit*, *temere* and others) and a title sign. 4,531 of the 4,550 units have a value in the key (99.6%); that is a count of values, not of understanding. In the word-divided reading, 3,544 of 4,048 plaintext letters stand in words accepted as read (87.5%).

The writer thanks a colleague for news sent "per Haniballe" and "per frate Eustachio"; fears that one Bocalino, who has been taken, "ad quest hora senza dubio deve esere stato meso a la c[o]rda"; and sends his "avisi". A muster would find "400 lance" of *fugit* "in tuto di qua da li monti". A man written with a title sign is sending "M. Antoni[o] Maria" to *languet* "per declararli il pericul[o] in che si trovan le cose". "Mon. S. de Ligni" has come; "M. Defendo Suardo" is in "la rocha de Casale". "A li tri del prese[n]te el secretario venet[o]" had a very long parley with the man of the title sign and protested to him "como a locotenente", asking for "Lecho cum la rivera del laco di Como". The league between *languet* and *temere* is "refermata". The same man "ha dicto che a questa primavera aspecta crandisima guera". A garrison has "cento cinqua[n]ta" *torquet*, among them "quaranta bombaderi scocesi", and victuals for ten [days?].

**A partial reading by one reader, on a first pass and a partial second pass, not checked by a second reader. What is not settled: the 87.5% is one reader's count of his own reading. The letter has no date, sender or addressee in what survives here: the text breaks off in mid-sentence, and the end of the letter is not among the record's three images. The date "winter of 1499-1500" is my inference from the content** and has not been checked against any source. **All fourteen Latin code words (*languet*, *fugit*, *temere* and the rest) are unidentified; any gloss of them is a guess from context. 114 labels of the transcription were changed after the first pass, 40 of them from the sense of the decoded word alone. 41 of the 129 lines were not looked at again on the image. Print and other archives have not been searched.** On 25 lines the reading departs from what the key gives, by 34 letters in all. No key sheet was found.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598, no. 58**, in a box of undated and unassigned cipher pieces of the Sforza chancery. DECODE R5532, three images: image 1 with 32 lines, image 2 with 33 lines, image 3 an open bifolium with 64 lines, 32 on the left page and 32 on the right. The sheets carry the pencil numbers 85 (images 1 and 2), 86 and 87 (image 3, left and right). No image is reproduced here or in the data file.

The letter begins in clear: "Spectabilis tanquam frater honorande. Nunc". Everything after that is cipher, broken only by Latin words in clear (section 3), by "et" and ".s.", and by one clear passage near the foot of image 2: "dice non li volere ... per conservarla". There is no date line, no place, no signature and no address on the three images. The last line of the right page of image 3 ends inside a sentence ("ma faco"). **The end of the letter is therefore not in this record.** Whether the left page of image 3 follows image 2 without a gap is also open: image 2 ends "al d" and image 3 begins "mo quella de la prudentia", which may be one word broken over the turn or the trace of a lost sheet.

The cipher is written in ordinary letter forms, not in drawn signs: Latin letters with closing strokes, rings, bars and raised letters.

# 2. Earlier work

Searched on 23 December 2026, before the first look at the images, on 24 December before the second pass, and again on 24 December 2026 (16:10 to 16:14 UTC) before this paper was written:

- DECODE: the record has no author, date, key or transcription.
- The CypherSolver repository (clone of 24 December 2026, commit 55d73fc45): R5532 stands only in the open catalogue entry 2645 for the cart. 1598 letters, marked "unknown", and in two lists of record metadata. The page of that entry says "Nothing read". It records keys recovered from cipher text alone by another contributor for other letters of the box (R5297, R5480, R5509, R5533, R5543); R5532 is not among them. No target folder; searches of its issues and pull requests for R5532 give nothing.
- Zenodo: no record for "R5532".

**Not seen:** any printed edition or study; M. Sanudo's *Diarii* for the months the content points to; the ASMi series Potenze Estere and the rest of the Carteggio, where the end of the letter, a clear copy or a decipherment of the time may lie; the neighbouring records of the box (nos. 57 and 59) as possible continuations. The loose key sheets of cart. 1591 (DECODE R5235 to R5296) and of cart. 1597 (R5301 to R5413) were looked through for an alphabet built of these units, and none was found; that search was made at small size and is a weak negative, and the records R5419 to R5480 were not viewed. **The rest of the letter, a clear copy, a printed text or the key sheet would change the claim of this paper.**

Some keys seen in that search are of the same make without being this key. The sheet DECODE R5300, which is the key of the letter R5298 of 1 October 1494 (Prizmic 2026), also builds its units from a base letter and a closing letter, and has ringed letters and a crossed q; but its bases and closing letters are not those of R5532. A key headed "Cifra col ser Picenardo" (in DECODE R5405 and R5260) uses letter pairs and Latin words as nulls in the same manner.

# 3. The cipher and how it was found

**The units.** A count of which sign follows which on image 1 showed that the text is built of pairs: a base letter and a closing sign, which is most often `a`, `t` or a hook below the line (written `P` here). So `ta`, `lt`, `dP` are one unit each. Beside these stand single letters, letters with a ring above (`x*`, `m*`), barred double letters (`dd+`, `pp+`), `ff`, `88`, `99`, several crossed forms of q (`Q`, `Q=`, `X`, `4`), a sign like a 2, and n and m with a small raised s. The three images hold 4,550 cipher units of 116 types.

**First transcription and the break.** Every sign of the three images was given a label, line by line. A simulated annealing (hill-climbing) search for a substitution was then run on the units. It was scored on a model of five-letter sequences of Italian, with a term that holds the letter frequencies near those of Italian, and **every unit type was left free to be a letter or a null**. Run on image 1 alone, and on images 1 and 2 together, the search gave no text. Run on all three images it gave Italian: *per mandarlo al* [languet] *per declararli il periculo*, *trecento lance*, *a questa primavera aspecta*. Every run in which the pair units were forced to be letters failed, because one of the three commonest units, `aP`, is a null. Trials on made-up ciphers of the same make-up showed why the whole text was needed: with so many units to a letter, with nulls and with first-pass misreadings, one page of text is not enough.

**Correction from context and a second look.** The first decode read in pieces. Each misread sign now showed as a broken word, and the images were looked at again at 2.5 times magnification where words broke. 114 labels were changed: 95 single edits and 19 groups of `t s` that had been divided wrongly. **74 of the 114 changes were seen on the image; 40 were made from the sense of the decoded word alone.** 41 of the 129 lines were not looked at again; the other 88 were looked at in full or at their doubtful places. The values of the less common units were then fixed from the words they stand in.

**The key.** `key.json` gives the value of each of the 116 unit types; 102 have a value. The table gives each value with its units and, in brackets, the number of times each unit stands in the transcription. The labels name shapes and are explained in `DATA_README.md`.

| value | units |
|--------|------------------------------------------------------------------------|
| a | `lt` (169) `nt` (133) `za` (90) `X` (48) `l` (1) |
| b | `m^s` (14) `ya` (10) `mt` (8) |
| c | `pt` (58) `nP` (50) `xa` (48) `G` (5) `ct` (1) |
| d | `do` (71) `p-` (59) `ua` (57) |
| e | `ta` (231) `b` (136) `x*` (108) `dd+` (65) `99` (19) `7` (15) `8` (10) `9*` (6) `9` (6) `x` (6) `8*` (5) |
| f | `tP` (16) `sa` (14) `T` (8) `ft` (7) |
| g | `lP` (15) `ra` (13) |
| h | `qa` (21) `4` (20) `g*` (8) |
| i | `dP` (181) `pa` (109) `gt` (104) `i` (2) |
| l | `fP` (72) `na` (57) `bo` (51) |
| ll | `K` (21) |
| m | `la` (38) `yP` (33) `o` (24) `o*` (1) |
| n | `ia` (83) `qt` (77) `m't` (6) |
| o | `ha` (149) `m*` (67) `pp+` (41) |
| p | `n^s` (43) `ga` (35) `Lt` (34) |
| q | `ht` (15) `t^s` (12) `fa` (11) |
| r | `or` (116) `da` (90) `Q=` (68) `5*` (6) `5` (4) `u` (2) |
| s | `ca` (77) `qu` (60) `r*` (58) `~` (34) `r` (6) |
| t | `s` (104) `ba` (90) `y*` (65) `89` (15) `y` (4) `c` (3) `#` (2) |
| u, v | `ts` (63) `bi` (55) `rt` (51) `ff` (38) |
| z | `xP` (6) `rP` (2) |
| che | `88` (42) |
| como | `5o` (2) |
| tuto | `tot` (4) |
| tut | `t` (6) |
| an | `z` (1) |
| M. | `mS` (5) |
| null | `aP` (180) `Q` (166) `mP` (142) `2` (96) `ot` (21) `q` (6) `a` (6) `d` (4) `g` (2) |

Counting only the unit types that stand ten times or more, there are 60 for 19 letters, 3.2 to a letter; counting all, 83 for 20 letters. The nulls are 623 units, 13.7% of all units; four of them carry 584. Also written out in clear inside the cipher are a numeral 400 and the abbreviation "R.sta" (*resposta*).

**Words in clear.** The cipher text holds 63 words or passages in clear. Three Latin words are nulls: *sicut* (5 times), *quid* (9) and *nihil* (2). *Sicut* stands inside a word, between "inceg" and "nato" (image 1, lines 10 and 11), and inside "deve esere | stato" (lines 17 and 18); *quid* and *nihil* stand where one sentence ends and the next begins. Fourteen other Latin words stand where the sense wants a person, a state or a kind of troops: *fugit* (5), *languet* (4), *temere* (3), *torquet* (2), *currit* (2), and once each *numerus*, *sentit*, *fero*, *intelligit*, *tedet*, *rogat*, *tacit*, *timor*, *levis*; 25 places in all. They are code words. **Their meanings are not in the letter and are not known**; only the key sheet could give them. Also in clear are "et" (12 times) and ".s." (7 times, for *signore* or *Signoria*).

**The title sign.** A capital with two bowls and a small raised o, labelled `Bo`, stands 10 times where a man is the subject: he "si scalda", he speaks, he expects war, the Venetian secretary protests to him "como a locotenente". Seen enlarged, the capital may be B or R. It is a title, and I do not read it. Other signs stand for names and have no value: an underlined triangle (`DELTA`, twice, after "a la inpresa de" and "resistere al"), an o with a cross above (`CROSSO`, once, after "M. Antoni[o] Maria", where a surname would stand), and a sign in image 3, line 44.

**Weak points of the key.**

1. **The corrections lean on the reading.** 40 of the 114 changes of label were made because the word asked for them and were not checked on the image. A percentage of letters "in words read" that is reached partly by changing the transcription to fit the words is not an independent test of the key. The strong evidence is elsewhere: the search found Italian without being told any word, and the common units of the table each give the same letter in many different words.
2. **Rare units.** 34 unit types with a value stand fewer than ten times each (143 units in all). Their values rest on one or a few words.
3. **`pt` (58) is c, and also stands where Italian has g**: *particulare*, *secretario*, *Francesco*, *burchi*, *rocha*, *cum*; and *bisocno*, *lica*, *dilicentia*, *intellicentia*, *ocni*, *cran*. I see one sign in both groups on the image.
4. **`K` (21) is ll** in *quello*, *fratello*, *illustrisima*, *intellicentia*; but "Salullo", "prestella" and "Castellallo" would be better with z. Either one sign serves ll and z or two like signs are under this label.
5. **`T` (8) is f** in *dificultate*; but it also stands before i in a word that f does not explain ("da fi havea in comisione", "ad fi", "e fi haveti cran torto"). *Voi* would suit each place. These are counted as unread.
6. **`qa` (21) is h** (*me ha lasato*, *Hanibal*, *per hora*); in the places where the first pass had `qa` and the sense wants p (*prefato*, *primavera*, *preparamenti*) the label was changed to `ga` from the sense only.
7. `m^s` (14) is b in *bisocno*, *bombaderi*, *subito*, *Brasca*, with a place against it ("se?ret", image 3, line 12). `ot` (21) is taken as a null because it stands between sentences. `tot` (4) is *tuto* and a single `t` (6) is *tut*; the second is weaker.
8. 14 unit types (19 units) have no value.
9. **The reading is not letter for letter what the key gives.** `check.py` compares the two: on 104 of the 129 lines they agree; on 25 lines the reading departs by 34 letters in all, where a letter the key does not give was written into a word without square brackets, or one was dropped.

# 4. The text

Word division, capitals, accents and punctuation are mine. Here, and only here, the words are in normal forms: doubled consonants are restored, the c of *lica*, *ocni*, *cran* is printed g, and letters the writer leaves out are supplied without brackets. Words in *italics* are in clear in the letter; among them are the code words, which are left as they stand. [Bo], [triangle] and [crossed o] are name signs. [...] is a stretch not read; a word in square brackets with a question mark is my guess and is not read. The line-for-line reading in the letter's own spelling, with every unread letter and every supplied letter marked, is `reading.txt`.

**Image 1.** *Spectabilis tanquam frater honorande. Nunc* [...] novamente [...] me haveti significato per Haniballe, per frate Eustachio e [...] qui ho [preso?] piacere incredibile de li avisi, e [...] ve ne regratio [...] pregandovi strectamente vogliati porre le cose in executione cum presteza, per il desiderio che ho di continuo de gratificarve, e [...] pensare mai altro dì e nocte; e son ingegnato havere quisti advisi sotoscripti, quali per esere di loco bono [...] subito ve li ho voluto [...] per il presente [...] e che sono stato [...] suspeso, pensando che per esere stato preso [...] Bocalino [...] ad quest'hora senza dubio deve esere stato meso a la corda e dicto quello che 'l sapia [...] molto più advertentia a li [pasi?] [...] pur, per il desiderio che siate [ben?] servito, [...] in tuto quello che per me si pò fare, mi è parso, havendo dicti avisi, [...] mandare il presente meso subito, e pregare [...] pervenire e havere bon recapito, benché [...] sia dubioso asai; e però [...] scrivere più mozo ho potuto, desiderando pure che tali avisi pervengano [...] vostre. [...] son certo dicto Bocalino habia inteso asai [...] (lines 29 to 32 are mostly not read) [...] essendo

**Image 2.** ogni demostratione de [...] havere ad stare. In tuto, computati li [...] *torquet*, e' sono trecento [cinquanta?] *currit*, quantunche si faci voce di grandisimo numero de gente d'arme; el si [afirma?] da chi il [sa?] che chi volesse vederle su la mostra [non?] si trovaria 400 lance *fugit* in tuto di qua da li monti, reservate quelle sono a la impresa de [triangle]. [Bo], quantunche atendi ad expedire M. Antonio Maria [crossed o] per mandarlo al *languet* per declararli il periculo in che si trovano le cose di qua [...] se li provede, [...] ch'à deliberato mandare avanti M. Angelo suo secretario in diligentia per solicitare il *languet* voglia mandare subito *numerus* lance e bon numero de *currit*. El prefato [Bo] si scalda in queste provisione [per esere?] advisato da Sancto Brasca, fratello de M. Herasmo, e de li andamenti de *sentit*; qual a dì dui de questo [dete?] e lese una litera de dui folii carichi, che [fece resentire?] molto dicto [Bo], per contenersi in quelle li preparamenti che si fano là ad questa impresa; et hoc est certum. El [...] retirà tute le sue gente a casa sua per havere aviso che Vesconte vole pasare cum *fero* da quel canto. Monsignor de Ligni g'è venuto; [...] tutavia il stato del [...] fin qui resta in [governo?] ad *intelligit* de Casal, e [...] havendosi pur rispecto al signor marchese di Salullo. Monsignor de Ligni è stato ambiguo; il marchese è al presente [...] e lì sta cum gran guardia; et ne la rocha de Casale [è?] M. Defendo Suardo, e *dice non li volere* [...] uscire *per conservarla* al [...]

**Image 3, left page.** [...] quella de la prudentia che [...] considerarà tutti li altri respecti, e questa [...] iudicarà quello che sii il bisogno. El prefato Hanibal in questa tera ha suplito a tuto quel che da [...] havea in comisione, et per altre haveriti el particulare del tuto. Me ha lasato qui due litere directive ad [...]; mi è parso mandarle [...] quello si contengano. Et advisi: a li tri del presente el secretario veneto la [matina?] per tempo fu ad longisimo parlamento cum [Bo] in secreto, cum grande disputatione; et fu aldito el prefato [Bo] dire per due fiate: "e [...] haveti gran torto". Nel fine del parlare chiamò [...] M. Francesco [...] e parlarono de certa conducta de sale; la *resposta* fu che per hora il potesse levare da Venetia octo in dece burchi de sale. Et di [bon loco?] se ha che sopradicto parlamento fu causato che 'l dicto secretario protestò a [Bo], como a locotenente [regio?], etiam ad Monsignor de Lison, che, havendo *tedet* per il mezo del *rogat* che la manda Venetia a li dì proximi recercato paso alla Illustrissima S[ignoria] [...], la prefata S[ignoria] [non?] ge lo potea negare [...] dal *languet* [non?] li sii prestato adiuto corespondente, similiter de potere resistere al [triangle]; item che se li dia Lecho cum la rivera del lago di Como da quella banda e Valletelina, secundo è debito e esere deva da Ada. El prefato [Bo] dice che novamente è refermata la liga tra *languet* [...] et *temere*; si ha certo ella è esere vero, quantunche la si [trami?]

**Image 3, right page.** e similiter ponga dicte dificultate; si estima che la venuta de dicto secretario sia stata potissime per *tacit* [...] li andamenti de *fugit* e li animi de li populi; il che si cognosce e si tolera per [smorzare?] la voce che era de la discordia fusse fra *fugit* e *temere*, e per la diferentia è fra lor del transito del Po per Cremona. Dicesi che 'l prefato secretario [non?] ha voluto consentire che [Bo] per crida facia publicare dicta nova liga, dicendo [non?] havere comissione da *temere*, e che [...] che lui stia in [sign] per segno di bona intelligentia fra epsi. Questo è certissimo, che tutti quilli magnati stano con molt[...]. Et [Bo] sta sera [...] in facende cum Monsignor de [Coreuse?] [...] de la guera e mistro Angelo e Costantio secretarii soliti intervenire, e a le volte M. Laurentio Mozanica. Et dicesi atendano a provisione, e che 'l [Bo] ha dicto che a questa primavera aspecta grandissima guera. A li tri de questo [...] se non in tuto cento cinquanta *torquet*, tra quali vi sono quaranta bombaderi, Scocesi valenti. Dicesi che in [...] a logiare da ducento in trecento lance de *fugit*; et intendo [spezano?] le *timor* [grosse?] che sono in tuto per [...] *levis* *fugit*. Di certo si ha che in tuto e' son victualie per dece [giorni?], e se [non?] fusse stato il ricordo de Mateo dal Castellallo e' haveriano per uno; e per ricordo del prefato si comprorno trecento porci, quali si atendano a vendere a minuto, ma faco[...]

*In English, as far as it is read.* The writer thanks the man he addresses for news sent through Hanibal and through frate Eustachio, and promises to think of nothing else day and night. He has got the news set out below from a good place. He has been in suspense, because Bocalino was taken and "by this hour must without doubt have been put to the rope and have said what he knows". He sends the present messenger at once, though he doubts the letter will arrive safely, and has written as shortly as he could.

The news. For all the talk of very great numbers of men-at-arms, anyone who saw them at muster would find 400 lances of *fugit* in all on this side of the mountains, apart from those at the enterprise of [triangle]. [Bo] is making ready to send M. Antonio Maria [crossed o] to *languet* to explain the danger things are in here, and has resolved to send his secretary M. Angelo ahead in haste, to press *languet* to send lances and a good number of *currit* at once. [Bo] is roused to this by what he has heard from Sancto Brasca, brother of M. Herasmo, about the doings of *sentit*: on the 2nd of this month a letter of two full sheets was read, which holds the preparations being made "there" for "this enterprise". Someone [not read] has drawn all his men home on news that "Vesconte" means to pass with *fero* on that side. Monsignor de Ligni has come. The state of [not read] remains so far with *intelligit* of Casale, regard being had to the lord marquis of "Salullo"; Monsignor de Ligni has been in two minds. The marquis is at present [not read] and is kept there under strong guard. In the rocca of Casale is M. Defendo Suardo, who says he will not let [not read] out, so as to keep it for [not read].

Hanibal has done here all that he had in commission, and has left two letters. On the 3rd of this month, early, the Venetian secretary had a very long parley in private with [Bo], with much dispute, and [Bo] was heard to say twice "you are much in the wrong". At the end they spoke of a certain carriage of salt; the answer was that for now eight to ten barges of salt might be taken from Venice. The parley came about because the secretary protested to [Bo], as to a lieutenant, and also to Monsignor de Lison, that *tedet*, through the *rogat* sent to Venice, had lately asked the Signoria for passage, and that the Signoria could not refuse it [unless?] matching help were given by *languet*, also for resisting [triangle]; further, that Lecco be given with the shore of Lake Como on that side and the Valtellina, as is due, and that the line be the Adda. [Bo] says the league between *languet* and *temere* has lately been confirmed again.

The secretary's coming is thought to be chiefly to [spy out?] the doings of *fugit* and the mood of the people; it is borne with, to quiet the talk of discord between *fugit* and *temere* and because of their difference over the passage of the Po at Cremona. The secretary is said not to have agreed that [Bo] should have the new league cried in public, saying he has no commission from *temere*. This evening [Bo] is busy with Monsignor de [Coreuse?], with mastro Angelo and Costantio, the secretaries who usually attend, and at times M. Laurentio Mozanica. They are said to be seeing to supply, and [Bo] has said that he expects very great war this spring. On the 3rd of this month [not read] no more than 150 *torquet* in all, among them forty gunners, good Scots. From 200 to 300 lances of *fugit* are said to be going into quarters. It is certain that there are victuals for ten [days?]; but for the reminder of Mateo dal Castellallo they would have for one; and on his reminder three hundred pigs were bought, which are being sold off piecemeal, but [the text breaks off].

# 5. Date and persons: inference, not proof

**Read in the letter.** These stand in the text and are counted as read:

- *Persons.* Haniballe or Hanibal; frate Eustachio; Bocalino; M. Antonio Maria, followed by a name sign; M. Angelo "suo secretario" and "mistro Angelo"; Sancto Brasca "fratello de M. Herasmo"; "Vesconte"; "Mon. S. de Ligni"; "S. marchese di Salullo"; "M. Defendo Suardo" in "la rocha de Casale"; "el secretario venet[o]"; M. Francesco, with a second name not read; "Mo. S. de Lison"; Costantio, a secretary; "M. Laurentio Mozanica"; "Mateo dal Castellallo".
- *Places.* Casale, Venetia, Lecho, the lake of Como, Valletelina, Ada, the Po, Cremona.
- *Days.* "A dì dui de questo", "a li tri del presente", "a li tri de questo". No month and no year.
- *Not a date.* The last units of line 1 of image 1 look like "dd 7 oct". They are cipher units: the closing ligature is the one that stands inside the name Bocalino in line 16.

**Not in the letter.** What follows is my inference from the content and from general knowledge of the period. I tried to check it on the web and found nothing I could use, so **none of it is checked against a source**.

- **The setting.** Lances of *fugit* "on this side of the mountains"; a lieutenant who writes for help to *languet*; a Monsignor de Ligni; a league between *languet* and *temere*, just confirmed, with a dispute over the Po at Cremona and a demand for Lecco and the line of the Adda put forward by a Venetian secretary. This reads like the duchy of Milan under the French after its conquest in September 1499, when Venice, the ally of Louis XII, had taken Cremona and the land beyond the Adda as her share, and Louis de Luxembourg, count of Ligny, was among the French commanders.
- **The code words.** If that is the setting, *languet* would be the King of France, *fugit* the French and *temere* Venice. **Each of these is a guess forced by the context, not a reading of the key.** For the others I have only weaker guesses: *sentit* for Ludovico Sforza or the King of the Romans; *tedet* for whoever asked Venice for passage; *fero* for Swiss or Germans; *torquet* and *currit* for kinds of troops, foot and horse or the like; *timor* for some heavy stores or guns; *intelligit* for an office at Casale. I have no guess for *numerus*, *rogat*, *tacit* and *levis* beyond their place in the sentence. The triangle sign would be a power that both the French and Venice might have to resist.
- **The date.** The letter was written in winter: "this spring" is still to come. A lieutenant who appeals to his king for lances, news from the brother of Erasmo Brasca of preparations "there" for "this enterprise", and "Vesconte" about to pass with troops would fit the weeks before Ludovico Sforza came back in February 1500. **That gives December 1499 or January 1500; if so, "a li tri" is 3 December 1499 or 3 January 1500. Nothing I have read excludes the winters of 1500-01 and 1501-02.**
- **The man of the title sign.** In that winter the French king's lieutenant in Milan was, as far as I know, Gian Giacomo Trivulzio. If the capital of the sign is R and the sign is "R.mo", he would be a prelate, which would pull towards a later date. The word after "locotenente", which I print [regio?], is doubtful.
- **Other names.** "Salullo" would be Saluzzo and "Lison" might be Luçon; "Coreuse" is a doubtful reading and I do not place it. Casale with its rocca and a marquis under guard points to Monferrato. The garrison with 150 men and forty gunners is in a place I have not read; the castle of Milan is a guess. I have not identified Antonio Maria, Defendo Suardo, Bocalino, Hanibal, frate Eustachio, Laurentio Mozanica or Mateo dal Castellallo.
- **Writer and addressee.** The writer reports the table talk of the lieutenant, the strength and victuals of a garrison and the errand of the Venetian secretary, and fears what a captured man will say under the rope: he is an informant with access to the government he describes. He addresses an equal ("tanquam frater"). That he served the Sforza side is suggested by where the letter lies and by what he reports; neither man is named.

# 6. What is open

- Image 1, lines 1, 3, 4, 6, 14, 16, 19, 20 and 29 to 32: image 1 is 75.9% read (784 of 1,033 letters), against 91.6% for image 2 (902 of 985) and 91.5% for image 3 (1,858 of 2,030). 17 lines hold ten or more unread letters each; 50 of the 129 lines have none.
- The 504 unread letters: 257 in 88 stretches the key decodes but I do not understand, 247 in 76 doubtful words.
- The 41 lines not looked at again, listed in `transcription.txt`; the 40 changes made from the sense alone, which need to be confirmed or withdrawn on the image.
- The "fi" word; `K` as ll or z; the title sign; the triangle, the crossed o and the sign in image 3, line 44; who "retirà tute le sue gente a casa sua" (image 2, line 24).
- Whether image 3 follows image 2 without a gap; where the end of the letter is.
- A second transcription by another reader.
- The date, the persons, the fourteen code words, the key sheet, and whether a clear text survives. A key sheet with *sicut*, *quid* and *nihil* among its nulls and *languet*, *fugit*, *temere* in its word list would be this key.

# 7. Data

`transcription.txt` has every cipher unit, line by line, with the clear words in braces, and at its end the record of the second pass (the 95 single changes, the count of re-divided groups, the lines not looked at again); `key.json` the value of each unit type; `reading.txt` the word-divided reading line for line, with unread stretches as [..n], doubtful words marked (?), and supplied letters in square brackets; `check.py` recounts every number of this paper from those three files and compares the reading with what the key gives. Its output is `check_output.txt`. The counts of changes and of lines not looked at again are records kept during the work; `check.py` adds them up but cannot test them. Transcription and reading were made by one reader from the DECODE images on 23 and 24 December 2026.

# References

- DECODE database, record 5532: https://de-crypt.org/decrypt-web/RecordsView/5532
- Megyesi, B., et al. (2020). Decryption of historical manuscripts: the DECRYPT project. *Cryptologia* 44(6), 545–559.
- CypherSolver repository: https://github.com/dbourdeau/cyphersolver (clone of 24 December 2026, commit 55d73fc45); its Italian text files were the text for the letter model.
- Prizmic, M. V. (2026). "La recuperacione ... costa cinque milia ducati": a ciphered duplicate dispatch of 1 October 1494, read in part with the key sheet that lies two leaves after it. Zenodo. https://doi.org/10.5281/zenodo.25591182
