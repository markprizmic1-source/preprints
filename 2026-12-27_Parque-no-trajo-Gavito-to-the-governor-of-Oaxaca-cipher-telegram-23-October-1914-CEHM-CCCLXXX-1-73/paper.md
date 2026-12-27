---
title: "\"Parque … no trajo\": a cipher telegram from Emilio Gavito to the governor of Oaxaca, Silacayoápam, 23 October 1914, read from the sender's own clarification (CEHM-Carso, CCCLXXX.1.73; CypherSolver catalogue 11449)"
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

On 23 October 1914 Emilio Gavito, *jefe político* at Silacayoápam, telegraphed the governor of Oaxaca that a captain had arrived with his men and that Zapatistas threatened Tamazola. Four phrases, 24 two-figure groups, are in cipher. The form has no decipherment, and none has been published.

Two days later Gavito sent a second telegram: "I answer last night's message. Clarification; *Clave uno circular*", followed by 24 groups in another key. The governor's clerk wrote the letters above them. This paper shows that the second telegram repeats the four cipher phrases of the first, in the same order and with the same lengths: **parque / no trajo / sin ese / por el**. The captain had not brought the ammunition that Gavito had asked for many times.

The result is a reading from a parallel text of the time, not a solution from the ciphertext alone. The key it yields shows a regularity that was not put in: groups 30 apart stand for the same letter in **6 of the 7 cases** that occur. None of 200,000 shuffles of the same letters does as well. **22 of the 24 groups** fit one letter to each cell of the table; the other two look like slips.

# 1. The telegram

Centro de Estudios de Historia de México Carso (CEHM-Carso), *Telegramas relativos a la Revolución Mexicana*, CCCLXXX.1.73, record 375974. A form of the Telégrafos Federales, received at Oaxaca on 23 October 1914.

> Gobernador del Estado. Acaba llegar Capitan Salinas con fuerza `18-33-35-10-60-30`. tengo pedido repetidisimas veces `27-37-36-35-63-38-67` voluntarios esta no `39-29-27-31-69-61` elemento. ¿Mando Huajuapam `48-37-65-35-52`? Avisame Tamazola amagado por Zapatistas Respetuosamente E J P E Gavito

The CypherSolver catalogue prints 24 for the first group of the second phrase. The form has 27.

# 2. Earlier work

- **CypherSolver** (D. Bourdeau and contributors) lists the telegram as catalogue 11449, unread. Its folder `canseco1914` reads telegrams from the same file, among them CCCLXXX.1.74, and rebuilds the key *Clave uno circular* from the clerks' glosses. It does not mention 1.73.
- **Other searches,** 26–27 December 2026, the last at 03:53 UTC, found no reading of 1.73 and no link between it and 1.74. They covered CypherSolver's files, issues and pull requests (commit 9f16294); GitHub issues at large; seven other public repositories of historical ciphers; the AI Decipherment Register of HCPortal; Zenodo; and the web.
- **Print.** R. R. Narváez's study of Constitutionalist ciphers of 1914–1915 (2025) does not mention it. Its figures of period key sheets were not seen.

# 3. The clarification

CCCLXXX.1.74, Silacayoápam, 25 October 1914, from Gavito to the governor. The letters in the second line are the clerk's:

```
Respondo mensaje anoche. Aclaración; Clave uno circular.
45-12-33-77-17-11 20-10-16-13-32-15-30 14-24-50-31-34-11 45-10-13-33-29
 p  a  r  q  u  e  n  o  t  r  a  j  o  s  i  n  e  s  e  p  o  r  e  l
```

The division into phrases is made here. The clerk's pencil has short strokes between *sin* and *ese* and at other word ends.

**A correction.** `canseco1914` prints the third phrase as "s[24?]m ese" and leaves it unexplained. In two other telegrams of the file with clerks' glosses, 24 is *i* (1.56 and 1.72) and 50 is *n* (1.72). The phrase is *sin ese*. Of the 24 letters, 15 fall on groups whose value is known from other telegrams in this key, and all 15 agree.

The two telegrams correspond exactly:

| Phrase | 1.73, 23 October | 1.74, 25 October | Length |
|---|---|---|---|
| parque | 18-33-35-10-60-30 | 45-12-33-77-17-11 | 6 |
| no trajo | 27-37-36-35-63-38-67 | 20-10-16-13-32-15-30 | 7 |
| sin ese | 39-29-27-31-69-61 | 14-24-50-31-34-11 | 6 |
| por el | 48-37-65-35-52 | 45-10-13-33-29 | 5 |

The phrases also complete the clear text around them: *tengo pedido repetidísimas veces*, *elemento* and *¿Mando Huajuapam … ?* all need them.

The governor's message of the 24th, to which Gavito replies, was not found. That he could not read the first telegram is inferred from the word *Aclaración* and from the absence of glosses on 1.73.

# 4. The key of 23 October

| tens \\ unit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3, 6 | u | e | · | a | · | r | t | o | j | s |
| 1, 4 | q | · | · | · | · | · | · | · | p | · |
| 2, 5 | · | · | l | · | · | · | · | n | · | i |

A dot marks a cell that does not occur.

The table has three rows of ten, and two tens digits, 3 apart, stand for each row. This is the general form of *Clave uno circular* and of a third Oaxaca key, glossed on CCCLXXX.1.100 (Zimatlán, 19 September 1914). The letters and the pairing of the tens digits differ in each.

**Tests** (`check.py`):

- **Groups 30 apart.** Seven such pairs occur. Six have the same letter: 18/48 *p*, 33/63 *a*, 35/65 *r*, 37/67 *o*, 39/69 *s*, 31/61 *e*. Nothing in the comparison with 1.74 imposes this. In 200,000 random orders of the 24 letters, no case of six was found.
- **One letter per cell.** 22 of 24 groups agree (91.7%).
- **The two exceptions** are both *e*: 30 in *parque*, where the table gives *u*, and 35 in *el*, where it gives *r*. In each case 31 would be regular. In the second telegram Gavito again writes a wrong group for the *e* of *el*, 33, which is *r* in his other key.

# 5. The text

Cipher phrases in capitals; punctuation is editorial.

> Gobernador del Estado. Acaba llegar Capitán Salinas con fuerza. PARQUE tengo pedido repetidísimas veces NO TRAJO. Voluntarios ésta no SIN ESE elemento. ¿Mando Huajuapam POR EL? Avísame. Tamazola amagado por zapatistas. Respetuosamente, el jefe político E. Gavito.

> *Captain Salinas has just arrived with his force. The ammunition that I have asked for over and over again he did not bring. The volunteers here will not [serve?] without it. Shall I send to Huajuapan for it? Let me know. Tamazola is threatened by Zapatistas.*

"Voluntarios ésta no sin ese elemento" has no verb; the sense supplied is a guess.

**Context.** Four days earlier, on 19 October, Gavito had telegraphed in clear from Tlaxiaco (CCCLXXX.1.85). He asked for something to be sent urgently by way of Teposcolula, to spare him having to send men back for it, "por ser indispensable ese elemento". The form reads "remita con auxilio porque me fue mandado". *Parque* in place of *porque* would suit what follows ("por él", "ese elemento"), but the form does not have it.

Only the word for ammunition and what depended on it was put into cipher. The danger to Tamazola was sent in clear.

# 6. Limits

- One reader made the transcription, in two passes over the scan.
- The reading depends on 1.74 and on its clerk's glosses. It is not independent of them.
- The whole table (13 cells) rests on this pair of telegrams. No third message in the key is known.
- Why Gavito used this key on the 23rd is unknown.

# 7. Data

The data file holds both transcriptions, the key, and `check.py` with its output. No archive image is reproduced.

# References

- CEHM-Carso, *Telegramas relativos a la Revolución Mexicana*, CCCLXXX.1: 1.73 (record 375974), <https://visor.cehm.org.mx/assets/docx/fondos/jzd/CCCLXXX/1/73/CCCLXXX.1.73.0001.jpg>; 1.74, <https://visor.cehm.org.mx/assets/docx/fondos/jzd/CCCLXXX/1/74/CCCLXXX.1.74.0001.jpg>; also 1.56, 1.72, 1.85 and 1.100.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue 11449; `targets/canseco1914`; commit 9f16294, 27 December 2026.
- R. R. Narváez, "Algunos casos criptográficos del movimiento constitucionalista, 1914-1915", *Historia Mexicana* 75/2 (2025), 841 ff.
