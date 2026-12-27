---
title: "\"Zaderjka dezorganizuet rabotu\": Viktor Kopp's SALAMBO cipher radiograms nos. 694 and 696 of 9 December 1920, asking Moscow for marks for the Berlin purchases. First decipherments (CAW-WBH I.301.8.660/5, pp. 96–98; CypherSolver catalogue 6636 and 6637)"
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

On 9 December 1920 Viktor Kopp, the Soviet representative in Berlin, sent Moscow two SALAMBO cipher radiograms about money, nos. 694 and 696. Polish radio intelligence took both down at Toruń; the only known copies are in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 5, PDF pp. 96–98). Neither has been read before. This paper gives their first decipherment.

**No. 694** continues no. 693 (catalogue 6635). Kopp totals his needs: 20 million marks for various orders and old obligations, 112 million in all, and 172 million required at once; of 50 million transferred but not yet received, 90 million must cover A. Eiduk's purchases. He asks for an urgent remittance: "delay will disorganise the work and put me in a critical position". **No. 696** is addressed to Lezhava, with a copy to Salomon: the promised 50 million marks have still not arrived; Kopp asks for a telegraphic transfer of at least part of the sum, as "today's payments exceed the cash in hand by three million".

Both are single ragged columnar transpositions of Russian in Latin letters. **No. 694** (indicator 10484: key 10, 484 cells) is read with CypherSolver's key-10 order of width 24, fitted on Kopp's no. 772 of 17 December, applied unchanged. **No. 696** (indicator 68226: key 68, 226 cells) is read with the key-68 order of width 24, recovered from the ciphertext of Eiduk's no. 717 in the companion paper, applied unchanged.

**No. 694: of 78 words, 57 are read letter for letter (73.1%), 65 (83.3%) allowing letters this clerk writes alike; no. 696: of 34 words, 22 exact (64.7%), 24 (70.6%).** The remaining words are read with corrections of reception errors; none is left unread. Neither order was fitted to these messages. Against 1,000 random orders each, the texts stand at z = 25.5 (no. 694) and 15.8 (no. 696); no random order reaches either.

# 1. The copies

Both are on pencil "Radjotelegram" forms of the Toruń station, received from Poznań ("z poz do msp").

**No. 694** (Toruń 5062):

- **Heading (p. 96, lower half):** "nr 149 berlin w 115 10/12 tschitscherin moscou – funkspruch nr 694 vom 9 dezember 1920 salambo odin nul tschetyre vosem tschetyre stop" (indicator 10484). Above it on the same page is the end of no. 693, closing "21866 – kopp ar".
- **Body:** 97 groups, 484 signs (pp. 96–98); one four-letter group (*essm*), whose lost letter is marked `?` at its start, and a final group written *tasse*, read *tase* (the clerk doubled the s).
- **Closing (p. 98, line 1):** "tasse 10484 – kopp ar".

**No. 696** (Toruń 5063):

- **Heading (p. 98):** "nr 142 berlin w 64 10/12 tschitscherin moscou funkspruch no 696 vom 9 dezember 1920 salambo schest vosem dva schest stop" (indicator 68226).
- **Body:** 45 groups, 222 signs, the last word written "no".
- **Closing:** "no 68226 – kopp ar". The tape is 4 cells short of the 226 the indicator gives; the lost cells are taken at its end.

**Transcription.** `694_transcription.txt` and `696_transcription.txt` give the groups line by line. Each scan was read twice, independently; the readings were collated letter by letter, keeping where they differ on a stroke this clerk writes in two ways the reading that gives Russian under the order. A third reader checked on the scan every letter the reading corrects. One cell of no. 694 could not be read. No image is reproduced here.

# 2. Earlier work

- **The key-10 order.** CypherSolver's edition of Kopp's nos. 771 and 772 of 17 December 1920 (`targets/kopp1920/supplement-771-772`, data file `772.key`) gives a width-24 order for no. 772, indicator 10264 (key 10). The order was fitted by Andrew Beling's research team; the edition calls it provisional, because its score on no. 772 fell short of the preset threshold. Applied unchanged to no. 694, which bears key 10, it reads at z = 25.5. This independently confirms that order. `key10.json` is its inverse, in this paper's convention, and `check.py` checks it against the CypherSolver file.
- **The key-68 order** is from the companion paper on Eiduk's no. 717 (catalogue 6634), where it is recovered from that ciphertext alone. The 222 received letters of no. 696 are too few to find the order by themselves; under it they read at z = 15.8, which is an independent test of it.
- **No. 693.** No. 694 opens *prod nomera shest deviatq tri*, "continuation of no. 693" (catalogue 6635, key 21, indicator 21866). No. 693 is not read; only part of its text was found in part 5 of the Warsaw file.
- **These messages.** CypherSolver lists catalogue 6636 and 6637 as open. No reading or reservation of either was found in any of the following (27 December 2026, last at about 05:00 UTC):
  - CypherSolver (commit 9f1629461): files, issues and pull requests;
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, OrjanLax345/computational-philology-cryptanalysis, y22t19053, JOPPA5, KubaFracek and D. Oranchak's misc-crypto-mysteries;
  - the HCPortal AI Decipherment Register, Zenodo and web searches in English and Russian.
- **Second copy.** None was found. CypherSolver's survey of I.301.8.660 lists no other reception of nos. 693, 694 or 696.
- **Print.** The texts are not in *Dokumenty vneshnei politiki SSSR* III (1959; nothing by Kopp for 2–20 December 1920) and are not cited by A. Nowak (2025). Not searched: *Soviet–German Relations* II and S. Chernoperov's monograph on Kopp.

# 3. The frame and the orders

SALAMBO writes the text row by row into a grid of W columns and sends it column by column in the key's order; the first (N mod W) columns are one cell longer. To decipher, the tape is cut into columns of those lengths in sending order and each is put back at its place. Plain column in sending order:

- key 10 (no. 694, 484 cells = 20 rows of 24 + 4): `9 17 18 0 1 14 13 8 21 23 4 22 15 5 19 10 11 16 2 6 7 12 20 3`
- key 68 (no. 696, 226 cells = 9 rows of 24 + 10): `1 18 6 4 11 15 20 12 22 0 13 14 10 5 9 21 17 23 7 2 3 8 16 19`

# 4. Controls

All numbers are recounted by `check.py`. The score is the mean log probability per letter under a four-gram model built only from the Russian Wikipedia corpus distributed with CypherSolver (143,168 letters, transliterated as in the telegrams; r and v merged), relative to letter frequencies.

| Text | No. 694 (key 10) | No. 696 (key 68) |
|---|---|---|
| Real order | **0.432** | **0.267** |
| 1,000 random width-24 orders: mean (sd) | −0.407 (0.033) | −0.421 (0.043) |
| best of the 1,000 | −0.289 | −0.271 |
| 1,000 letter-shuffled tapes, best | −0.315 | −0.267 |
| z against random orders | 25.5 | 15.8 |

Neither order was fitted on these messages, so the controls test a prediction made in advance. They test the order as a whole, not any single correction.

# 5. The texts

Transliteration as in the telegrams (word division editorial; *x* is the separator; q = soft sign, w = ю, h = х, c = ц, j = ж, y = ы).

**No. 694:**

> prod nomera shest deviatq tri stop raznye zakazy i plateji po prejnim obiazatelstvam dvadcatq millionov marok stop itogo sto dvenadcatq millionov marok stop a vsego trebuetsia nemedlenno sto semqdesiat dva milliona marok stop iz perevedennyh no ne poluchennyh esce piatidesiati millionov marok doljny bytq pokryty devianosto millionov na pokupki x eiduka x stop proshu rasporiaditqsia v samom srochnom poriadke o vysylke mne summy dostatochnoi dlia pokrytia prejnih i novyh obiazatelstv stop zaderjka dezorganizuet rabotu i postavit menia v kriticheskoe polojenie

> Прод. номера 693. Разные заказы и платежи по прежним обязательствам — двадцать миллионов марок. Итого сто двенадцать миллионов марок. А всего требуется немедленно сто семьдесят два миллиона марок. Из переведённых, но не полученных ещё пятидесяти миллионов марок должны быть покрыты девяносто миллионов на покупки Эйдука. Прошу распорядиться в самом срочном порядке о высылке мне суммы, достаточной для покрытия прежних и новых обязательств. Задержка дезорганизует работу и поставит меня в критическое положение.

> "Continuation of no. 693. Various orders and payments on earlier obligations: twenty million marks. Total: one hundred and twelve million marks. In all, one hundred and seventy-two million marks are needed at once. From the fifty million marks transferred but not yet received, ninety million for Eiduk's purchases must be covered. Please arrange with the utmost urgency for a sum to be sent to me sufficient to cover the earlier and the new obligations. Delay will disorganise the work and put me in a critical position."

**No. 696:**

> x lejave x kopie peredana x salomon x x obescannye piatqdesiat millionov marok esce ne pribyli stp proshu telegrafnogo perevoda hotia by chasti summy v vidu otchaiannogo polojenia stp segodniashnie dnevnye plateji prevyshawt na tri milliona nalichnostq kassy x kopp

> Лежаве, копия передана Саломону. Обещанные пятьдесят миллионов марок ещё не прибыли. Прошу телеграфного перевода хотя бы части суммы ввиду отчаянного положения. Сегодняшние дневные платежи превышают на три миллиона наличность кассы. Копп.

> "To Lezhava; copy handed to Salomon. The promised fifty million marks have still not arrived. I ask for a telegraphic transfer of at least part of the sum, in view of the desperate position. Today's payments for the day exceed the cash in hand by three million. Kopp."

**Counts** (`words.tsv`; *x* not counted):

| | Words | Exact | + look-alikes | Corrected | Unread | Received letters kept |
|---|---|---|---|---|---|---|
| No. 694 | 78 | 57 (73.1%) | 65 (83.3%) | 13 | 0 | 464 of 481 (96.5%) |
| No. 696 | 34 | 22 (64.7%) | 24 (70.6%) | 10 | 0 | 202 of 216 (93.5%) |

"Look-alikes" are letters this clerk writes alike (n/u, g/q, r/z, r/v, e/c). Corrected words carry one to three wrong letters each, e.g. *semqdesiat* for received *somqdesiot*, *pokupki* for *fokupki*, *telegrafnogo* for *tllngrafnogn*, *chasti* for *ohasti*. The third reader found most of these letters on the sheet as transcribed, so they are slips of reception or copying.

**Notes on the readings.**

- **The figures in no. 694 do not reconcile.** Twenty, 112, 172, 50 and 90 million are each fixed by their letters (*dvadcatq, sto dvenadcatq, sto semqdesiat dva, piatidesiati, devianosto*), and the passage "from the 50 million … 90 million must be covered" is clean on the grid. The difficulty is in the original, or is explained by no. 693, which carried the first part of the account. It is not emended here.
- The 50 million of no. 694 are the "promised fifty million" of no. 696, sent the same day.
- **Addressees.** *Lejave* is A. M. Lezhava, deputy people's commissar for foreign trade. *Salomon* (undeclined in the telegram) is probably G. A. Solomon of the same commissariat. *Kopie* stands as written for *kopiia*.
- *Eiduka*: A. V. Eiduk, then in Berlin, whose purchases these sums were to cover (see the companion paper).

# 6. Limits

- **One copy each.** The corrections cannot be checked against another reception.
- **The model.** The controls show that the orders read, not that each word is right.
- **No. 694 is half a message.** Its first part, no. 693, is unread, and may explain the figures.

# Data and acknowledgements

Data (`Prizmic_2026_Kopp_SALAMBO_radiograms_694_696_9_December_1920_6636_6637_data_v1.zip`): `694_transcription.txt`, `696_transcription.txt`, `key10.json`, `key68.json`, `694_reading.txt`, `696_reading.txt`, `words.tsv`, `check.py`, `check_output.txt`, and the files of the companion paper on no. 717. `check.py` needs numpy and a clone of the CypherSolver repository, for the corpus and the key-10 order.

The key-10 order is CypherSolver's, fitted by Andrew Beling's research team for Kopp's no. 772; the corpus and the catalogue are CypherSolver's as well. I thank Dan Bourdeau and the CypherSolver contributors. The scans are from the Wojskowe Biuro Historyczne (CAW, Warsaw), as archived by the Internet Archive.

**Sources.** CAW-WBH I.301.8.660, part 5, PDF pp. 96–98 (https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=96). CypherSolver, https://github.com/dbourdeau/cyphersolver (catalogue 6635–6637; `targets/kopp1920/supplement-771-772`). *Dokumenty vneshnei politiki SSSR*, vol. III (Moscow, 1959). A. Nowak, "The Road to Rapallo … Kopp's Reports for Chicherin", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* (2025), DOI 10.12775/SDR.2025.EN9.04.
