---
title: "\"Di conferir la voce elettorale a Baviere\": two intercepted sheets in the Venetian cipher A = Z10, read with the Venetian key (The National Archives, SP 106/10, ff. 186–187 and 199; DECODE R704 and R723)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Draft working note v2, 25 December 2026 (v1 of the same day; changes in section 9)
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
header-includes: |
  \usepackage{needspace}
linkcolor: blue
urlcolor: blue
---

# Abstract

Box 10 of SP 106 at Kew holds the working file of an English codebreaker of the 1620s. Two of its sheets, DECODE records R704 and R723, are written in groups of a letter and a number (`Z6 n54 m56 g42 …`), with his trial syllables above the groups. This note shows that the cipher is the Venetian state cipher known as A = Z10, in use from 1599 to 1624, whose original key sheet survives in Venice and was published by Paolo Bonavoglia in 2023. This is therefore not a first decipherment of a cipher. What is new is the identification of the two sheets, their transcription (1,033 groups), and their reading with the Venetian key: 1,029 groups (99.6%) have a value on the key sheet. The text is a letter of the Venetian Senate of early 1623 on the Emperor's decision to give the electoral vote to Bavaria, the Count of Mansfeld's engagement, the Valtelline and the Spanish match. The reading is the work of one reader: 88.0% of R704 is so far read as connected Italian, and R723 has been read three times, with 326 of its 340 groups (95.9%) read without doubt. The English codebreaker's own values can now be marked against the true key: 548 of his 638 legible syllables on R704 (85.9%) are right.

# 1. The two sheets

| DECODE | Kew | Content |
|---|---|---|
| R704 | SP 106/10, ff. 186–187 | Two images. A sheet headed "B.", with lines numbered 1–16 on one page and 17–31 and 34–46 on a spread. 693 groups. Lines 32–33 are not on the images, or the numbering jumps |
| R723 | SP 106/10, f. 199 | One image. A head line and lines numbered 1–13. 340 groups |

DECODE labels both "TNA_SP106/10_UND", Italian plaintext, dates 1558–1714. Over almost every group stands a syllable in the hand of the codebreaker whose worksheets fill the box. R724 (f. 204), filed beside R723, is his list of words found in R704 ("portato el proprio", "intender", "dal Palatinato", "el Pontifice", "Cesare", "la Valtelina").

R723 speaks of what "vi scrivessimo la passata settimana", so it is a weekly letter. R704 is headed "B." and begins in the middle of the business. It may be the second sheet of the same letter. That is not proved.

# 2. Earlier work

- **The English codebreaker, 1620s.** His syllables on the sheets are a partial solution made at the time (section 5).
- **CypherSolver (D. Bourdeau and contributors).** The project separated the ciphers of the box in September and October 2026 and lists R704 as "system C", a letter-and-figure syllabary, "attempted, open": the plaintext is said to be Italian, with no transcription and no alignment of the glosses. R723 is noted as "fetched, not examined". The cipher is not identified there (repository at commit 88df5c025, checked again on 25 December 2026 at 20:24 UTC; no issue or pull request names either record).
- **Bonavoglia (2022, 2023).** He describes the cipher A = Z10 and reproduces its original key sheet (2023, Figure 1). He does not mention the Kew sheets.
- **The Suriano edition** (Huygens Institute) describes the same key as the cipher of the Venetian resident at The Hague, 1616–1623. Its site was closed for maintenance on the day of writing; I know its description from a search summary only.
- Zenodo and GitHub were searched on 25 December 2026 (last at 20:25 UTC) for the record numbers, the shelfmark and the names in the text. No reading of either sheet by anyone else was found.

# 3. The cipher

The key sheet (Archivio di Stato di Venezia, Consiglio dei Dieci, Cifre, chiavi e scontri di cifra, busta 1, f. 3) has an encipher side and a decipher side. Its design:

- **Z1–Z20** are the single letters (Z10 = a, which gives the cipher its name; Z6 r, Z8 l, Z9 d, Z11 n, Z12 o, Z16 e, Z17 u, Z19 s).
- **b, g, m, n** with a number carry the syllables. The tens digit is the consonant and the units digit 1–5 is the vowel a e i o u: b1–b5 pa–pu, b11–b15 pra–pru, b31–b35 ra–ru, b41–b45 sa–su, b51–b55 sca–scu; g41–g45 la–lu, g51–g55 ma–mu, g61–g65 na–nu; m1–m5 ba–bu, m11–m15 ca–cu, m31–m35 da–du, m61–m65 ga–gu; n1–n5 sta–stu, n21–n25 ta–tu, n41–n45 va–vu, n51–n55 za–zu.
- **The other units** of each decade are words: b10 lettere, b20 mente, b26 far, b38 one, b46 per, b49 più, g17 esse, g20 et, g26 non, g28 nostr, g48 have, g56 in, g57 il, m8 al, m16 amb(asciator), m17 an, m27 che, m29 con, m38 capit, m56 del, m57 dal, n8 quel, n9 quant, n10 quest, n20 nel, n40 Signor, n59 Spagnoli.
- **d1–d10** are the figures 9 to 0.

I read the decipher side of Bonavoglia's figure into a table of 295 entries (`key_z10.tsv`). Two entries used in the text below are doubtful readings of the figure.

The match with the Kew sheets is exact in design and in detail. Every one of the 141 distinct groups of R704 has an entry on the key sheet, and the values make Italian.

# 4. Transcription and counts

The groups were transcribed from the DECODE images by one reader. No image is reproduced here.

| | R704 | R723 |
|---|---|---|
| Numbered lines transcribed | 44 | 14 (head line and 1–13) |
| Groups | 693 | 340 |
| Groups with a value on the key sheet | 693 (100.0%) | 336 (98.8%) |
| Groups whose reading on the sheet is doubtful | 12 | 10 |
| Groups read without doubt | 681 (98.3%) | 326 (95.9%) |
| Groups lost at a torn edge | 0 | 2 |
| Groups read as part of a connected Italian phrase | 610 (88.0%) | not counted yet |

On R723 a sign like "ph" stands twice where "pli" is wanted ("replica", "supplire"); it is not on the key sheet. In line 13 a figure 8 with a raised a stands in clear among the groups; it is not counted. The count of connected phrases on R704 is one reader's judgment, line by line (`r704_sense.tsv`). All numbers are recounted by `check.py`.

# 5. The English codebreaker against the Venetian key

On R704, 638 groups carry a legible syllable of his. 548 of them (85.9%) are the value of the Venetian key. He had seen the rule of the vowels and filled the syllable rows from it. His errors are nearly all in the words and the single letters:

| Group | His value | Key | Times |
|---|---|---|---|
| g56 | al | in | 17 |
| g57 | el | il | 10 |
| m56 | dal | del | 8 |
| g20 | que | et | 5 |
| m24 | co | cro | 5 |
| Z9 | t | d | 4 |
| n10 | quel | quest | 3 |
| g17 | gli | esse | 3 |
| g28 | gui, sig | nostr | 3 |

m24 is a case apart. The Venetian clerk writes m24 (cro) where the sense wants "co" ("costì", "cotesti", "corte"), and the codebreaker wrote the right group, m14, under it. On R723 he has g20 "et" and n8 "quell" right, and over g28 a first "quest" is corrected.

# 6. The text

Square brackets are my completions. A row of dots is text decoded but not yet understood. Spelling is that of the syllables.

**R723.** "… [..]stra(?) scritura di promessa … l'elegger Re de' Romani, il che. Nel punto che vi scrivessimo la passata settimana le nostre de … qui(?) aggiunte in replica, ci capitò l'ordinario di Roma, et in quella angustia di t[e]mpo solo acenarvi si puote alcuna cosa di quello tenessimo atinente a coteste ocorenze. Hora havendosi il modo di più pienamente supplire, vi dicemo col Sena(?)to tenersi ancor dal Imperator la risolutione di conferir la voce elettorale a Baviere, et esserne pas[s]a[to] con alcun Principe inter-posto; visi che Spagnoli se sta(?)n in aparenza per adormantar in Inghilterra(?), si mostrano di totalmente oponersi, non lo farebon però effe[tti]vamente, mentre rit[e]ngono la metà(?) del Palatinato; già pensandosi da essi, per conservar dal altra canto l'In(?)perio(?) nella lor casa, di far marit[a]r Leopoldo et dargli la sorella del Catolico, facendo(?) …" Line 13 is decoded but not understood.

**R704** (passages). "Le lettere nostre … qui alligate … per informa[ti]one l'intiero del seguito [in] questa condota del Signor Cont[e] … Mansfel[t] … con la distintione oportuna …" (ll. 1–5). "… col solo fine renderti instruto di quanto passa … comunicar l'esse-to [l'essito] del negotiato nel resto a cotesti Signor[i], et … tanto più che, essendose … la stipulatione de' capitoli, divulgato infra l'essercito d'esso Conte che va venirsene a nostro servi[t]i[o] …" (ll. 9–14). "… di che molti gli haveano [a]verto, et fatte van diverse levate con [o]portuno rinforzo delle genti necessari[e] …" (ll. 15–17). "… che ne sia portato il proprio costì; il modo di farlo ti rimanerà espresso … dal uficio che passamo con questo Amb[asciator] …" (ll. 18–20). "… intendemo da … solecitarsi da' Spagnoli la congregatione destinata sopra il negotio delle noze del Infante con … d'Ingilter[r]e, ma che in effe[t]to non si … che si tengi solo pendente il negocio …" (ll. 26–31). "… con che in corte Cesarea si pensa al[l'] ispeditione d'Amb[asciator] a quella Maestà. Chiaro si scorge il fine [a]lli quali s'adrizano tali aparenze, et quanto convenga discerner … il veleno … et guardarsene …" (ll. 34–39). "… di tener ferma l'investitura del Palatinato in Baviera, viene ultimamente comprobata da ciò che quella Maestà s'intende haverne di novo assicurato il Pontifice" (ll. 41–46).

The full decoded text, group by group, is in `r704_decode.txt` and `r723_decode.txt`.

# 7. Who wrote, and when

- The writer speaks in the plural and names the Senate ("vi dicemo … col Senato"). The sheets are a letter of the Venetian Senate to one of its envoys.
- The envoy is addressed among "cotesti Signori". The Suriano edition shows the Z10 key in use by the Venetian resident at The Hague until 1623. That suggests The Hague. London is also possible. I leave the addressee open.
- R723 reports the Emperor's decision to give the electoral vote to Bavaria as news. R704 says that the investiture is "ultimamente comprobata". The Duke of Bavaria was invested with the electorate at Regensburg on 25 February 1623. The sheets belong to the first months of 1623.
- I looked for the letter in the Calendar of State Papers, Venice, vol. 17, among the Senate's letters to the ambassador in England of March and April 1623 (nos. 793, 805, 839). None has this text. Vol. 18 and the Senate's own registers in Venice were not searched. If the minute survives in Venice, the wording of the letter is known there in clear; the Kew sheets would still be the English copy of its cipher.

# 8. Limits

- The key is not mine. It is the Venetian sheet as published by Bonavoglia, read by me from his figure at the size printed.
- One reader: three passes on R723 and about one and a half on R704. 22 groups are doubtful and 2 are lost at torn edges. No second reader has checked the transcription.
- Of the ten doubtful groups of R723, three are marked because the figure on the sheet does not look like what the sense wants (l. 5 g61 for "Senato", l. 10 n21 for "metà", l. 11 g56 for "Imper-"); two are overwritten or blotted (l. 2, l. 11); the rest stand at tears or blots. A further pass on these images will not settle them.
- The connected text is incomplete: lines 1, 5–8, 24–25 and 40 of R704 and line 13 of R723 are decoded but not yet understood. Some of this will be my misreadings of single figures.
- The link between the two sheets, the addressee and the exact date are not settled.
- The Suriano edition's page on the key and the Venetian registers were not seen.

# 9. Changes in version 2

Version 1 gave R723 after one pass: 342 groups, 334 with a key value, 9 doubtful, 6 not read. Two more passes changed 18 places. The main ones: three groups given as unread are now read, all three with doubt (l. 0 first group; l. 8 "stan" and "Inghilterra"), and a fourth unread place in l. 13 proved to be a figure written in clear; l. 2 now opens with b23 "qui", doubtful, where v1 had b33 "ri"; l. 11 g34 "io" replaces g48, giving "l'Imperio"; one group counted in error in l. 5 is removed, and in l. 13 one lost group is dropped and another marked at the tear; n13 in ll. 9 and 13 and m14 in l. 12 are no longer doubtful; three groups are newly marked doubtful (section 8). R704 is unchanged.

# References

- Bonavoglia, P. (2022). The ciphers of the Republic of Venice: an overview. *Cryptologia* 46(4). https://doi.org/10.1080/01611194.2021.1901797
- Bonavoglia, P. (2023). Ottavian Medici and the decline of Venetian cryptography. *Proceedings of the 6th International Conference on Historical Cryptology (HistoCrypt 2023)*, Linköping Electronic Conference Proceedings. https://ecp.ep.liu.se/index.php/histocrypt/article/view/691
- Bourdeau, D., and contributors. CypherSolver. https://github.com/dbourdeau/cyphersolver (targets/sp106r704, sp106box10).
- DECODE database, records 704, 723, 724. https://de-crypt.org/decrypt-web
- Hinds, A. B. (ed.) (1911). *Calendar of State Papers Relating to English Affairs in the Archives of Venice*, vol. 17, 1621–1623. London. British History Online.
- Huygens Institute. The correspondence of Christofforo Suriano: "Venetian cipher". https://suriano.huygens.knaw.nl/about/venetian-cipher/
