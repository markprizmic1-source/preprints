---
title: "“Without cavalry I can do nothing against Rocha”: six cipher telegrams on the flight of General Sóstenes Rocha, San Luis Potosí, Zacatecas and Celaya, February–March 1876 (AHSEDENA XI/481.4/11565)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 2, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

At three in the morning of 17 February 1876, as the revolution of Tuxtepec spread, General Sóstenes Rocha left Celaya with eight companions, and the government ordered his arrest. A file of the Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA) follows the hunt for him, and has six telegrams to the Minister of War, Ignacio Mejía, that are wholly or partly in cipher. The longest, from General M. Palacios at San Luis Potosí on 3 March, has no decipherment in the file and is read here: Palacios can do nothing against Rocha without cavalry, the orders to mount his men have not come, and the neglect may let the rebels grow. The other five have the ministry's own clear text and are edited here with their four keys. Two of the keys are not new: Palacios's is in the CypherSolver project, from other telegrams of his, and Escobedo's was published by Roberto Narváez in 2015. Of 687 cipher signs, 23 are mended as slips and 6 are not read.

## 1. The telegrams

General Antillón reported from Guanajuato on 18 February that Rocha had left Celaya the day before at three in the morning, towards San Miguel de Allende, with his aide, one other person, four orderlies and two servants. Mejía ordered that he be seized wherever he appeared (pp. 23–24). The cipher telegrams follow from that.

All are in Operaciones Militares, XI/481.4/11565, and were read from the scans published by Memórica México.[^1] Page numbers are those of the PDF file. No images are reproduced.

[^1]: <https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11565.pdf>.

| No. | Pages | From | Date, 1876 | Key | Signs | Slips | Not read | Clear text in the file |
|:-|:---|:---------|:-----|:-|--:|--:|--:|:--------|
| 1 | 4–5 | Palacios, San Luis Potosí | 26 Feb. | P | 261 | 7 | 6 | "Traducción", p. 3 |
| 2 | 6–7 | Palacios, San Luis Potosí | 3 March | P | 317 | 11 | 0 | none seen |
| 3 | 8 | Escobedo, Celaya | 20 March | E | 31 | 2 | 0 | over the groups |
| 4 | 18 | Palacios, San Luis Potosí | 26 March | P | 24 | 1 | 0 | note at the head |
| 5 | 22 | Revueltas, Zacatecas | 19 Feb. | R | 21 | 0 | 0 | over the signs |
| 6 | 26 | López de Nava, Zacatecas | 19 Feb. | N | 33 | 2 | 0 | over the signs, and at the foot |

A slip is counted wherever a sign must be changed, added or dropped. The word separators of key P (122 in all) are not counted as signs.

## 2. The keys

**P** (Palacios). One letter for one letter, with *w* between words; in nos. 1 and 2 four of the signs carry an accent, which no. 4 leaves out. á *l*, b *m*, c *n*, d *d*, é *o*, f *q*, g *r*, h *h*, i *s*, j *u*, l *v*, ll *ll*, m *x*, n *z*, ó *a*, p *p*, q *b*, r *c*, s *e*, t *t*, ú *f*, v *g*, x *i*, y *y*. This is the key published by the CypherSolver project in `targets/palacios1876`, from eight telegrams of January to April 1876 in files 11530 and 11632, and used there by A. J. Condey (`condey1876`) and in part by Tolentino (`tolentino1875b`). None of those telegrams is one of these. The clear copy of no. 1 confirms it.

**E** (Escobedo). Pairs of the letters x, y, z, k, b. Roberto Narváez published the table in 2015 from a telegram of Escobedo of 17 March 1876,[^2] and CypherSolver (`targets/escobedo1876`) showed that it is a square of five by five. The pairs that occur here agree with it, and with the letters written over them in the file: xx *a*, yx *b*, kx *c*, bx *d*, zx *e*, kb *h*, xg *l*, yg *m*, kg and ki *n*, zg and zi *o*, bz *s*, zz *t*, xk *u*, bk *y*, zk *z*. The forms with g and i are variants of the pairs with y (xy, yy, ky, zy).

[^2]: R. Narváez, "Algunos ejemplos de criptografía militar mexicana (1860–1879)", *Historia Mexicana* 65:2 (2015), pp. 866–869, <https://www.scielo.org.mx/pdf/hm/v65n2/2448-6531-hm-65-02-00841.pdf>.

**R** (Revueltas). One letter for one letter: m *a*, d *c*, g *d*, n *e*, b *f*, l *g*, a *h*, u *l*, e *n*, f *o*, v *r*, q *u*. In this key *u* is written for *l*, and *q* for *u*.

**N** (López de Nava, governor's office). Two-figure numbers: 61 *a*, 53 *c*, 51 *e*, 35 *g*, 55 *h*, 31 *i*, 13 *j*, 37 *l*, 39 *n*, 11 *o*, 19 *p*, 25 *r*, 23 *u*.

## 3. The telegram without a clear copy: Palacios, 3 March 1876

Palacios first repeats in clear a report from Pinos: a rebel called Placencia had fallen on the troop near La Jaula and taken horses, and sixty men with a leader were at Mesa de Gallinas; "by the description, among them is the person who has been so much recommended", that is, Rocha. His own scouts say the same. Then in cipher:

> *Sin caballería, he dicho, ya no puedo hacer nada contra Rocha. Se me ofreció montar la que tengo, y las órdenes no han venido. No doy importancia á esto; pero con el abandono pueden acrecentar su fuerza é invadir más tarde alguna villa ó población interesante de este Estado. Le ruego se remitan las órdenes correspondientes, para que no sea estéril mi vigilancia y pueda aprehender á revoltosos.* M. Palacios.

"*Without cavalry, as I have said, I can now do nothing against Rocha. I was promised that the men I have would be mounted, and the orders have not come. I give this no importance; but if it is neglected they may increase their force and later on invade some town or place of consequence in this State. I beg that the proper orders be sent, so that my watchfulness may not be barren and I may seize rebels.*"

The slips are single letters, and none leaves a word in doubt: *conqra* for *contra*, *vonido* for *venido*, *imporvancia*, *lbandono*, *sr* for *su*, *mar varde* for *más tarde*, *alquna*, *nrdeoes* for *órdenes*, and a lost letter in *tengo*.

"The promise" is documented: on 27 February Mejía had answered no. 1 that the order to buy horses was being given (p. 5).

## 4. The five with a clear text

**No. 1**, Palacios, 26 February.

> Informado *de que Rocha ha estado y salido de ésta para haciendas inmediatas, no he podido aprehenderlo por falta de caballería*. Ruego á V. [*l i d p á v*] libre sus órdenes para que se *monte la que tengo á pie, autorizando á Jefatura para el gasto*. Si fuere posible que mandara *situar un escuadrón para auxiliar fuerza de Tula y perseguir sublevados, que, como Orellana, salió impunemente de esta plaza, quedaría así* guarnición con elementos para todo servicio.

"Informed *that Rocha has been here and left for estates close by, I have not been able to seize him for want of cavalry*. I beg you [six signs] to issue orders that *those I have on foot be mounted, and to authorise the Command to spend for it*. If you could *station a squadron to help the force at Tula and pursue the rebels, who, like Orellana, left this town unpunished*, the garrison would then have means for every service."

The six signs decode as *v s d p l g*. The ministry copied them as "Vsdplg", without understanding them, and they are not read here either; they may be the initials of a form of courtesy.

**No. 3**, Escobedo, 20 March. "Me dicen de San Luis que *Rocha y Buzo están* con *Bustamante* en el *Salado*": "I am told from San Luis that *Rocha and Buzo are* with *Bustamante* at *El Salado*." Mejía answered the next day that Rocha was being ordered to come to the capital.

**No. 4**, Palacios, 26 March. "Llegó general Rocha con Orellana y Buzo. *Tomo precauciones y lo visito* esta noche": "General Rocha has arrived with Orellana and Buzo. *I am taking precautions, and I visit him* tonight."

**No. 5**, Revueltas, 19 February. "Enterado de *la fuga del general Rocha*, cumpliré lo dispuesto": "Informed of *the flight of General Rocha*, I shall carry out the orders."

**No. 6**, López de Nava, 19 February. "Se ha enterado este Gobierno del telegrama de V. fecha de ayer, relativo á *general Rocha*, y se cumplirán las disposiciones que contiene. *Guerra ocupó á Juchipila*": "This Government has noted your telegram of yesterday about *General Rocha*, and the orders in it will be carried out. *Guerra has occupied Juchipila*." Guerra is no doubt Donato Guerra, one of the leaders of the revolution.

## 5. How it ended

The clear papers of the same file give the end. On 21 March Mejía telegraphed to Rocha at El Salado that the President, in view of what Rocha had declared through José Rincón and Juan Bustamante, and of his consent to go abroad on a commission, had resolved that he should come to the capital, and that the authorities on the way had orders to protect him (p. 12). The same day Rocha telegraphed from El Salado that he awaited orders there, and that Orellana and Buzo, who were with him, also put themselves at the disposal of the government (p. 20). Five days later he was at San Luis Potosí, where Palacios, who for a month had asked for horses to catch him, paid him a visit with precautions. The papers do not say that Rocha had taken up arms.

## 6. Limits

The signs were read from enlarged scans by one reader; there is no independent second transcription. No. 2 rests on key P, which is proved by no. 1 and by CypherSolver's telegrams, and on its own sense. In no. 1 the sign for *z* in *plaza* is m and not n; Condey's telegram has the same variant.

## 7. Search for earlier readings

On 29 December 2026 the CypherSolver repository (commit 7b7478d), GitHub code search, Zenodo and the web were searched for the file number and the names. CypherSolver's survey (`research/hunt_2026-12-23/mexico/held.json`) lists pp. 4–7, 8, 22 and 26 of this file as readable and says that no. 2 is in the key of no. 1; it gives no reading of any of them. No other reading was found. Narváez's article of 2015 is cited for key E as reported by CypherSolver; his book was not seen.

## 8. Data

`data.txt` has the telegrams with their signs, `keys.tsv` the keys with the source of each value, and `readings.txt` the intended text of each passage. `python3 check.py` decodes them and prints the counts given here (`check_output.txt`). The files are in the data archive that goes with this paper.

## Change in version 2

Version 1 gave key E without saying that it had been published by Narváez in 2015. This is put right in the abstract and in section 2. The readings and counts are the same.

## Sources

1. AHSEDENA, Operaciones Militares, exp. XI/481.4/11565 (General Rocha, 1876), scans published by Memórica México (note 1).
2. CypherSolver, <https://github.com/dbourdeau/cyphersolver>, `targets/palacios1876`, `targets/condey1876`, `targets/tolentino1875b` and `targets/escobedo1876`, and the survey named in section 7.
3. Narváez 2015 (note 2).
