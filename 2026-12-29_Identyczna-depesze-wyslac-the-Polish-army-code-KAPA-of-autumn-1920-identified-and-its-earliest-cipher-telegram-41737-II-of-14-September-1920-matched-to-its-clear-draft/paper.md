---
title: '"Identyczną depeszę wysłać": the Polish army code "KAPA" of autumn 1920 identified, and its earliest cipher telegram (41737/II, 14 September 1920) matched to its clear draft'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: 'Working paper v1, 29 December 2026'
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Eleven cipher telegrams of the Polish General Staff from October to December 1920 are in a code that has not been read. They were sent to the army commands for Colonels Rybak, Bołdeskuł and Hempel, to Lieutenant Dukiet, to the Armistice Commission and to the 18th Infantry Division. Their five-figure groups make sense only when cut into three-figure units. They are numbers 6260–6263 and 8971–8982 of the CypherSolver catalogue, held there without a reading. This note adds a twelfth sheet to the set and gives the first fixed point in the code.

- **The twelfth sheet.** Telegram 41737/II of 14 September 1920, from the High Command to the commands of the 2nd, 3rd, 4th and 6th Armies (CAW-WBH I.301.8.640, part 7, PDF p. 26), is in the same code. 113 of its 123 units occur on the other eleven sheets; texts with the same digits shuffled average 60.6 (z = 9.5). It is the earliest known sheet of the code.
- **Its clear draft.** The draft of the same telegram survives in the Cipher Bureau's office file (I.301.8.647, part 1, PDF p. 34). It has the same number 41737, the stamp "Szyfrowano: 14.9.1920" and the note "Hughes Szyfr." It orders the armies to report by cipher telegram when the message arrived, which officer deciphered it and how long that took. It also asks for a list of the commands that hold **the code "KAPA"**.
- **The code's name.** Krzysztof Leszczyński reports that the Cipher Bureau brought in a new system called "Kapa" in mid-September 1920, in place of "Ceha". A test telegram of 14 September asking who holds "KAPA" is therefore very probably the first message in that code. The eleven later sheets are in the same code, so **the three-figure code of October–December 1920 is very probably "KAPA"**.
- **First values.** Matching the cipher to the draft fixes eight values, each by two places or by firm neighbours: *wy* 405, *sła* 020, *ć* 395, *prze* 749, *do* 913, *i* 673, and *szyfr* 232 + *ow* 998. The rest of the alignment is not settled.

**What this is not.** It is not a decipherment. The text of 41737 is known from its draft (100% of its words), not from the code. None of the other eleven sheets is read here (0%). The units of 41737 make up only 30.2% of the units on those sheets, so the draft alone cannot open them.

**Status.** As far as checked on 29 December 2026, nobody has published the identification of this code as "KAPA", the draft of 41737, or any value of the code. The checks covered: CypherSolver at commit `b493608da0`, with its issues and pull requests; GitHub code search; seven other solvers' repositories; Zenodo; the AI Decipherment Register; and web searches. CypherSolver lists 41737 only as a held entry with no reading. **Not searched:** printed collections of documents and the army-side files at CAW (series I.311), which are not online.

# The documents

**The cipher sheet.** CAW-WBH I.301.8.640, part 7 (scan `I_301_8_640_7.pdf`), PDF p. 26. Register number 41737/II, 14 September 1920, to the 2nd, 3rd, 4th and 6th Army commands. It has 74 five-figure groups (370 digits), transcribed twice from the scan and checked against an independent machine reading. They agree in every group.

**The draft.** CAW-WBH I.301.8.647, part 1 (scan `I_301_8_647_1.pdf`), PDF p. 34, archive folio 32. It is a typed text on the High Command's form, addressed "Do Dow Armji" with the note "Hughes Szyfr.". Pencil marks give "Nr. 41737", "Koncypient: 41737/II", "Wysłano 14/9" and "Hughes-Węgr[…]"; there is also a stamp "Szyfrowano: 14.9.1920" and an initialled signature. The text:

> Meldować natychmiast telegraficznie i szyfrowo datę i godzinę odbioru niniejszego szyfrogramu, nazwisko oficera deszyfrującego oraz ile czasu zajęło deszyfrowanie. Identyczną depeszę wysłać do podległych jednostek które otrzymały kod "KAPA". Przesłać jaknajprędzej wykaz dowództw posiadających kod "K A P A".

*Report at once, by telegraph and in cipher, the date and hour this cipher telegram was received, the name of the officer who deciphered it, and how long the deciphering took. Send an identical message to the subordinate units that have received the code "KAPA". Send as soon as possible a list of the commands that hold the code "KAPA".*

Both the number and the date agree, and the draft calls for encipherment by Hughes, the line by which a cipher telegram to the four armies would go. The draft has 36 words. In the second "KAPA" the letters are typed spaced out.

# The code

**Units.** The groups are joined, with the first group kept, and cut in threes from the first digit. On 41737 this gives 123 units and one digit of fill. Cut this way, 113 of the 123 units are found on the other eleven sheets. Cut from the second or third digit, only 62 are. Over 2,000 texts made of 41737's digits shuffled, the mean is 60.6 (s.d. 5.5, highest 77), so z = 9.5. The twelve sheets together have 1,966 units and 504 different values.

**Kind of code.** The draft has 36 words and 262 letters; the cipher has 123 units, so the average is about 2.1 letters per unit, a little more if some units stand for punctuation. The code is therefore mostly syllabic, with a few whole words. Some items have more than one group. The two "kod KAPA" blocks are 743 342 938 097 206 731 and 743 252 938 097 644 731: they share 743, 938 097 and 731, but differ in the second and fifth units. Likewise *szyfr* is 232 in *szyfrowo* and *deszyfrowanie*, but 232 does not appear in *deszyfrującego*. The Bureau's instructions in the same file tell clerks to vary their groups, but for Kod St I (647/1, p. 37), not for KAPA.

**Name and history.** Leszczyński (2023, p. 154, citing his *Polskie szyfry 1919–1945*, 2019, p. 76) gives the sequence:

- Order 25989/II of 16 July 1920 brought in the code "Ceha" in place of the St and Jota codes and the compromised Dyw 1, while Kod St I and the cipher St III stayed in force.
- A cipher "Rota" followed.
- In mid-September the Bureau brought in "Kapa" in place of Ceha.

Leszczyński calls Kapa a cipher; the draft of 41737 calls it a *kod*. A telegram of 14 September asking for a list of the commands that hold "KAPA" fits the start of a new code exactly. The other eleven sheets are in the same code, so they are very probably KAPA too. That inference rests on two points: the shared vocabulary above, and the fact that no other three-figure system turns up in these files. Another sheet labelled "Szyfr ROTA" (37422, 21 August) is in a different system: it shows no link to these units under any digit permutation (best score 214 against 199–207 for shuffled controls).

# The match

Only the units fixed by two places, or held between firm neighbours, are given here.

| Units (position in 41737) | Value | Words in the draft |
|---|---|---|
| 405 020 395 (71–73) | wy-sła-ć | *wysłać* |
| 913 (74) | do | *do* (the word after *wysłać*) |
| 749 020 395 (97–99) | prze-sła-ć | *Przesłać* |
| 673 (13, 48, 62) | i | *i* (godzinę), *i*-le, *I*-dentyczną |
| 232 998 (8–9, 57–58) | szyfr-ow | *szyfrowo*, *de-szyfrowanie* |
| 743 … 938 097 … 731 (89–94, 116–121) | kod "KAPA" | the two places of *kod "KAPA"* |

The order of the words is that of the draft. *wysłać* and *Przesłać* are 26 units apart, with *-sła-ć* repeated, and the two *kod "KAPA"* blocks are 27 units apart. Those distances fit the draft. On the other sheets, 749 020 (*prze-sła*) occurs again in 6261, Kuliński to Rybak of 20 November, where *przesłać* is a likely word. How the six units of each KAPA block divide among *kod*, the quotation marks and *KA*/*PA* is not settled. The other units of 41737 could be split in several ways that score about the same, and they are not given values here.

# How far this goes

Counted by units, 41737 is 123 of the set's 1,966 units, about 6%. Its 105 different values cover 556 of the 1,843 legible units on the other eleven sheets (30.2%). The other sheets need values for the remaining units. A test on the published Kod St I telegrams, with about 2,000 units of text, a codebook of the same kind and an EM fit, suggests what can be expected:

- Starting from nothing, 8–10% of units come out right.
- With 20 values given, about 16%.
- With a perfect language model and 60 values given, 48–64%.

So the draft of 41737 is a start but not a key. The best hopes are the KAPA code book itself, or more clear drafts. The army files (CAW I.311.2–6) should hold the deciphered copies as received. The Cipher Bureau file 647/3 could not be fetched (server error) and was not searched.

The pencil notes on the sheets support this picture. The sheet 8974 (48460/II, PDF p. 109) carries "59-38" and its Kod St I copy (p. 110) carries "176-94". The first number is the group count on every sheet checked, and the second looks like the clear text's word count. If so, p. 109 is a 38-word text, not the same text as p. 110 (94 words), and the Kod St I reading of p. 110 is not a crib for it.

# Earlier work and credits

- The sheets 6260–6263 and 8971–8982 were catalogued, and 41737 held, by the CypherSolver project (`research/hunt_2026-12-22/wbh_b/held.json`, commit `b493608da0`). The project did not identify the code or read any text.
- The author's paper on Kod St I telegrams of October–December 1920 (Prizmic 2026) first noted that p. 109 and six other sheets "look like another code read in three-figure units".
- The names and dates of the 1920 codes are from Leszczyński (2023).
- Scans: Wojskowe Biuro Historyczne, Centralne Archiwum Wojskowe (CAW-WBH), files I.301.8.640/1, /2, /7 and I.301.8.647/1.

# References

- Leszczyński, K. (2023). Współpracownicy Jana Kowalewskiego – twórcy polskich szyfrów 1919–1921. In G. Nowik and S. Artymowski (eds.), *Jan Kowalewski (1892–1965). Kryptolog do zadań specjalnych*. Sulejówek–Emów–Warszawa: Muzeum Józefa Piłsudskiego, ABW, ASW, Instytut Józefa Piłsudskiego. p. 154.
- Leszczyński, K. (2019). *Polskie szyfry 1919–1945. Łączność – wywiad wojskowy*. Mogilany–Ursus. (Cited through Leszczyński 2023; not seen.)
- Prizmic, M. V. (2026). "Należy wysłać niezwłocznie do atamana Petlury oficera": five Polish General Staff cipher telegrams of October–December 1920 (CypherSolver 8974, 8976, 8977, 8978, 8987). Zenodo. https://doi.org/10.5281/zenodo.25731930.
- CypherSolver (2026). https://github.com/dbourdeau/cyphersolver, commit `b493608da0`.
- CAW-WBH scans `I_301_8_640_7.pdf` (p. 26) and `I_301_8_647_1.pdf` (p. 34), wbh.wp.mil.pl/c/pages/atts/2020/6/ (via web.archive.org).

# Data

`transcriptions.txt` (all twelve sheets), `draft_and_units.txt` (the draft, the 123 units and the fixed values) and `check.py`, which recomputes every count in this note (`python3 check.py`; standard library only). Its output is `check_output.txt`.
