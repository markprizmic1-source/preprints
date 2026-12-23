---
title: "\"El secreto alma del estado\": a Spanish number key of the Vigenère kind and its two example sentences (Vienna, Haus-, Hof- und Staatsarchiv, Staatskanzlei, Interiora, Chiffrenschlüssel, Kt. 20, alt Fasz. ad 27, f. 3; DECODE R2223)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working note v1, 23 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

A slip among the cipher keys of the Austrian Staatskanzlei (HHStA, Staatskanzlei, Interiora, Chiffrenschlüssel, Kt. 20, alt Fasz. ad 27, f. 3; DECODE record 2223) carries a Spanish key headed "Llave", a text in Spanish that explains it, and two sentences in numbers. DECODE lists it as not deciphered, with the uploader's note "Not sure what it is".

The system is a Vigenère cipher in numbers over an alphabet of 23 letters (A–Z without J, U and W). The key is the verse "El secreto alma del estado", repeated, and each number is the plain letter's place plus the key letter's place, counted modulo 23, plus one. The slip's own worked examples fit this rule exactly.

The sentence under the heading on p. 1 reads "La nezesidad madre del arvitrio busca en este el alivio del poderoso" ("Necessity, mother of expedients, seeks in this the relief of the powerful"). 54 of its 55 numbers are exactly those the rule gives; the writer left out two numbers and made one slip. The example on p. 2 reads "La nezesidad obliga a pedir i al poderoso a dar memento mei", with 45 of 48 numbers exact and three slips.

# 1. The document

**The slip.** HHStA, Staatskanzlei, Interiora, Chiffrenschlüssel, Kt. 20, alt Fasz. ad 27, f. 3; DECODE record 2223, two images. DECODE gives no date (its range is 1686–1877), no writer and no system. A German covering sheet lies under the slip ("Der gegenwärtige deutsche Ziffernschlüssel …"); I have not read it in full.

**What is on it.**

- a heading with the key's name, "Llave P.3.71.&";
- a text in Spanish that explains the method: "El verso El secreto Alma del estado es la llave; sobre sus letras se busca el numero, y a su lado la letra …", with worked examples, and "concluidas las letras del verso se buelbe a començar por la misma E";
- 55 numbers under the heading on p. 1;
- an example sentence with its 48 numbers on p. 2.

No image of the slip is reproduced here or in the data file.

# 2. Earlier work

On 23 December 2026 I searched the following and found no reading or identification of the system:

- the CypherSolver repository (files to commit 4b89634, issues and pull requests);
- Zenodo;
- the open web, for the key verse and the sentence of p. 1.

Not checked: the literature on the HHStA Chiffrenschlüssel series and the German covering sheet. Either may say what the slip is and where it came from.

# 3. The system

**Alphabet.** 23 letters, numbered from 0:

A B C D E F G H I K L M N O P Q R S T V X Y Z.

There is no J, U or W; *u* is written *v*, and *j* is written *i*. In both sentences the writer spells *c* before *e* as *z* (*nezesidad*) and *y* as *i*.

**Key.** The verse "El secreto alma del estado", 22 letters: ELSECRETOALMADELESTADO. When it runs out it starts again from its first E ("se buelbe a començar por la misma E").

**Rule.** If *p* is the place of the plain letter and *k* that of the key letter, both counted from A = 0:

- number = ((*p* + *k*) mod 23) + 1;
- to decipher: *p* = (number − 1 − *k*) mod 23.

**The worked examples.** The slip's own examples fit the rule:

- column E, the letter L, is 15;
- column L, the letter A, is 11;
- "Señor" begins 22 15 7 (S under E, E under L, N under S).

An earlier note of mine said that no simple additive rule fits these numbers. It does, once the 23-letter alphabet and the writer's spellings (*z* for *c*, *i* for *y*) are allowed for.

# 4. The two sentences

## 4.1 Page 2: the example

The 48 numbers decipher, with the key from its start, to

LANEZESIDADOCLICAAPEDIRIALPODEROSOADARMEMENTOFEI.

With three letters corrected this is **"La nezesidad obliga a pedir i al poderoso a dar memento mei"**, "Necessity obliges one to ask, and the powerful to give, *memento mei*". 45 of the 48 numbers are exactly what the rule gives for that sentence. The other three are slips of the writer:

| no. | letter | written | rule | written number gives |
|---|---|---|---|---|
| 13 | b | 3 | 2 | c |
| 16 | g | 13 | 17 | c |
| 46 | m | 16 | 22 | f |

The slip at no. 46 is the number of *m* in column E, not column L. If the clear form of the sentence on the slip is spelled *necesidad* and *y*, two more numbers differ from it, by the writer's spelling.

## 4.2 Page 1: the sentence under the heading

The 55 numbers are:

15 11 7 9 2 21 22 4 17 1 14 23 1 7 21 15 8 6 1 7 10 13 6 11 13 / 16 18 1 13 16 1 15 1 5 21 23 15 9 5 19 11 12 10 13 1 21 9 13 8 22 / 18 17 1 6 14.

**As written, by stretch.**

- Nos. 1–17 decipher straight: LANEZESIDADMADRED.
- From no. 18 the writer is one key letter ahead: nos. 18–49 give LADVITRIOBVSCAENESTEELALIVIODELP.
- From no. 50 he is two ahead: nos. 50–55 give DEROSO.

Twice, then, he moved the key on without writing the number of the letter: the *e* of *del* after no. 17, and the *o* of *poderoso* after no. 49.

**The sentence.** **"La nezesidad madre del arvitrio busca en este el alivio del poderoso"** = *La necesidad, madre del arbitrio, busca en éste el alivio del poderoso*: "Necessity, mother of expedients, seeks in this [the cipher?] the relief of the powerful". Enciphered with the rule, it has 57 numbers. The writer wrote 55 of them; 54 are exactly those, and the 55th is a slip: no. 20 is 7 (= *d*) for 20 (the *r* of *arvitrio*).

**Doubtful readings.** In this hand 9 and 2, and 12, 13 and 19, are easily confused. Nos. 25, 40, 44 and 47 were read at the highest zoom: 13, 19, 13 and 9. Those readings are the ones that fit the rule.

**What the sentences are.** Both sentences are about "la necesidad" and "el poderoso". They read as sample texts for the key, and perhaps as a motto for it: necessity, mother of expedients, looks to the cipher for the relief of the great. A web search for the sentence of p. 1 found nothing, and I have not looked for either sentence in printed collections of proverbs or emblems.

# 5. Counts

All counts come from the data file and are recomputed by `check.py`.

| | p. 1 | p. 2 |
|---|---|---|
| numbers written | 55 | 48 |
| letters of the sentence | 57 | 48 |
| numbers exactly as the rule gives | 54 | 45 |
| numbers left out by the writer | 2 | 0 |
| slips | 1 | 3 |

# 6. Limits

- **One reader.** The numbers were read by one reader from the DECODE images.
- **The German sheet.** The covering sheet and the series' literature were not seen. They may date the slip or name its user.
- **Date and use.** The slip itself gives no date and no correspondent. The spellings (*z* for *c* before *e*, *v* for *u*) are of the Spanish of the seventeenth or eighteenth century, but that is not a date.

# 7. Data

The data file holds the numbers as written (`numbers.tsv`), the cipher as a script (`vig23.py`), a script that recounts every number in §§ 3–5 (`check.py`), and a readme.

# Acknowledgements

The images are served by the DECODE database of B. Megyesi and her colleagues. The slip is kept by the Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv.

# References

- DECODE record 2223: M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114; <https://de-crypt.org>.
- CypherSolver project, commit 4b89634, accessed 23 December 2026, MIT licence: <https://github.com/dbourdeau/cyphersolver>.
