---
title: "\"Polnyi boikot plebistsita\": Viktor Kopp's SALAMBO cipher radiogram no. 645 of 3 December 1920 on the communists and the Upper Silesian plebiscite, read from the ciphertext alone (CAW-WBH I.301.8.660, part 5, pp. 130–131; CypherSolver catalogue 6646)"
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

The Polish radio-intelligence files of 1920 in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.660) hold the intercepted copy of a SALAMBO letter radiogram from the Soviet mission in Berlin to Chicherin in Moscow: no. 645 of 3 December 1920, signed Kopp. Its indicator 97627 gives key number 97 and 627 letters. No order for key number 97 was known. I recovered an 18-column order from this ciphertext alone. Against 1,000 shuffled orders it scores z = 31.2 with a Russian model built from general text only, and no shuffle comes near it; no other width from 12 to 36 gives text.

The Polish copy has 121 of the 126 groups. Of 91 words, **44 come out letter for letter as the key gives them (48%)**; 15 more differ only in letters this hand writes alike; 15 only in letters lost in reception; 17 need a letter repaired, mostly one-dot or one-dash Morse slips. Every word is identified. To my knowledge this is the first reading of the message and the first recovery of this key; the limits of the check are in section 7.

The radiogram continues Kopp's no. 644. It reports that the Central Committee of the German Communists and the Left Independents propose, for the Upper Silesian plebiscite, to vote "for a Soviet republic" in general, without saying which, and it gives the case against: such a decision will disorient the workers, will not satisfy the Germans and will break the unity of the Silesian communists; a complete boycott of the plebiscite is the most expedient for agitation; only complete abstention can create a united front of all communists regardless of nationality. It asks Moscow to reconsider and to order by telegraph that the appeal be held back, and ends with the name of the Foreign Department of the Communist Party of Poland.

# 1. The radiogram

Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), Naczelne Dowództwo Wojska Polskiego, Oddział II, I.301.8.660, part 5, PDF pages 130–131. Two printed forms "Radjotelegram" of the Toruń station, file 3098, received 5 December 1920 at 20.35. No image is reproduced here. CypherSolver catalogue no. 6646.

The first form opens in clear (as written): "berlin nr 60 w 144 – tchitcherin moskau – funkspruch nummer 645 vom 3 dezember 1920 – salambo deviat sem schest dva sem stop". The cipher follows in groups of five letters, eleven lines on the first form and six on the second (marked "II", "ciąg dalszy"), and closes "97627 – kopp ar". The spelled indicator and the closing figures agree: 97627.

By the SALAMBO indicator rule used in this traffic (the first two figures name a key, the last three give the number of letters), this is key number 97 and 627 letters: 34 full rows of 18 and one row of 15. The heading count "w 144" fits 18 words of clear heading and 126 cipher groups; the forms hold 121 groups, so five groups (25 letters) were lost in reception.

# 2. What was known, and what is owed

- **CypherSolver** (D. Bourdeau and contributors), catalogue entry 6646: the intercept is "visually verified" and "no exact reading" is located. There is no transcription, key or reading of this message in the repository (commit 9f1629461, 27 December 2026), its issues or pull requests.
- **The indicator rule** is CypherSolver's (pull request no. 3206, "KKLLL key-book rule"). No order for key number 97 is held there.
- **The search program** is CypherSolver's `targets/moscow1920no356/recovery/salsa.c` (simulated annealing for one columnar transposition with movable reception gaps), used unchanged.
- **The language statistics** for the control in section 4 come only from the Russian general-text corpus in CypherSolver (`targets/stomoniakov1921/ru_wiki_corpus.txt.gz`). The search itself used a model that also included decryptions already in CypherSolver; the control shows the result does not depend on them.

What is new here: the transcription, the column order of key 97, the placing of the lost groups, the reading and its translation.

# 3. Transcription

The groups were read twice from the archive's PDF, the second time line by line at about three times the size of the first, and every group behind a doubtful letter was cropped and compared again. The hand confuses k and h, c and e, o and v, n and u. Two decisions matter for the fit:

- The last group of line 10 is written with four letters, "oivz". The fifth letter is lost inside the group, not at its end ("oi?vz").
- One group on line 2 is written "itkeop", six letters. As six letters it breaks the decryption (score 0.190 against 0.488); I take it as "itkop", the extra "e" being the receiver's.

The 25 lost letters are placed as 15 in one stretch at the end of the second form's fifth line (before the third letter of "iiaui") and two single groups earlier; in a columnar transposition each column is one stretch of the wire, so these empty part of plain column 16 and five cells each of columns 7 and 9. The places are a fit, not an observation.

# 4. Method and control

The plaintext is written in rows of 18 and the columns are sent whole. The plain column filled by each wire block, in sending order (columns numbered 0 to 17), is

12, 14, 5, 1, 6, 8, 10, 17, 0, 2, 4, 7, 3, 11, 9, 13, 15, 16.

**Recovery.** `salsa.c` was run from random orders at every width from 12 to 36 with five movable five-letter gaps. Width 18 scored 0.460 a letter; every other width scored 0.003 or less. The same search on the same letters shuffled scored at best −0.095 (four trials).

**Control.** With the general-text model only, the key's decryption scores 0.514 a letter; 1,000 random orders of the same 18 columns on the same gapped tape score −0.396 on average (s.d. 0.029, best −0.241): z = 31.2, none reaching it. `check.py` recomputes this from a CypherSolver clone.

# 5. Counts

Words are counted with "stop" (written STP) as a word and the separator x not counted.

| class | words | meaning |
|---|---|---|
| exact | 44 | every letter as the key gives it from the transcription |
| look-alike | 15 | only letters this hand writes alike (k/h, c/e, o/v, n/u, a/o, r/v, i/j) or lost cells |
| restored | 15 | only lost cells, filled from the sense |
| repaired | 17 | other letters changed, mostly Morse slips (k/c, s/i, a/r, m/n, d/b) |
| not read | 0 | |
| **total** | **91** | exact 48.4%; with look-alikes 64.8%; with restored cells 81.3%; identified 100% |

The 48% is the figure that depends on nothing but the copy and the key. The repaired words depend on my judgment; `words.tsv` lists each one with the letters the key gives.

# 6. Reading and translation

Russian in Latin letters as on the wire (q = soft sign, x = separator, c = ц, sc = щ; "ux" is written for the ending -ую; "prod" abbreviates *prodolzhenie*, "continuation"). Letters I changed or supplied are in brackets; the rest are as the key gives them.

> prod [n]omera shestq chetyr[e] c[h]etyre x ceka x germanskih kommunistov i levy[h] neza[v]isimyh poka predlagaet [u]chastie s golosovan[i]em za sovetskux resp[u]b[l]iku voobs[c]e [b]ez uk[a]zaniia kakux stp vas[h]e resheni[e] dezorien[t]iruet rabo[c]hih ne ud[o]vlet[v]orit ne[m]cev na[r]us[h]it edinstvo sile[z]ski[h] k[o]mmu[n]istov st[p] my s[c]hit[a]e[m] samym ce[l]esoobr[a]znym s to[c]hk[i] zreniia agitacii po[l]nyi boikot plebis[c]i[t]a stp uc[h]astie v golo[s]ova[n]ii v kakoi by [n]i b[y]lo forme porodit [n]ed[o]razum[e]ni[i]a oblegchit polo[je]n[i]e s[h]atki[h] elemen[t]ov [s]tp t[o]lqko polnoe voz[d]erjanie mojet sozda[t]q edinyi front vseh kom[m]unistov bez razlic[hi]ia na[c]ionalqnostei [s]tp prosim peresmotr[e]tq vopros i poka rasp[o]riaditqsia telegrafn[o] [o] zaderjanii vozzvaniia x zagranic[h]nyi otdel kompartii x polqshi x

Translation:

> Continuation of number six four four. The Central Committee of the German Communists and of the Left Independents for the time being proposes taking part [in the plebiscite] by voting for a Soviet republic in general, without saying which. Stop. Your decision disorients the workers, will not satisfy the Germans and will break the unity of the Silesian communists. Stop. We consider a complete boycott of the plebiscite the most expedient from the point of view of agitation. Stop. Taking part in the voting in any form whatever will give rise to misunderstandings and will ease the position of the wavering elements. Stop. Only complete abstention can create a united front of all communists regardless of nationality. Stop. We ask you to reconsider the question and meanwhile to order by telegraph that the appeal be held back. Foreign Department of the Communist Party of Poland.

"Your decision" in the second sentence is addressed to Moscow and must refer to an earlier instruction or to the line taken in no. 644, which is not read. The signature at the end is that of the sender whose message Kopp relays; the radiogram itself is signed Kopp on the wire.

**Historical setting.** The plebiscite on Upper Silesia was held on 20 March 1921. A recent study of the Upper Silesian communists reports that at the congress of the Communist Party of Upper Silesia on 12 December 1920, part of the delegates, supported by a KPD delegate, wanted to vote for a "Soviet republic", and that the party decided on a boycott (*Res Gestae*, Uniwersytet Komisji Edukacji Narodowej, Kraków, DOI 10.24917/24504475.10.13, citing *Czerwony Sztandar* no. 6, 24 December 1920, and Archiwum Państwowe w Katowicach, KW PZPR 102/VI/22). The radiogram shows the same dispute nine days earlier, at the level of the two parties' leaderships and Moscow.

# 7. Limits

- One copy only. The 17 repaired words cannot be made exact from this copy; a second reception (another Polish station, or a copy elsewhere) would be needed.
- The reading has not been checked by a second reader or by a native reader of Russian.
- Prior publication. I found no reading of this message in CypherSolver, its issues and pull requests, Zenodo, the AI Decipherment Register, the repositories of other solvers working on this traffic, or a web search (27 December 2026, 04:15–04:25 UTC). In print, *Dokumenty vneshnei politiki SSSR* III (nos. 185–220, 23 November–13 December 1920) and *Sovetsko-germanskie otnosheniia* II (nos. 155–158, 24 November–7 December 1920) do not print it, and A. Nowak's study of Kopp's reports (2025) and V. L. Chernoperov's article on the Foreign Commissariat and the Comintern in Germany do not cite it. Chernoperov's book on Kopp and the documentary volumes on the Silesian labour movement were not searched.

# Data

The data package (CC BY 4.0) holds the transcription, `key.json`, `reading.json`, `decryption.txt`, `words.tsv`, `check.py` and its output. `python3 check.py` recounts section 5; `python3 check.py /path/to/cyphersolver` also runs the control of section 4.
