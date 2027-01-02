---
title: "\"Komendant Piłsudski będzie 26.I\": the Polish General Staff's cipher telegram of 22 January 1920 to Captain Myszkowski in Riga, calling the Latvian commander-in-chief to meet Piłsudski at Dźwińsk (Daugavpils), read with a known key (CAW-WBH I.301.8.652/1, pp. 85–86; CypherSolver catalogue 6743)"
author: "Mark Vladimir Prizmic"
date: "1 January 2027 · working paper, version 3"
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 22 January 1920 the Polish Supreme Command in Warsaw sent an urgent cipher telegram, Ew/6 no. 1348/II, to Captain Aleksander Myszkowski, its representative with the Latvian army in Riga. The office copy and the telegraph strip are in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.652, part 1, PDF pp. 85–86). CypherSolver lists the telegram as catalogue 6743, with no reading.

It says that Commandant Piłsudski will be at Dźwińsk (Dyneburg, now Daugavpils) on 26 January and would like to meet the Latvian commander-in-chief, Colonel Balod (Jānis Balodis). Myszkowski is to come there with Balod, if possible, on the morning of the 25th. The next day Myszkowski wrote to General Rydz-Śmigły's command at Dźwińsk that he, Balod and Colonel Radziń would arrive on the morning of 25 January. That note survives and is published as a scan, but as far as I know it has not been connected with this telegram.

**Method.** The code is the four-figure staff code Kod St I. Its table was rebuilt by Craig Vander Galien and later contributors to CypherSolver; it is used here as published, with the additions of section 5. The ten figures are replaced by others on each sheet. The replacement was found by testing all 3,628,800 orders against the vocabulary of the code, and it is the order already known from two other telegrams to Myszkowski of the same day.

**Reading.** 34 words, counted by `check.py`:

| basis | words | running total |
|---|---|---|
| published key alone | 16 | 16 (47.1%) |
| values fixed by other telegrams in the code, or by elimination | 10 | 26 (76.5%) |
| words fixed with the help of Myszkowski's note | 6 | 32 (94.1%) |
| conjecture | 2 | 34 (100%) |

**New for the code.** Unit 7814 is the sign "keep the first nine letters of the entry before it". The published key has such signs for three to eight letters and leaves 7814 without a value.

**Priority.** I found no earlier reading, print or translation of the telegram before publishing (section 2; but see the note on priority). **By the known dates this is the first published reading. The code table is not mine.**

# 1. The two copies

The office copy (p. 85) is typed, partly on pasted strips. It is addressed in French to the Supreme Command of the Latvian army "pour Capitaine Myszkowski de l'Armée Polonaise", Riga via Wilno, and marked *très urgent*. The clear heading reads "NaczDow. Ew/6 No. 1348/II z dnia 22 stycznia 1920". The indicator 3965 and 85 four-figure groups follow. The telegraph strip (p. 86) carries the same text, with the service heading "warszawa sztbgen 2903 22.-11.-30".

The two copies agree in every group. A punch hole has taken the first figure of group 80 on the office copy; the strip gives 8328. No image is reproduced here.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given. Texts, values and counts are unchanged.

**Change in version 2.** The reading by George Lasry is credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 06:31 UTC. By the known dates it is the first published reading of this telegram. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has a reading of it. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his reading later: 28 December, 11:44 UTC.

# 2. Earlier work

- **The code.** Kod St I and its table are in CypherSolver, `targets/kodst1920` (Craig Vander Galien, pull request #1926, with later review), and a further 113 telegrams in `targets/kodst1920b`. All unit numbers below are the "frame" numbers of that table. The digits of the printed code book are not known.
- **The neighbours.** Nos. 1343/II (catalogue 6742) and Ew/6 1355 (catalogue 6744) went to Myszkowski on the same day, with the indicators 3964 and 3974. CypherSolver reads both in part.
- **This telegram.** The CypherSolver catalogue (commit e129e0b, 28 December 2026, 06:17 UTC) says that no exact reading was located. No target folder has it, and no note in the key table cites its pages.
- **Other searches,** 28 December 2026, 04:26–06:27 UTC: CypherSolver issues and pull requests (6743, 1348/II, Myszkowski, Balod); D. Oranchak's misc-crypto-mysteries; NoAutopilot/cipher-lab; KubaFracek's lab; JOPPA5/hcsolve; computational-philology-cryptanalysis (OrjanLax345); y22t19053/verified-archival-ciphers-oeis-2026; aaymeloglu/unsolved-ciphers; the AI Decipherment Register (full JSON); Zenodo; web searches in Polish and English. Nothing turned up.
- **Drafts.** I.301.8.630, part 1, which holds Cipher Bureau drafts of January 1920, was paged in full. No draft of 1348/II is there.
- **Not searched.** Jędrzejewicz and Cisek's *Kalendarium życia Józefa Piłsudskiego*, Piłsudski's *Pisma zbiorowe* and *Rozkazy*, *Dokumenty i materiały do historii stosunków polsko-radzieckich* II, Myszkowski's recollections in *Ģenerālis Jānis Balodis* (Riga 1931), and GitHub code search. The text or its sense may be in one of the books.

# 3. Method and controls

**The digit order.** On each sheet the ten figures of the code are replaced by a permutation. The CypherSolver test scores every permutation by how well the groups then fall on units that are common in 299 telegrams of file I.301.8.640. This telegram is in file 652, so it had no part in those counts. The best order is 1269754038 (cipher figure 0 to 9 becomes 1, 2, 6, 9 …).

- Its score is 94.4. The next different order is 122.3 lower.
- Ten copies with the figures shuffled inside each group reach −83.8 at best, 178.2 lower. The project's rule asks for 12 and 15.
- The order is the same as that of nos. 1343/II and 1355. I had expected this from the indicator before I saw the sheet.

**The key applied.** 61 of the 85 units (71.8%) have a value of grade A or B in the published table, 6 have one of grade C, and 18 have none. The unedited output is in `check_output.txt`. The gaps were then worked on in three steps, which the counts keep apart.

1. *Other telegrams.* Each open unit was looked up in the 325 decoded telegrams of the two CypherSolver folders (section 5).
2. *Elimination.* The first unit stands before *-n-t Piłsudski*, so it is a title in *-nt*. *Komendant*, the usual title among his soldiers, fits, and *komenda* is a natural entry for a code.
3. *Myszkowski's note* (section 4), found after the first two steps. By then "Bal-…-em", "B-…-lo-…", a nine-letter verb before "do", and a town with the endings *-u* and *-a* were already on record.

# 4. The telegram and the note

> **Komendant Piłsudski będzie 26.I (26/1) w** Dźwińsku **i chciałby spotkać się z naczelnym wodzem łotewskim, pułkownikiem** Balodem. **Kapitan Myszkowski, o ile możności, z** [pułkownikiem] Balodem [ma] przyjechać **do** Dźwińska rano **25.I (25/1). Otrzymanie depeszy potwierdzić.**

Bold: read from the key and other telegrams. Plain: fixed with the help of the note. Square brackets: conjecture.

*English.* Commandant Piłsudski will be at Dźwińsk on 26 January (26/1) and would like to meet the Latvian commander-in-chief, Colonel Balod. Captain Myszkowski is, if possible, to come to Dźwińsk with [Colonel] Balod on the morning of 25 January (25/1). Confirm receipt of this telegram.

**The note.** It is in pencil, dated "Ryga, 23.I.1920", addressed to the command of General Rydz-Śmigły's group at Dźwińsk, and signed by Myszkowski:

> 25 stycznia rano przyjeżdża do Dźwińska pułkownik Balod, pułkownik Radziń i kpt. Myszkowski.

"On 25 January in the morning Colonel Balod, Colonel Radziń and Capt. Myszkowski arrive in Dźwińsk." Radziń is Pēteris Radziņš, chief of staff of the Latvian army. The portal 1920.gov.pl published the scan with the reference 2/1191/0/0/AII/81/1. The page is no longer online; I used the archived copy.

The note is not the clear text of the telegram, and it is not an answer to Warsaw: it passes the arrival on to the host. But it was written the day after the order, by the man who received it, and it has the same people, town, day and time of day. It supplies *Dźwińsk*, *Balod*, *rano* and the verb. A reader who does not accept the link should use the figure of 76.5%.

**The town.** The unit read as Dźwińsk (1972) occurs only here. The published table has another unit for Dźwińsk (6685), used in a telegram to Myszkowski of 15 January. So 1972 may be a second unit for that name, or it may be *Dyneburg*, which takes the same endings. It is the same town.

**The event.** Piłsudski went to Dyneburg and met Balodis there, and he decorated Rydz-Śmigły. The portal enters this under 27 January; *Tygodnik Wileńszczyzny* (2020, no. 51) has him arrive on the 26th. The telegram shows that the 26th was the date planned on the 22nd. It does not show the day on which he arrived.

# 5. New values

The clerk spelled what the code book lacked, and shortened its words with signs meaning "keep the first *n* letters".

**7814 = keep nine letters.** It occurs twelve times in the 325 telegrams. Six places show the word before it:

| telegram | key output | word |
|---|---|---|
| 6323 | przyjechał + 7814 + ć | przyjecha-ć |
| 6449 | porozumieni + 7814 + wać | porozumie-wać |
| 6844 | bolszewick + 7814 + y | bolszewic-y |
| 6474, twice | polit(yczny) + 7814 + o | polityczn-o |
| 7011 | ewentualn + 7814 + ego | ewentualn-ego |

*Porozumiewać* excludes the other simple idea, "drop the last letter". In the other six places the word before the sign is itself unread. In no. 1348/II the sign gives *przyjecha-ć*.

**Other values** (evidence in `new_values.tsv`): 7592 *spo* and 6691 *tka* (6754 has *spo-tka-nie*); 9515 an entry beginning *szko-* and 6191 one beginning *wsk-*, which spell *My-szko-wsk-i*; 5592 an opening bracket; 8831 = 25, where the table has a doubtful *czym*; 7520 the stroke in a date or file number; 9482 = 26. The dates are written twice, "26.I (26/1)" and "25.I (25/1)", and this fixes the last four. With the note: 1972, 8221 *od*, 7160 *a*, 1684 *dem-*, 9620 *przyjecha-*, 4176 *rano*. These six rest on this one telegram.

# 6. Open points

- *[pułkownikiem]* (4672, 1699) and *[ma]* (0187) are guesses from sense. The note gives Balod the rank.
- The second *Balodem* is spelled *b-a-lo-dem*, the first *ba-l-od-em*. The change is odd, though the code allows it.
- The published grade of unit 9667 (*m*) and 3109 (*im*) is C. They are counted here as supported, because the case endings leave no choice.
- The draft of 1348/II, Myszkowski's answer to Warsaw, or the printed edition of 6442 (for 8831) would test the reading.

# 7. Credits and sources

- **Code table, vocabulary counts and test:** Craig Vander Galien and contributors, CypherSolver `targets/kodst1920`; the further telegrams in `targets/kodst1920b` were gathered by agp1p7.
- **Catalogue entry:** Dan Bourdeau and the CypherSolver project, <https://github.com/dbourdeau/cyphersolver>, <https://cyphersolver.com/solve/6743.html>.
- **The telegram:** Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne, Warsaw, I.301.8.652, part 1, PDF pp. 85–86: <https://web.archive.org/web/20200703165229id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_1.pdf#page=85>.
- **The note:** 2/1191/0/0/AII/81/1, on the portal 1920.gov.pl, archived at <https://web.archive.org/web/20230208031642/https://1920.gov.pl/27-stycznia-1920/>.
- **The visit:** the same portal page; *Tygodnik Wileńszczyzny*, 2020, no. 51, <http://www.tygodnik.lt/202051/bliska5.html>.

# Data

The zip file deposited with this paper holds the transcription, the digit order, the word table, the new values with their evidence, and `check.py` with its output. `python3 check.py /path/to/cyphersolver` repeats the test, its controls, the decoding and every count.
