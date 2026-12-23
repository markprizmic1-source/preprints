---
title: "A Milanese cipher letter of 1424 on Lodovico Michelotti and Giacomo di Vico, read in part with Gabbrielli's key \"Zaninus et Conradinus\" (Archivio di Stato di Firenze, Dieci di Balìa, Responsive 7, c. 61; DECODE R3759)"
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

Among the letters that the Florentine Dieci di Balìa intercepted in 1424 is a page headed with the titles of Filippo Maria Visconti, duke of Milan, and addressed to an unnamed "Dilecte noster". Apart from the salutation and one clear sentence, its 42 lines are in cipher. It is DECODE record R3759, Archivio di Stato di Firenze (ASF), Dieci di Balìa, Responsive 7, c. 61. This paper reads the cipher with the key that P. D. Gabbrielli rebuilt in 1863–64 from the Milanese letters of that file, his key no. 4, "Zaninus et Conradinus" (DECODE R5690), together with values found in the letter itself.

By a mechanical count, 1,143 of the letter's 1,337 cipher signs (85.5%) fall in Latin words. Of these, 146 were first counted as read in a last pass, in which a Latin letter model proposed readings among signs that look alike, and not all of those were checked at the highest magnification. Before that pass the count was 1,000 (74.8%). Two code words (one of them ten times) and nine signs have no value.

The letter concerns a plan of Lodovico de' Michelotti, the Perugian exile, whose envoy Tutilus came to the duke in secret. It speaks of a city and of taking it out of someone's hands, of 300 horse and the pay of foot soldiers for one month, of a subsidy of horse and money to be sought from the Pope, and of the troops being received in the lands of the Church and in those of Giacomo di Vico, prefect of Rome. The addressee is to weigh the whole business and press it with the Pope together with Lodovico; the last line offers 1,300 gold florins.

This is not a first decipherment in an absolute sense: Gabbrielli built his key from these letters, so he read at least parts of them, and the Dieci may have read them in 1424. I have found no written decipherment of this letter in print or online. The letters were brought to notice, and to DECODE, by Mark Knowles.

# 1. The document

**ASF, Dieci di Balìa, Responsive 7, c. 61.** The DECODE record R3759 ("Dieci_di_Balia_Responsive_7_061", Florence State Archives; record owner Mark Knowles; status Non-decrypted, language Latin, dates 1401–1500) has one image of the page. It is numbered "N° 60" at the head (the old number) and has the line numbers 1 to 43 in its left margin in a later hand.

- The heading reads "Dux Mediolani etc. Papie Anglerieque comes ac Ianue dominus", the titles of Filippo Maria Visconti, and the salutation "Dilecte noster." is in clear.
- Lines 1–42 are in cipher, except for one sentence in lines 21–22: "Igitur his attentis volumus quod omni postposita dilatione". Line 43 is a row of dotted groups that I take for filler; it is not transcribed or counted.
- I saw no date, no signature and no address in the parts I read.

The same file holds sibling letters with the same heading in the same cipher: R3758 (c. 59, signed "Conradinus"), R3760 (c. 66) and R3762 (c. 70, dated Abbiategrasso, 24 May 1424, signed "Zaninus"). "Zaninus" and "Conradinus" are the duke's secretaries Zanino Riccio and Corradino da Vimercate. Ducal letters of these years are subscribed with their names (Guasti, vol. 2; Osio, vol. 2), and Osio's documents name both as secretaries. The letter is dated here to 1424 by its file (Gabbrielli's heading for filza 7) and by R3762; the page itself gives no year in what I read.

No image of the letter or of the key is reproduced here or in the data file.

# 2. Earlier work

**Catalogues and repositories.** I searched these on 23 December 2026:

- **DECODE.** R3759 is listed as Non-decrypted, with no transcription or decryption. The key records R5689 ("Johannes") and R5690 ("Zaninus et Conradinus") are Gabbrielli's tables, not decipherments.
- **CypherSolver** (commit 9539c1e). The project lists R3758–R3762 as letters of Filippo Maria Visconti in the family of Gabbrielli's keys 3 and 4 (`targets/medici1425/NOTES.md`; `decode_updates/queue.json`, where R3759 is "Non-decrypted" with no reading). Its inventory of the key headings in Gabbrielli's volume (`targets/florence1429/gabbrielli_vol1_headings.tsv`, from B. Dudout's issue #610) gives keys 3 and 4 as "Johannes" and "Zaninus et Conradinus", 1424, filza 7. GitHub issues and pull requests mention no reading of R3758, R3759, R3760 or R3762, nor of Michelotti.
- **Zenodo** has no record for R3758, R3759, R3760, R3762, "Zaninus" or "Conradinus".
- **The web.** M. Knowles calls the 1424 Milanese letters intercepted by Florence his "best discovery" (voynich.ninja, 28 March 2026). He writes that the key was generated by Gabbrielli from the letters, and that he has written about these letters and given a presentation on them (19 April 2025). The posts that can be read without signing in give no reading of the cipher. N. Pelling's *Cipher Mysteries* post of 2011 on Meister's Florentine keys gives none either.

**Printed works.** Three were checked on 23 December 2026:

- **Meister.** A. Meister, *Die Anfänge der modernen diplomatischen Geheimschrift* (1902), pp. 43–52, seen in the scan of the ULB Münster.
    - On pp. 44–46 he describes Gabbrielli's key volumes as reconstructions. Gabbrielli often had only a few cipher passages to build from, and each volume has an index of the senders of the letters from which he drew his keys (p. 45).
    - Meister prints "the two oldest Florentine keys", of 1414 and of 1424, the latter that of Galeotto Fibindacci da Ricasoli (pp. 49–50). By Gabbrielli's note of October 1863, he built that one from a few words in four cipher letters (p. 50 n. 1).
    - Meister does not mention keys 3 and 4 or the Milanese letters. J. W. Somogyi's study of fourteenth- and fifteenth-century keys (2016) takes its Florentine keys from him.
- **Guasti.** C. Guasti's edition of the *Commissioni di Rinaldo degli Albizzi*, vol. 2 (1424–1425), was searched in its OCR text. It prints copies of Milanese letters that the Dieci sent to their envoys, among them a "copia litterarum ducalium" dated Abbiategrasso, 6 August 1424, signed "Zanninus", and a letter of Giacomo di Vico of 29 September 1424. I found nothing of the text of R3759 in it: I searched for Tutilus, Vico, Michelotti, Perusini and phrases of the clear and the deciphered text.
- **Osio.** L. Osio, *Documenti diplomatici tratti dagli archivj milanesi*, vol. 2 (1869), was searched in the same way, for the names of the secretaries.

**What I have not seen.**

- Gabbrielli's volume, except the two key pages that DECODE serves (R5689, R5690). Its notes, any glosses of his on the letters, and the Ilardi microfilm of it (reel 58 at Yale; doi:10.60600/YU/XKVOWE) were not seen.
- Any decipherment of the time in the ASF, in the Dieci di Balìa or elsewhere.
- Knowles's presentation, and his forum posts that need a sign-in.

The content of the letter may therefore be known, in part, to Gabbrielli's readers or from the Florentine records. What is new here is a reading of the whole page, as far as it goes, with the counts and the data behind it.

# 3. The key

**Gabbrielli's keys 3 and 4.** Gabbrielli's volume *Chiavi delle cifre delle lettere ai Dieci di Balìa dal 1424 al 1530*, vol. 1 (ASF), was made in 1863–64. Its keys no. 3, "Johannes", and no. 4, "Zaninus et Conradinus", are headed 1424, filza 7; their names are the signatures of the letters they come from. As I read the two DECODE images, they are the same table, laid out a little differently. I transcribed key 4 sign by sign. It has:

- letters with homophones (three signs each for *a*, *e*, *o* and *u/v*);
- some forty syllables, most of two letters;
- syllables written as Roman numerals (XI *se*, XIIII *mi*, XVIIII with a ring *si*, LXVI *tu*, LXVIII *tur*, and others);
- longer syllables and words (*quam*, *tam*, *nos*, *pre*, *bus*, *gent*, *per*);
- short false words in Latin letters that stand for syllables or words (*cul* = de, *ciot* = ne, *ter* = no, *rit* = sub, *sel* = pro, *pau* = ut, *dla* = dictus; two of them, which I label `Sla` and `Slaf`, = Papa).

**The table used here.** The data file has a table of the 155 sign labels of my transcription. 115 have their value from key 4 and 2 from key 3 (*ffo* = ret and *go* = fac, where the key-4 values do not fit). 17 have a value found in this letter, 19 have none, and 2 are code words. The values found in the letter are:

- the numeral `xviiij` without a ring = *ta* (with the ring it is the table's *si*);
- `xxiiij` without a ring = *su*, as with the ring;
- `x°` = *dominus* before names, and *con*, *cum*, *com* elsewhere (perhaps two signs I cannot tell apart);
- `fir` = *ia* (also *es*, *us*), `SS` = *fi*, `qp` = *uti* (a ligature), `-p` = *fa*, `+6` = *ri*, `999` = the numeral *ccc*, and a slash = *t*.

The other seven are letters written plain (`a`, `c`, `r`, `ut`), *h* with a stray stroke, and two doubtful values (`d8` = *o*, `n` = *u*).

At single places I also identified signs of the key that I had not labelled, among them:

- `tt` = *gi* (the key's double cross) and `lxl` = *ga* (the key's false word *hil*);
- the tall hooked stroke that I labelled `Ibeam?` = *ve* (the key's J with a dot);
- the n-like sign `n` = *cur* in line 40 (the key's second n).

**Look-alike signs.** In this hand several signs look alike, and the table value of my label is not always the sign meant:

- the 9-like signs stand for *u*, *c* and *n* (the key's n is written like a 9 whose head opens to the left);
- *k* (re) and *h* (i) are written alike;
- *p* (fa) and *p* with a stroke (s) are written alike;
- `lxvj` (tu) and `lxviij` (tur) are written alike.

These are told apart by context, and 217 places are read with a value other than the table value of their label (§ 4).

**Code words.** `dlal` (10 times) and `dlauj` (once) are not in the table. *dlal* often stands next to *Ludovicus* (lines 2–3, 7, 24, 34); "ipse" or "ipsius" fits most places, but I leave it unread.

# 4. How it was read

**Transcription.** The page was transcribed sign by sign from the DECODE image, at 0.9 to 3.5 times magnification, with labels taken from my transcription of key 4.

- The whole page was done once at about 1.2 times, and some places in lines 1–14 again at 1.7 times.
- Lines 8–42 were done a second time at 1.56 and 3 times, which corrected many values.

The decoding script in the data file applies the table and the readings of single places and prints the result; it uses no language model.

**Look-alike signs.** Where I could not tell look-alike signs apart by eye, a Latin letter model chose among their values. It was a 5-gram model of letters, built from about 300,000 words of Latin letters from the Latin Library: Cicero (*Ad familiares*, *Ad Atticum*), Petrarch, Poggio and Aeneas Silvius Piccolomini, with one further collection. A small cost was charged for changing my reading. I checked each choice against the sense and the image.

**Last pass.** For the remaining gaps, the model proposed fillings, in two ways:

- by changing a sign to one of its look-alike values;
- by giving a syllable to a sign with no value.

It also used a Latin word list. I kept a proposal only where it gives good Latin and uses only look-alike changes. Some of these I checked at 3 times; those in lines 2, 3, 8, 10, 13, 15, 17–18, 27, 38 and 39 I did not. In the data file, the readings of single places are marked P (set before this pass, 152 places) or M (set in it, 65 places).

**The count.** A sign counts as read if every letter it gives falls in an accepted word.

- The reading is cut into words with the word list of the same letters. To it, 175 forms read in this letter were added (*negocium*, *subventionem*, *Ludovicus*, *Iacobus*, *Vico*, *ecclesie*, *expedicionem* …); 63 of them are not in the list at all.
- A word is accepted if it has four or more letters and occurs at least three times in the list. Words of three letters need fifty occurrences, and short function words are always accepted.
- Code words and signs with no value count as unread.

The cut is mechanical. It accepts some chance words (*mira*, *tua*, *is* …) and joins some it should not (in line 9 "tum ccc" becomes "tu mccc"). It also misses real words that are not in the list. The count is a guide to how much of the letter is read, not a measure of how much is right.

# 5. The cipher text

Cipher text is printed in roman type, clear text in *italics*. Word division, capitals and punctuation are mine. *u* and *v* are printed as the sense needs; the spelling is the letter's (*e* for *ae*). A stretch in square brackets is not read. It holds the table values of its signs, a code word in capitals, or the label of a sign with no value in `code` type. (?) marks a doubtful word. The numbers are the line numbers of the page.

- **0** *Dilecte noster.*
- **1** Venit ad nos harum lator nomine Tutilus [s ut ta f i c ia] cum tu
- **2** Ludovici de Michelotis sub secreto nobis [i] eius quod Ludovicus
- **3** [DLAL] tam [i a] pre manibus habet, quibus credit et sperat [pre ta e e] statum
- **4** civitatis per[u ta re tur na le] posse, eoque civitatem de [ſlaf] manibus au-
- **5** -ferre; que si [da] succedere [o u ti e], et commoda foret pro nobis et statu
- **6** nostro et pro [q uti u d i fa `b-` ni]. Non dubitamus a te [mi rat] quam a nobis
- **7** intelligi. Adseruitque idem Tutilus dictus dominus Ludovicus [DLAL] non [d ad]
- **8** [`-6?`] et ad eam perficiendam [i m] sufficere equites ccc [u et ret u et i t u d i] que
- **9** [fa re o] domino nostro Pape subventionem [DLAL] equitum ccc et floreno-
- **10** -rum non [d] auri pro stipendio peditum [d] per unum [m] mensem [es `€`] quem-
- **11** -quam [b t `gul` tu] negotium ad effectum perduci [a u u re ia] Sanctitate
- **12** gratiosum [i q e si o] responsum ut [ca] prebendam etiam [o d i]
- **13** subventionem tam equitum quam pecunie [no dominus `Sib` t u am ia] providens [DLAL]
- **14** Ludovicus [i] qui [i re] gentibus ad hanc impresiam pro [`u-` e u tu i fa] in terris
- **15** ecclesie receptum [fa h] non [i] suas [re d] prorsus recusare ad se [i u fa
- **16** ta es] contentari et se daturum operam ut in terris Iacobi de
- **17** Vico receptum haberet si ad hoc [ad tu es ta]; qui Iacobus requisi-
- **18** -tus se etiam [o d re] gentibus receptum dare inuit (annuit?) adquisitionem predicti.
- **19** Papa videtur [ta ia d re u u to] Ludovico respondisse, dictus quam [d o]
- **20** [`·X·`]que sub nomine nostro et tamquam gentes [no s bus] proficiscerentur receptum
- **21** in suis terris [g] isdem non negare. *Igitur his attentis volumus quod omni postposita*
- **22** *dilatione* domino dicto Ludovico [tu i per i ad ui de ad que si t a ia] [DLAL] [o] e-
- **23** -um ad nos dominus etiam [o d re] comissione missus fuit, et si predicta,
- **24** ut prefertur, in facto [ta o que ta], eaque Ludovicus [DLAL] pro Perusi-
- **25** -nis [ta tu fa e uit si o ne] pre manibus habet, et si taliter [f o u `f.` ta
- **26** ta] dictus [`d'` re o] similiter ad effectum duci posset, et qualiter, quibus [a] modis
- **27** locum habitura [u ta], audiendo, intelligendo et mature ponderando
- **28** totum negotium cum rationibus, respectibus, causis et motivis,
- **29** que eidem Ludovico [c u i], et in casu quo [i per re] ad dictum [t g e lu m]
- **30** de predictis nobis referendis [c], eodem Ludovico comissionem
- **31** habuisse, et eadem ipsa, ut prefertur, in facto consistere, comprehendas-
- **32** -que respectus et motivo dicti Ludovici [u re ta mi li a na e et]
- **33** negocium faciliter posse, et [s] [DLAL] simili coniectura debere [b dominus] sortiri
- **34** et effectum [vo da fa], cum deliberatione [DLAL] Ludovici, ad Papa(m) [et ad o d]
- **35** [DLAL] opereris pro viribus et instes ut pro[e re ia m o et t tu re fu c tu fa] negoci-
- **36** -o facit (faciat?) eidem Ludovico subventiones equitum et pecunie [ci ce i
- **37** i qui si i et si i `xxviij` fac t t to u u u es fa tu fa] nobis [tor] cum te domino Iacobo
- **38** de Vico dictus gentibus [DLAL] tamquam nostris gentibus et nomine nostro proficiscen-
- **39** -tibus [i] et ductum in suis terris exhibea[t] ad quod [e ta su se fi] potue-
- **40** -ris una cum dicto Ludovico huius negocii expedicionem cura-
- **41** -re, quemadmodum [am am] videretis expedire, ubi [DLAUJ] Papa de summa pecunie
- **42** se gravare (?) instes, dictus subvenire velit [o] dum de florenis auri mccc.

**Notes on the text.**

- **Written forms.** *Commoda* is written *comoda* and *ecclesie* *eclesie*; *comissione(m)* (23, 30) has one *m*. In *proficiscerentur* (20) and *suis* (21) the sign *p* keeps its table value *fa* in the data (pro-fi-ci-fa-ce-re-n-tur, su-i-fa); I read it there as its look-alike *s*, as in *Perusinis* (24–25).
- **Case.** *Dictus dominus Ludovicus* (7) is written with the key's fixed signs for *dictus* and *dominus*; the case the sense needs (*dictum dominum Ludovicum*) is not marked. The same holds for *Papa* in 34.
- **Unread parts.** The commonest unread stretches are "etiam [o d re]" (18, 23; and "etiam [o d i]" in 12) and the long run of lines 36–37. The run in line 1 may give the bearer's charge.
- **Doubtful readings.** *Tutilus* (1, 7) rests on a ligature of 9 and *ti*, and the name itself is not certain. *Iacobi de Vico* (16–17) and *Iacobo de Vico* (37–38) need *k* read as *i*, as *requisitus* (17–18) and *comissione* (23) do.
- **Numerals.** *ccc* (8, 9) and *mccc* (42) are the numerals 300 and 1,300.

# 6. What the letter adds

**Summary.** As far as it is read, the letter says the following.

- Tutilus, the bearer, came to the duke in secret, from Lodovico de' Michelotti or on his behalf (1–2; the words between are not read).
- Lodovico has means in hand in which he trusts and hopes, by which the state of the city (*civitas*) could be [...], and the city thereby taken out of the hands of [ſlaf] (2–5). If it succeeded, it would be to the advantage of the duke and his state (5–6).
- Tutilus said that 300 horse would suffice for the enterprise (7–8). A subsidy is in question, of 300 horse and of gold florins for the pay of the foot for one month, with "our lord the Pope" (9–10), and a gracious answer of His Holiness and a prebend are mentioned (11–12).
- Lodovico, with troops for the enterprise, is to be received in the lands of the Church (13–15). Someone would undertake to see him received in the lands of Giacomo di Vico, and Giacomo, when asked, seems to have agreed (15–18).
- The Pope seems to have answered Lodovico (19). The troops, marching in the duke's name, would not be refused in Giacomo's lands (20–21).
- Then, after the clear sentence "Having considered these things, we wish that without any delay": the addressee, with Lodovico, is to hear, understand and weigh the whole business with its reasons, considerations, causes and motives (22–28). He is to understand Lodovico's motives and that the business could be done easily (29–34).
- He is to work with all his strength and insist that the Pope grant Lodovico a subsidy of horse and money (35–36), and to see with Giacomo di Vico to the reception of the duke's troops in his lands (37–39).
- Together with Lodovico he is to see to the dispatch of the business (40). Where the Pope [...] burden himself with a sum of money, "dictus" will help with 1,300 gold florins (41–42).

**The people.**

- **Lodovico de' Michelotti** was one of the Perugian exiles. Guasti prints a letter of the Florentine envoys of 2 July 1424 in which Lodovico, whom they found there, denies a part in "the plot of Cortona" and calls himself a servant of Florence. On 26 August 1425 he is reported near Assisi with Antonuccio dell'Aquila, with some 700 horse and more foot, among the exiles of Perugia.
- **Giacomo di Vico**, "alme Urbis prefettus", held the lands of the Vico family north of Rome. His letter of 29 September 1424 to the Florentine envoys in Rome is in Guasti.

The letter adds a Milanese side to these stories: an envoy of Lodovico at the duke's court in secret, and the duke's support for his plan, in troops and money, with the Pope's help sought.

**An open question: ſlaf.** Gabbrielli's table gives *ſlaf* the value *Papa*, as it gives *ſla*. Read so, line 4 would have Lodovico take the city "out of the Pope's hands". That sits badly with the rest of the letter, where the Pope's help is sought. One possibility is that *ſlaf* stands for another lord. Braccio da Montone, who held Perugia until his death in June 1424, would fit the Perugian context. Nothing in the letter or the key shows this, and I leave the word unread.

These are summaries of what the readings say. I have not compared them with the histories of the war of 1424 or of Perugia.

# 7. Limits

- **One reader.** The signs were transcribed by one reader: lines 1–7 once (with some places checked again), lines 8–42 twice. Look-alike signs are the main risk.
- **Readings of single places.** 217 signs are read with a value other than their label's table value. 65 of these were set in the last pass, from the model's proposals, and those listed in § 4 were not checked at 3 times.
- **The count.** It is mechanical (§ 4). It counts some chance words as read and misses some real ones. 85.5% is an upper-end figure; 74.8% was the count before the last pass.
- **Unread.** 194 signs are not read: the code words (11 signs), 9 signs with no value, and stretches whose values give no word. The bearer's charge (1), the comparison in 6, much of lines 8, 10–12, 19, 22, 29 and 35–37, and the end of the clause in 41 are not read.
- **Not seen.** Gabbrielli's own work on these letters and any decipherment of the time (§ 2). Until they are seen, this is a first modern reading of the page as far as I know, and nothing more.
- **Date and addressee.** The letter is dated to 1424 by its file. The addressee is not named; "Non dubitamus a te ... quam a nobis intelligi" suggests someone close to the affair and to the Pope.

# 8. Counts

All counts come from the data file and are recomputed by `check.py`.

| source of the value | signs | read |
|---|---|---|
| K: Gabbrielli's key 4 | 999 | 858 |
| K3: Gabbrielli's key 3 | 5 | 4 |
| L: value found in this letter | 96 | 72 |
| P: reading of one place, before the last pass | 152 | 147 |
| M: reading of one place, in the last pass | 65 | 62 |
| C: code word | 11 | 0 |
| U: sign with no value | 9 | 0 |
| all | 1,337 | 1,143 (85.5%) |

Before the last pass, 1,000 signs (74.8%) were counted as read. 146 were first counted as read in that pass, and 3 counted before are not now. The reading has 530 words, 401 of them accepted. Lines 1–42 use 155 distinct sign labels.

By line (signs; read; read before the last pass):

| line | signs | read | before | line | signs | read | before | line | signs | read | before |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28 | 21 | 21 | 15 | 37 | 30 | 25 | 29 | 36 | 23 | 24 |
| 2 | 34 | 33 | 25 | 16 | 30 | 29 | 29 | 30 | 33 | 32 | 27 |
| 3 | 31 | 27 | 22 | 17 | 31 | 30 | 27 | 31 | 34 | 34 | 33 |
| 4 | 27 | 21 | 21 | 18 | 34 | 28 | 18 | 32 | 33 | 29 | 24 |
| 5 | 29 | 27 | 22 | 19 | 31 | 24 | 17 | 33 | 32 | 29 | 25 |
| 6 | 28 | 20 | 18 | 20 | 30 | 27 | 27 | 34 | 34 | 28 | 25 |
| 7 | 33 | 31 | 24 | 21 | 15 | 13 | 9 | 35 | 35 | 23 | 23 |
| 8 | 35 | 24 | 16 | 22 | 28 | 24 | 24 | 36 | 35 | 32 | 31 |
| 9 | 29 | 23 | 20 | 23 | 33 | 30 | 21 | 37 | 32 | 16 | 16 |
| 10 | 34 | 29 | 17 | 24 | 27 | 24 | 24 | 38 | 30 | 29 | 24 |
| 11 | 34 | 27 | 27 | 25 | 27 | 18 | 18 | 39 | 35 | 32 | 20 |
| 12 | 34 | 25 | 25 | 26 | 32 | 28 | 28 | 40 | 34 | 34 | 30 |
| 13 | 34 | 31 | 28 | 27 | 32 | 32 | 27 | 41 | 33 | 30 | 24 |
| 14 | 36 | 29 | 29 | 28 | 34 | 34 | 34 | 42 | 34 | 33 | 31 |

# 9. Data

The data file holds:

- the transcription, sign by sign, with each sign's table value, the value read at its place, the source of that value, and whether it counts as read (now and before the last pass);
- the table of sign values with their sources;
- the reading cut into words, with each word's count in the word list and whether it is accepted;
- the decoding script and its output;
- a script that recounts every number in §§ 3, 4 and 8 and checks that the read flags follow from the word list;
- a readme.

# Acknowledgements

The image is served by the DECODE database of B. Megyesi and her colleagues, from the record that Mark Knowles made; he found these letters and drew attention to them. The letter is kept by the Archivio di Stato di Firenze. The key is P. D. Gabbrielli's. The CypherSolver catalogue of D. Bourdeau and its contributors, and B. Dudout's inventory of Gabbrielli's key headings, are cited in § 2.

# References

- Archivio di Stato di Firenze, Dieci di Balìa, Responsive 7, c. 61 (DECODE R3759); siblings cc. 59, 66, 70 (R3758, R3760, R3762).
- DECODE records 3758, 3759, 3760, 3762, 5689 and 5690: M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114; <https://de-crypt.org>.
- P. D. Gabbrielli, *Chiavi delle cifre delle lettere ai Dieci di Balìa dal 1424 al 1530*, vol. 1 (ASF, 1863–64), keys 3 and 4 (DECODE R5689, R5690). Microfilm: V. Ilardi collection, reel 58, Yale University Library Dataverse, doi:10.60600/YU/XKVOWE (not seen).
- A. Meister, *Die Anfänge der modernen diplomatischen Geheimschrift. Beiträge zur Geschichte der italienischen Kryptographie des XV. Jahrhunderts* (Paderborn, 1902), pp. 43–52; scan of the ULB Münster, <https://sammlungen.ulb.uni-muenster.de/hd/content/titleinfo/3075984>.
- J. W. Somogyi, "Caratteristiche strutturali di cifrari monoalfabetici italiani nei secoli XIV e XV", *Verbum. Analecta neolatina* 17 (2016), 1–2, pp. 195–213.
- C. Guasti (ed.), *Commissioni di Rinaldo degli Albizzi per il Comune di Firenze dal MCCCXCIX al MCCCCXXXIII*, 3 vols (Florence, 1867–73), vol. 2, Commissioni XLI–XLVII (1424–1426); scan: Internet Archive, bub_gb_3ZkvD-9ug8IC.
- L. Osio (ed.), *Documenti diplomatici tratti dagli archivj milanesi*, vol. 2 (Milan, 1869); scan: Internet Archive, bub_gb_XkUAjq5V07wC.
- M. Knowles, posts in the threads "€400 Reward" (thread 3533, 2021–22), "Useful Exercise?" (thread 4618, 19 April 2025), "Archive Proximity" (thread 3943, 28 March 2026) and "Barbavara Ciphers" (thread 5828, 18 June 2026), <https://www.voynich.ninja>.
- N. Pelling, "Milanese enciphered letters, call for help…", *Cipher Mysteries*, 28 June 2011, with comments by M. Knowles (2017), <https://ciphermysteries.com/2011/06/28/milanese-enciphered-letters-call-for-help>.
- CypherSolver project, *CATALOGUE.md*, `targets/medici1425`, `targets/florence1429` and `decode_updates/queue.json`, commit 9539c1e, accessed 23 December 2026, MIT licence: <https://github.com/dbourdeau/cyphersolver>.
- The Latin Library, texts of the letters of Cicero (*Ad familiares*, *Ad Atticum*), Petrarch, Poggio Bracciolini and Aeneas Silvius Piccolomini, used for the letter model and the word list; <https://www.thelatinlibrary.com>.
- Not seen: Gabbrielli's notes and any glosses of his on these letters; decipherments of the time in the ASF; M. Knowles's presentation on the 1424 letters.
