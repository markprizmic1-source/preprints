---
title: "\"Vse ego shifrovki ... sdelany nepravil'no\": Moscow's SALAMBO cipher radiogram no. 367 of 24 November 1920 on Bronski's undecipherable telegrams, read from the ciphertext alone (CAW-WBH I.301.8.660, part 5, pp. 118–119; CypherSolver catalogue 9204)"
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

The Polish radio-intelligence files of 1920 in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.660) hold the intercepted copy of a SALAMBO letter radiogram from Moscow to Berlin: no. 367, received on 24 November 1920. Its spelled indicator "vosem sem tri deviat nol", 87390, gives key number 87 and 390 letters. No order for key number 87 was known. I recovered a 20-column order from this ciphertext alone. Against 1,000 shuffled orders it scores z = 17.9 with a Russian model built from general text only, and no shuffle comes near it.

The Polish copy has 375 of the 390 letters; the last 15 (three groups) are lost with a missing third form. Of 64 words, **27 come out letter for letter as the key gives them (42%)**; 3 more differ only in letters this hand writes alike; 8 only in lost letters; 20 need a letter repaired, mostly one-dot or one-dash Morse slips; 6 words in three short stretches are not read. In all **58 of 64 words (91%) are identified**. To my knowledge this is the first reading of the message and the first recovery of this key; the limits of the check are in section 7.

The radiogram asks Berlin to tell Bronski (M. G. Bronski, the Soviet representative in Vienna) that all his cipher telegrams are evidently made wrongly: of eight of them only two could be deciphered, number 156, first and second parts. It adds that copies of Berlin's own cipher telegrams have come by courier and that four of them did not decipher, among them 09 and 416, and asks that numbers 402 and 47 be repeated in "our cipher", because something "does not decipher". It is a small but direct witness to the cipher trouble in the Soviet missions' radio traffic in late 1920.

# 1. The radiogram

Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), Naczelne Dowództwo Wojska Polskiego, Oddział II, I.301.8.660, part 5, PDF pages 118–119. Two printed forms "Radjotelegram" of the Toruń station, file 2892, received from Moscow on 24 November 1920 at 19.40. No image is reproduced here. CypherSolver catalogue no. 9204.

The first form opens in clear (as written): "nr 336 w 98 le 24/11 17 m 10 – berlin … eins – nr 367 salambo vosem sem tri deviat nol stop". The cipher follows in groups of five letters, twelve lines on the first form and two on the second (marked "ciąg dalszy"). The second form ends with an ordinary group and no closing figures or signature, so at least one further form is missing. Two groups on the second form are written with four letters.

By the SALAMBO indicator rule used in this traffic (the first two figures name a key, the last three give the number of letters), this is key number 87 and 390 letters: 19 full rows of 20 and one row of 10. The forms hold 375 letters.

# 2. What was known, and what is owed

- **CypherSolver** (D. Bourdeau and contributors), catalogue entry 9204: "no interlinear decipherment or associated reading identified". There is no transcription, key or reading of this message in the repository (commit 9f1629461, 27 December 2026), its issues or pull requests.
- **The indicator rule** is CypherSolver's (pull request no. 3206). No order for key number 87 is held there.
- **The search program** is CypherSolver's `targets/moscow1920no356/recovery/salsa.c`, used unchanged.
- **The language statistics** for the control come only from CypherSolver's general-text corpus `targets/stomoniakov1921/ru_wiki_corpus.txt.gz`. The search itself used a model that also included decryptions already in CypherSolver; the control shows the result does not depend on them.

What is new here: the transcription, the column order of key 87, the reading and its translation.

# 3. Transcription

The groups were read twice from the archive's PDF, the second time line by line at about three times the size, and every group behind a doubtful letter was cropped and compared again. This hand writes q and g alike; the decryption wants q (the soft sign) in every case tested. Four groups were changed on the second pass (ipvor to ipror, thmsq to thmiq, evoco to evaco, gonnv to qonnv). One group read on the first pass as "oddso" looks on the scan like "odotso"; as six letters it breaks the decryption (score −0.109 against 0.539), so it is kept at five.

The two four-letter groups ("evea", "dtai") are each one letter short; the decryption places the missing letter at the end of each. The 15 letters missing at the end fall in one wire block, the last sent, so plain column 2 is empty from row 5 down.

# 4. Method and control

The plaintext is written in rows of 20 and the columns are sent whole. The plain column filled by each wire block, in sending order (columns numbered 0 to 19), is

8, 16, 13, 5, 14, 18, 4, 9, 11, 1, 10, 15, 17, 3, 6, 7, 12, 19, 0, 2.

**Recovery.** `salsa.c` was run from random orders at every width from 12 to 40 with three movable five-letter gaps. Width 20 gave 0.28 a letter at first and 0.539 in longer runs, where four of eight restarts returned the identical order. The same search on the same letters shuffled scored at best −0.037 (four trials); the best other widths reached 0.10 (39) and 0.23 (40, a partial of the same text).

**Control.** With the general-text model only, the key's decryption scores 0.208 a letter; 1,000 random orders of the same 20 columns score −0.414 on average (s.d. 0.035, best −0.289): z = 17.9, none reaching it. `check.py` recomputes this from a CypherSolver clone.

# 5. Counts

Words are counted with "stop" and "tchk" as words and the separator x not counted. Stretches not read are counted as one word per six letters.

| class | words | meaning |
|---|---|---|
| exact | 27 | every letter as the key gives it from the transcription |
| look-alike | 3 | only letters this hand writes alike, or lost cells |
| restored | 8 | only lost cells, filled from the sense |
| repaired | 20 | other letters changed, mostly Morse slips (s/i, g/z, k/c, h/s, a/r, e/i) |
| not read | 6 | |
| **total** | **64** | exact 42.2%; with look-alikes 46.9%; with restored 59.4%; identified 90.6% |

# 6. Reading and translation

Russian in Latin letters as on the wire (q = soft sign, x = separator, tchk = *tochka*, full stop). Letters I changed or supplied are in brackets; [...] is not read.

> pere[d]aite x bronskomu x chto vse ego sh[if]rovki [z]ashifr[o]van [...] o[c]hevidno [s]delany nepravilqno [i]z vosqmi ego telegr[a]m[m] rasshifrovany tolq[k]o dv[e] sto piat[q]desiat s[h]estq per[v]aia i vtoraia [s]top po[l]u[c]heny kopii va[s]hih shifrovok s kurqer[o]m i[z] nih ne ras[s]hif[r]ova[l]isq chety[re] no[l]q dev[i]a[t]q i chet[y]r[e] o[d]in shes[t]q [a]b[z]ac x registru [...] pro[s]i[m] nomera chetyr[e] nolq dv[a] i chetyre semq [...] povtorit[e] nas[h]im shifrom tak [...] ne ra[s]shifrovyv[aet]sia tchk

Translation:

> Tell Bronski that all his cipher telegrams are [...] evidently made wrongly. Of his eight telegrams only two have been deciphered: one hundred and fifty-six, first and second [parts]. Stop. Copies of your cipher telegrams have been received by courier; of them four did not decipher: nought nine and four one six, paragraph; register [...] we ask numbers four nought two and four seven [...] repeat in our cipher, since [...] does not decipher. Full stop.

The unread stretches are: eight letters after *zashifrovan-* (the key gives `nyeninoi`), one letter after *registru* (`p`), about fifteen letters after *sem'* (`seaqotx?vipekax`), and eleven letters after *tak* (`kamunig?oni`; perhaps *kak my ni odnoi*, "since we [cannot read] a single one", but this is not counted). The word *abzac* ("paragraph") needs one lost letter and one Morse slip and is counted as repaired.

**Setting.** Mieczysław Broński (Bronski) headed the Soviet mission in Vienna in 1920–1921; CypherSolver holds his own NINA cipher radiograms of 1920 (`targets/bronski1920no160`). Berlin was the relay between Moscow and Vienna, which is why Moscow asks Berlin to pass the message on.

# 7. Limits

- One copy only, with its third form missing. The 20 repaired words and the 6 unread words could be settled only by a second reception.
- The reading has not been checked by a second reader or by a native reader of Russian.
- Prior publication. I found no reading of this message in CypherSolver, its issues and pull requests, Zenodo, the AI Decipherment Register, the repositories of other solvers working on this traffic, or a web search (27 December 2026, 04:15–04:25 UTC). In print, *Dokumenty vneshnei politiki SSSR* III (nos. 185–220, 23 November–13 December 1920) and *Sovetsko-germanskie otnosheniia* II (nos. 155–158) do not print it, and A. Nowak's study of Kopp's reports (2025) does not cite it. V. L. Chernoperov's book on Kopp was not searched.

# Data

The data package (CC BY 4.0) holds the transcription, `key.json`, `reading.json`, `decryption.txt`, `words.tsv`, `check.py` and its output. `python3 check.py` recounts section 5; `python3 check.py /path/to/cyphersolver` also runs the control of section 4.
