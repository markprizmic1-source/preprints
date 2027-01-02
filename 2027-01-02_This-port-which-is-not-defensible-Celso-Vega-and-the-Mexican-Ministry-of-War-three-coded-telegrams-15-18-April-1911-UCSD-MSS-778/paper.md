---
title: "“This port, which is not defensible”: three coded telegrams between Colonel Celso Vega at Ensenada and the Mexican Ministry of War, 15–18 April 1911 (UC San Diego, MSS 778, Box 42, Folder 4)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 2 January 2027"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

In April 1911, during the Magonista invasion of Baja California, Colonel Celso Vega, military commander at Ensenada, and the Ministry of War in Mexico City exchanged three telegrams partly in numbers. They are in a file now at UC San Diego, without a decipherment. They are read here from the numbers, the clear words around them and two later replies in clear. Vega reports that the filibusters who hold El Álamo are gathering there to attack Ensenada; that he has 130 men and two machine guns; that he would have to meet them outside the port, which cannot be defended because its houses are of wood; and that the gunboat *General Guerrero* seems to have held them back. The Minister asks whether the ship is needed there, and Vega answers that it is, until his small garrison is increased. The cipher is a table of numbers for letters, syllables and words. Its syllables stand in strict vowel order, which fixes 19 of the values independently of the sense. Of 47 cipher words, 41 are read; six rest on five whole-word numbers whose meaning is inferred; for two of these five, clear telegrams support it.

## 1. The file

The telegrams are in “Mexicali – relativo á asalto en esa Plaza por revoltosos”, 1911, 270 pages, in the Baja California Government Documents Collection of UC San Diego (MSS 778, Box 42, Folder 4).[^1] It is the letter file of the military command (Jefatura de Armas) at Ensenada. Page numbers below are those of the PDF.

[^1]: <https://library.ucsd.edu/dc/object/bb65630839>, marked “Public domain (MX)”. No image is reproduced here.

| | Date | From and to | Pages |
|:-|:------|:----------------------|:----------------------|
| A | 15 April 1911 | Coronel Jefe Armas (Vega) to the Minister of War, by Nogales | 234 (typed copy), 235 (draft in ink) |
| B | 16 April | G. Cosío (the Minister, Manuel González Cosío) to the Coronel Jefe Armas | 256 (received on the 17th), 257 (duplicate, the 18th) |
| C | 18 April | Jefe Armas to the Minister of War | 258 (draft in pencil), 259 (typed copy) |

So each text stands twice in the file. The two copies agree in every number but one: page 256 has 32 where page 257 has 132.

Two replies in clear follow. On the 18th or 19th Cosío wires: “Enterado del contenido su mensaje cifrado ayer y de acuerdo con que el guerrero continue alli” (p. 250). On the 20th, received on the 24th, one Salamanca wires from Mexico City: “Enterado del contenido de su mensaje cifrado del 18 continuara el guerrero en ese puerto” (p. 254). They give the subject of the cipher, and the word *Guerrero*, without giving its text.

## 2. The texts

Cipher is in italics; accents, capitals and punctuation are added. Words in brackets with a question mark are whole-word numbers whose value is inferred.

**A.** *Filibusteros* que ocupan *Álamo*, según informes fidedignos, *concentran* en dicho [*punto?*] sus *elementos para atacar este puerto*. Tengo ciento treinta *de* [*tropa?*] *disponible* y *dos ametralladoras*. Con esto *podré* salir á *batirlos* fuera *este puerto*, que no es *defendible* por ser sus casas *de madera*. La presencia del [*cañonero? General?*] *Guerrero* aquí parece que los ha *contenido*.

> Filibusters who occupy Álamo are, according to trustworthy reports, concentrating their resources at that [place] to attack this port. I have a hundred and thirty [troops] available and two machine guns. With this I shall be able to go out and fight them outside this port, which is not defensible because its houses are of wood. The presence of the [gunboat General] Guerrero here seems to have held them back.

**B.** Sírvase usted decirme si *cree necesaria la presencia del Guerrero* en ese puerto.

> Please tell me whether you think the presence of the Guerrero in that port is necessary.

**C.** Mientras no se aumente [*fuerza?*] *de esta* pequeña *guarnición, sí* creo necesaria *presencia del Guerrero* en *este puerto*, el cual no ha sido *atacado por filibusteros* por *temor a* dicho [*cañonero?*]. Contesto respetuosamente telegrama de usted del dieciséis.

> Until the [strength] of this small garrison is increased, I do think the presence of the Guerrero necessary in this port, which has not been attacked by filibusters for fear of that [gunboat]. I respectfully answer your telegram of the 16th.

## 3. The cipher

The numbers run from 4 to 153. Low numbers are mostly single letters, and the higher ones syllables, with some whole words among them. 65 different numbers occur, in 144 places.

| | Numbers |
|:-----|:-------------------------|
| Letters | b 4, c 5, d 7, f 8, g 9, a 13 14 15, ll 16, l 17, n 19, r 23, rr 24, u 25, s 28, t 29, i 37 38, e 42 49 50 51 |
| Syllables in vowel order | ba 44, bu 48; ca 60, ce 61, ci 62; de 71, di 72, do 73; la 90, le 91, li 92, lo 93; ma 98, me 99, mo 101; ne 105, ni 106; po 117; ra 131, re 132, ri 133, ro 134; sa 143, se 144, si 145; ta 150, te 151, ti 152, to 153 |
| Other groups | ción 65, con 66, el 77, pre 125 |
| Words | esta 78, este 79, puerto 120, para 121, por 122 |
| Inferred words | cañonero 43, fuerza 81, General 83, punto 123, tropa 148 |

**Method.** The repeated group 8 37 92 48 28 151 134 28 was taken as *filibusteros*, and 9 25 49 24 50 134, in the place where the replies speak of the Guerrero, as that name. The rest followed from the sense, and then from the order of the table. The values were found by hand, not by a search program.

**The order of the table as a check.** In every syllable family the number rises by exactly one for each step in *a, e, i, o, u*, with a place left where a syllable does not occur (*ma* 98, *me* 99, *mo* 101; *ba* 44, *bu* 48). Once one syllable of a family is known, the others are fixed. There are 29 such syllables in ten families; so 19 of them have their place fixed in this way, and all 19 stand in it (`check.py`). The order was noticed in the course of the work and helped with some of the last values, so it is not a wholly blind test; but the syllables in the long spelled words (*ametralladoras, concentran, elementos, necesaria, contenido, batirlos*) make sense and fit the order at the same time.

**A slip.** In A the first syllable of *disponible* is 78, which is *esta* in C. 72, *di*, is needed. Both copies have 78, so the slip is probably Vega’s office’s. In the same draft the clerk wrote 78 before *puerto*, struck it out and put 79: *esta* mended to *este*.

**The inferred words.** 43 and 83 stand before *Guerrero* in A, and 43 stands alone after *dicho* in C. On 8 March General Torres had written to Vega of “el canonero general Guerrero” (p. 60), and on 26 May the Ministry wired that the “Cañonero ‘General Guerrero’” had orders to remain at Ensenada.[^2] The words fit both places, and *General* fits the order of the table, after *esta, este* and before *la*. 81 (*fuerza*), 123 (*punto*) and 148 (*tropa*) rest on the sense alone. 148 is the least sure: *soldados* would suit its place after the syllables in *s*.

[^2]: Archivo Histórico de la Secretaría de la Defensa Nacional (AHSDN), Operaciones Militares, XI/481.5/11, part 1, ff. 212–214 (PDF pp. 283–286), <https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_11_1.pdf>.

**Another table of the same kind.** In the same months the Ministry of War wrote to Chihuahua in “clave 2”, a syllabary of 160 numbers rebuilt by Bernardo Montalvo in December 2026.[^3] It also mixes letters, syllables and words such as *fuerza, general* and *tropa*. But its numbers have other values: of 65 numbers in common, one has the same meaning. The table used with Ensenada is a different one. No name for it is given in the file.

[^3]: CypherSolver repository, folder `targets/guerra1911` (commit 8b9aebe27), <https://github.com/dbourdeau/cyphersolver>.

## 4. What the telegrams add

The clear papers of the file agree with the reading. On 26 March Vega reported that some 150 rebels had raided the mining town of Álamo three days before, and that the garrison of Ensenada was “ciento treinta hombres de combate, mas ó menos” (p. 171), the same number as in A. On 3 May he reported the death of the rebel leader Simón Berthold, who “murió el 14 de Abril en Alamo” (p. 266). Telegram A was written the day after that. Vega says in May that he had not reported it earlier because he was not sure of the fact.

What he kept for the cipher was his own weakness: that he had 130 men for the whole port, that the town could not be held if attacked, and that in his opinion one ship stood between the rebels and Ensenada. Others thought the same. On 25 May merchants at San Diego begged the Ministry not to let the *General Guerrero* leave, as “ultimo obstaculo” to the rebels’ taking the whole district, and were told that she had orders to stay.[^2] These telegrams show that the same question had been put and settled, in cipher, five weeks earlier.

Whether the rebels were in fact about to attack Ensenada is another matter; this is what Vega had heard.

## 5. Limits

The numbers were read by one reader, and compared between the two copies of each text. The reading rests on sense and on the order of the table; no contemporary decipherment was found to test it against. 27 of the 65 numbers occur only once. Five whole-word values are inferred, and they affect six of the 47 cipher words.

## 6. Search for earlier readings

On 2 January 2027 these were searched:

- **The UC San Diego file.** All 270 pages are scanned; about 190 were looked at, many at small size, including all found between 1 April and the end. No clear text of A, B or C was seen.
- **The Ministry’s own file on Baja California in 1911,** AHSDN XI/481.5/11, both parts, 565 pages, looked through at small size: none of the three is there, in cipher or in clear.
- **The Ministry’s summary of the First Military Zone’s telegrams for April 1911,** AHSDN XI/481.5/268, part 5, searched by machine reading: nothing from Ensenada between 11 and 18 April was found. Parts 1 to 4 were not searched.
- **Decipherments.** The CypherSolver repository (commit 8b9aebe27) with its issues and pull requests; the AI Decipherment Register; Zenodo; the public repositories of other solvers already cloned for an earlier paper; and the web: nothing.

So this is a first reading as far as could be checked. Not searched: DECODE and HCPortal; the other papers of MSS 778 as a whole; the archives in Mexico beyond the volumes named; and the printed documents and histories of 1911 (Aldrete, Velasco Ceballos, Blaisdell and others), except what web searches show of them.

## 7. Data

`telegrams.txt` has the three texts with their numbers; `key.tsv` the table. `python3 check.py` decodes the texts, gives the counts used here and tests the vowel order (`check_output.txt`).
