---
title: "„Aby prokurator Rużycki … przystąpić do przeprowadzenia śledztwa”: two Polish General Staff cipher telegrams of 5 and 7 October 1920 to the liaison officer with Symon Petliura, on a reported plot against the Chief Ataman, read with a known key (CAW-WBH I.301.8.640/3, pp. 35–37; CypherSolver audit no. 9417 and telegram 45460/II)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 2"
---

# Summary

Two outgoing cipher telegrams of the Polish Supreme Command (Naczelne Dowództwo WP, Sztab Generalny) to Rotmistrz (Leon) Kniaziołucki, the Polish liaison officer with the Chief Ataman Symon Petliura at Kamieniec Podolski, survive as typed office sheets in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 3, PDF pp. 35–37). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with that table and with values fixed by parallels in other telegrams, they say:

* **45460/II** (5 October 1920, "Bardzo pilne", p. 36): a report from Captain Docenko is to be passed at once to the Chief Ataman: within days an attempt (*zamach*) is to be made on the Chief Ataman; money has been spent for the purpose; officers and soldiers of the Ataman's personal guard are to carry it out. The text ends with the name Docenko.
* **9417** (Sz. No. 45497/X-20, 7 October 1920, pp. 35 and 37): the text of a telegram signed by Docenko is to be passed to the Chief Ataman: he asks for an immediate order, through the chief [judicial officer?], so that the prosecutor Rużycki can open an investigation into the matter "reported by me by telegraph on 4 October". The wording is to be altered before the telegram is handed over.

Of 190 code units, 136 (71.6%) read with grade A or B values of the published key, and 179 (94.2%) with fitting grade-C key values and values supported by parallels or forced by the word. 9417 is read to 94.8% and 45460/II to 93.6%. Without the 11 units whose value rests on these two telegrams alone, the shares are 92.7% and 84.0%.

**Changes in version 2.** Two values in the data file are corrected: unit 7901 is 19, not 20, and unit 9938 is 27, not 30. No printed text changes.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks listed below did not cover that site. By the dates he gave to CypherSolver (`research/ww1ciphers_lasry_2026-12-30/requests.md`) the readings of the following appeared here some hours before his (28 December 2026, 14:03 UTC): 45460: /m/1535; 9417: /m/1534. The source of each value used here is named in the values file.

**Status.** These are not first decipherments: the key is not ours, and CypherSolver has shown rough machine look-ups of p. 35 (OCR) since 13 December 2026 (`research/audit_2026-12-13_kodst/fits.tsv`). Its sweep of 13 December lists 9417 as open, with no reading. 45460/II on p. 36 is not in the audit list. As far as checked, no text of either telegram was found. The plot is not identified here with any event known from the literature; that has not been searched (see below).

# The documents

| Text | Register | Date | Sheet | Indicator | Units |
|---|---|---|---|---|---:|
| 45460/II | Naczdow No. 45945/II; Sz. No. 45460/II | 5 Oct 1920 | p. 36 (faint; one group damaged by a punch-hole) | 3265 | 94 |
| 9417 | Ndszgen 4597; Sz. No. 45497/X-20 | 7 Oct 1920 | p. 35; p. 37 a second typed copy, identical | 3288 | 96 |

Both are addressed *Kamieniec Podolski, Rotmistrz Kniaziołucki, Oficer Łącznikowy przy Atamanie Petlurze*, sent by Hughes. p. 37 carries a pencil note of transmission on 7 October. Leon Kniaziołucki was the Supreme Command's liaison officer at Petliura's headquarters in 1920 and later an aide-de-camp of Piłsudski; Ołeksandr Docenko was Petliura's adjutant.

# Method

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For each sheet all 3,628,800 permutations were scored with `fit.py` of the CypherSolver target, without plaintext; the target's rule is a margin of at least 12 and at least 15 above the best of ten shuffled controls. As a further control, 2,000 random orders were decoded per sheet.

| Text | Digit order | Margin | Above null | Key A/B hits | Random: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9417 | 7208316549 | 160.1 | 210.6 | 70 of 96 | 29 (0/2000) |
| 45460/II | 7028316945 | 121.6 | 209.1 | 66 of 94 | 28 (0/2000) |

(Order: the code digit for cipher 0, 1, … 9; `check.py … fit` re-derives it.)

**Counting.** A unit counts as read if its key value is grade A or B; if its key value is grade C and fits every use (C); if its value also makes sense in at least one independent telegram (P, other solvers credited in `values.tsv`); or if the value is known only from these telegrams but is forced by the word (S). The lost group counts as unread.

| Text | Units | Key A/B | + C | + P | + S | Read | % | % without S |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 9417 | 96 | 70 | 6 | 13 | 2 | 91 | 94.8 | 92.7 |
| 45460/II | 94 | 66 | 6 | 7 | 9 | 88 | 93.6 | 84.0 |
| Both | 190 | 136 | 12 | 20 | 11 | 179 | 94.2 | 88.4 |

# Texts

Square brackets mark unread units; a question mark, a conjecture not counted as read. Endings that the code leaves out are supplied without a mark.

**45460/II, 5 October 1920.** *[Przesyła?] się zawiadomienie kapitana Docenki. Należy natychmiast zakomunikować atamanowi: „Proszę zakomunikować Głównemu Atamanowi następujące: rosyjscy [lost] razem z […]imi w tych dniach chcą urządzić zamach na Głównego Atamana. Na ten cel wydano [dużo?] pieniędzy. Zamach ma [wykonać?] oficerowie i żołnierze z osobistej ochrony atamana. […] Docenko”.*

"[Forwarded is] the report of Captain Docenko. It is to be passed at once to the Ataman: 'Please inform the Chief Ataman of the following: Russian [lost] together with […] intend in the next few days to make an attempt on the Chief Ataman. [Much?] money has been spent for the purpose. The attempt is to be [carried out?] by officers and soldiers of the Ataman's personal guard. […] Docenko.'"

The group after *rosyjscy* lies in a punch-hole; only its last two digits remain. *Atamana* in "zamach na Głównego Atamana" is spelled *ata(k)* + *ma* + *na*; *zamach* is *zam-ach* here and *za-ma-ch* later in the same text. The values *urządz-*, *zam-*, *ten*, *-owie* and the name *Do-cen-ko* (with *Do-centr^3-ki* at the start) are forced by these words alone and are marked S.

**9417, 7 October 1920.** *Treść […]e depeszy podpisanej przez Docenkę należy zakomunikować Głównemu Atamanowi: „Proszę o niezwłoczny rozkaz Pana […] […]iego Atamana przez Głównego […]a, aby prokurator Rużycki mógł na podstawie […]ej przystąpić do przeprowadzenia śledztwa w sprawie telegraficznie przeze mnie meldowanej dnia 4 października.” Przed doręczeniem depeszy zmienić jej tekst.*

"The text of the [following?] telegram signed by Docenko is to be passed to the Chief Ataman: 'I ask for an immediate order of Mr […] Ataman through the Chief […], so that the prosecutor Rużycki may, on the basis of […], open an investigation in the matter reported by me by telegraph on 4 October.' Before handing over the telegram, change its text."

The two telegrams belong together: the first passes on Docenko's warning, the second his request that a prosecutor open an investigation. The report "of 4 October" is probably the warning sent on as 45460/II the next day. Who Rużycki was is not established here.

# New values

`values.tsv` lists every value used beyond the key's grade A/B entries with its evidence. Values found in this work that are supported elsewhere include *emu* 8417 (= *głównemu*; also 6660, 6659), *ży* 2612 and *cki* 5760 (Ru-ży-cki; 6324 *zuży-ty*, 6361 *sowiec-ki*), *pro* 8433, *or* 8196, *twa* 4869 (*śledztwa*; 6423), *meldow-* 8603 and *-ane* 9603 (6361 "z Helsingforsu meldowano", 6270), *podpisan-* 6639 (6838, 6842), *ręcz* 9218, and *niezwłoczn-* 1365.

# Search for earlier work

Checked on 28 December 2026, 08:57–09:25 and again 09:53–10:00 UTC: CypherSolver at commits f16da9e and 91c49c6 (all files, by register numbers, page references and runs of three code groups from each page), its issues and pull requests; the public repositories of other solvers (cipher-lab e4a63cf, OrjanLax345 75d8dcc, KubaFracek e73ef63, doranchak dbacf13, y22t19053 6735f1b, prinz-ai 0da5e95); Zenodo; the AI Decipherment Register; web searches. The only matches were CypherSolver's own OCR look-ups and lists. **Not checked:** Ukrainian and Polish document editions on Petliura's headquarters in October 1920 and memoirs of its officers (Docenko's included); *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III; the Piłsudski Institute archives beyond a search by register number. A clear copy or an account of the plot may exist in print.

# Data and credits

The transcriptions, values and `check.py`, which recounts every figure above, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and the later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926); further values come from the other batches of this project as credited in `values.tsv`. The archive's scans are not reproduced.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.640, part 3.
* CypherSolver, targets `kodst1920`, `kodst1920b`; `research/audit_2026-12-13_kodst`, `research/sweep_2026-12-13_octoberstaff`.
* "Leon Kniaziołucki", Polish Wikipedia (liaison officer at Petliura's headquarters, 1920).
* *Nie tylko Petlura* (Toruń, Wydawnictwo Naukowe UMK), on Ołeksandr Docenko as Petliura's adjutant.
