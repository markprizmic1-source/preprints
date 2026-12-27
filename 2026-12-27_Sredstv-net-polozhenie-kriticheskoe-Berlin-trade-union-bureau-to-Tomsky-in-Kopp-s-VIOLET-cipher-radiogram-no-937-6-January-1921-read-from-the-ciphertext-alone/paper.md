---
title: "«Средств нет, положение критическое»: a report from the Berlin trade-union bureau to Tomsky in Viktor Kopp's VIOLET cipher radiogram no. 937, Berlin to Moscow, 6 January 1921, read from the ciphertext alone"
author: "Mark Vladimir Prizmic"
date: "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029 · 27 December 2026 · Working paper, version 1"
---

## Abstract

Radiogram no. 937 was sent from the Soviet mission in Berlin to Chicherin in Moscow on 6 January 1921 in the letter cipher that its heading calls VIOLET, and was taken down at the Polish station in Toruń on 7 January (Central Military Archive, Warsaw, CAW-WBH I.301.8.660, part 7, PDF pp. 3–4; CypherSolver catalogue 6707). The copy has 127 five-letter groups, exactly the 635 letters announced by the indicator 16635. A single columnar transposition of width 23 was recovered from the ciphertext alone. It is not among the 259 orders held in the CypherSolver repository. The order turns the copy into Russian text in the Latin transliteration of the Berlin–Moscow traffic. Against 1,000 shuffled orders, its letter-model score stands 21.8 standard deviations above the mean, and none of the shuffles comes near it. Of 79 counted words, 45 come letter-perfect from the key (57.0%). With the copyist's look-alike letters corrected, 76 are read (96.2%), and 3 remain unread. The message is a report addressed "Коминтерн Томскому", signed Беленький(?). It says the trade-union bureau in Berlin has been finally formed with Brandler and Heckert, a party commission for union work set up, and a bulletin and paper begun. A campaign is opened for taking part in the Moscow congress. There is no money and the situation is critical, so money should be sent at once, in advance, by courier. To my knowledge this is the first reading of this message. The paper, transcription, key and a script that recounts every number are published with it.

## 1. Source

- **Archive.** Centralne Archiwum Wojskowe, Wojskowe Biuro Historyczne, Warsaw: I.301.8.660, part 7 (Polish High Command, Division II, radio intercepts), PDF pp. 3–4, foliated 843–844.
- **Form.** Two "Radjotelegram" forms of the Toruń station, received 7 January 1921 and written out by hand. The heading reads: "nr 49 berlin w 145 – tschitscherin moskau – funkspruch nummer 937 vom 6 januar 1921 violet adin schest[…] piat stop". The text ends "… 16635 – Kopp ar – 20,54".
- **Catalogue.** CypherSolver 6707 ("Soviet cipher radiogram no. 937, Berlin to Moscow, 6 January 1921"), listed as open.
- **Transcription.** I made it from the scan. It has 127 groups and 635 letters, with one letter unread (group 11). One overwritten letter (group 92, first letter, read o) was checked again at full size. The page images are not reproduced here.

## 2. System and key

The SALAMBO, VIOLET and RAION radiograms of 1920–21 are single columnar transpositions of Russian written in Latin letters, with the length given in the indicator. That is established for this traffic by the decrypted messages in CypherSolver (targets `violet1920`, `violet1920no882`, `violet1921no947`, `violet1921no953`, `kopp1920*`, `salambo1920*`). Earlier VIOLET orders are different for each message (CypherSolver widths 17, 18, 24, 25, 27, 28).

- **Bank test.** None of the 259 column orders that I harvested from the CypherSolver repository reads no. 937.
- **Search.** A simulated-annealing search over column orders at widths 21–25, scored with a four-letter model, found the same width-23 order in 4 of 12 runs (score +0.369 per letter). No other width rose above −0.63. Shuffling the letters of the copy and searching again at width 23 gave −0.69 to −0.71 in three runs.
- **Control.** The key scores +0.369 per letter. 1,000 random orders of the same width give a mean of −1.251 (sd 0.074, best −1.008): z = 21.8.

The key (zero-based plaintext column filled by each successive block of the wire) is:
12 1 11 13 16 2 22 3 21 5 6 7 9 14 17 18 0 10 4 20 8 15 19.

The plaintext is written in 28 rows of 23 letters, the last row of 14. The letter model is trained on the published CypherSolver decryptions of this traffic and on the repository's frozen Russian Wikipedia sample. The paper's own text was not used to build it.

## 3. Text

Telegraphic `x` separates names and words; `w` stands for ю and `q` for ь; `stp` = stop. Brackets mark letters or words supplied. A query marks a reading I am not sure of; [?] marks a word not read.

> **Коминтерн — Томскому.** Бюро окончательно оформлено [в] составе Руша(?), Брандлера, Гекерта. Кроме того, образована при [?] партийная комиссия для работы [в] союзах; приступает [к] изданию неофициального бюллетеня и партийно-профессиональной газеты. Открываем кампанию среди союзов за участие [в] московском конгрессе. Смету высылаю; средств нет, положение критическое. Предлагаю немедленно авансом выслать деньги непосредственно курьером. [?] Остаюсь в Берлине в ожидании дальнейших указаний и оформления работы бюро. Грелельская(?), Трофимов выезжают в Россию. Дарагона активно участвовал [в] лондонском конгрессе и [?] итальянской организации. Регулярно высылайте бюро всю прессу, особенно профессиональную. **Беленький.**

*English.* Comintern, for Tomsky. The bureau has finally been formed, consisting of Rush(?), Brandler and Heckert. A party commission for work in the unions has also been set up at [?]. It is starting to publish an unofficial bulletin and a party–trade-union newspaper. We are opening a campaign among the unions for taking part in the Moscow congress. I am sending the estimate; there are no funds, the situation is critical. I propose that money be sent at once, in advance, directly by courier. [?] I remain in Berlin awaiting further instructions and the setting-up of the bureau's work. Grelelskaya(?) and Trofimov are leaving for Russia. Daragona took an active part in the London congress and [?] of the Italian organisation. Send the bureau all the press regularly, especially the trade-union press. Belenky.

The "Moscow congress" fits the founding congress of the Red International of Labour Unions, which was being organised for 1921. Tomsky headed the Soviet trade unions. The names Rush(?), Grelelskaya(?) and Daragona are given as received.

## 4. Count

The count is made by `check.py` from `transcription.txt`, `key.json` and the word division in `seg937.txt`. The protocol tokens `x` and `stp` are not counted.

| | words | share |
|---|---|---|
| letter-perfect from the key | 45 | 57.0% |
| read with look-alike letters corrected | 31 | |
| **read in all** | **76** | **96.2%** |
| not read | 3 | 3.8% |
| **total** | **79** | |

Forty letters of 635 are changed. Nearly all are pairs that this hand writes alike: o/v (as in *oysylaite* for *vysylaite*), n/m/u, e/c and e/z. The full list, word by word, is in `words_937.tsv`.

Three words remain unread: a five-letter group after "при" (perhaps ЦК), a three-letter group after "курьером", and a six-letter word before "итальянской организации".

## 5. Prior work and limits

**Prior work.** On 27 December 2026 (03:47 UTC) I checked the following:

- a fresh clone of the CypherSolver repository (commit 9f1629461);
- its issues and pull requests;
- D. Oranchak's misc-crypto-mysteries repository, and the repositories of other solvers of this traffic;
- the AI Decipherment Register;
- Zenodo, and a web search.

None of these holds a reading of no. 937. V. L. Chernoperov's article on the relations between the Foreign Commissariat and the Comintern in Germany in 1920–21 does not mention it.

**Not checked.** Printed collections of Profintern and Comintern documents (for example M. Taber, ed., *The Founding of the Red Trade Union International*, Leiden: Brill, 2024) and the Moscow archives (RGASPI). A clear text of the message may exist there.

**Limits.** The reading rests on one handwritten copy. Corrected letters are corrections of the copy, not of the cipher, and a second reception could change some of them. The order is new as far as the CypherSolver repository goes. I have not compared it with keys published elsewhere.

## Acknowledgements and data

- The archival pages were identified and catalogued by Daniel Bourdeau's CypherSolver survey.
- The letter model uses decryptions published in the CypherSolver repository by its contributors, and its frozen Russian Wikipedia sample (CC BY-SA 4.0).
- Data files: transcription.txt, key.json, decryption.txt, seg937.txt, words_937.tsv, an.c (search), search_real.txt and search_shuffled.txt, lm.py (rebuilds the letter model from a CypherSolver clone), check.py and check_output.txt.
