---
title: "\"Hagan movimiento ... con todos los contingentes\": Adolfo de la Huerta's radio cipher message no. 134 to General Nabor A. Ojeda, 22 February 1924 (Archivo Plutarco Elías Calles, MX CM_CFCE_0020_0810, PDF p. 28)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 24 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 22 February 1924 Adolfo de la Huerta, head of the rebellion against President Obregón, sent a radio message in number cipher from Frontera, Tabasco, to General Nabor A. Ojeda at Tuxtepec, Oaxaca. A government radio station at Torreón took it down. This note gives the key and the text.

The key is a table of three rows of ten letters. The units digit gives the column, and two different tens digits can stand for each row. It was found from the message alone. Of the 100 groups, 86 stand in sure words, and 3 more form the probable opening "es y". The message orders a movement "con todos los contingentes con que cuenta la expresada plaza de Santa Lucrecia".

**Not settled:** the objective of the movement, which the message names in ten groups that decode as *santaexico*, and one further group. **This is a partial reading by one reader.** To my knowledge it is the first of this message.

# 1. The message

The source is a typed telegram form of the Telégrafos Nacionales, stamped by the radio station at Torreón, Coahuila, in a file of intercepted rebel traffic in the Calles archive (Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca; online at El Colegio de México). The sheet carries three messages. The second is headed in clear:

> núm 134. Frontera Tab 22 de Feb. Gral Nabor A. Ojeda. Tuxtepec. Oax. via radio Oaxaca. A 101. Stop.

Then come 100 two-digit groups, and the close in clear: "Saludolo afectte. El Jefe Sup de la Rev. Adolfo de la Huerta." No image is reproduced here.

One group is overtyped. In the fourth line of numbers a 3 and an 8 stand on top of each other before a 2. I read 32, which gives *contingentes*; 82 would give *contingontes*.

# 2. Earlier work

- **CypherSolver** (D. Bourdeau and contributors) lists the message as catalogue 11463, open, with no reading.
- Other messages of the same file use other ciphers and have been read by others: the contributor Zelozzzz found four letter keys (issue #3492, 24 December 2026) and states that this message is not read there; a pull request of 25 December 2026 UTC (#3772, agp1p7) reads no. 244 to Villegas. None of those keys is used here.
- No other reading was found on 24 December 2026 in CypherSolver's issues and pull requests, on Zenodo or on the web. The printed histories of the rebellion were not searched.

# 3. The key

| units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| tens 1 or 8 | l | q | o | · | r | p | t | n | s | m |
| tens 2 or 7 | · | · | ? | u | · | z | · | x | · | v |
| tens 3 or 9 | b | g | e | a | h | · | · | d | i | c |

The dots are cells that do not occur. Each row holds a stretch of the alphabet in mixed order: l to t, u to z, a to i.

**How it was found.** The message has 36 different groups. If 7, 8 and 9 as tens digits are taken as second names for 2, 1 and 3, there are 23, and the index of coincidence rises from 0.033 to 0.067, close to that of plain Spanish. The five other ways of pairing the tens digits give 0.057 or less. A search for a one-to-one substitution, scored on Spanish four-letter groups, then gives the text below.

**Checks.**

- In 13 cases both names of a letter occur. All 13 pairs fit the same letter.
- The grouping of the rows by stretches of the alphabet was not used in the search. It appeared only when the letters were put in the table.
- The search reaches this text, apart from the letters of the single groups 11 and 22, in 13 of 100 random starts, and no other text scores as well. On five shuffled copies of the message the best scores are 94 to 118 points lower and nothing is readable. On five pieces of real Spanish of the same length it finds the text, with a few rare letters wrong, in 13 to 36 of 100 starts.

# 4. The text

As decoded, with spaces added:

> es y hagan movimiento sobre santa exico con todos los coontingentes con qu? cuenta la expresada plaza de santa lucrecia

Read:

> [...] es y hagan movimiento sobre [Santa ...éxico] con todos los contingentes con qu[e] cuenta la expresada plaza de Santa Lucrecia.

> ("... and make a movement on [...] with all the forces that the said garrison of Santa Lucrecia has.")

- **The objective.** The heading announces 101 groups and the page has 100. One missing *m* (19 or 89) would give *Santa México*. No such place is known to me on this front. Puerto México, now Coatzacoalcos, was the port at the end of the railway through Santa Lucrecia, so a slip by the cipher clerk for *Puerto México* is possible. This is a guess and is not counted as read.
- **The opening.** "es y" looks like the end of a sentence that began in an earlier message; "expresada plaza" also points back to one. The group 47 (y) lies outside the table and occurs once. It may be 74 with its digits turned round.
- **The open group.** 22 stands where *que* needs *e*, which is 32 or 92; probably a slip.
- One *o* too many stands in *contingentes*.

Santa Lucrecia, now Jesús Carranza in Veracruz, was the junction of the Veracruz and Tehuantepec railways, which explains its garrison.

# 5. Limits

- One reader made the transcription and the reading. There is no blind second transcription.
- Five letters of the key rest on a single group each (z, v, b, h, y), and q on a single group read from the sense.
- Whether the movement was made is not examined here.

# 6. Data

The data file holds the transcription, the key, a script that decodes the message and recounts the numbers, the search program with its output, and a readme.

# References

- CypherSolver, <https://github.com/dbourdeau/cyphersolver>, `catalogue.json` entry 11463; issue #3492; pull request #3772; commit 42676d5, 25 December 2026 UTC.
- El Colegio de México, Repositorio, Archivo Calles, file MX CM_CFCE_0020_0810, <https://repositorio.colmex.mx/downloads/qv33s157g?locale=es>.
