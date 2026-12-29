---
title: "“General Corella was defeated”: a cipher telegram of Governor José María Mena of Veracruz, Jalapa, 2 March 1876, and the minister's answer (AHSEDENA XI/481.4/11638)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

On 2 March 1876 the governor of Veracruz, José María Mena, telegraphed to the Minister of War, Ignacio Mejía, wholly in cipher. General Corella was said to be defeated near Yanhuitlán, federal troops had come to Perote, and Mena asked where they were going. The telegram is in the Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA) with the ministry's own decipherment. This note is an edition of it: the 281 signs are transcribed, checked against a key that has been in print since 2015, and compared with the ministry's text. It adds one point to that text, the name *San Cristóbal*, where four letters were lost on the wire. Mejía answered in clear that nothing had been lost and that it was only an encounter of little importance.

## 1. The document

Operaciones Militares, XI/481.4/11638, PDF pp. 184–185 (telegram) and 186 (decipherment), read from the scans published by Memórica México.[^1] No images are reproduced. The form is that of the old telegraph company between Mexico and Veracruz; it was sent from Jalapa at 2.25 in the afternoon. The ministry's clerk wrote letters over the first four and a half lines, stopped, and put the whole on a separate leaf.

[^1]: <https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11638.pdf>.

## 2. The key

Each letter is a pair of the five letters x, b, y, z, k. Roberto Narváez published the table in 2015 from a telegram of General Escobedo.[^2] The CypherSolver project (`targets/escobedo1876`) showed that it is a square of five by five:

| | x | b | y | z | k |
|:-|:-|:-|:-|:-|:-|
| **x** | a | f | l | p | u |
| **y** | b | g | m | q | v |
| **k** | c | h | n | r | x |
| **b** | d | i | ñ | s | y |
| **z** | e | j | o | t | z |

[^2]: R. Narváez, "Algunos ejemplos de criptografía militar mexicana (1860–1879)", *Historia Mexicana* 65:2 (2015), <https://www.scielo.org.mx/pdf/hm/v65n2/2448-6531-hm-65-02-00841.pdf>, pp. 866–869. Cited as reported by CypherSolver.

The first letter of a pair gives the row, the second the column. Mena's telegram uses 23 of the 25 places, all with these values; *by* (ñ) and *kk* (x) do not occur, and *v* in *sirvase* is written with the sign for *u*. Once *n* is *ki* for *ky*. The double letters ll and rr are sent as one. So the governor of Veracruz had the same cipher as General Escobedo at Celaya and San Luis Potosí in the same month: it was a common cipher of the ministry and not Escobedo's own.

## 3. The telegram

> Dícenme de Orizaba que general Corella fué derrotado San Cristóbal, tres leguas Yanhuitlán, habiendo en Tehuacán muchas mujeres y jefes. Marcelo León salió Cosamaloapam encuentro enemigo. Diré resultado. Anoche llegó fuerza Perote, federal, según informan. Si usted lo cree conveniente, sírvase decirme rumbo que lleva, para arreglar mis operaciones. José María Mena.

"I am told from Orizaba that General Corella was defeated at San Cristóbal, three leagues from Yanhuitlán, and that there are many women and officers at Tehuacán. Marcelo León has left Cosamaloapan to meet the enemy; I shall report the result. Last night a force arrived at Perote, a federal one, they tell me. If you think it proper, please tell me which way it is going, so that I can arrange my operations."

Mejía's answer is drafted under the telegram, in clear:

> En el diario oficial de hoy verá U. lo ocurrido con la fuerza del General Corella. No se ha perdido nada, pues no fué más que un encuentro con el enemigo, de poca consideración. Espero sus noticias de la costa.

"In today's official gazette you will see what happened to General Corella's force. Nothing has been lost, for it was only an encounter with the enemy, of little importance. I await your news from the coast." He does not answer the question about the troops at Perote.

## 4. The signs and the ministry's reading

Of 281 signs, 14 have to be changed or supplied; none is unread. They are: *corena* for *Corel(l)a*, *fuc* for *fué*, *sancrial* for *San Cristóbal* (four letters lost), *yanhustlan* for *Yanhuitlán*, *muccas* for *muchas*, *cosamaloalam* for *Cosamaloapam*, *fuerzp* for *fuerza*, *susteb* for *si usted* (two), and *siruasz* for *sírvase* (two).

The clerk wrote "San Cristo." in brackets, as a guess. The signs are *s a n c r i a l*. The *al* at the end, which he passed over, shows that the word was *Cristóbal*, with *stob* lost. The place may be San Cristóbal Suchixtlahuaca, north of Yanhuitlán in the Mixteca of Oaxaca; this is a suggestion from the map, not from the document.

## 5. Whose version was true?

This note cannot settle it. Diódoro Corella was in the field at Yanhuitlán against the revolution of Tuxtepec early in 1876, and was reported wounded on 2 June.[^3] The official gazette to which Mejía sends the governor was not seen. The telegram shows what was being said at Orizaba, and that the minister took care to deny it at once to a governor on the threatened coast. What the women and officers at Tehuacán were, survivors or families of a beaten column, is a natural guess, and Mena leaves it to the reader.

[^3]: "Diódoro Corella", English Wikipedia, <https://en.wikipedia.org/wiki/Di%C3%B3doro_Corella>.

## 6. Limits and search

The signs were read from enlarged scans by one reader; the ministry's leaf is an independent check on the sense. On 29 December 2026 the CypherSolver repository (commit 7b7478d), GitHub code search, Zenodo and the web were searched. CypherSolver's survey (`research/hunt_2026-12-23/mexico/held.json`) lists the telegram, names the system and quotes the first words of the decipherment; it gives no transcription. The survey dates it 1–2 March, but the sheet of 1 March (p. 187) is another telegram of Mena's, in clear. Narváez's book was not seen.

## 7. Data

`data.txt` has the signs line by line, `keys.tsv` the key and `readings.txt` the intended text. `python3 check.py` decodes them and prints the counts given here (`check_output.txt`). The files are in the data archive that goes with this paper.

## Sources

1. AHSEDENA, Operaciones Militares, exp. XI/481.4/11638 (Veracruz, 1876), scans published by Memórica México (note 1).
2. Narváez 2015 (note 2).
3. CypherSolver, <https://github.com/dbourdeau/cyphersolver>, `targets/escobedo1876`.
