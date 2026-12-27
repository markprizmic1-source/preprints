---
title: "“Zulassung unserer Korrespondenten nach Moskau”: Viktor Kopp's SALAMBO cipher radiogram no. 454 of 8 November 1920, in German, on United Telegraph's terms for a news exchange with ROSTA, read from the ciphertext alone"
author:
  - "Mark Vladimir Prizmic, Independent Researcher, Anaheim, CA"
  - "ORCID 0009-0005-7729-3029 · markvprizmic@alumni.ucla.edu"
date: "Working paper, version 1, 27 December 2026"
---

## Abstract

The Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 6) holds two Polish intercepts of the SALAMBO cipher radiogram no. 454 that Viktor Kopp sent from Berlin to Georgy Chicherin, People's Commissar for Foreign Affairs, on 8 November 1920. One is a typed copy of the Nauen–Moscow transmission (PDF p. 108). The other is a handwritten copy from the Toruń station (PDF pp. 119–121). SALAMBO is a single columnar transposition. The indicator gives key number 23 and 999 letters; no column order for key 23 was known. I recovered the order (width 35) from the ciphertext alone. The message opens in Russian, *peredaem po-nemecki* ("we are sending in German"), and the rest is German. It relays a statement by the president of United Telegraph, a Berlin news agency, on the terms of a news exchange with ROSTA, the Soviet telegraph agency. The agency would credit ROSTA's news and the admission of its correspondents to Moscow at 500 dollars a month. In return it asks for its radio costs, 1,500 dollars a month paid into its Berlin bank account, and the right to publish ROSTA news. Of 138 words, 136 are read (98.6%): 80 stand as received and 56 need a correction, mostly of one letter. Two words are unread. With 1,000 random column orders, the decryption never comes near the reading. A later radiogram in the same file, already read in the CypherSolver project, reports that an agreement with the agency was concluded at 500 dollars a month.

## 1. The documents

**Typed copy (PDF p. 108, upper).** A typed intercept form, "Nauen do Moskwy", received on 10 November 1920 (Polish serial w. 221). The German heading reads *berlin nr. 62 9.4. volkskomissar des aeusseren tchitcherin moskau. – funkspruch nr. 454 von 8. 11. 1920. salambo dwa tri diewiat diewiat stop*. Then 200 cipher groups follow: 199 of five letters and a final group of four. The close is *23999. kopp. ar.* The second dispatch on the page is no. 453 of 6 November and is not part of this paper.

**Handwritten copy (PDF pp. 119–121).** A Toruń station copy (sheets 2510/2511) of the same transmission, with the same heading and close. It was copied in a running hand. It repeats a few groups at the start, and one group is lost where the operator left dots.

**Indicator.** The spoken figures *dwa tri diewiat diewiat* (2-3-9-9) and the close 23999 agree on key 23 and a length of 999 letters. One spoken figure is missing. The typed groups give exactly 999 letters once two four-letter groups (*kerx*, *renu*) are completed from the handwritten copy (*kierx*, *reneu*). One group, *rnag*, has only four letters in both copies; one unknown letter is kept in its place.

## 2. The key

In SALAMBO the clear text is written in rows of fixed width and the columns are sent whole in key order. The first two figures of the five-figure indicator give the key number; the last three give the number of letters. Messages that share a key number share a column order. No order for key 23 is held in the CypherSolver repository. None of the 348 column orders stored in its `key*.json` files reads this message.

I searched for the order by simulated annealing over column orders. I used the annealer of the CypherSolver project unchanged (`targets/kopp1920no409/recovery/fit.cpp`), scored with a four-letter model. Russian models gave nothing at any width from 12 to 34. The letter counts (E 15%, many N, S and T) suggested German. A German model built from the German corpus of the same repository gave nothing up to width 34. At **width 35** it gave connected German. As a positive control, the same model and annealer read Kopp's German radiogram no. 736 (CypherSolver `kopp1920no736`) at once.

Sending order of the 35 columns (numbered from 1): 7, 11, 20, 22, 24, 5, 27, 32, 30, 29, 10, 13, 25, 4, 15, 3, 1, 2, 8, 19, 23, 28, 9, 34, 6, 17, 26, 33, 14, 18, 31, 21, 16, 12, 35. With 999 letters the grid has 28 full rows and a last row of 19, so the first 19 columns hold 29 letters and the other 16 hold 28.

Of the received length, 999 is the one that fits. With one letter fewer (as if *rnag* were complete) the best score falls from 0.96 to 0.73 per letter.

## 3. Collation and decipherment

The typed copy is the base. Where the two copies differ, I took the handwritten letter if it fitted the key better. That happened in nine groups (*ugoce, euhes, reneo, eseks, eigce, nxksr, rnig?, smngi, nhddu* for the typed *uooee, iuhes, reheo, lseks, eigee, nxker, rnag?, smngd, nhdou*). The score of the decryption rose from 0.957 to 0.998 per letter. Every other group is as typed.

The decryption runs in German from the second word to the last, with separators *x* around names. Most of the remaining differences are single letters that differ by one Morse element or are commonly confused in reception: *m/n*, *u/n*, *e/h*, *o/v*, *t/u*. They are errors of reception, not of the key: they fall in different columns in different rows.

**Counts** (`check.py`). There are 138 words, with 17 separators left out. Of these, 80 stand exactly as received and 56 are corrected; 2 are unread, giving 136 of 138 words read (98.6%). Of the 957 letters in read words, 882 (92.2%) equal the decryption as received.

**Control.** With the same letters and 1,000 random column orders, the agreement with the reading is 71.8 letters on average and at most 152. No random order reaches 882.

## 4. The text

Umlauts are written *ae, oe, ue* as in the cipher. Separators are left out. Corrected words are given in their corrected form; the received forms are listed word by word in `reading.tsv`. [?] marks an unread word.

**As read:**

> Peredaem po-nemecki. Stop. Praesident des United Telegraph teilt folgendes mit: Zulassung unserer Korrespondenten nach Moskau nehmen wir dankend entgegen. Stop. Jedoch koennen wir diese Zulassung als Gegenleistung fuer unser Nachrichtenmaterial nur minimal bewerten, weil eine ganze Anzahl Korrespondenten auslaendischer Zeitungen in Moskau sind. Stop. Sogar Vertreter von Associated Press, welcher Mitglied offizioeser Regierungsagenturen ist und uns Konkurrenz bietet, aufhaelt sich [in] Moskau. Punkt. Was Rostamaterial anbetrifft, habe ich bereits Litwinow in Kopenhagen auseinandergesetzt, dass die Rostanachrichten fuer uns von verhaeltnismaessig geringem Werte sind, weil sie in alle Welt gefunkt werden. Punkt. Wir sind bereit, Rostanachrichten sowie Zulassung unserer Korrespondenten als Gegendienst Ihrerseits mit fuenfhundert Dollars monatlich zu bewerten. Punkt. Unsere Bedingungen sind die nachfolgende: erstens Ersatz unserer Radiospesen, zweitens monatlich auf unser Bankkonto Berlin [?] tausendfuenfhundert Dollars, drittens Anzeigenrecht auf Rostanachrichten. [?]

**In English:**

> We are sending in German. The president of United Telegraph states the following: We gratefully accept the admission of our correspondents to Moscow. However, as a return for our news material we can value this admission only minimally, because a whole number of correspondents of foreign newspapers are in Moscow. Even the representative of the Associated Press, which is a member of official government agencies and competes with us, is staying in Moscow. As to ROSTA material, I have already explained to Litvinov in Copenhagen that ROSTA news is of relatively small value to us, because it is broadcast to the whole world. We are ready to value ROSTA news, together with the admission of our correspondents, as a counter-service on your part, at five hundred dollars a month. Our conditions are the following: first, refund of our radio costs; second, 1,500 dollars a month into our bank account in Berlin, [payable ...?]; third, the right to publish ROSTA news. [Signature?]

## 5. Notes

1. *Praesident des United Telegraph.* The decryption gives PRAESIDEMT DES XNITED RELEGRAPF: the agency's name is between separators, with three letters damaged. The CypherSolver reading of Berlin radiogram no. 953 of 8 January 1921 (`targets/violet1921no953`) gives the same name as *wnaited tetgaaf*. Its editors read it, with a query, as "United Telegraph".
2. *Associated Press … offizioeser Regierungsagenturen.* As written, the speaker calls the Associated Press a member of official agencies. He probably means its links with the official agencies of the Reuters–Havas–Wolff cartel. The text does not say more.
3. *Litwinow in Kopenhagen.* Maxim Litvinov led the Soviet delegation in Copenhagen in 1920. The speaker had made his case there before.
4. *[?] after "Bankkonto Berlin".* The decryption gives OORISIIEINZAHLBAR, 17 letters ending in *einzahlbar* ("payable"). The beginning is not read.
5. *The close.* The last word before the indicator is PEODSLLD between separators: a name, perhaps a signature. It is not read.
6. *The sequel.* No. 953 (CypherSolver `violet1921no953`, read in part by others, in a different cipher) reports that an agreement with the agency for three months at 500 dollars a month was concluded, with the participation of Oskar Cohn, and confirmed by Kopp. It also says the first 500 dollars were paid on 30 December. No. 454 gives the agency's opening terms seven weeks earlier. In 454 the 500 dollars a month are the value the agency puts on ROSTA's news and the admission of its correspondents, and it asks 1,500 dollars a month on top.

## 6. Prior art and limits

On 27 December 2026 (03:07–04:07 UTC) I checked the following for dispatch 454, indicator 23999, its opening and closing groups, catalogue 6697 and the name United Telegraph:

- the CypherSolver repository (fresh clone, commit 9f1629461), its catalogue entry 6697 ("No exact reading located in the sources checked"), its target notes, and its issues and pull requests;
- D. Oranchak's repository doranchak/misc-crypto-mysteries, prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab and OrjanLax345/computational-philology-cryptanalysis;
- the AI Decipherment Register (ai.hcportal.eu), Zenodo and a web search.

No reading of no. 454 was found. The only related item is the reading of no. 953 in the CypherSolver project (note 6).

**Not checked.** I could not consult A. Nowak, "The Road to Rapallo: Germany in the Soviet Russia's Policy in the Light of Viktor L. Kopp's Reports for Georgy V. Chicherin from 1920–1921", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60:3 (2025), 99–132. It draws on Kopp's reports in Moscow archives, and neither the journal's site nor the repository copy could be reached on 27 December 2026. Nor did I check *Sovetsko-germanskie otnosheniia* II or V. L. Chernoperov's articles for this report. A clear copy of the report in Moscow may have been printed or quoted there. Until that is checked, this paper claims a reading of the intercept, not a first publication of the text.

## Acknowledgements and credits

The annealer and the Russian four-letter model are those of the CypherSolver project (github.com/dbourdeau/cyphersolver, `targets/kopp1920no409/recovery`), used unchanged. The German model was built from the German corpus in the same repository (`targets/adfgvx/corpus`). The reading of no. 953 is that of the CypherSolver `violet1921no953` target. The scans belong to the Central Military Archive (CAW-WBH) and are not reproduced here.

## References

- Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), Naczelne Dowództwo WP, Oddział II, I.301.8.660, part 6, PDF pp. 108 and 119–121.
- CypherSolver, github.com/dbourdeau/cyphersolver: catalogue 6697; targets kopp1920no409 (recovery tools), kopp1920no736, violet1921no953.
- A. Nowak, "The Road to Rapallo …", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60:3 (2025), 99–132, doi:10.12775/SDR.2025.EN9.04 (not consulted).

## Data

The data files accompany this paper: `transcription.txt` (the 200 groups as collated), `key.json`, `decryption.txt` (the grid as decrypted), `reading.tsv` (one row per word: reading, received letters, status) and `check.py` with its output `check_output.txt`.
