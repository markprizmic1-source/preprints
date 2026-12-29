---
title: "Twenty-two cipher telegrams of the Mexican War Ministry, 1868–1880, with General Sóstenes Rocha's warning to the President of 7 January 1873 (AHSEDENA XI/481.4/9867, 9871, 9873, 9875, 9877, 10839, 10879, 10890, 10907, 11005)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 3, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

Ten files of the Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA) hold twenty-two telegrams in number cipher, sent to or from the Mexican War Ministry between 1868 and 1880. They are read here. For ten of them no decipherment was found in the files. The other twelve have a clear copy of the time beside them; these are editions, and they serve to rebuild or check the keys. The most important of the ten was sent from Durango by General Sóstenes Rocha to the President on 7 January 1873. It reports that his unpaid division knows its money has been withheld, that the Governor of Zacatecas expects a new revolution, and that his men would rather die fighting than be worn down by poverty. Three keys are worked out here for the first time as far as could be found; Rocha's code, which others also used, has 43 values from earlier work and gains 45 here. Of 2,396 cipher signs, 168 are mended as slips and the values of two, both in Rocha's telegram, are not proved.

**Changes from version 2.** (1) The sign 53 in Rocha's telegram is read as 253, *se*, with a figure lost: very likely, not certain (section 3.5). (2) Version 2 called Veracruz the most likely value of 371 and Guerrero a first guess for 355. Both are withdrawn: the order of the list does not decide them, and the history of that month speaks for other places as much. They are left open.

**Changes from version 1.** (1) The CypherSolver target `olvera1876` (agp1p7, 28 December 2026) uses the same code as Rocha's telegrams and already had thirteen of the values that version 1 called new. It was overlooked, and is now credited (section 2). (2) The code word 252 in Rocha's telegram is read: *sí*. (3) No. 17 is corrected: *tres días sin haberes*, not *urgencia*. (4) Section 3.6 is new.

## 1. The telegrams

All belong to the series Operaciones Militares, XI/481.4, and were read from the scans published by Memórica México.[^1] Page numbers are those of the PDF files. "Clear copy" gives the page where the ministry's own decipherment stands. No images are reproduced.

[^1]: <https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9867.pdf>, and the same address with the other file numbers. Pages open with `#page=` and the number.

| No. | File, page | Sender, place | Date | Key | Signs | Clear copy |
|:--|:--------|:---------------|:-------|:--|--:|:-----|
| 1 | 9867, 134–136 | Col. J. Montesinos, S. Luis Potosí | 12 May 1868 | L | 325 | none |
| 2 | 9867, 248–249 | San Luis Potosí | 12 May 1868 | L | 135 | 247 |
| 3 | 9867, 166 | I. Mejía, Minister, to Montesinos | 13 May 1868 | L | 84 | none |
| 4 | 9871, 13 | J. Carrillo, Guadalajara | 15 Jan 1870 | C | 22 | none |
| 5 | 9871, 41–42 | A. Lancaster Jones, Guadalajara | 19 Jan 1870 | C | 28 | none |
| 6 | 9871, 99 | Donato Guerra, Guadalajara | 23 Jan 1870 | C | 27 | none |
| 7 | 9873, 30 | J. Gómez Portugal, Aguascalientes | 13 Jan 1870 | P | 30 | none |
| 8 | 9873, 33 | the same | 13 Jan 1870 | P | 6 | none |
| 9 | 9877, 89 | the same | 13 Jan 1870 | P | 31 | 90 |
| 10 | 9875, 25 | Donato Guerra, S. Luis Potosí | 2 May 1870 | G | 9 | none |
| 11 | 9875, 50 | Donato Guerra, Zacatecas | 8 May 1870 | G | 151 | 50, margin |
| 12 | 10839, 167–168 | J. Carrillo, Guadalajara | 19 Jan 1870 | C | 122 | 169 |
| 13 | 10839, 178 | G. García, Zacatecas | 21 Jan 1871 | G | 51 | 177 |
| 14 | 10879, 15 | M. Orellana Nogueras, Cuautitlán | 10 May 1880 | K | 24 | 15, foot |
| 15 | 10879, 16 | the same, Pachuca | 12 May 1880 | K | 17 | 16 |
| 16 | 10879, 17 | the same, Huichapan | 17 May 1880 | K | 64 | 18 |
| 17 | 10879, 35 | the same, Toluca | 31 May 1880 | K | 26 | none |
| 18 | 10879, 19–20 | the same, Querétaro | 20 May 1880 | O | 66 | 21 |
| 19 | 10890, 58–59 | J. Ortiz Monasterio, Mazatlán | 12 Aug 1879 | M | 364 | 60 |
| 20 | 10907, 23–29 | Gen. S. Rocha, Durango, to the President | 7 Jan 1873 | R | 412 | none |
| 21 | 10907, 3–7 | Gen. S. Rocha, Durango | 31 Dec 1872 | R | 367 | 8–11 |
| 22 | 11005, 60 | A. Olaeta, Puruándiro | 31 Jul 1874 | R | 35 | 60–61 |

All but nos. 3 and 20 are addressed to the Minister of War. A word code standing alone between clear words is not counted as a sign. "None" means that no decipherment was seen on the telegram or on the pages of the file that were opened; not every page of every file was read.

## 2. The keys

Every cipher is a table of numbers for letters. Key R adds a list of whole words with numbers above about 29. All values, with their source, are in `keys.tsv`.

**Known keys.** L and C are the keys of Larrañaga and Carrillo of 1869, published as tables by R. Narváez (2015)[^2] and in the CypherSolver project (targets `larranaga1869`, `carrillo1869`).[^3] G is CypherSolver's `garciaguerra1871` (B. Dudout). The clear copies of nos. 11 and 13 confirm it, with 16 = *f*, 74 = *m*, 76 = *b* and 96 = *ñ*; A. Beling's work on `garcia1873` had already reached 16 = *f* and discussed 74 and 76. O is `orellana1881` (tox5tox5), extended here by seven values from no. 18. The first 30 values of R are Beling's (`rocha1873`), taken from a telegram of 1874 (exp. 11019); on the next thirteen see below.

**New keys.** P, of Governor Gómez Portugal (18 values), comes from the clear copy of no. 9. K, of General Orellana Nogueras in May 1880, headed "K. L." on the forms, comes from the clear copies of nos. 14–16; it is not the key he used in no. 18, between these telegrams, or in 1881. M, of the naval commander Ortiz Monasterio, comes from the clear copy of no. 19.

**Rocha's code.** Beling's 30 values were joined on 28 December 2026 by thirteen more in the target `olvera1876` (agp1p7), from three telegrams of Querétaro of May and June 1876: seven letters, 17 = *ll*, 29 *al*, 76 *de*, 95 *el*, 121 *fuerza* and 127 *general*. No. 21 has the ministry's decipherment. Set beside the numbers, it confirms these and gives 29 further values, most of them words: 58 *caballería*, 84 *dar*, 110 *estado*, 162 *más*, 181 *no*, 281 *soldados*, 285 *tienen*, 304 *una*. Nine more come from the sense of no. 20 (131 and 133 *ha*, 161 *me*, 171 *movimiento*, 186 *nuestra*, 201 *pero*, 254 *su*, 290 *tropa*, and 15 = *ñ*), and so does 98 *en*. No. 22 then came to light, with the ministry's decipherment written over the numbers. It confirms three of these values (131 *ha*, 171 *movimiento*, 201 *pero*) and adds 156 *luego* and 360 *Morelia*. It was sent by A. Olaeta at Puruándiro, in Michoacán, so the code was not Rocha's alone. A clear telegram confirms this: asked by the Minister which key he used, General Carlos Fuero answered from Monterrey on 17 June 1875, "Tengo la clave que tenia general Rocha con ese Ministerio, en la revolucion pasada" (11154 pp. 4–5). Four more values (77 *del*, 99 *está*, 149 *le*, 252 *sí*) come from the telegrams of 1876; see 3.6. The words stand nearly in alphabetical order, which checks all of these: 98 *en* falls between 96 *es* and 109 *ejército*, 201 *pero* beside 198 *por*, 254 *su* after 253 *se*.

[^2]: R. Narváez, "Algunos ejemplos de criptografía militar mexicana (1860–1879)", *Historia Mexicana* LXV:2 (2015), <https://historiamexicana.colmex.mx/index.php/RHM/article/download/3164/2569>. It uses exps. 7621, 9288, 9924 and 11632.
[^3]: <https://github.com/dbourdeau/cyphersolver>, commit b493608 (29 December 2026).

## 3. Rocha to the President, 7 January 1873 (no. 20)

### 3.1 Setting

On 31 December Rocha answered an order to march on Sinaloa (no. 21): 30,000 pesos were owed to the merchants for food, 600 mules had to be hired, the soldiers had only linen clothes, and the sierra was under snow. The ministry in Mexico City sent the text on to the Minister, General Mejía, who was at Veracruz, with the remark that the cipher seemed to contain mistakes ("La clave parece que está equivocada", p. 13). A week later Rocha wrote over the Minister's head. The archive's own summary of the file (pp. 14–18) gives only the part of this telegram that is in clear, on the lack of money, and says nothing of the rest. No answer to it was found in the file.

### 3.2 Text

Cipher is in italics. Spelling and punctuation are made regular; the telegram as written is in `data.txt`; {n} is a sign whose value is not proved.

> Varias veces me he dirigido al C. Ministro de la Guerra, manifestándole la situación angustiosa que tanto yo como las tropas de mi mando guardamos hace mucho tiempo por falta de recursos, y sobre todo en estos dos últimos meses: importando nuestro presupuesto económico doscientos mil pesos, sólo hemos recibido veinticuatro mil, en dos partidas, y cuatro mil que yo he conseguido. *El señor Ministro*, á pesar *de que también* [16 84] y he manifestado que los fondos de la Aduana de Mazatlán no son bastantes ni para cubrir ni la 3ª parte de los presupuestos, *se conforma con decirme que ya* están dadas las órdenes á dicha Aduana para que cobren nuestros adeudos. Últimamente, *y con motivo de un movimiento preparatorio que se me mandaba ejecutar*, se nos dijo que iban á venir cuarenta mil pesos á esta Jefatura. Para nosotros no ha llegado esa cantidad, y se ha conseguido en la plaza; *pero lo que sí, solo ya* fué una orden del Ministerio de Hacienda *para que dicha suma se mantenga en depósito, y* [18 6 2] *no se nos* [...] *un peso* de ella. Todo esto no [lo?] *han sabido* perfectamente *los jefes, los oficiales y tropa de mi* mando. *Su subordinación, su disciplina y lealtad* jamás desmentidas los han hecho guardar *un profundo silencio*; pero yo, que los conozco y los comprendo, he visto que esa disposición les *ha producido un efecto terrible*. Me escribe el Gobernador de Zacatecas *que me prepare*, pues tiene *datos fidedignos para* asegurarme *que próximamente reestallará de nuevo una revolución ramificada con* {371} *y* {355}. Me apresuro á ponerlo en conocimiento de V., así como todo lo anterior, para que remediando *nuestra deplorable situación* podamos estar *aptos para volar en donde nos* llame nuestro deber, pues todos tenemos positivos deseos de manifestar á V. nuestra profunda adhesión *y de morir mejor peleando que agobiados por la miseria*. Tiene la clave el Ministro.

### 3.3 Translation

> I have written several times to the Minister of War, telling him of the distress in which I and the troops under my command have long been kept for want of funds, above all in these last two months: our reduced budget comes to 200,000 pesos, and we have received only 24,000, in two payments, and 4,000 that I obtained myself. *The Minister*, although I have also [...] and have shown that the funds of the Mazatlán customs house would not cover even a third of the budget, *is content to tell me that* orders have *already* been given to that customs house to collect what we are owed. Lately, *and because of a preparatory movement that I was ordered to carry out*, we were told that 40,000 pesos would come to this command. For us that sum has not arrived. It has been obtained in the town; *but what there was, indeed, was only* an order from the Ministry of Finance *that the said sum be kept on deposit, and* [...] *not a peso* of it [is given] *to us*. All this the *chiefs, officers and troops under my* command *have come to know* perfectly. *Their obedience, their discipline and loyalty*, never belied, have made them keep *a deep silence*; but I, who know and understand them, have seen that this measure *has had a terrible effect* on them. The Governor of Zacatecas writes to me *that I should prepare myself*, since he has *trustworthy information* to assure me *that a revolution will very soon break out anew, with branches in* {371} *and* {355}. I hasten to bring this to your knowledge, with all that precedes, so that, our *wretched situation* being put right, we may be *fit to fly wherever* our duty calls *us*; for we all truly wish to show you our deep loyalty, *and to die fighting rather than weighed down by poverty*. The Minister has the key.

The clear word "no" before *han sabido* contradicts what follows, that they have kept silent and that the effect was terrible. It is taken as a slip for "lo".

### 3.4 What supports the reading

The Governor's warning has a parallel. On 2 January 1873 Governor G. García of Zacatecas telegraphed to the ministry, in a cipher read at CypherSolver (`garcia1873`, exp. 10908), that there was a conspiracy and that he wanted some troops sent. Two days after no. 20, on 9 January, Rocha wrote in clear that he would march when the 40,000 pesos were handed over (pp. 30–31). On the 13th he left for Mexico City (p. 35).

### 3.5 The signs that are not proved

- **53, read as *se*.** The passage is "y [...] no {53} nos [m]n pe[s]o de ella", said of the money kept on deposit. It is taken as 253, *se*, with its first figure lost: "no se nos [da] un peso de ella", "not a peso of it is given to us". There are four grounds. (a) The clerk of this telegram breaks and drops figures in this very stretch of the code: he writes "25 3" for 253 on the second sheet, and "25 48" for 254 8 on the same sheet as 53; the telegram of 29 May 1876 has 129 for 229. (b) 253 is one of the commonest words of the code and stands three more times in this telegram. (c) Between *no* and *nos* Spanish grammar leaves room for little else than *se*. (d) As a code in its own right 53 would lie between *atrás* (37) and *caballería* (58), and no word was found there that fits. The scan was looked at again: only two figures are written. The reading is a correction of the clerk's text, very likely but not certain, and not a value of the code. The verb is still missing.
- **371 and 355, open.** Two places, with which the new revolution is said to be connected. The end of the list holds persons (346, 347) and then places in alphabetical order: 360 is *Morelia* and 366 *Sinaloa*. So 371 is a place in *s* to *z* and 355 one before *Morelia*. The list mixes towns with states, and one entry more or fewer moves the result, so the count gives no single name. No other telegram that uses either code was found in the files searched, which now include 9597–9796.
- **[16 84]** gives *m* and *dar*, and **[18 6 2]** gives *luy*, perhaps *hoy* with two slips. The values are known but the words are not understood.

The sign 30, in *pro30imamente*, is taken as a slip for 3 = *x*.

### 3.6 The same code in Querétaro, 1876

Three telegrams in this code (AHSEDENA XI/481.4/11355, pp. 161, 178–179) were read in part in the target `olvera1876`, which left eleven word codes without a value. The values from nos. 20–22 supply 110 *estado*, 161 *me*, 285 *tiene* and 304 *una*, and with these the sense gives four more: 77 *del* (after 76 *de*), 99 *está* or *están* (between 98 *en* and 110 *estado*), 149 *le* (between 148 *la* and 150 *lo*) and 252 *si* (beside 253 *se* and 254 *su*). Two are probable only: 60 *capital* (after 58 *caballería* and 59 *camino*) and 158 *llega* (between 156 *luego* and 161 *me*). The passages now read, with the new words in bold:

- **General Rafael Olvera, 8 June 1876.** Estoy listo para salir á batir á doscientos que **están** en Tolimán. [...] Suplico á V. ordene al coronel Reyes **me** dé los dragones que **tiene**, y á cuarenta **del Estado**; veré **si** reuno ciento cincuenta para batir también á Vega.
- **Colonel A. F. Valle, 29 May 1876.** [...] para **esta capital**. [...] existe aquí un círculo que trabaja sin descanso porque el Gral. Olvera **reemplazase** en el Gobierno **del Estado** al actual [...] estas se **le** dieron al Gral. Olvera, que **llega** mañana [...] la fuerza que he visto **del** Gral. **está** muy mal armada.

"Veré si reuno ciento cincuenta" fixes 252. In Rocha's telegram it is then the *sí* of emphasis: "pero lo que sí, solo ya fué una orden". The word *reemplazase* stands in a garbled run (9 22 9 26 9 26 36 16 12 18 27 8 2 28 8 26), of which *re…emplazase* takes four mended signs; it is likely, not certain. One code, 25, is still open there.

## 4. The other telegrams without a decipherment

**No. 1, Montesinos, 12 May 1868.** It sends on a copy of a letter of 7 May from Albercas. Tirso and Miguel Lara met. Lara offered *gente*; Tirso said he did not need *gente* and wanted *armas* and *un clarín*; Lara promised *cien armas de fuego y un clarín*. At Rioblanco men gathered round Luis Velázquez, José Reyna and Octaviano de Landa, with *porción* from Atarjea, Jalpan, El Pinal and Saucillo, and with Yáñez, *es jefe de ellos*. They *subieron al* Pinal and took the pass of Las Ánimas, facing Jalpan. *El general Olvera* sent Felicitas Chávez *a verlos*, then went himself, and *lo desairaron*. He offered *dinero* for the *fuerza* to *disolverse*, but they *pedían* 30,000 pesos in cash. He went home, and the *fuerzas entraron*; the *pueblo* received them with *repiques de campana*. José Velázquez is *nombrado general*, Luis is *su segundo*, Yáñez is *jefe de la caballería* with Tirso as *segundo*, and Juárez has *la infantería*. They are to *salir de Jalpan* the next day, meaning to *tomar Rioverde*. The *número de hombres* is not given, but they have the old *soldados de la sierra y de todos sus contornos*.

**No. 3, Mejía to Montesinos, 13 May 1868** (the answer). Procure V. que se *defienda Rioverde* y comunique V. cuanto ocurra. Ya va el *general Joaquín Martínez a la sierra*, y cuando llegue deberán *obrar* en *combinación* con él la *fuerza de Rioverde* y cualquiera otra de ese *rumbo*. — Rioverde is to be defended; General Joaquín Martínez is on his way to the sierra, and the Rioverde force is to act with him.

**No. 4, Carrillo, 15 January 1870.** He asks from what funds he may pay unavoidable extra costs, and what is known at the ministry of Lieutenant-*coronel Manuel* M. A. *Rodríguez*, who is there.

**No. 5, Lancaster Jones, 19 January 1870.** *El redactor Urbano Gómez recibió* telegrama siguiente, fecha 18, en Sayula. — A telegram of the 18th from Sayula had reached the newspaper editor Urbano Gómez.

**No. 6, Donato Guerra, 23 January 1870.** Enterado de lo que me ordena. *Marchar mañana* para *cuartel general*. — He will march to headquarters the next day.

**No. 7, Gómez Portugal, 13 January 1870.** *Salgo para Lagos. Vienen mil zatecas* [zacatecas]. — "I am leaving for Lagos. A thousand Zacatecans are coming." The draft answer on the sheet takes note of the enemy's movement and of his own.

**No. 8, the same.** Me atreví á tomar su nombre para *una orn* [orden]. Según escribiré de Lagos. — He has used the Minister's name for an order. The draft answer takes note that he did so.

**No. 10, Donato Guerra, 2 May 1870.** If General Loaeza's force leaves he needs that of Durango; above all he needs *caballería*.

**No. 17, Orellana Nogueras, 31 May 1880.** Llegué á esta sin novedad. *Hoy tengo tres días sin haberes.* Avisé oportunamente Tesorería General. Mañana sigo mi marcha. — "Today I have been three days without pay" for his men. Three signs are mended (65 for *t*, 86 for *d*, 83 *ñ* for *n*); the words fill the 26 signs exactly, and no. 18 has the same complaint in clear. Version 1 read *urgencia* here.

## 5. The telegrams with a clear copy

These were read in the ministry at the time. The full cipher and its reading are in the data files.

- **No. 2 (1868).** The Governor of Querétaro reports that the sierra has risen and that there are 300 rebels in Jalpan; 200 men are at Rioverde and 100 horsemen are to go there.
- **No. 9 (1870).** Aguascalientes is being evacuated; Gómez Portugal has taken out more than 500 badly organised men and lacks pay for them.
- **No. 11 (1870).** Donato Guerra leaves for the campaign in the south. The State's cavalry is weaker than the enemy's, and he asks for 100 dragoons of General Neri's.
- **No. 12 (1870).** Guadarrama's rising seems to be local, against the powers of Jalisco. The Executive wants the state of siege extended to the whole State, since the legislature is not equal to the situation.
- **No. 13 (1871).** "García Cadena arrived here last night and has not presented himself. What do I do?"
- **Nos. 14–16 and 18 (1880).** Marches from Cuautitlán to Querétaro; the money convoy from León, its escort and the troops' pay.
- **No. 19 (1879).** General Manuel Márquez has landed at Mazatlán from the schooner *Occidental*, by night, to move his family to Lower California. Ortiz Monasterio thinks that he wants them away from what may follow, and says he can answer for the ships.
- **No. 21 (1872).** Rocha's answer to the order to march; see 3.1.
- **No. 22 (1874).** Manuel Rangel, at Coeneo, has put himself at the head of a revolution. He has 60 soldiers at most, but is expected to grow with other bands that are roaming the State.

## 6. How sure the readings are

A slip is counted wherever a sign must be changed, added or dropped to give the intended word. `check.py` compares the output of the keys with the readings and prints every such place.

| No. | Signs | Slips | | No. | Signs | Slips | | No. | Signs | Slips |
|:-|--:|--:|:-|:-|--:|--:|:-|:-|--:|--:|
| 1 | 325 | 3 | | 8 | 6 | 0 | | 15 | 17 | 2 |
| 2 | 135 | 0 | | 9 | 31 | 2 | | 16 | 64 | 8 |
| 3 | 84 | 0 | | 10 | 9 | 0 | | 17 | 26 | 3 |
| 4 | 22 | 1 | | 11 | 151 | 22 | | 18 | 66 | 1 |
| 5 | 28 | 0 | | 12 | 122 | 3 | | 19 | 364 | 47 |
| 6 | 27 | 0 | | 13 | 51 | 10 | | 20 | 412 | 31 |
| 7 | 30 | 0 | | 14 | 24 | 0 | | 21 | 367 | 34 |
| | | | | | | | | 22 | 35 | 1 |

Nos. 11, 13 and 19 have many slips, but there the clear copy shows the intended words. In no. 20 there is no such help, and the 30 slips are mended from the sense.

## 7. Limits

The cipher signs of the ten telegrams without a clear copy were read twice from the scans, the second time from enlarged images. Both readings were made by the same hand, so the second is not an independent, blind copy. The others were compared with their clear copies. In no. 1 the name "Juárez" is hard to read. The files were found by a search that picks out pages with rows of separate numbers, so further cipher telegrams may stand in the same files.

## 8. Search for earlier readings

Searches on 29 December 2026 found no earlier reading of any of the twenty-two: the CypherSolver repository with its issues and pull requests; Zenodo, including B. Montalvo's record of Mexican cipher telegrams (25734115), which covers series XI/481.5 and two other files of XI/481.4; the AI Decipherment Register; and the web. Narváez's articles of 2015 and 2025 in *Historia Mexicana* do not use these files. His book of 2019 was not seen, and the solvers' own repositories were not all searched. "Not found" is therefore the most that can be claimed.

## 9. Data

`data.txt` has every telegram with its numbers, `keys.tsv` the seven keys with the source of each value, and `readings.txt` the intended text of every cipher passage. `python3 check.py` decodes them all and prints the counts given here (`check_output.txt`). The files are in this folder at <https://github.com/markprizmic1-source/preprints>.

## Sources

1. AHSEDENA, Operaciones Militares, exps. XI/481.4/9867, 9871, 9873, 9875, 9877, 10839, 10879, 10890, 10907 and 11005, scans published by Memórica México (note 1).
2. R. Narváez (2015), as in note 2; and "Algunos casos criptográficos del movimiento constitucionalista, 1914–1915", *Historia Mexicana* LXXV:2 (2025).
3. CypherSolver, targets `larranaga1869`, `carrillo1869`, `garciaguerra1871`, `orellana1881`, `rocha1873`, `olvera1876` and `garcia1873` (note 3).
4. B. Montalvo, *Mexican cipher telegrams transcribed and read (1878–1920)*, Zenodo record 25734115.
