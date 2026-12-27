---
title: "\"Ne ostanovitsia pered krainimi repressiiami\": A. Eiduk's SALAMBO cipher radiogram no. 717 from Berlin, 10 December 1920, on the Hungarian officer hostages. A first decipherment, with the key-68 column order recovered from the ciphertext alone (CAW-WBH I.301.8.660/5, pp. 90–91; CypherSolver catalogue 6634)"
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

On 10 December 1920 the Soviet mission in Berlin sent Moscow a SALAMBO cipher radiogram numbered 717, addressed to Chicherin and signed "A. Eiduk". Aleksandr Eiduk was then in Berlin as head of the Soviet evacuation administration. Polish radio intelligence took the message down at Toruń, and its only known copy is in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 5, PDF pp. 90–91). It has not been read before. This paper gives the first decipherment.

No. 717 is the second half of Eiduk's no. 716, which Jacob Houtrouw deciphered in December 2026 (CypherSolver catalogue 12115, issue #3759). Eiduk reports that he has stressed that the ten Hungarian officers held by Moscow as hostages include "Horthy's nephew and a certain Count Károlyi". He has telegraphed this to Fridtjof Nansen and to the Hungarian representative with whom he had negotiated. He proposes that Moscow choose, from the thousand Hungarian officers it holds, "the same number of 'non-noble' origin", because this would show that "the Soviet Republic will not stop at the most extreme reprisals". He ends with a supply order for TsUS and his return to Moscow.

The cipher is a single ragged columnar transposition of Russian in Latin letters. The closing indicator 68752 gives key 68 and 752 cells. No key-68 order was known, so the order (width 24) was recovered here from the ciphertext alone, with a letter model built only from Russian Wikipedia. The same order, applied unchanged, also reads Kopp's no. 696 of 9 December (catalogue 6637), which is published in a companion paper.

**Of 129 words, 59 are read letter for letter from the intercept (45.7%), and 88 (68.2%) once letters this clerk writes alike are allowed (n/u, g/q, r/z, r/v, e/c).** The other 41 words are read with corrections of reception errors. No word is left unread. Under the order the text scores 0.351 on the letter model; none of 1,000 random orders (best −0.328) and none of 1,000 letter-shuffled tapes (best −0.321) comes near (z = 29.7 and 31.4).

# 1. The copy

The radiogram fills the lower half of PDF p. 90 and eight lines of p. 91: pencil "Radjotelegram" forms of the Toruń radio station, numbered 5713 in blue.

- **Heading (p. 90):** "berlin nr 163 w 167 11/12 tschitscherin moskau funkspruch nummer 717 vom 10 dezember 1920 salambo schest vosem sem piat dva". The spoken indicator *shest vosem sem piat dva* is 68752.
- **Body:** 151 groups, 752 signs, matching the 752 cells of the indicator. The last group has two letters (*uk*). Where the clerk wrote a four-letter group, the transcription marks the lost letter with `?` at the place that scores best; where he wrote six, the extra letter is dropped (notes in `717_transcription.txt` and `words.tsv`).
- **Closing (p. 91, line 8):** "uk 68752. kopp. ar ss." The next message on the sheet is Berlin no. 164 (Toruń 5714).
- Just above the heading on p. 90 is the end of no. 716 ("… k 95766. – kopp. ar ss."), the message Houtrouw read.

**Transcription.** `717_transcription.txt` gives the groups line by line. The scan was read twice, independently, and the two readings were collated letter by letter. Where they differ on a stroke this clerk writes in two ways, the reading that gives Russian under the order was taken. A third reader then checked on the scan every letter that the reading corrects (section 5). Three cells could not be read (`?`). No image is reproduced here.

# 2. Earlier work

- **No. 716.** Jacob Houtrouw deciphered no. 716 (CypherSolver catalogue 12115, key 95, indicator 95766) from the ciphertext alone and posted it in CypherSolver issue #3759 (closed 25 December 2026). His text deals with the thousand Hungarian officers and the ten singled out among them. It ends "prod. sled." ("continued"), and the issue points to no. 717 as the possible continuation, adding that he had not looked at it. No. 717 opens *prod nomera semq odin shestq x eiduka*, "continuation of no. 716, Eiduk's", so it is that continuation. Its wording follows his closely in places: his *tysiachi chelovek vengerskih oficerov* and *ia rezko podcherknul* recur in 717 as *iz chisla tysiachi chelovek vengerskih oficerov* and *ia esce podcherknul*.
- **This message.** CypherSolver lists catalogue 6634 as open. No reading of no. 717, and no reservation of it, was found in any of the following (27 December 2026, last at about 05:00 UTC):
  - CypherSolver (commit 9f1629461): its files, its key files (283 column orders, none of key 68 width 24), issues and pull requests;
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, OrjanLax345/computational-philology-cryptanalysis, y22t19053, JOPPA5, KubaFracek and D. Oranchak's misc-crypto-mysteries;
  - the HCPortal AI Decipherment Register, Zenodo and web searches in English and Russian.
- **Second copy.** None was found. CypherSolver's survey of all eight parts of I.301.8.660 lists no other reception of nos. 716 or 717.
- **Print.** The text is not in *Dokumenty vneshnei politiki SSSR* III (1959), whose documents for 2–20 December 1920 contain nothing by Eiduk or Kopp. A. Nowak's study of Kopp's reports (2025) cites none of these telegrams. Not searched: *Soviet–German Relations* II and S. Chernoperov's monograph on Kopp.

# 3. The order

SALAMBO writes the Russian text in Latin letters row by row into a grid, here of 24 columns, and sends it column by column in the order of the key. With 752 cells, the first 8 columns hold 32 letters and the other 16 hold 31. To decipher, the received tape is cut into columns of those lengths in the sending order, and each column is put back at its place.

The order (`key68.json`, plain column in sending order) is

`1 18 6 4 11 15 20 12 22 0 13 14 10 5 9 21 17 23 7 2 3 8 16 19`

**How it was found.** Simulated annealing over column orders (`sa.c`), scored by a letter four-gram model built only from the Russian Wikipedia corpus distributed with CypherSolver (143,168 letters, transliterated as in the telegrams; r and v merged, because this hand writes them alike). The search sees only the ciphertext. At width 24 it returns exactly this order in 2 of 2 random restarts, at 0.351 per letter. At every other width from 20 to 28 the best runs stay between −0.21 and −0.12 (`anneal.sh`, `anneal_output.txt`). In earlier runs the same model refound the order in 6 of 6 restarts.

**An independent test.** Kopp's no. 696 of 9 December has the indicator 68226 (key 68, 226 cells). Its 222 received letters are too few for the search to find the order by themselves, but under the key-68 order, applied unchanged, they read as Russian at z = 15.8 against 1,000 random orders (companion paper).

# 4. Controls

All numbers are recounted by `check.py`. The score is the mean log probability per letter under the Wikipedia model, relative to letter frequencies; unknown cells are skipped as predicted letters.

| Text | Score |
|---|---|
| No. 717 under the key-68 order | **0.351** |
| 1,000 random width-24 orders | mean −0.402, sd 0.025, best −0.328 |
| 1,000 letter-shuffled tapes, same order | mean −0.407, best −0.321 |

The real text stands 29.7 standard deviations above the random orders and 31.4 above the shuffled tapes. These controls test the order as a whole, not any single correction in the reading.

# 5. The text

Read, in the telegram's transliteration (word division editorial; *x* is the telegram's separator; q = soft sign, w = ю, h = х, c = ц, j = ж, y = ы):

> prod nomera semq odin shestq x eiduka x ia esce podcherknul chto sredi etih desiati chelovek nahoditsia plemiannik x horti x i nekii graf x karoli x segodnia ia daw telegrammu ob etom professoru x nansenu x i predstavitelw vengerskogo pravitelqstva s kotorym ia v svoe vremia vel peregovory stp a potomu ia schitaw nujnym esli pervaia partiia iz x vengrii x uje pribyla v x rossiw x vse taki iz chisla tysiachi chelovek vengerskih oficerov vybratq takoe je chislo kavychki neznatnogo kavychki proishojdenia i polagaw chto eta mera ne tolqko ne povredit vengerskim narodnym komissaram a naprotiv ona ukajet chto x sovetskaia x respublika x v dannom sluchae ne ostanovitsia pered krainimi repressiiami stp segodnia vozvratilisq moi agenty iz poezdki po x vostochnoi x prusii x i ia esli poluchatsia na dniah denqgi dlia oplaty sdelannogo mnow zakaza dlia x cusa x nemedlenno vyedu v x moskvu x x a x eiduk x

In Russian (punctuation and capitals editorial):

> Прод. номера 716 Эйдука. Я ещё подчеркнул, что среди этих десяти человек находится племянник Хорти и некий граф Кароли. Сегодня я даю телеграмму об этом профессору Нансену и представителю венгерского правительства, с которым я в своё время вёл переговоры. А потому я считаю нужным, если первая партия из Венгрии уже прибыла в Россию, всё-таки из числа тысячи человек венгерских офицеров выбрать такое же число «незнатного» происхождения, и полагаю, что эта мера не только не повредит венгерским народным комиссарам, а напротив, она укажет, что Советская республика в данном случае не остановится перед крайними репрессиями. Сегодня возвратились мои агенты из поездки по Восточной Пруссии, и я, если получатся на днях деньги для оплаты сделанного мною заказа для ЦУСа, немедленно выеду в Москву. А. Эйдук.

> "Continuation of Eiduk's no. 716. I further stressed that among these ten persons are Horthy's nephew and a certain Count Károlyi. Today I am telegraphing about this to Professor Nansen and to the representative of the Hungarian government with whom I conducted negotiations at the time. And so I consider it necessary, if the first party from Hungary has already reached Russia, all the same to choose from among the thousand Hungarian officers the same number of 'non-noble' origin, and I believe that this measure will not only do no harm to the Hungarian people's commissars but, on the contrary, will show that the Soviet Republic will not stop, in this case, at the most extreme reprisals. Today my agents returned from a trip through East Prussia, and if the money to pay for the order I placed for TsUS comes through in the next few days, I shall leave for Moscow at once. A. Eiduk."

**Count** (`words.tsv`; the separator *x* is not counted): **129 words**: 59 exact (45.7%); 29 more differ from the received letters only in shapes this clerk writes alike, giving 88 (68.2%); 41 are corrected; none unread. Of the 724 received letters inside words, 677 (93.5%) stand in the reading unchanged or as a look-alike.

**The corrections.** Most corrected words carry one wrong letter (e.g. *chislo* for received *shislo*, *komissaram* for *kouissaram*, *pered* for *pereg*, *agenty* for *adenty*). A third reader checked every corrected letter on the scan: most stand on the sheet as transcribed, so they are slips of reception or copying, not of reading. They cannot be confirmed letter by letter without a second copy.

**Readings that rest on judgement.** These are the readings most open to doubt:

- *neznatnogo* ("non-noble", received *vezeatnogo*, two corrections). It is the only Russian word of that length that fits; the quotation marks are the telegram's own (*kavychki*). In context Moscow would hold back the notable officers as hostages and choose others; *znatnogo* ("noble") has 8 letters and does not fit the 10 cells. A historian's judgement is needed.
- *plemiannik x horti* ("Horthy's nephew", received *plemialnik x hevte*) and *nekii graf x karoli* (received *lekii*). Chicherin's note of 6 August 1920 (*DVP* III, doc. 41) names the ten hostages; they include a Major Árpád Károlyi, but no relative of Horthy and no Count Károlyi (the only count is Bálint Széchényi). So these are Eiduk's words, not facts; the letters fit them well.
- *ona ukajet* ("it [the measure] will show", received *o?i ukajvt*), rather than *oni ukajut*: same number of corrections, but it gives the clause its subject, *eta mera*.
- *cusa*: ЦУС, the Red Army's Central Supply Administration (received *eusa*, e/c look-alike).
- The sender is Eiduk: the text ends *a x eiduk*, although the closing service line reads "kopp".

**Context.** Chicherin's note of 6 August 1920 said that about a thousand Hungarian officers would be put in camps in Soviet Russia, and named ten of them as hostages for the people's commissars of the Hungarian Soviet Republic on trial in Budapest. Nos. 716 and 717 show Eiduk using the hostages and Nansen's repatriation channel in December 1920, while that trial was under way. The Hungarian minister in Berlin at the time was Dr. Emich; he is probably the "representative of the Hungarian government". The exchange treaty of 28 July 1921 later handed the commissars over to Soviet Russia.

# 6. Limits

- **One copy.** The 41 corrected words cannot be checked against another reception.
- **The model.** The controls use a model built from modern Russian Wikipedia; they show that the order reads, not that each word is right.
- **Judgement readings.** *neznatnogo*, *horti*, *karoli*, *ona ukajet* and *cusa* are the readings most open to revision by a Russian historian.

# Data and acknowledgements

Data (`Prizmic_2026_Eiduk_SALAMBO_radiogram_717_10_December_1920_6634_data_v1.zip`): `717_transcription.txt`, `key68.json`, `717_reading.txt`, `words.tsv`, `check.py`, `check_output.txt`, `sa.c`, `anneal.sh`, `anneal_output.txt`, and the files of the companion paper (nos. 694 and 696), which `check.py` recounts as well. `check.py` needs numpy and a clone of the CypherSolver repository for the Wikipedia corpus.

I thank Jacob Houtrouw for his reading of no. 716, which gives this message its context and confirmed several of its readings, and Dan Bourdeau and the CypherSolver contributors for the catalogue, the corpus and the key files. The scan is from the Wojskowe Biuro Historyczne (CAW, Warsaw), as archived by the Internet Archive.

**Sources.** CAW-WBH I.301.8.660, part 5, PDF pp. 90–91 (https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=90). CypherSolver, https://github.com/dbourdeau/cyphersolver (catalogue 6634 and 12115; issue #3759). *Dokumenty vneshnei politiki SSSR*, vol. III (Moscow, 1959), doc. 41. *Papers and Documents Relating to the Foreign Relations of Hungary*, vol. I (Budapest, 1939), doc. 845. A. Nowak, "The Road to Rapallo … Kopp's Reports for Chicherin", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* (2025), DOI 10.12775/SDR.2025.EN9.04.
