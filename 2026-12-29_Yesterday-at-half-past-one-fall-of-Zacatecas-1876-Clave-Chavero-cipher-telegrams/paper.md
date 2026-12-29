---
title: "“Yesterday at half past one García Cadena took the city”: the fall of Zacatecas in cipher telegrams, July–August 1876, and the “Clave Chavero” (AHSEDENA XI/481.4/11288), with a telegram of General José Ceballos, March 1876"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

Three cipher telegrams in one file of the Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA) follow the loss of Zacatecas to the rebels of Trinidad García de la Cadena in 1876. In the first, General Mariano Escobedo passes on a warning, dated 3 July, that the State government is drawing in its forces and that a rising is feared. It was received on the evening of 5 July, the day after an armed attack in the city. In the other two, both of 26 August, General A. J. Condey reports from San Luis Potosí that the city fell at half past one the day before. No decipherment of the first two was seen in the file; the third has one. Condey names his key, the "Clave Chavero". It is a reciprocal alphabet already recovered by the CypherSolver project from a telegram of November 1876. The ministry's decipherment of August confirms it and settles a doubt left open there. A telegram of General José Ceballos of 8 March 1876, edited with the ministry's own translation, adds six values to a known number key.

## 1. The telegrams

All are in the series Operaciones Militares, XI/481.4, and were read from the scans published by Memórica México.[^1] Page numbers are those of the PDF files. No images are reproduced.

[^1]: <https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11288.pdf>, and the same address ending in `11516.pdf`.

| No. | File, page | Sender, place | Date | Key | Signs | Slips | Clear text |
|:-|:--------|:-------------|:--------|:-|--:|--:|:------|
| 1 | 11288, 75 | Escobedo, Monterrey | 3 Jul 1876 | E | 74 | 10 | none seen |
| 2 | 11288, 148 | Condey, San Luis Potosí | 26 Aug 1876 | V | 105 | 0 | none seen |
| 3 | 11288, 149–150 | Condey, San Luis Potosí | 26 Aug 1876 | V | 216 | 4 | 151 |
| 4 | 11516, 68 | Ceballos, Guadalajara | 8 Mar 1876 | N | 42 | 3 | 67 |

All are addressed to the Minister of War, Ignacio Mejía. A slip is counted wherever a sign must be changed, added or dropped.

## 2. The keys

**E, Escobedo.** Two letters for one, from a square of the letters *x y k b z*. The table was published by Roberto Narváez in 2015,[^2] and CypherSolver has used it for a telegram of 15 April 1876 (`escobedo1876`).[^3] It reads no. 1 as it stands.

**V, "Clave Chavero".** Eleven pairs of letters change places: *a–b, c–m, d–s, e–f, g–t, h–r, i–x, j–l, n–v, o–p, u–z*; *q* and *y* stand for themselves. An accent on a cipher letter has no effect. The eleven pairs were first recovered, without a clear text, by the contributor warrofua with Anthropic's Claude from a telegram of Abraham Bandala, Querétaro, 3 November 1876 (CypherSolver, `bandala1876`, issue 4021). *Q* and *y* were left over there, and the choice between *a* and *e* rested on the words alone. I derived the same pairs from no. 3 and its clear text before I found that entry, and no. 2 then read without a fault. What this file adds is the ministry's own decipherment of no. 3, which fixes *a* and *e* and gives *y*; the word *quitado* in no. 2, which gives *q*; the name of the key; and its use ten weeks earlier. The name may point to Alfredo Chavero, but nothing in the file says so.

**N, Ceballos's numbers.** One number for a letter, some for a word. The basic values are those I gave for a telegram to Ceballos of 16 June 1876,[^4] where the earlier sources are named. No. 4 confirms ten of them (51 *r*, 53 *a*, 54 *e*, 4 *s*, 65 *i*, 73 *n*, 67 *m*, 60 *b*, 70 *c*, 93 *v*) and adds to that table 90 *t*, 50 *o*, 10 *l*, 19 *ll*, 96 *y* and the word sign 12 *Lagos*. It also shows the key in use by 8 March.

[^2]: R. Narváez, "Algunos ejemplos de criptografía militar mexicana (1860–1879)", *Historia Mexicana* 65:2 (2015), at pp. 866–869, as cited in CypherSolver, `escobedo1876`.

[^3]: <https://github.com/dbourdeau/cyphersolver>, commit b493608 (29 December 2026).

[^4]: "Five cipher telegrams to General José Ceballos, June–December 1876", 2026, <https://github.com/markprizmic1-source/preprints>.

## 3. Zacatecas, 1876

In what follows the words that were in cipher are in italics. Accents and punctuation are supplied.

### 3.1 No. 1: the warning, 3 July

> Coronel Cabrera dice de Zacatecas que *[el] gobierno del Estado reconcentra* fuerzas de los *distritos y* que le han *denunciado* persona[s] que le *pronunciarse con* ellas[;] dicen también que necesita una *medida urgente*, lo cual se me ha anunciado con mucha anticipación.

"Colonel Cabrera says from Zacatecas that the State government is drawing in forces from the districts, and that persons have reported to him … to rise with them. They say also that an urgent measure is needed, which was announced to me long ago."

A verb is missing before *pronunciarse*. The likely sense is that the State government, or someone in it, meant to rise with the troops so gathered. The telegram does not say who.

It was received on 5 July at 8.40 in the evening. Mejía's draft answer of that day (pp. 75–76) says that he had heard this already and took it for a vulgar rumour or the product of certain passions, but that he had told General Martínez and Colonel Cabrera to be on the alert and ready to act. Nothing should be done beforehand, he adds, because that would bring on the evils they wished to avoid.

By then it had happened. Cabrera's report of 5 July (pp. 77–79) says that at a quarter to nine the night before he heard shots from the citadel, where the State's cavalry was quartered. When he went to the federal barracks of San Francisco he found it under attack by armed groups cheering for Porfirio Díaz and García de la Cadena. The attack was beaten off and prisoners were taken.

### 3.2 No. 2: the fall, 26 August, 11.15 a.m.

On 24 August Condey wired in clear that García de la Cadena was attacking the city (p. 132). On the 25th came the news that he had been driven back that morning (p. 146).

> Urgente. Telegrafista de esta oficina de la línea de Zacatecas me dice hoy a las 10 y 15 de la mañana: "Acaba de llegar diligencia a Ojo Caliente; dice cochero que *ayer a la una y media García Cadena tomó la plaza*, habiendo *quitado dos piezas al gobierno*; que ayer *mismo salió*, después de *haber cometido infinidad de abusos*." Clave Chavero. Condey.

"Urgent. The telegraphist of this office on the Zacatecas line tells me today at 10.15 in the morning: 'The stagecoach has just reached Ojo Caliente. The driver says that yesterday at half past one García Cadena took the city, having taken two guns from the government, and that he left the same day after committing no end of abuses.'"

Every one of the 105 signs is right.

### 3.3 No. 3: the governor in hiding, 26 August, 12.45 p.m.

> Urgente. Telegrafista de línea Zacatecas a las 11 y 5 ms. me dice: "Me dicen de Guadalupe: El Gobierno *no pudo salir*. Unos *dicen que gobernador escondido en* Zacatecas, otros que *se escapó*. *El coronel Cabrera escapó solo* por una *ventana de la ciudadela*; todas *las fuerzas federales y del Estado, prisioneras*. *Parte de la fuerza de Cadena* salió anoche *rumbo al Fresnillo en persecución de coronel* Álvarez, y parte *en Zacatecas* y unos cuantos *en Guadalupe*." Clave Chavero. A. J. Condey.

"… 'They tell me from Guadalupe: The government could not get away. Some say that the governor is hidden in Zacatecas, others that he escaped. Colonel Cabrera escaped alone by a window of the citadel; all the federal and State forces are prisoners. Part of Cadena's force left last night towards Fresnillo in pursuit of Colonel Álvarez, part is in Zacatecas, and a few are in Guadalupe.'"

The ministry's pencil decipherment (p. 151) agrees. Mejía answered that he had received "sus partes en cifra", in the plural, and that Colonel Ornelas and Lieutenant Colonel Medina were to advance (p. 152).

The cipher kept little secret. An undated pencil note headed León, 11.30, and signed J. Piña (pp. 158–159) gives the same report from the telegraph clerk at Guadalupe, almost word for word and all in clear. It has the hour of the capture as well: "Ayer á la una y media de la tarde tomó García de la Cadena á Zacatecas."

### 3.4 What followed

García de la Cadena did not hold the city. On 27 August Medina wired that he had been completely beaten at Las Pilas at four in the afternoon of the 26th by Colonels Lobato and Herrera (p. 169). Ornelas entered Zacatecas at one o'clock on the 27th (p. 175). When Condey's two cipher telegrams were being read in Mexico City the rebels had a few hours left.

## 4. No. 4: Ceballos, Guadalajara, 8 March 1876

> Día doce estarán *[en] Lagos ciento veinte hombres* infantería del 14, al mando capitán Loreto Mendoza, a recibir *convoy artillería*. Con la oportunidad avisaré si necesitare reforzarse *escolta*.

"On the 12th a hundred and twenty men, infantry of the 14th, under Captain Loreto Mendoza, will be at Lagos to receive the artillery convoy. I shall give notice in good time if the escort needs to be strengthened."

This is an edition: the ministry's "Traducción" is on the page before (p. 67) and agrees. Two wrong signs stand in *convoy* and one in *hombres*.

## 5. Limits

The signs were read from enlarged scans by one reader; there is no independent second transcription. Nos. 3 and 4 are checked by the ministry's clear texts, no. 2 by the same key and by the León note, which agrees on the hour. No. 1 has no outside check of its wording. Ten of its 74 signs must be changed or supplied, and its grammar is broken at *pronunciarse*. The sense there is an inference. The reports are what a stage driver and telegraph clerks said on the day. No other account of the capture was compared.

## 6. Search for earlier readings

On 29 December 2026 file 11516 was not found in the CypherSolver repository, its issues or its pull requests. The number 11288 occurs there only as a catalogue number of an unrelated paper. The keys were compared with every key file there; that search found `bandala1876`. The web and my own earlier papers gave no reading of these telegrams. Narváez's article was not seen in full, and he may name the Clave Chavero elsewhere. Printed histories of Zacatecas in 1876 were not consulted; the capture of the city is no doubt known to them.

## 7. Data

`data.txt` has the telegrams with their signs, `keys.tsv` the three keys with the source of each value, and `readings.txt` the intended text of each passage. `python3 check.py` decodes them all and prints the counts given here (`check_output.txt`). The files are in the data archive that goes with this paper.

## Sources

1. AHSEDENA, Operaciones Militares, exps. XI/481.4/11288 and 11516 (1876), scans published by Memórica México (note 1).
2. CypherSolver, targets `bandala1876` and `escobedo1876` (note 3).
3. R. Narváez 2015 (note 2).
