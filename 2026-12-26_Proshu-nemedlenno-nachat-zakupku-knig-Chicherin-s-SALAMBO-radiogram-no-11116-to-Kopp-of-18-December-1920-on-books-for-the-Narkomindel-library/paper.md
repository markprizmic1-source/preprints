---
title: "“Proshu nemedlenno nachat' zakupku knig”: Chicherin's SALAMBO radiogram no. 11116 to Kopp of 18 December 1920 on books for the Narkomindel library"
author:
  - "Mark Vladimir Prizmic, Independent Researcher"
  - "ORCID 0009-0005-7729-3029 · markvprizmic@alumni.ucla.edu"
date: "Working paper, version 1, 26 December 2026"
---

## Abstract

A Polish intercept of 19 December 1920 in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.660, part 6, PDF pp. 18–19) preserves a SALAMBO cipher radiogram from Georgy Chicherin, People's Commissar for Foreign Affairs, to Viktor Kopp in Berlin, dispatch no. 11116 of 18 December 1920. SALAMBO is a single columnar transposition of Russian written in Latin letters. The indicator gives key number 35. The column order for that key was recovered earlier by others for two other dispatches. Applied to the 512 letters of no. 11116, it gives running Russian text from the first cell to the last. In the text, Chicherin asks Kopp to begin buying books and journals at once for the Commissariat's main library, and to send them to Moscow as they are bought. Of 79 words, 78 are read (98.7%): 45 stand exactly as received, 33 need a correction of one or two letters, and one personal name is unread. As far as I have been able to check, the text has not been published before.

## 1. The document

The intercept is a Toruń radio-station form, received on 19 December 1920 at 19:10 (Toruń packet 5319). Its heading gives Moscow radio serial 497, the address "berlin lützowufer 1 kopp", the word *salambo* in a box, and the spoken figures *piat odin dva*. The cipher runs to the top of p. 19. It closes with "35572. 18 december 1920 nummer 11116 – tschitscherin". The next dispatch on p. 19 (no. 11115, radio 496) was read by others and is not part of this paper.

The sheet holds 103 cipher groups: 102 of five letters and a final group of two, so 512 letters in all. The spoken figures give 512, which matches. The written footer "35572" is therefore most probably a slip for 35512 (key 35, 512 cells).

## 2. The cipher and the key

In SALAMBO the clear text is written in rows of fixed width and sent column by column in key order. The first two figures of the five-figure indicator give a key number; the last three give the number of letters. Messages that share a key number share a column order. Key 35 (width 26) was recovered in the CypherSolver project for Chicherin's dispatch no. 7950 of 5 November 1920 (indicator 35526, `targets/chicherin1920no7950`). It was confirmed for the Berlin–Moscow radiogram no. 764 of 16 December 1920 (indicator 35770, `targets/kopp1920no764`, reading by Jacob Houtrouw, CypherSolver issue #3670). I did not recover the key; I applied it.

Sending order of the 26 columns (numbered from 1): 7, 5, 14, 2, 4, 9, 17, 23, 13, 21, 16, 8, 10, 11, 18, 19, 6, 12, 15, 20, 1, 22, 3, 24, 25, 26. With 512 letters the grid has 19 full rows and a last row of 18. The first 18 columns therefore hold 20 letters and the other eight hold 19.

## 3. Transcription and decipherment

The groups were transcribed from the archive scan and checked a second time at higher magnification. Applying the key order to the 512 letters gives the decryption in full. The text runs in Russian from the first cell (*dlia*) to the last (*biblioteki*), with no gaps and no shift.

Control. Of the 511 letters that the reading supplies, 466 (91.2%) are equal to the decryption as received. With the same 512 letters and 200 shuffled column orders, the agreement is 35.3 letters on average and at most 87; no shuffled order comes near 466. `check.py` recounts every figure in this paper.

The 45 letters where the decryption differs from the reading are spread over 33 words. The ones I re-examined on the scan are clearly written, so they are errors of reception rather than of transcription. Most differ from the expected letter by one Morse element: *z/o*, *f/e*, *a/r*, *v/u*, *h/k* and *l/e*. Kopp's own outgoing traffic of the same days, received at the same station, is far more corrupt.

## 4. The text

Name markers (*x*) are left out. Words in which a received letter has been corrected are given in their corrected form; the received forms are listed word by word in `reading.tsv`. [?] marks an unread letter.

**As read (Russian in the Latin letters of the cipher):**

> dlia [?]anskogo stop proshu nemedlenno nachatq zakupku knig i jurnalov dlia osnovnoi biblioteki komissariata stop sleduet priobresti vse vyshedshie za poslednie desiatq let knigi po obshestvenno-politicheskim i ekonomicheskim voprosam, po vneshnei politike, vse oficialqnye otchety i izdaniia, osnovnye spravochnye izdaniia po neskolqko ekzempliarov, vse knigi o Rossii stop osnovnye politicheskie jurnaly za poslednie shestq let stop knigi peresylaite po mere priobreteniia ne zaderjivaia stop knigi i soprovoditelqnye pisqma doljny bytq adresovany v Narkomindel [?]erjemoevu dlia biblioteki

**In Cyrillic:**

> Для [?]анского. Прошу немедленно начать закупку книг и журналов для основной библиотеки Комиссариата. Следует приобрести все вышедшие за последние десять лет книги по общественно-политическим и экономическим вопросам, по внешней политике, все официальные отчёты и издания, основные справочные издания по нескольку экземпляров, все книги о России. Основные политические журналы за последние шесть лет. Книги пересылайте по мере приобретения, не задерживая. Книги и сопроводительные письма должны быть адресованы в Наркоминдел [?]ержемоеву для библиотеки.

**In English:**

> For [?]ansky. Please begin buying books and journals at once for the Commissariat's main library. All books published in the last ten years on social, political and economic questions and on foreign policy should be acquired, all official reports and publications, the main reference works in several copies, and all books about Russia; also the main political journals of the last six years. Send the books as they are bought, without delay. The books and covering letters are to be addressed to the Narkomindel, to [?]erzhemoev, for the library.

## 5. Notes

1. *[?]anskogo.* Between the name markers the decryption gives ANSKOGO, the genitive of a surname in *-anskii*. A first letter may have been lost in reception, or the name may be complete. It is left unread.
2. *[?]erjemoevu.* The decryption gives RERJEMOEVU. The first letter is uncertain and the name is not identified. It is the one unread word.
3. *komissariata* is received in full; the opening *narkom-* is not in the text. *Narkomindel* at the end is received exactly.
4. The request names no budget, bookseller or country of purchase.

## 6. Prior art

On 26 December 2026 (22:51–23:05 UTC) I checked the following. No reading of dispatch 11116, of indicator 35572 or 35512, or of catalogue 6717 was found in any of them.

- The CypherSolver repository (fresh clone, commit 75003efb1), its issues and pull requests, and the catalogue entry 6717 ("No exact reading located").
- Five other public cipher repositories: prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab and JOPPA5/hcsolve.
- Zenodo and a web search.
- *Dokumenty vneshnei politiki SSSR*, vol. III, whose documents of 10–20 December 1920 (nos. 211–231) include no letter to Kopp.
- *Sovetsko-germanskie otnosheniia … 1919–1922*, vol. II, whose only Chicherin–Kopp telegram of December 1920 is that of 7 December (no. 158).

## Acknowledgements and credits

Key 35 was recovered in the CypherSolver project (github.com/dbourdeau/cyphersolver), targets `chicherin1920no7950` and `kopp1920no764`, the latter read by Jacob Houtrouw. The scan is the Central Military Archive's (CAW-WBH). It is not reproduced here.

## References

- Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), Naczelne Dowództwo WP, Oddział II, I.301.8.660, part 6, PDF pp. 18–19.
- CypherSolver, github.com/dbourdeau/cyphersolver: catalogue 6717; targets chicherin1920no7950 and kopp1920no764; issue #3670.
- *Dokumenty vneshnei politiki SSSR*, vol. III (Moscow, 1959).
- *Sovetsko-germanskie otnosheniia ot peregovorov v Brest-Litovske do podpisaniia Rapall'skogo dogovora*, vol. II, *1919–1922* (Moscow, 1971).

## Data

The data files accompany this paper: `transcription.txt` (103 groups), `key.json`, `reading.tsv` (one row per word: reading, received letters, status) and `check.py` with its output `check_output.txt`.
