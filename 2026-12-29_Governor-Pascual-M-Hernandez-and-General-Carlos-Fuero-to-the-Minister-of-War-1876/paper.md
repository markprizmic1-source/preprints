---
title: "Governor Pascual M. Hernández and General Carlos Fuero to the Minister of War, September–October 1876: five cipher telegrams read with known keys (AHSEDENA XI/481.4/11364)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

File XI/481.4/11364 of the Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA) holds telegrams sent to the Minister of War in the autumn of 1876, during the Tuxtepec revolt. Five of them carry passages in cipher that have not been printed in readable form. Four are from Pascual M. Hernández, governor of San Luis Potosí (22 September, 20, 28 and 30 October 1876); one is from General Carlos Fuero at Monterrey (16 October 1876). This paper gives the Spanish reading and an English translation of each; every cipher sign is listed in the data file. The keys are not new: Hernández's reciprocal letter key was recovered by Andrew Beling and Fuero's letter key by Hamilton Wang, both in the CypherSolver project. A fifth Hernández telegram (6 October), whose clear copy is filed on the facing page, serves as a test of the key. Of 113 cipher words, 77 (68%) decode exactly from the keys, 33 need one mended slip, and 3 stay open. The telegrams tell of a governor stripped of troops, of the death of José Martínez, governor of Tamaulipas, and of a general who could not get money from the Matamoros customs house.

## 1. Source and prior work

All five telegrams are on printed telegraph forms in AHSEDENA, Operaciones Militares, exp. XI/481.4/11364, at PDF pages 32–33, 129, 152, 202 and 211 of the scan published by Memórica México.[^1] The test telegram is on p. 73, with its clear copy on p. 72. The pages were read at 150 dpi from that scan, letter by letter from enlargements, before any key was applied. A second transcription of every cipher sign was then made blind, from the same images, by a reader who had not seen the keys or the readings. The two agree sign for sign. The only differences were in naming letter shapes that look alike in these hands (*g* and *q*, *f* and *j*); they were settled on the images, and two signs changed from *g* to *q* in the telegram of 22 September. No images are reproduced here.

[^1]: <https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11364.pdf>

The keys come from CypherSolver, a public decipherment project on GitHub.[^2] Its target `hernandez1876` (Andrew Beling) reads nine other telegrams of Hernández from this period, not those given here. Its target `fuero1876sep` (Hamilton Wang) reads five telegrams of Fuero from other files (11631 and 11510), not this one. The CypherSolver catalogue lists other pages of exp. 11364 (General Pedro Martínez, pp. 171–212), and its research lanes list pp. 32, 125 and 129 as readable with a held key, without a reading.

[^2]: <https://github.com/dbourdeau/cyphersolver>, commit b493608 (29 December 2026).

Searches made on 29 December 2026 found no reading of these five telegrams: the CypherSolver repository, catalogue, issues and pull requests; GitHub code search for the scan's file name; Zenodo (including B. Montalvo's large record of Mexican cipher telegrams, which covers series XI/481.5 and two other files of XI/481.4, not this one); the AI Decipherment Register; and the web. The two articles by Narváez on Mexican military ciphers in *Historia Mexicana* (2015, 2025) could not be consulted, so a reading there cannot be excluded. "First full published reading" below means first as far as these searches go.

## 2. Keys

**Hernández (reciprocal pairs).** a–h, d–e, o–x, i–ll, n–j, t–c, s–ñ, r–f, q–m, u–b, g–l, v–ch; *p*, *z* and *y* stand for themselves. To read, replace each sign by its partner. Hernández mixes cipher and clear text in the same line, and the cipher words are often split across lines.

**Fuero (letter substitution).** Cipher to plain: a=t, b=u, c=x, d=y, e=e, f=c, g=z, h=a, i=b, j=q, l=d, m=g, n=h, ñ=i, o=o, p=f, q=l, r=r, s=m, t=n, v=v, x=p, y=j, z=s. Fuero writes each letter with a full stop after it.

**Counting.** A word counts as *exact* when the key gives it without change. It counts as *mended* when one or two signs must be read differently or supplied; each mend is listed in the data file with its reason. Most mends are of the kind a telegraph clerk makes when copying the Morse: *t* and *l* swapped, *p* for *h*, *g* for *q*, a letter dropped. In American Morse, *L* is one long dash and the figure 5 is three, which may explain the "5" written where *ll l* is needed in *obligue*.

**Test.** The cipher of 6 October (p. 73) reads with the key as "que su fuerza no tenía haberes ... se le procuren"; the clear copy on p. 72 has the same words. Seven of its nine cipher words are exact; *haberes* and *procuren* are garbled on the form.

## 3. The telegrams

Cipher words are in italics in the readings below; the rest is written in clear on the form. Spelling and punctuation follow the forms. Words in square brackets are supplied.

### 3.1 Hernández, San Luis Potosí, 22 September 1876, 9.10 p.m. (pp. 32–33)

61 cipher words: 42 exact, 16 mended, 3 open.

**Spanish.** De aquí salió la *única fuerza [de] confianza*, quedando *reclutas* y *del Valle los* 250. = Yo hice salir rumbo á Ojuelos 30 dragones y he mandado escoltas con parque á otros puntos, *teniendo* que *enviar a Charcas* 25 gendarmes *que me quedan*. = En estas *circunstancias, habiendo presos políticos* en número considerable, *me exigen* hasta *relevo de guardia*. = Ruego á V. me diga si es posible que, *dando todos elementos de Estado, se me abandona* [?] y *obligue a imposibles*. = *Por* [?] este Estado *siempre se ha desatendido por* [?] federación, siendo el punto de mira, cuando *golpes que sufra son irreparables*. = Yo ya *no puedo hacer más*; anoche me dicen de Matehuala que pronunciados en Santa María amagan Catorce ó Charcas, y *no se me dan ningunos auxilios*, pues dije á V. que Zabala *no tiene fuerza*.

**English.** The only reliable force has left here, leaving recruits and the 250 of Valle. I sent 30 dragoons towards Ojuelos and have sent escorts with ammunition to other points, having to send to Charcas 25 gendarmes, who are all I have left. In these circumstances, with a considerable number of political prisoners, they even demand that I relieve the guard. I beg you to tell me whether it is possible that, after giving all the resources of the State, I am abandoned and forced into the impossible. This State has always been neglected by the federation, though it is the point aimed at, when the blows it suffers are irreparable. I can do no more; last night they told me from Matehuala that rebels in Santa María threaten Catorce or Charcas, and I am given no help at all, for I told you that Zabala has no force.

The three open groups are *e a ll h* after *Por* (the key gives "dhia"), *h ll* after *abandona* (the key gives "ai": perhaps *ahí* or *así*), and *f e r e* before *federación* (the key gives "rdfd"; perhaps a false start). *Me exigen* rests on *q d* read as *me* and on *o t ll* mended to *x i g*. Pages 35–36 of the file put Valle's men at 150 infantry and 100 horse. The minister's answer is written in clear on p. 33.

### 3.2 Hernández, 20 October 1876, 11.29 a.m. (p. 152)

9 cipher words, all exact.

**Spanish.** Aquí no está más *que Ortiz* para que provisionalmente *reemplace a Ramírez*, mientras, si Ud. lo aprueba, *viniera Ornelas*, el más apropósito para esa expedición, que es conocido *de* [la] fuerza *de Tula*, y contará con la misma cooperación que Ramírez. = El gral. Condey está bastante enfermo.

**English.** There is no one here but Ortiz to replace Ramírez provisionally, until, if you approve, Ornelas should come, the most suitable man for that expedition, who is known to the force of Tula, and he will have the same cooperation as Ramírez. General Condey is quite ill.

### 3.3 Hernández, 28 October 1876, 11.50 a.m. (p. 202)

5 cipher words: 3 exact, 2 mended.

**Spanish.** Me dice Araujo que el gral. Martínez le comunica para que por mi conducto lo diga á V. que *no emprenderá* operaciones *sin más refuerzo* y pertrechos que necesita. Ignoro por qué no lo ha dicho directamente.

**English.** Araujo tells me that General Martínez informs him, so that I may tell you through me, that he will not undertake operations without more reinforcements and the supplies he needs. I do not know why he has not said so directly.

*Emprenderá* has *p* for *h* (*a*) at the end; *refuerzo* has *s* for *z*.

### 3.4 Hernández, 30 October 1876, received the 31st (p. 211)

14 cipher words: 11 exact, 3 mended.

**Spanish.** El Gefe Político Rangel me dice hoy lo siguiente, que extracto y que ya se comunicó á V.: también se ha confirmado la *infausta noticia de la muerte de José Martínez*, Gobor. y Comandante militar *de Tamaulipas*. Convendría que este nombramiento recayera en *el general Pedro Martínez*, reforzándolo convenientemente con fuerzas que vienen de Celaya.

**English.** The political chief Rangel tells me today the following, which I summarise and which has already been reported to you: the unhappy news of the death of José Martínez, governor and military commander of Tamaulipas, has also been confirmed. It would be well for this appointment to fall to General Pedro Martínez, reinforcing him suitably with the forces coming from Celaya.

Other pages of the file (209, 210, 215) report the death of José Martínez at El Chorro.

### 3.5 Fuero, Monterrey, 16 October 1876, received the 17th (p. 129)

24 cipher words: 12 exact, 12 mended.

**Spanish.** Se hace indispensable ó que se den órdenes terminantes á [el] *administrador* [de la] *aduana de* Matamoros [que] *no haga negocios con el* comercio sin que sean autorizadas por mí, ó que se *nombre cuanto antes otra persona* de más energía y que sepa *cuidar los intereses de la nación*, pues mientras yo estoy *luchando* con la más absoluta *miseria*, en aquella plaza se están *derrochando grandes cantidades*, sin que hasta hoy haya podido remitírseme un solo real.

**English.** It is indispensable either that peremptory orders be given to the administrator of the Matamoros customs house not to make deals with the merchants without my authorisation, or that another person be appointed as soon as possible, of more energy and who knows how to look after the interests of the nation; for while I struggle in the most absolute poverty, great sums are being squandered in that place, and to this day not a single real has been sent to me.

Fuero's telegram is the most damaged of the five. The clerk wrote *l o s* of *nombre* as if it were the clear word "los"; *nación* lacks its first letters; *intereses* is short of two signs. Every mended word is listed in the data file. The minister's answer in clear (pp. 129–130) shows that the message was understood.

## 4. Remarks

The cipher passages carry what the senders did not want a telegraph clerk to read: the names of officers to be moved, the size of a garrison, a request for an appointment, and a complaint against a customs official. The clear text around them is often enough to show the sense, and the readings fit it. Of the 113 cipher words, 77 (68%) come exactly from the keys and 110 (97%) are read in all. The telegrams of 20, 28 and 30 October are nearly clean; those of 22 September and from Fuero rest more on mended words, and their readings should be taken with that in mind.

## 5. Data

`data.txt` gives every cipher word with its signs, its reading and the reason for any mend. `check.py` decodes each word with the keys and prints the counts given here (`python3 check.py`; output in `check_output.txt`). The files are in the data archive of this record and at <https://github.com/markprizmic1-source/preprints>.

## References

1. AHSEDENA, Operaciones Militares, exp. XI/481.4/11364 (1876), scan published by Memórica México (see note 1).
2. CypherSolver, targets `hernandez1876` (A. Beling) and `fuero1876sep` (H. Wang), <https://github.com/dbourdeau/cyphersolver>, commit b493608.
3. B. Montalvo, *Mexican cipher telegrams transcribed and read (1878–1920)*, Zenodo record 25734115 (version of 29 December 2026); consulted for overlap.
4. Narváez, articles on Mexican military ciphers in *Historia Mexicana* (2015 and 2025); not consulted.
