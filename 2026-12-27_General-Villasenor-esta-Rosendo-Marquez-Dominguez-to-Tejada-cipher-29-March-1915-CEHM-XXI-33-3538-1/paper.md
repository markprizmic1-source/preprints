---
title: "\"General Villaseñor, está Rosendo Márquez\": a cipher message from Lieutenant Colonel M. E. Domínguez to Colonel Carlos Tejada, Veracruz to Tehuacán, 29 March 1915, read from the ciphertext (CEHM-Carso, XXI.33.3538.1; CypherSolver catalogue 11452)"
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

On 29 March 1915 Lieutenant Colonel M. E. Domínguez wrote from Veracruz, the seat of Venustiano Carranza's government, to Colonel Carlos Tejada at Tehuacán. Seven words of the message are in a number cipher of 48 two-figure groups. No key and no decipherment of the time is known. This paper reads all seven: *mañana, parte, fondos, Villaseñor, Rosendo, Márquez, refuerzo*. Domínguez tells Tejada to get in touch with General Villaseñor, who is at the railway station Rosendo Márquez, and to ask him for reinforcements.

The key is a table of three rows of ten letters. Several tens digits share a row, and the unit gives the column. It was recovered from the ciphertext, in two steps: a computer search that knew only this form of table, then completion word by word.

**47 of the 48 groups fit one letter to each cell of the table.** The best of 100,000 shuffles of the same letters reaches 29. If each word is left out in turn, the other six give 39 of the 40 letters they can predict. The general and the station were looked up only after the reading, and both fit: General Pedro Villaseñor was at Tehuacán in June 1915, and the station lay on the railway to that town.

# 1. The document

Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo XXI, *Manuscritos del Primer Jefe del Ejército Constitucionalista*, XXI.33.3538.1, record 16318. One leaf of pencil on lined paper.

The clear text runs, with the cipher groups in place:

> Veracruz Marzo 29 de 191[5]. Coronel Carlos Tejada, Tehuacán, Pue. Sus telegramas fechas ayer, presentados Secretario 254. 512 y 816 serán destribuidos `38-84 32-94-60-64`. estoy esclavo [?] pendiente recibir muestra [or nuestra] `55-64-53-59 57`. asi como `89-18-40. 93-18-97` Conveniente ponerse en comunicación General `39-52-36-64-87-57 32-18-113`. está `53.78.87 77 30 83-78`: `38 84 53 56 50.57-64` pidiendole `53 77 89 50 57-53 34-58`. Respetuosamente El Tte Coronel M E Domínguez.

Under the signature, in darker pencil: "Salgo miercoles con toda seguridad."

The group written "113" has two strokes before the 3. It is read as 13.

# 2. Earlier work

- **CypherSolver** (D. Bourdeau and contributors) lists the message as catalogue 11452, unread, with its first eight groups.
- **OrjanLax345** published a full transcription and a study of the message in December 2026 (repository `computational-philology-cryptanalysis`, packet `stream/cat11452`). It counts 48 groups, rejects the known four-row Constitutionalist tables, and concludes "not solved". It marks a second reading for six groups (48, 84 or 44 beside 78, 87 and 77, and 13 beside 43). The transcription used here was made separately and then compared with it. The main readings agree, except for the group taken here as 13.
- **Other searches,** 26–27 December 2026, the last at 03:53 UTC, found no reading. They covered CypherSolver's files, issues and pull requests (commit 9f16294); GitHub issues at large; seven other public repositories of historical ciphers; the AI Decipherment Register of HCPortal; Zenodo; and the web.
- **Print.** R. R. Narváez's study of Constitutionalist ciphers of 1914–1915 (2025) does not mention the message. Its figures of period key sheets were not seen.

# 3. The system

The headquarters at Veracruz usually wrote in tables of four alphabets in regular order over the numbers 1 to 100 (CypherSolver `carranza1915`; Prizmic 2026). Those tables do not read this message.

Another kind of table was in use in the same region. The telegrams of the governor of Oaxaca in 1914 (CEHM CCCLXXX.1), glossed by his clerks, use tables of three rows of ten letters in no alphabetical order. Two or three tens digits stand for the same row, so that 10 and 30, for instance, are the same letter. The unit gives the column, and each letter has one cell only. The "Clave Extra 3" of the same year (CypherSolver `murguia1914`) also has rows of ten shared by pairs of tens digits, and it gives single signs to *ñ* and *ll*.

That form was taken as a working hypothesis.

# 4. How the key was found

**Search.** `solver.cpp` places 26 letters in a grid of 3 × 10 cells and assigns each tens digit to a row. It scores the seven groups of numbers, with their word limits, by four-letter sequences from a Spanish frequency list. No word of the message was supplied.

- Ten runs on the real text score between −368.8 and −357.7.
- One hundred runs on shuffled groups score at best −388.4 (median −417.6).
- Eight of the ten real runs put the tens digits in the same three sets: 1, 5, 7; 3, 4; 6, 8, 9. The other two agree on 1, 5, 7 and run the last two sets together.

The search did not give the reading. Its best output is *pologo forme castan porqueo recuerda hizonelar ranesta*. The search knew neither *ñ* and *ll* as single signs nor proper names.

**Completion.** The grouping of the tens digits and strings such as *recuerzo* and *porqueo* led on:

1. *pidiéndole* + `53 77 89 50 57 53 34 58` = **refuerzo**.
2. Its letters, with *así como* + `89 18 40 93 18 97`, give **fondos**, and with *recibir nuestra* + `55 64 53 59 57`, **parte**.
3. Those values alone turn `53 78 87 77 30 83 78` into **rosendo**.
4. The next word, `38 84 53 56 50 57 64`, is then *?arque?*: **Márquez**, with 64 written for 34.
5. *serán destribuidos* + `38 84 32 94 60 64` = **mañana**, with *ñ* = 32.
6. The general's name, `39 52 36 64 87 57 32 18 13`, ends in *-aseñor*: **Villaseñor**, with *ll* as the single sign 36.

# 5. The table

| tens \\ unit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, 5, 7 | u | · | i | r | · | p | q | e | o | t |
| 3, 4 | n | · | ñ | · | z | · | ll | · | m | v |
| 6, 8, 9 | (n) | · | · | d | a | · | · | s | · | f |

A dot marks a cell that does not occur.

| Groups | Word |
|---|---|
| 38 84 32 94 60 64 | mañana |
| 55 64 53 59 57 | parte |
| 89 18 40 93 18 97 | fondos |
| 39 52 36 64 87 57 32 18 13 | v-i-ll-a-s-e-ñ-o-r |
| 53 78 87 77 30 83 78 | rosendo |
| 38 84 53 56 50 57 64 | marque(z) |
| 53 77 89 50 57 53 34 58 | refuerzo |

Two groups are irregular. In *Márquez* the last group is 64 (*a*) where 34 (*z*) is expected. In *mañana* the second *n* is 60, while *n* stands elsewhere at 30 and 40. Both would be the same slip, a 6 for a 3 in the tens place. They are left as written.

# 6. Tests

`check.py` recounts these numbers.

- **One letter per cell.** 47 of 48 groups agree (97.9%); the exception is the *z* of *Márquez*. The 48 letters were shuffled among the groups 100,000 times. The best shuffle reaches 29.
- **Each word from the other six.** With one word left out, the remaining six give 39 letters right of the 40 whose cells they contain. *Fondos* and *rosendo* come out complete, *-aseñor* and *refuer-o* nearly so.
- **What rests on one word.** *v, i, ll, p, t* and *q*, and the regular *z*, occur once each. They rest on the word in which they stand.
- **Outside evidence, looked up after the reading.**
  - **The general.** Pedro Villaseñor wrote to Carranza from Tehuacán on 30 June 1915, on paper headed "Correspondencia particular del General Pedro Villaseñor" (CEHM XXI.43.4747.1). The day before, the general artillery stores at Veracruz issued 50,000 Mauser cartridges to "C. General Pedro Villaseñor" (XXI.43.4741.1).
  - **The station.** Rosendo Márquez was a station of the Ferrocarril Mexicano del Sur, on the line from Puebla to Tehuacán, listed between Tepeaca and Tecamachalco. It bore the name of a former governor of Puebla.

# 7. The text

Cipher words in capitals; accents and punctuation are editorial.

> Coronel Carlos Tejada, Tehuacán, Pue. Sus telegramas fechas ayer, presentados Secretario. 254, 512 y 816 serán destribuidos MAÑANA. Estoy esclavo [?] pendiente recibir nuestra PARTE, así como FONDOS. Conveniente ponerse en comunicación General VILLASEÑOR, está ROSENDO MÁRQUEZ, pidiéndole REFUERZO. Respetuosamente, el Teniente Coronel M. E. Domínguez. Salgo miércoles con toda seguridad.

> *Your telegrams of yesterday have been laid before the Secretary. 254, 512 and 816 will be distributed tomorrow. I am tied here [?] waiting to receive our share, and funds. You should get in touch with General Villaseñor, who is at Rosendo Márquez, and ask him for reinforcements. Respectfully, Lieutenant Colonel M. E. Domínguez. I leave on Wednesday for certain.*

**The sender** is very probably Mariano E. Domínguez. A letter from Carlos Tejada to Carranza, of 10 December, introduces "el C. coronel Mariano E. Domínguez", of the brigade that Tejada commanded (CEHM XXI.63.6996.1). He seems to have been at headquarters on Tejada's business, waiting for funds and supplies. 29 March 1915 was a Monday, so he meant to leave on the 31st.

**The numbers** 254, 512 and 816 are in clear. They may be the numbers of Tejada's telegrams or quantities of goods; the message does not say.

# 8. Limits

- One reader made the transcription, in two passes over the scan.
- The solver's own output is not a reading. The words were completed from its table, and the tests in section 6 carry the claim.
- 48 groups are few. The seven letters that occur once cannot be checked inside the message.
- *Esclavo* and *muestra/nuestra* are doubtful clear words.
- Whether Villaseñor already ranked as general in March 1915, and whether he was then at that station, has not been confirmed in another document.
- No other message in this table is known.

# 9. Data

The data file holds the transcription, the key, the solver with its output, the script that makes its word list, and `check.py` with its output. No archive image is reproduced.

# References

- CEHM-Carso, Fondo XXI: XXI.33.3538.1 (record 16318), <https://visor.cehm.org.mx/assets/docx/fondos/jzd/XXI/33/3538/1/XXI.33.3538.1.0001.jpg>; XXI.43.4741.1 (record 14254); XXI.43.4747.1 (record 14453); XXI.63.6996.1 (record 18631).
- CEHM-Carso, Fondo CCCLXXX.1, telegrams to the governor of Oaxaca, 1914: 1.56, 1.72, 1.74 and 1.100.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue 11452; `targets/carranza1915` (Prabal Gupta), `targets/murguia1914`, `targets/canseco1914`; commit 9f16294, 27 December 2026.
- OrjanLax345, *computational-philology-cryptanalysis*, packet `stream/cat11452`, <https://github.com/OrjanLax345/computational-philology-cryptanalysis>, commit 3839188, 27 December 2026. MIT licence.
- R. R. Narváez, "Algunos casos criptográficos del movimiento constitucionalista, 1914-1915", *Historia Mexicana* 75/2 (2025), 841 ff.
- M. V. Prizmic, "Del libro de claves al disco cifrador: tres correspondencias cifradas del gobierno mexicano, 1885-1915" (2026), doi:10.5281/zenodo.24233389.
- On the station: "El Ferrocarril Mexicano del Sur, estación Oaxaca", *El Bable* (14 August 2018), <http://vamonosalbable.blogspot.com/2018/08/el-ferrocarril-mexicano-del-sur.html>; *Mirada Ferroviaria* 13, <https://miradaferroviaria.cultura.gob.mx/files/revistas/mf_13.pdf>.
