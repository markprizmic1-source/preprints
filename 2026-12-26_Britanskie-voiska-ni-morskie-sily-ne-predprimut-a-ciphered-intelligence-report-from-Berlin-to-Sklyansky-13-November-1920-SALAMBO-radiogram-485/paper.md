---
title: "\"Britanskie voiska ni morskie sily ne predprimut\": a ciphered intelligence report from Berlin to Sklyansky of 13 November 1920 on the Crimean evacuation and Entente traffic through Danzig (SALAMBO radiogram no. 485; CAW-WBH I.301.8.660, part 7, pp. 35–36), read with a key recovered by others"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 26 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

The Polish radio intelligence files of 1920 in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.660) hold the intercepted copy of a SALAMBO letter radiogram from the Soviet mission in Berlin to Moscow: no. 485 of 13 November 1920, signed Kopp on the wire and addressed inside to E. M. Sklyansky. Its indicator 20689 gives key number 20 and 689 letters. CypherSolver holds a provisional 29-column order for key number 20, recovered from another Kopp radiogram (kopp1920no535). Applied unchanged to this message, it gives Russian text. Against 1,000 shuffled orders the key scores z = 17.4, with no shuffle reaching it, and an annealing search from random orders on the same tape found the same order in three of four runs.

The Polish copy has 654 of the 689 letters, and its cursive confuses o and v, n, u and m, e and c, and s and h. Of 105 words, **38 come whole from the key (36%)**, 63 more are identified with one or more letters supplied by me and shown in brackets, so that **101 are identified in all (96%)**, and 4 are not read: the name of the person the report is "from", and about three words before the last word. **This is not a first break of the cipher or of the key**: the system is known and the order is CypherSolver's. To my knowledge the text of this radiogram has not been read or printed before; the limits of that check are in section 7.

The report says that informed circles in Berlin know of an order to the British fleet to help the refugees from the Crimea, but that neither British troops nor naval forces will act for Wrangel; that all who arrive from the Crimea tell of panic in the army and among the people; that there are no French divisions in Danzig; and that the Entente is moving technical staff and matériel through Danzig and Memel, in all three thousand men and up to ten thousand horses, to form Cossack units of its own from Cossack prisoners in Poland. It ends with three battalions of French infantry in Danzig and an unread phrase closing "by treaty".

# 1. The radiogram

Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), Naczelne Dowództwo Wojska Polskiego, Oddział II, I.301.8.660, part 7, PDF pages 35–36 (WBH ff. 875–876). Two printed forms "Radjotelegram" of the Toruń station, file 2754, received 13 November 1920. No image is reproduced here. CypherSolver catalogue no. 6902.

The first form opens in clear (German and Russian in Latin letters, as written): "berlin nr 113 w 160 – volkskommissariat des auswärtigen tchitcherin moskau – funkspruch no 485 vom 13 november 1920 salambo dva nul schest vosem deviat stop". The cipher follows in groups of five letters, ten lines on the first form and eight on the second, and closes "vdio 20689 – kopp ar". The spelled indicator and the closing figures agree: 20689.

By the SALAMBO indicator rule used in this traffic, the first two figures name a key number and the last three give the number of letters. Key number 20 and 689 letters, so 23 full rows of 29 and one row of 22.

# 2. What was known, and what is owed

- **CypherSolver** (D. Bourdeau and contributors), catalogue entry 6902: the original intercept is "visually verified", with "no exact reading located". There is no transcription or reading of this message in the repository (commit 75003efb1, 26 December 2026), nor in its issues and pull requests.
- **The key.** The 29-column order of key number 20 is CypherSolver's, in `targets/kopp1920no535/key.json`, recovered from Kopp's radiogram no. 535 (catalogue 6892, indicator 20960) and marked provisional there. Without it this paper would not exist. I applied it unchanged.
- **The language statistics** used to score and to fill gaps are drawn from the decryptions of this traffic already in CypherSolver (69 of them).
- **The rule** that the first two figures of a SALAMBO indicator name the key is CypherSolver's (pull request no. 3206, "KKLLL key-book rule").

What is new here: the transcription of the two forms, the decryption, the placing of the lost letters, the reading and its translation.

# 3. Transcription

The groups were read twice from the archive's PDF, the second time line by line at about one and a half times the size of the first. The second pass changed four groups where the ink is clear (naph? to napts, ivavv to ivave, cnhln to cnlne, cdosg to cdozg). Where a cursive group can be read two ways (for instance asehi or aseki, eivot or livot), I kept the reading that gives the better decryption; `DATA_README.md` lists the other readings. The first pass is kept as `transcription_pass1.txt`.

The two forms hold 132 groups and 654 places, three of them illegible (marked ?). That is 35 fewer than the indicator declares, about seven groups. The forms give no sign of where the copyist lost them. In a columnar transposition each column is one stretch of the wire, so a lost stretch empties the lower cells of one or two columns. I placed the 35 missing cells as 10 before place 155 of the received text, 5 before place 245 and 20 before place 630, where the decryption fits best; the places are a fit, not an observation.

# 4. Method

The plaintext is written in rows of 29, and the columns are sent whole, in the key's order; the first 22 columns have 24 letters and the other 7 have 23. The send order (columns numbered 0 to 28) is

13, 15, 4, 11, 0, 25, 1, 17, 22, 24, 28, 18, 20, 26, 2, 16, 19, 7, 12, 27, 3, 6, 10, 23, 21, 5, 9, 8, 14.

**Control.** On the same gapped tape, the key's decryption scores 0.2504 in mean log-likelihood ratio against the letter statistics of section 2. One thousand random orders of the same 29 columns score −0.6239 on average (standard deviation 0.0503, best −0.4814). The key stands 17.4 standard deviations above them and no shuffle reaches it. Separately, simulated annealing from random orders on the gapped tape returned the identical order in three of four runs. `check.py` recomputes the first figures.

**Reading.** The decryption was read row by row. Where the received letter makes no Russian and a cursive look-alike does, I supplied the look-alike in brackets; where a lost cell falls inside a word, I supplied the letter the word needs, also in brackets. `reading_rows.txt` gives every one of the 689 cells, marked as given by the key, changed, filled or not read; `words.tsv` gives the status of each word.

# 5. Counts

| | count | share |
|---|---|---|
| cells given by the key as they stand | 540 of 689 | 78.4% |
| letters changed to a look-alike | 85 | |
| lost cells filled from the sense | 36 | |
| cells not read | 28 | |
| words whole from the key | 38 of 105 | 36.2% |
| words identified with letters in brackets | 63 | |
| words identified in all | 101 of 105 | 96.2% |
| words not read | 4 | |

The commonest changes, received to read: o to v 7, v to o 7, s to h 5, n to m 5, e to c 4, u to n 3. They are the confusions of the Polish operator's hand and of the copy, and they are the reason so few words come out letter-perfect. The 36% is the figure that depends on nothing but the copy and the key; the 96% depends on my brackets.

# 6. Reading and translation

The text is Russian in Latin letters. On the wire q stands for the soft sign, w for *ю*, j for *ж*, and x for a word space. Letters in brackets are mine; [name?] and [...] are not read.

> x Sklianskom[u] x ot x [name?] x [v] zdes[h]nih osvedo[m]itelqnyh krugah i[m]eiutsia svedeniia chto a[n]gl[i]iski[i] f[l]ot polu[c]hil prikazanie sodeis[t]v[ov]atq kry[m]ski[m] bejencam no chto britan[s]kie [v]ois[k]a ni [m]orskie [s]ily ne predprim[u]t nikak[ih] deistvii d[l]ia p[o]dderjk[i] x [V]r[a]ngeli[a] x s[t]op vse priezja[iu]s[hch]ie iz x Kr[ym]a peredaiut o panichesk[o]m nastroen[i]i kak v [ar]mii tak i v nas[e]leni[i] stop iz [n]esk[o]lqkih isto[ch]n[i]ko[v] imeiu svedeniia [ch]to d[v]e franc[u]zskie divizii [v] x Dancige [x] ne na[h]o[d]iatsia st[o]p t[och]no [u]stanovleno [ch]to Antanta pro[v]ozit c[h]e[r]ez Dan[ci]g x [i] x Memelq x t[eh]nicheskii [i] perso[n]al i material vse[go] tri ty[s]ia[ch]i [ch]elo[v]ek do d[e]siati x tysia[ch] loshadei pre[dn]aznac[h]en[n]yh [d]l[ia] [f]or[m]i[r]o[va]niia kazachii svoih x [i]z [p]lenny[h] [k]azakov v x Polqshe x st[op] v [x] Dan[c]ig[e] [x] naho[d]iat[s]ia t[r]i [b]ata[l]iona fran[c]uzskoi [p]e[h]oty [...] dogo[v]orom

Translation (bracketed words are not in the text or not read):

> To Sklyansky, from [name not read]. In local intelligence circles there is information that the English fleet has received orders to assist the Crimean refugees, but that the British, neither troops nor naval forces, will undertake any action to support Wrangel. Stop. All who arrive from the Crimea report a panic mood both in the army and among the population. Stop. From several sources I have information that two French divisions are not in Danzig. Stop. It has been firmly established that the Entente is bringing through Danzig and Memel technical personnel and matériel, in all three thousand men and up to ten thousand horses, intended for forming Cossack [units] of its own from Cossack prisoners in Poland. Stop. In Danzig there are three battalions of French infantry [...] by treaty.

**Notes on the reading.** *kazachii svoih* ("Cossack ... of its own"): the noun after *kazachii* is not written; "units" is supplied. *dve francuzskie divizii v Dancige ne nahodiatsia* reads literally "two French divisions are not in Danzig", and seems to deny a report of two divisions there. *vse[go] tri ty[s]ia[ch]i*: received "vsema tritysiaih"; *vsego* needs two letters changed (m to g, a to o) and is the least certain of the bracketed readings in this sentence. *t[r]i [b]ata[l]iona*: received "tsi beta?iona"; the r is supplied.

**Date and place.** The report is dated 13 November 1920, the days of the evacuation of Wrangel's army from the Crimean ports. Its subject, Entente traffic through Danzig and Memel and Cossack formations from prisoners in Poland, belongs to the same weeks.

# 7. Limits

- **One reader.** The transcription and the reading were each made by a single reader and have not been checked by a second. A reader of Russian should check the text before it is used as evidence; the translation is not to be quoted as settled.
- **Copy errors.** 85 letters are changed to look-alikes. Most changes are forced by the sense; some (noted above) are not.
- **The lost letters.** Their places are fitted, not seen; a second reception of no. 485, if one survives, would test them.
- **The key** is the order CypherSolver marks provisional. That it reads this message, and that a search from random orders found the same order again, supports it for key number 20 in November 1920.
- **Prior publication.** I checked CypherSolver's repository, issues and pull requests, five other public cipher repositories (prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab, JOPPA5/hcsolve), Zenodo and the open web on 26 December 2026 (last at 23:11 UTC). I did not search the printed collections *Dokumenty vneshnei politiki SSSR*, vol. III, or *Soviet–German Relations*, vol. II, for a clear text of this report; it may be printed there.

# 8. Data

The data deposited with this paper (CC BY 4.0): `transcription.txt` (second pass) and `transcription_pass1.txt`; `key.json` (the order, its source, and the gaps); `decryption.txt`; `reading_rows.txt` (the reading cell by cell); `words.tsv` (the status of each word); `check.py`, which recomputes every count in section 5 and, given a CypherSolver clone, the control of section 4; and its output `check_output.txt`.

# References

- Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), I.301.8.660, part 7, PDF pp. 35–36. Scan: <https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf>
- CypherSolver (D. Bourdeau and contributors), catalogue entry 6902, and `targets/kopp1920no535/key.json`. <https://github.com/dbourdeau/cyphersolver>
- *Dokumenty vneshnei politiki SSSR*, vol. III. Not searched for this report.
- *Soviet–German Relations*, vol. II, 1919–1922. Not searched for this report.
