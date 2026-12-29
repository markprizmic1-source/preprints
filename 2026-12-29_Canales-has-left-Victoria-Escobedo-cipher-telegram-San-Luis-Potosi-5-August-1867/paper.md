---
title: "“Canales has left Victoria with a force for Linares”: a cipher telegram of General Mariano Escobedo, San Luis Potosí, 5 August 1867, in the key later used by Larrañaga (AHSEDENA XI/481.4/9824)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

A telegram partly in number cipher from General Mariano Escobedo to the Mexican Minister of War, dated 5 August 1867, is edited here from the Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), with the ministry's clear copy that lies beside it. Escobedo has just reached San Luis Potosí and reports that Servando Canales, in revolt in Tamaulipas, has left Ciudad Victoria for Linares, that 700 infantry have gone there from Monterrey, and that his own column will march on Matamoros the next day. The key is the one known from General Larrañaga's telegrams of 1869, so this is not a new decipherment. The interest is the date: the earliest use of this key known to me until now was of May 1868. Of 186 cipher signs, 8 are mended as slips and none is unread.

## 1. The document

The telegram is in Operaciones Militares, XI/481.4/9824, PDF pp. 218–219 (folio 145), in a file on the revolt of General Ascensión Gómez in Tamaulipas. It was read from the scan published by Memórica México.[^1] No image is reproduced. The form is headed as deposited at Querétaro on 5 August and was received in Mexico City on the 6th at 10.10 in the morning. The ministry's clear copy, on p. 220, is headed "San Luis P.í Agto. 5/67". San Luis is right: on p. 223 J. Bustamante, military commander of that State, writes the same day that Escobedo has arrived there. Querétaro must have been the station that passed the message on.

[^1]: <https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9824.pdf>.

## 2. The key

Each letter has a two-figure number, and there are no word codes. It is the key of Larrañaga's and Escobedo's telegrams of June 1869 to January 1870, whose table R. Narváez printed in 2015[^2] and which the CypherSolver project holds as targets `larranaga1869` and `monroy1869`.[^3] Three telegrams between San Luis Potosí and the ministry of 12 and 13 May 1868 are in the same key.[^4] The present one is nine months older. Nothing in it goes beyond the known table.

[^2]: *Historia Mexicana* 65/2 (2015), p. 856, <https://doi.org/10.24201/hm.v65i2.3164>, cited here after CypherSolver.

[^3]: <https://github.com/dbourdeau/cyphersolver>, commit b493608 (29 December 2026).

[^4]: M. V. Prizmic, "Twenty-two cipher telegrams of the Mexican War Ministry, 1868–1880", nos. 1–3, <https://doi.org/10.5281/zenodo.25750148>.

## 3. The telegram

Words that were in cipher are in italics. Accents and punctuation are supplied.

> C. Ministro de Guerra. A las 12 del día he llegado á esta ciudad. *La primera noticia que tengo de Victoria de Tamaulipas* es que *Canales ha salido de Victoria con una fuerza para Linares. De Monterey han salido setecientos infantes para Linares, y mañana saldrá de aquí* la columna. *Va á Matamoros.* Todos *el rumbo de Tula*. Lo más que vaya sabiendo lo comunicaré á V. oportunamente. Escobedo.

"To the Minister of War. I arrived in this city at 12 noon. *The first news I have from Victoria in Tamaulipas* is that *Canales has left Victoria with a force for Linares. From Monterrey seven hundred infantry have left for Linares, and tomorrow* the column *will leave here. It goes to Matamoros.* All *by way of Tula*. Whatever more I learn I shall report to you in good time."

"Todos el rumbo de Tula" is as it stands in the telegram and in the clear copy. A word such as *por* is missing, and it is not certain to whom *todos* refers.

### 3.1 Slips

| Written | Meant | Word |
|:----|:----|:------|
| 95 *m* | 94 *p* | Tamaulipas |
| 93 | 92 *z* | fuerza |
| 33 *f* | 48 73 *in* | Linares, the first time |
| 66 *e* | 86 *y* | Monterey |
| 77 | 57 *o* | salido |
| 37 | 27 *r* | Linares, the second time |
| 66 *e* | 86 *y* | y mañana |

The ministry's clerk met the same trouble. In the clear copy he first wrote "l pares" for the first *Linares*, struck it out and put the name above the line. The numbers 93, 77 and 37 are not in the table; since each differs by one figure from the number wanted, they are counted as slips and not as new values.

## 4. The letters around it

The file bears the telegram out. On 1 August the governor of Nuevo León, Manuel Gómez, wrote from Monterrey (p. 221) that Canales was moving from Ciudad Victoria towards Villagrán, pressed by government troops coming from Tula, and was thought to be making for the towns on the Río Bravo. The governor had sent Major David Cantú's squadron to Linares, and a battalion had left that day by double marches. Bustamante's letter of the 5th (p. 223) says that the forces meant to cover the frontiers of Nuevo León and Tamaulipas would probably march on the 8th, not on the 6th as the telegram has it. He adds that Canales was said to be advancing on Tampico, but was more surely heading for the frontier, perhaps to disband and escape across the river.

## 5. Limits and earlier readings

The signs were read from an enlarged scan by one reader and checked against the ministry's clear copy. On 29 December 2026 the file number was not found in the CypherSolver repository, its issues or its pull requests, and searches of Zenodo and the web gave no edition. Narváez's articles and book were not seen in full. "Earliest use known to me" means among the telegrams named in section 2, no more.

## 6. Data

`data.txt` has the telegram with its signs, `keys.tsv` the key, and `readings.txt` the intended text. `python3 check.py` decodes it and prints the counts given here (`check_output.txt`). The files are in the data archive that goes with this paper.

## Sources

1. AHSEDENA, Operaciones Militares, exp. XI/481.4/9824, PDF pp. 218–223 (note 1).
2. R. Narváez 2015, CypherSolver and the author's earlier paper (notes 2 to 4).
