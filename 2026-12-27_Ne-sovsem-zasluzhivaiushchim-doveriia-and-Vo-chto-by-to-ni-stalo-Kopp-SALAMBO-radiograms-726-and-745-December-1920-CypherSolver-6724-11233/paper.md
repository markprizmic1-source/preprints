---
title: "\"Ne sovsem zasluzhivaiushchim doveriia\" and \"Vo chto by to ni stalo\": Viktor Kopp's SALAMBO cipher radiograms no. 726 (13 December 1920) and no. 745 (15 December 1920), read from the ciphertext alone (CAW-WBH I.301.8.660/6, pp. 41–43 and 55–56; CypherSolver catalogue 6724 and 11233)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 27 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

In December 1920 the Soviet mission in Berlin, headed by Viktor Kopp, sent Moscow two radiograms in the SALAMBO cipher. Polish radio intelligence took them down at the Toruń station, and the intercepts are in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 6). CypherSolver lists both as open:

- **No. 726, 13 December 1920** (PDF pp. 41–43; catalogue 6724). A message from one Cherniak to the Revvoensovet. A "worker" named Gross, who holds a Revvoensovet mandate and means to go to Poland, wants 30,000 German marks put at his disposal. Vanini, recently arrived from Moscow, saw Gross in Berlin and was surprised at the mandate; he "does not consider him fully deserving of trust". Moscow is asked to make enquiries and reply through the Narkomindel. A second paragraph reports a visitor who came with a valid password, calling himself "Kom", whom Moscow had never announced.
- **No. 745, 15 December 1920** (PDF pp. 55–56; catalogue 11233). A message to A. M. Liubovich of the Narkompochtel on radio equipment, signed Nikolaev. Equipment in Germany is "incredibly" dear and needs a 50% advance; "at any cost" Russia must set up its own production, above all of high-power valves. Siemens has a new high-speed printing apparatus, of which a pair might be ordered. The writer will bring the drawings and has visited the factories.

**Method.** Both are single columnar transpositions of Russian written in Latin letters. The orders were found here from the ciphertext alone: 23 columns for no. 726 and 20 for no. 745, each with whole groups lost in reception. The order of no. 726 turned out to be identical to the key-90 order already recovered by Craig Vander Galien for Kopp's no. 673 (CypherSolver 6645), and the credit for that key is his. The order of no. 745 is new. Under its order, each text scores far above every one of 1,000 random orders (z = 17.4 and 17.7) and 1,000 shuffled texts.

**Reading.** Each message was transcribed twice, the second time blind. A word counts as received only if one of the two transcriptions gives every letter of it, or the sheet shows the letter on re-inspection.

| | words | as received | corrected | unread | read, incl. corrected |
|---|---|---|---|---|---|
| no. 726 | 96 | 61 (63.5%) | 32 | 3 | 96.9% |
| no. 745 | 89 | 43 (48.3%) | 43 | 3 | 96.6% |

The corrections are almost all single letters of a few recurring kinds (t for p, v/o, e/c, n for h, s for h inside *sh*). Most are written plainly on the sheet, so they are reception or enciphering errors, not misreadings.

**Priority.** I found no earlier reading, print or translation of either message (section 2). **Both readings are first decipherments**; for no. 726 the column order is Vander Galien's key 90, found again here.

# 1. The copies

Both messages are Toruń station copies on the printed *Radjotelegram* form, received by Grajkowski. No other copy of either was found in the file.

**No. 726** begins under a separate clear-text message on p. 41 (Toruń 5762). The clear heading is "nr 183 berlin w 134 – tschitscherin moskau – funkspruch nr 726 vom 13 dezember 1920 salambo deviat nue piat vosem tri stop". The spelt indicator 90583 gives key 90 and 583 letters. The cipher runs over pp. 41 (lower half), 42 and 43 and closes "oio ---- kopp ar". Two repeats by the operator ("ixsla exlli", "otatj mssno") are counted once. 578 letters stand on the sheets. The five missing letters fit one whole group lost after the third group of the first full line (stream position 25), which is where the solver places them.

**No. 745** begins on p. 55 (Toruń 5231): "nr 210 berlin w 129 16/12 – tschitscherin moskwa – funkspruch nr 745 vom 15 dezember 1920 salambo vosem schest nue vosem stop". It continues on the upper half of p. 56 and closes "oarhv cao 8760 kopp ar". The operator wrote four groups twice at a line break on p. 56; they are counted once. 598 letters stand on the sheets. The solver places two lost groups of five, at stream positions 480 and 550, giving 608 cells. The spelt group *vosem schest nue vosem* (8608) ends in 608, the length the solve needs. The figures "8760" in the close are not explained.

**Transcriptions.** Transcription A was made from the full-resolution page images inside the archive's PDF. Transcription B was made later by a second reader from the same images, without sight of A or of any decryption. A and B differ at 99 letters of no. 726 and 64 of no. 745. No image is reproduced here.

# 2. Earlier work

- **The system.** SALAMBO is described in the declassified NSA article "Before Bourbon" (*Cryptologic Quarterly*). CypherSolver (Dan Bourdeau and contributors) edits many SALAMBO dispatches of November 1920 to January 1921, each a single columnar transposition. In these, the first two indicator digits name a key and the last three give the length.
- **Keys.**
  - *No. 726.* Its indicator 90583 names key 90. CypherSolver already holds a key-90 order: `targets/kopp1920/frozen/key.json`, the width-23 order of Kopp's no. 673 of 7 December 1920 (catalogue 6645, indicator 90749), read by Craig Vander Galien. The order found here for no. 726, from the ciphertext alone and before I noticed that file, is identical to it in all 23 positions. **The key is his**; this paper only confirms it on a second message and confirms the key-number rule.
  - *No. 745.* Its spelt indicator *vosem schest nue vosem* gives 8608. It ends in **608**, exactly the length the solve needs. (A four-figure indicator of the same shape, 8203 for Kopp's no. 577, goes with a width-19 order in CypherSolver, so the leading 8 is not taken here as a key number.) No order in the repository's JSON key files (72,287 integer lists checked) matches the width-20 order found here, so it is new as far as checked.
- **These messages.**
  - CypherSolver catalogue (commit 9f16294, 27 December 2026): entry 6724, "no exact reading located"; entry 11233, "open as far as checked". There is no target folder for either.
  - No issue or pull request names either message, its dispatch number or its people. GitHub was searched on 27 December 2026 at 02:55 and 04:44 UTC.
- **Other searches,** 26–27 December 2026, last at 04:46 UTC. No text or reading of either message turned up in:
  - D. Oranchak's misc-crypto-mysteries;
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, OrjanLax345/computational-philology-cryptanalysis and y22t19053/verified-archival-ciphers-oeis-2026;
  - the AI Decipherment Register (HCPortal, 2,184 records);
  - Zenodo (only my own papers);
  - the web.
- **Print.** A web search found no published text of either telegram. I have not checked the printed volume of *Dokumenty vneshnei politiki SSSR* III (1959) page by page, nor B. Nowak's study of Kopp's reports to Chicherin.
- **Related.** Kopp's SALAMBO no. 744 of the same day, on an order for German factories, was read from the ciphertext alone in a companion paper (Prizmic 2026, 10.5281/zenodo.25675687). It uses a different key.

# 3. Key recovery and controls

**Solver.** The solver uses simulated annealing over column orders, with swap, block-move, shift and rotation moves. Whole groups of five can float within the stream to stand for lost receptions. Candidate orders are scored with a four-letter model of Russian in this transliteration. The model was built from CypherSolver's frozen Russian Wikipedia corpus, transliterated, and from the decryptions of other 1919–21 Soviet letter messages in its targets. Neither message read here is in it.

On a solved neighbour held out of the model (CypherSolver kopp1920no764, width 26), the solver recovers the published order exactly in under two seconds.

**No. 726.** I searched widths 10–36, without using any held order (the agreement with key 90 of no. 673 was found afterwards; section 2). Width 23, with one lost group at stream position 25, scored far above every other width (−0.37 per letter at the search stage, against −0.99 to −1.43). The order, as the 0-based grid column sent k-th:

`3 0 6 18 1 7 10 17 11 4 13 16 12 19 21 14 22 2 5 8 9 15 20`

**No. 745.** Width 20, with lost groups at positions 480 and 550, scored −0.39, against −0.96 to −1.35 at other widths. 27 of 30 restarts reached the same order:

`8 16 13 5 14 18 4 9 11 1 10 15 17 3 6 7 12 19 0 2`

Both grids are filled raggedly: the first (cells mod width) columns are one row longer.

**Controls** (`check.py`, on the final transcriptions):

| | score | 1,000 random orders | 1,000 shuffled texts |
|---|---|---|---|
| no. 726 | −0.470 | mean −1.990, sd 0.088, best −1.650 (z = 17.4) | best −1.670 |
| no. 745 | −0.391 | mean −1.912, sd 0.086, best −1.648 (z = 17.7) | best −1.681 |

No random order or shuffled text comes near either message. The solver run on letter-shuffled texts finds nothing better than −1.25 at the right widths.

**Where the errors fall.** The letters that need correction are spread evenly over the grid columns and rows, so they are not the trace of a wrong column order.

# 4. Readings

Word division, capitals and punctuation are editorial. *x* in the received text marks names and is left out below. [ ] marks a corrected or restored word, and […] an unread stretch. The SALAMBO texts write ж as *j*, ь as *q*, ю as *w* and й as *i*. Both received texts in full, with the letters on which the two transcriptions disagree, are in the data (`decryption_726.txt`, `decryption_745.txt`).

## No. 726, 13 December 1920

> [В?] Реввоенсовет […] [от] [Черняка]. [Сотрудник] [Гросс] по его [словам] наладил [апарат] и [хотел] бы в ближайшие дни отправиться в Польшу. [Просим] [предоставить] его распоряжению тридцать тысяч герммарок. Стп. Телеграфируйте срочно, находите ли возможным выдачу. Стоп. Гросса у нас видел [случайно] [приехавший] недавно [из] [Москвы] Ванини и был [удивлён], [что] [Гроссу] дан мандат [Реввоенсоветом]. Он [считает] его не совсем [заслуживающим] доверия. [Стп.] [Наведите] [справки] и [телеграфируйте] через [Наркоминодел]. [Абзац.] Вчера [явился] [ко] мне сотрудник, [называющий] себя […]; он же «Ком», с действительным [паролем]. [Стп.] Он нам до сих пор не сигнализирован. [Сообщите], в чём дело. [Черняк].

> "[To the] Revvoensovet, […], from Cherniak. The worker Gross, by his account, has set up an apparatus and would like to leave for Poland in the next few days. We ask that thirty thousand German marks be put at his disposal. Stop. Telegraph urgently whether you find the payment possible. Stop. Gross was seen here by chance by Vanini, who arrived recently from Moscow and was surprised that Gross had been given a mandate by the Revvoensovet. He considers him not fully deserving of trust. Stop. Make enquiries and telegraph via the Narkomindel. Paragraph. Yesterday a worker came to me calling himself […]; he is also 'Kom', with a valid password. Stop. He has not been announced to us so far. Tell us what this is about. Cherniak."

**Count** (`words_726.tsv`): **96 words**. **61 as received (63.5%), 32 corrected, 3 unread** (14 letters). The unread stretches are:

- the lost letter before *revvoensovet*;
- the addressee *skipeku* (seven letters, probably a name in the dative);
- the visitor's name *bre[b/h]ep* (perhaps Brener).

Points to note:

- *naladil aparat i hotel* rests on grammar and context. The letter model does not prefer it; take it as probable, not certain.
- *Narkominodel* stands for Narkomindel. One letter (i for e) is written plainly on the sheet.
- The five letters of the lost group cannot be recovered from the sheet.

## No. 745, 15 December 1920

> [Наркомпочтель], [Любовичу]. [Сообщите] [немедленно], почему не [было] [слышно] «MHK» в [условленное] [время] от восемнадцатого до [двадцать] первого. Стоп. [Радиоприборы] невероятно […] требуется [аванс] [в] пятьдесят [процентов]. Стоп. Во [что] бы то [ни] [стало] необходимо [наладить] [собственное] [производство]. Стоп. [Нажимайте] на [производство] [ламп] [большой] [мощности]. Стоп. [Сколько] бы не дали [премиальных], это будет всё же дешевле, [чем] покупать здесь. [Возможность] строить [собственными] силами есть. [Стоп.] У «Сименса» имеется новый [печатающий] [скородействующий] аппарат […] заказать пару. [Стоп.] [Привезу] с собой [чертежи]. [Стоп.] [Посетил] заводы. [Большие] [надежды] [местными] фирмами [возлагаются] на [Россию]. [Николаев].

> "Narkompochtel, to Liubovich. Report at once why 'MHK' was not heard at the agreed time, from the eighteenth to the twenty-first. Stop. Radio equipment is incredibly […] an advance of fifty per cent is required. Stop. At any cost we must set up our own production. Stop. Press on with the production of high-power valves. Stop. Whatever bonuses are paid, it will still be cheaper than buying here. We have the means to build with our own resources. Stop. Siemens has a new high-speed printing apparatus; […] order a pair. Stop. I will bring the drawings with me. Stop. Visited the factories. Local firms place great hopes on Russia. Nikolaev."

**Count** (`words_745.tsv`): **89 words**. **43 as received (48.3%), 43 corrected, 3 unread** (30 letters). The unread stretches are:

- *mhk*: all three letters are clear on the sheet; probably a call sign;
- 19 letters after *neveroiatno*. The best fit is *dorogi stp pri zakazah* ("dear; stop; for orders"), with six changes; it is not counted;
- *zapduiaw* before *zakazatq paru*: eight letters, all clearly written; unresolved.

Points to note:

- *vo chto by to ni stalo* needs two adjacent letters read in reverse order (*nsi* for *nis*).
- *bolqshie nadejdy mestnymi* needs five single-letter changes and fills two lost letters.

# 5. Re-inspection of the sheet, and the counting rule

**Counting rule.** A word counts as **received** if every letter of it is given by transcription A or by transcription B. Otherwise it is **corrected** (letters changed, or lost letters filled) or **unread**. Telegraphic words (*stop*, *stp*, *abzac*) count as words. The markers *x* do not.

**Letters settled on the sheet.** After the first count, disputed letters were looked at again on the scan.

- *No. 726, p. 41.* The six-stroke group read "aesaiv" by A and "alsair" by B is **psaiv**. That one group gives five words their correct letters: *prosim*, *rasporiajeniw*, *tysiach*, *telegrafiruite* and *li vozmojnym*.
- *No. 726.* Eight letters are written so that they support the wanted reading, and they count as received:
  - five unlooped *c* read as *e*;
  - one undotted minim read as *c*;
  - two where the operator's repeat of the group shows the wanted letter (*ixsld*, *msnno*).
- *No. 745.* In this hand a straight descender is **q** and a looped one **g**. Groups read with *g* by both transcriptions are *qaqhs*, *qolde*, *qoqsr* and *eqomi*. This gives *bolqshoi*, *zdesq*, *estq*, *zakazatq* and *pokupatq*.
- *Errors on the sheet.* In no. 726, 23 of the corrected letters are clearly written as transcribed. These include every *t* for *p*, every letter that should be *h*, and most *v*/*o*. They are errors of enciphering or transmission and stay corrections.

# 6. Notes

- **People.**
  - A. M. Liubovich was then a leading official of the Narkompochtel; Lenin sent him a telephone message on 17 November 1920.
  - Cherniak, Gross, Vanini, "Kom" and Nikolaev are not identified here.
  - "Revvoensovet" and the mandate suggest that Gross worked for the military side. "Naladil aparat" would then mean an organisation, not a machine; that reading is uncertain.
- **The channel.** Both texts travel as Kopp's numbered dispatches to Chicherin, although neither is Kopp's own business. Other Soviet services used the Narkomindel's cipher channel in the same way that winter.
- **The Siemens apparatus.** This is probably a high-speed printing telegraph. The message does not name a model.
- **Dates.** The "eighteenth to twenty-first" in no. 745 is earlier than the message date, so it may be of November, or of an earlier month. The text does not say.

# 7. Limits

- Each message rests on one copy, and the reading on two transcriptions of it. The re-inspection in section 5 is my own.
- Corrected words are reconstructions that fit both the letters and the context. A reader of Russian of the period should check them, the ones flagged above above all.
- The controls test the column orders and the lost-group positions as a whole; they do not prove each word.
- The identifications in section 6 come from general knowledge of the period, not from archival research. RGVA, AVPRF and the Narkompochtel files were not consulted. The printed *Dokumenty vneshnei politiki SSSR* III was not checked page by page.

# 8. Data

The data file holds:

- both transcriptions of each message and the alignment used;
- the keys (`keys.json`: width, order, lost groups, letters settled on the sheet);
- the token lists from which the word tables are built;
- the decoded texts and word tables;
- `check.py` and its output. The script recounts every number in this paper. It needs a clone of CypherSolver only to rebuild the letter model (`build_model.py`).

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 6, PDF pp. 41–43 and 55–56, <https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=41>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entries 6724, 6645 and 11233; `targets/kopp1920` (key 90, no. 673, Craig Vander Galien; `frozen/key.json`); `targets/kopp1920no764` and other 1919–21 targets; `targets/stomoniakov1921/ru_wiki_corpus.txt.gz`; commit 9f16294, 27 December 2026. MIT licence.
- "Before Bourbon", *Cryptologic Quarterly* (NSA, declassified), <https://www.nsa.gov/portals/75/documents/news-features/declassified-documents/cryptologic-quarterly/Before_Bourbon.pdf>.
- B. Nowak, on Kopp's reports to Chicherin, 1920–1921, <https://rcin.org.pl/ihpan/Content/248163>.
- V. I. Lenin, telephone message to A. M. Lyubovich, 17 November 1920, *Collected Works*, <https://www.marxists.org/archive/lenin/works/1920/nov/17b.htm>.
- M. V. Prizmic, "Zakaz raspredelen mezhdu krupneishimi zavodami": Viktor Kopp's SALAMBO cipher radiogram no. 744 of 15 December 1920, working paper (2026), <https://doi.org/10.5281/zenodo.25675687>.
- *Dokumenty vneshnei politiki SSSR*, vol. III (Moscow, 1959).
