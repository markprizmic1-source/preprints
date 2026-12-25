---
title: "“Par Castrocaro, qui est le chemyn que feit monsieur de Bourbon”: the cipher passage of Cardinal de Tournon's letter to Henri II, Fossombrone, 27 February 1556 (old style), aligned with its decipherment of the time, and the key recovered from it (Paris, BnF, Français 3138, f. 21v; DECODE R4274)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 25 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---
Contact: markvprizmic@alumni.ucla.edu. Source: Paris, Bibliothèque nationale de France, Français 3138, f. 21v, with the slip bound before f. 21 (Gallica, ark btv1b90601662, views 25 and 26). DECODE record R4274.

# Abstract

The letter of François, cardinal de Tournon, to the king, dated "Fossenbrum" (Fossombrone), 27 February 1556, has twelve lines of cipher on f. 21v. A slip in a hand of the time, headed "Dechiffrement de ce quy est escrit dessous ce present billet", gives their content in eight lines. DECODE lists the record as not decrypted; Tomokiyo lists the leaf as a letter "with cipher and decipherment" and gives no key.

This note is **not a first decipherment**. It reads the slip, sets the cipher against it sign by sign, and recovers the key. 507 of the 541 letters of the passage are placed on their signs (93.7%); in the nine lines that are not struck through, 406 of 419 (96.9%). The alignment corrects three words of the slip as I first read it. The key table has not been published before, as far as the checks in section 6 reach.

# 1. The passage

The cipher begins with five signs at the end of the last clear line and runs for twelve lines. The first line and the last two are crossed by a horizontal stroke, and a long diagonal stroke crosses the block; all of it is covered by the slip, so the strokes do not mark text left out.

Text, in the order of the cipher, with the spelling of the cipher where it differs from the slip:

> On faict ses journees ou fera si petites journees a vostre advis quoy se va tousjours a temps de luy faire prendre tel chemyn qu'on vouldra, sans que led[ict] duc s'en puisse appercevoir, d'aultant qu'il aura occasion de croyre, ayant veu que vostredicte armee a passé Bolongne et s'en venir par la Romaigne, qu'elle doibve aller droict a la Marque et a la Bruzzo, comme le commun bruict est de faire le mesme chemin que feit mons[ieu]r [de] Lautrec. Et toutesfois il y a ung endroict par ou l'on peult (s'il est ainsi advisé) faire tourner tout court vostredicte armee et entrer au cueur des pays dud[ict] duc par Castrocaro, qui est le chemyn que feit mons[ieu]r de Bourbon quant il alla a Rome.

In English, the first clause being unsure: "[At the marches he is making, or the short marches he will make, in your judgment,] there is always time to have him take whatever road is wished, without the said duke being able to notice it; for he will have cause to believe, having seen that your said army has passed Bologna and is coming on through the Romagna, that it must go straight to the Marches and the Abruzzi, the common report being that it will take the same road as Monsieur de Lautrec. And yet there is a place by which (if it is so decided) your said army can be turned short and brought into the heart of the said duke's lands, by Castrocaro, which is the road Monsieur de Bourbon took when he went to Rome."

# 2. Date and matter

At the French court the year then began at Easter, so 27 February 1556 is 27 February 1557 by the modern count. That is the month in which the Duke of Guise brought the king's army across northern Italy towards the Papal States and Naples. The army whose road is discussed is then Guise's, and "he" of the first clause is its commander. Lautrec marched down the Adriatic side to Naples in 1528; the Constable of Bourbon crossed the Apennines to Rome in 1527. Castrocaro lay in the Florentine Romagna, so "the said duke" is most likely the Duke of Florence. These identifications are inferences from the passage; the clear text of the letter (ff. 21r to 22v) was not transcribed for this note and should confirm or correct them.

# 3. The system

A letter cipher in graphic signs, one sign to a letter, written without word division. It has:

- homophones for the common letters (three signs each for a, e and o; two for d, m, n, r, s and t);
- one sign for u and v, and one for i and j, with a second sign for i;
- signs for doubled letters: ss, mm, ll, ee, zz;
- word signs: faict, faire, que, qui, est, et, de (two signs), par, duc, monsieur, vostre.

No null was found in the placed part.

# 4. The key

The signs are described in words; no image of the manuscript is reproduced.

| value | signs |
|---|---|
| a | a g-shape; a b-shape; a long s |
| b | o with an upright through it |
| c | f |
| d | a dagger with two bars; a lambda |
| e | a double f; a small a; a y with a swash under it |
| f | 7 |
| g | o with an upright and a tail |
| h | a small double loop |
| i, j | a reversed c with a dot (also j); a w with a small ring |
| l | a capital lambda |
| m | a y-shape; a star |
| n | o with a long upright; a psi |
| o | a reversed epsilon; an m; a small q with a round head |
| p | a reversed d with a curl |
| q | X |
| r | two slanted strokes; three dots |
| s | a plus; four uprights |
| t | s with a small ring; a long s with a dot |
| u, v | a double loop with a dash; p; a psi |
| y | a hash |
| ss, mm, ll, ee, zz | an N-shape; a double m; a large eye; an a with a loop; two loops with tails |
| word signs | three bars = faict; z = faire; pi = que; m with a tilde = qui; m with a bar = est; a ladder = et; a ladder with a foot = de; reversed c with a cross = de; an m-shape = par; a 3-shape = duc; pi with a bar = monsieur; g with a beta = vostre |

The psi stands in places that need u (tous, peult, Bruzzo) and in places that need n (sans, prendre, tourner). On the microfilm I cannot tell two signs apart there; the original would settle whether there are two.

# 5. The count

A letter is counted as placed when the sign standing for it has the same value elsewhere in the passage, or is a word sign that occurs at least twice. `check.py` recounts every figure from `align.tsv` (125 words).

| part | letters placed | of | share |
|---|---|---|---|
| signs at the end of the clear line | 10 | 10 | 100% |
| line 1 (struck) | 41 | 51 | 80% |
| lines 2 to 10 | 406 | 419 | 96.9% |
| lines 11 and 12 (struck) | 50 | 61 | 82% |
| **all** | **507** | **541** | **93.7%** |

106 of the 125 words are placed in full. Not placed: "fera" (one sign, met once, probably a word sign), the middle of "advis", the first letter of "va", single signs in "chemyn", "appercevoir", "daultant", "occasion", "venir", "aller", "Marque", "armee" and "des", and parts of "trocaro", "Bourbon", "quant" and "alla a" under the strokes of the last two lines.

Three words of the slip were first read wrongly and were put right by the cipher: "veu" (read as "bien"), "a passé" (read as "avance a") and "ung" (read as "bien"). A fourth, "qu'il" after "quoy", was a guess for a gap and has no signs in the cipher.

# 6. Limits and earlier work

- The alignment was made once, by eye, from the digitised microfilm, with the slip at hand. There is no second, independent transcription of the cipher. The signs were not redrawn.
- The decipherment is the work of the king's clerks in 1557. What is added here is the sign-by-sign alignment and the key.
- Tomokiyo, "Ciphers during the Reign of Henry II of France" (cryptiana), lists BnF fr. 3138 f. 21 as "with cipher and decipherment" and gives no key for it; the key he reconstructs under Tournon's name (BnF Colbert 391 f. 43, 1557) is for another letter and was not compared.
- Michel François, *Correspondance du cardinal François de Tournon* (Paris, 1946), was not available to me. If it prints this letter with the deciphered passage, the text in section 1 is not new; the key would still be.
- Searches on 25 December 2026 (Zenodo; the CypherSolver repository, its issues and pull requests; Frąckiewicz's decipherment lab) found no reading or key of this leaf. CypherSolver's La Guiche target (fr. 3138 ff. 59 to 61) is a different cipher.

# Data

`align.tsv` (word, letters, letters placed, signs), `check.py` (recount), `check_output.txt` (its output), `DATA_README.md`. Released under CC BY 4.0.
