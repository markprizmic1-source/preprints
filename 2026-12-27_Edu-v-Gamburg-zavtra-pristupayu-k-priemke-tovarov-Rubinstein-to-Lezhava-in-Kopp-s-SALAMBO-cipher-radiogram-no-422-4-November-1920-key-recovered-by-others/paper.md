---
title: "«Еду в Гамбург, завтра приступаю к приёмке товаров»: Rubinstein's trade report to Lezhava in Viktor Kopp's SALAMBO cipher radiogram no. 422, Berlin to Moscow, 4 November 1920, read with a key recovered by others"
author: "Mark Vladimir Prizmic"
date: "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029 · 27 December 2026 · Working paper, version 1"
---

## Abstract

Radiogram no. 422 was sent from Berlin to the People's Commissariat for Foreign Affairs in Moscow on 4 November 1920 in the SALAMBO letter cipher. It was taken down at the Polish station in Toruń on 8 November (Central Military Archive, Warsaw, CAW-WBH I.301.8.660, part 6, PDF p. 122; CypherSolver catalogue 6865). Its spoken indicator, "dva nul dva piatdesiat", gives key 20. The column order already recovered for key 20 in the CypherSolver repository (target `kopp1920no535`) reads it unchanged, once one lost group and three lost letters are fitted. **This is therefore not a first break of the cipher or of the key.** Against 1,000 shuffled orders the key scores z = 12.2. Of 29 counted words, 9 come letter-perfect from the key (31.0%). With the copyist's look-alike letters corrected and the gaps filled, 25 are read (86.2%), and 4 stretches remain unread. The message is addressed to Lezhava and signed Rubinstein. It says the writer is leaving for Hamburg and will begin taking delivery of goods the next day, that the steamers are contracted, and asks whether transport in Petrograd is well organised and for an urgent reply. To my knowledge this is the first reading of this message.

## 1. Source

- **Archive.** Centralne Archiwum Wojskowe, Wojskowe Biuro Historyczne, Warsaw: I.301.8.660, part 6, PDF p. 122 (folio 822).
- **Form.** A Toruń "Radjotelegram" form, received 8 November 1920 at 20:55 and written out by hand. The heading reads: "berlin nr 49 … volkskommissariat des auswärtigen tschitscherin moskau – funkspruch nr 422 vom 4 november 1920 salambo dva nul dva piatdesiat stop". The close reads "… a – 2024 – Kopp ar".
- **Transcription.** I made it from the scan. It has 50 groups and 243 letters. Two letters of group 2 are not read with certainty; the group looks like *uoūm*. Group 1 is read *btoho*: the catalogue's *btobo* would not give the h of "хорошо" (§ 3). The page image is not reproduced here.

## 2. Key and length

SALAMBO indicators give the key number in their first two figures and the length in the rest (CypherSolver pull request #3206, "KKLLL key-book rule").

- **Key.** Key 20 is held in CypherSolver as a 29-column order (`targets/kopp1920no535`). Our paper on SALAMBO no. 485 (Zenodo 10.5281/zenodo.25670875) also read with it. It is applied here unchanged.
- **Length.** The copy is 8 letters short of 251. A search with one whole lost group fixed at wire position 80 tested every placement of the remaining single gaps. For 251 cells the best fit is gaps at 128, 192 and 199 (score +44.3). For the spoken 250 cells the best fit is far worse (−54.3), and its text breaks up. So the text runs to 251 cells, and the clerk's spoken count has probably lost a figure.
- **Control.** The key scores +0.176 per letter. 1,000 random orders of the same width, with the same gaps, give a mean of −1.049 (sd 0.101, best −0.751): z = 12.2.

## 3. Text

Brackets mark letters or words supplied. [?] marks a stretch not read.

> **Лежаве.** От [?]. Еду в Гамбург, завтра приступаю [к] приёмке товаров. Пароходы законтрактованы. Хорошо ли в Петрограде организован транспорт? Могу [?] туда направить то [?] количество. Прошу срочного ответа. **Рубинштейн.** [?] ноября.

*English.* For Lezhava. From [?]. I am going to Hamburg; tomorrow I begin taking delivery of the goods. The steamers are contracted. Is transport in Petrograd well organised? I can [?] send that [?] quantity there. Please reply urgently. Rubinstein. [?] November.

Andrei Lezhava was then deputy People's Commissar for Foreign Trade. A Rubinstein also writes to Lezhava about a defective-goods dispute in Kopp's SALAMBO no. 737 of 14 December 1920, which is read in CypherSolver (target `kopp1920no737`). The unread sender's stretch after "От" may be the same name (*rnbi?shnina*, "Рубинштейна" with one letter short), but it is not counted.

## 4. Count

The count is made by `check.py`. The protocol tokens `x` and `stop` are not counted.

| | words | share |
|---|---|---|
| letter-perfect from the key | 9 | 31.0% |
| read with letters corrected or gaps filled | 16 | |
| **read in all** | **25** | **86.2%** |
| not read | 4 | 13.8% |
| **total** | **29** | |

Twenty-five letters are changed or filled. Most of them are this hand's v written as o (*zaotra* for *zavtra*, *tooaroo* for *tovarov*), u/n, e/c and r/p. Five filled cells come from the gaps. The full list is in `words_422.tsv`.

## 5. Prior work and limits

**Prior work.** On 27 December 2026 (03:47 UTC) I checked the following:

- a fresh clone of the CypherSolver repository (commit 9f1629461), its issues and pull requests;
- D. Oranchak's repository and the other solvers' repositories;
- the AI Decipherment Register;
- Zenodo, and a web search.

None holds a reading of no. 422. Printed Soviet foreign-trade and diplomatic collections were not searched.

**Limits.** The reading rests on one handwritten copy with one whole group lost. The gap positions are chosen by fit, not seen on the page.

## Acknowledgements and data

- The key-20 order is CypherSolver's (`kopp1920no535`), and the indicator rule is from its pull request #3206.
- The archival page was catalogued by Daniel Bourdeau's CypherSolver survey.
- The letter model uses decryptions published in the CypherSolver repository and its frozen Russian Wikipedia sample (CC BY-SA 4.0).
- Data files: transcription.txt, key.json, decryption.txt, seg422.txt, words_422.tsv, gap_search.py, lm.py, check.py and check_output.txt.
