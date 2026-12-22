---
title: "\"Si mestier est courre sur ceulx qui tienent les passages\": a French cipher letter about troops for an Alpine crossing, deciphered (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 106)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 22 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

A ten-line cipher letter in the Sforza "keys and ciphers" boxes of the Archivio di Stato di Milano (Carteggio Visconteo-Sforzesco, cart. 1598 no. 106; DECODE record 5580) is wholly in cipher, with no address, signature or clear date. It is deciphered here for the first time as far as we could find.

The plaintext is French. The cipher is a simple substitution without word division: 365 signs of about 35 forms, with two signs for *a*, *e*, *o*, *u* and *s*, and a hash-like sign for *et*. It was broken from the ciphertext alone with a quadgram solver and then read sign by sign on enlarged views; all but two signs are read.

The writers ("nous") have written three letters "de nostre venue". They mean to take men "du baili" and of "Bartelemi Collon", with some crossbowmen, towards "Cental" and further onto the passes, to help the addressee's army pass and, if need be, to attack "those who hold the passages"; they ask for the time and place of the crossing so that they can come to meet it, and for news. The letter is dated at "Seva" (probably Ceva in Piedmont), in August; the day is a single unread sign.

The names fit the summer of 1453, when René of Anjou came to Italy by sea while his army was refused passage by the Duke of Savoy and the Marquis of Montferrat. At that time Renaud du Dresnay, *bailli* of Sens and governor of Asti, was with René, and Bartolomeo Colleoni was in Francesco Sforza's service. "Cental" would be Centallo, below the Stura valley, and "Seva" Ceva, on the road from Savona into Piedmont. This identification is a hypothesis; the year is not on the leaf.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598 no. 106**: DECODE record 5580 (image IMG_R5580_I30673, 1,759 × 681 px). Ten lines of cipher signs on the upper half of a leaf, with an archival number "160" and the archive's stamp. No clear text, address, signature or decipherment.

DECODE gives no date, writer, recipient, language or decipherment (placeholder date 1450). The CypherSolver project places the leaf in its "sign family Z" of cart. 1598 (catalogue entry 2645), whose status on 22 December 2026 is "Nothing read", with R5580 among "the other 33 records of this group [that] are not covered". Searches on 22 December 2026 found no reading of R5580 in that repository (files, issues and pull requests), on Zenodo or on GitHub. Printed editions of the Milan–France correspondence of the 1450s, in particular Pontieri's *Carteggi diplomatici fra Milano sforzesca e la Francia* I (1978), were not checked; a contemporary deciphered copy in print therefore cannot be excluded.

The DECODE images are not in the public domain and are not reproduced here.

# 2. The cipher and how it was read

The signs are written continuously, without word spaces. They are a mixture of letter-like and geometric forms: a cross, a chevron, an H, a reversed *c* with a tail, a crossed *p*, a *b3* ligature, a reversed P with a flag, two or three uprights joined by bars, a square bracket, rings with and without a divide sign, a cross with upturned arms, a cup, a loop with a descender, three dots and others.

**First pass.** The ten lines were transcribed from the DECODE image and given to a quadgram hill-climbing solver. The output was recognisably French, and the key was then completed by hand.

**Second pass.** Every line was read again on enlarged views in three overlapping segments. Three corrections proved decisive:

1. The plain cross (straight arms, *a*) and the cross with upturned arms (*u/v*) had been merged in places; separated, they give *venue*, *courre*, *vostre*, *vous*, *toute* and *voz*.
2. An upright with a loop (*g*) and an upright with a 2-shaped stroke (*f*) are different signs (*gens*, *passages* against *afin*, *fayre*).
3. Hashes with two and with three uprights are different: the three-upright hash is *m* (*Bartelemi*, *mestier*, *temps*); the two-upright hash is a word sign for *et*.

**Table 1. The key**

| Sign | Value | Sign | Value |
|---|---|---|---|
| plain cross; chevron | a | three dots | p |
| H-shape | r | reversed c with a tail | t |
| crossed p; *b3* ligature | o | reversed P with a flag | i |
| two uprights with bars; three uprights with bars (once) | s | square bracket | l |
| ring; ring with divide sign | e | cross with upturned arms; cup on a stem | u, v |
| crossed z (4-shape) | n | cup | c |
| loop with a descender | d | delta with a tail | q |
| reversed c without tail | b | upright with a loop | g |
| upright with a 2-shape | f | double loop | y |
| two rings joined by a bar | h | hash with three uprights | m |
| phi joined to a ring | z | hash with two uprights | *et* (word sign) |

Two signs are not read: a bow-tie after *aide* (l. 5) and a phi joined to *m* before *d'aost* (l. 10), probably the day of the month. One blotted sign in l. 9 is a cancellation. In l. 6 the *et* sign stands where *ceulx* needs a final *x*; either the writer used it for *x*, or *ceul* is followed by *et*.

# 3. Edition

Word division, capitals and punctuation are added; `[..]` marks an unread sign, `[x]` a supplied letter.

> 1 Par trois letres vous avons escript de nostre ve-\
> 2 nue, et que entendons nous aider des gens du baili\
> 3 de Bartelemi Collon, et aucuns arbalestriers, pour\
> 4 tirer vers Cental et plus avant sur les pas, pour\
> 5 vous doner aide [..] que puissez passer, et, si mest-\
> 6 ier est, courre sur ceul[x] qui tienent les passa-\
> 7 ges. Si nous avisez du temps et lieu de vostre\
> 8 passage, afin que vous soyons au devant. Et au-\
> 9 ssi de toute voz novelles, a ce que sachi-\
> 10 ons que fayre. Escr[i]pt a Seva, [..] d'aost.

Notes. 2–3: *du baili de Bartelemi Collon*: see §6. 5: the unread bow-tie sign stands between *aide* and *que* (perhaps *afin*, *tant* or *si*). 6: see above on *ceul[x]*. 9: before the *h* of *sachions* a sign is blotted out. 10: *escr[i]pt*: the dotted sign has four or five dots instead of three and may stand for *ip*; *Seva* is written with the *s* sign.

# 4. Translation

"We have written to you by three letters about our coming, and that we intend to make use of men of the bailli [and] of Bartolomeo Colleoni(?), and some crossbowmen, to go towards Cental(?) and further onto the passes, to give you help so that you can pass and, if need be, to attack those who hold the passes. If you let us know the time and place of your passage, so that we may come to meet you. And also of all your news, so that we know what to do. Written at Seva [Ceva?], the [..] of August."

# 5. How much is read

Of 365 signs, 361 are read with a value of the key. Two signs are unread (l. 5 and the day in l. 10), one is a blot, and one (*et* for *x* in l. 6) is uncertain. Every word of the letter is read except the word in l. 5 and the day.

# 6. Commentary

The letter is French, in the first person plural, from a commander who is coming ("nostre venue") with troops to meet an army that has still to cross the passes, and who is ready to attack "those who hold the passages". It names "the bailli", "Bartelemi Collon", "Cental" and "Seva", and is dated in August.

**A hypothesis: the summer of 1453.** In 1453 René of Anjou agreed to come into Italy with 2,400 horse to fight for Francesco Sforza and Florence against Venice. The Duke of Savoy and the Marquis of Montferrat, friends of Venice, refused his army passage; René came by sea, and his troops were later allowed through Savoy at the instance of the King of France (Machiavelli, *Istorie fiorentine* VI.31). René joined Sforza in Lombardy in the autumn. Three details of the letter fit this:

- *Le bailli.* Renaud du Dresnay, *bailli* of Sens, royal lieutenant and governor of Asti, was with René at Savona in 1453 (Cavasola Pinea 2012). A French writer could call him simply "le bailli".
- *Bartelemi Collon.* Bartolomeo Colleoni served Francesco Sforza from August 1451 to April 1454 (*Dizionario Biografico degli Italiani*, "Colleoni, Bartolomeo"). Men of Colleoni with René's party would be Sforza's contribution.
- *Seva* and *Cental.* Ceva lies on the road from Savona into Piedmont; Centallo lies between Cuneo and Fossano, at the foot of the Stura valley, one of the routes from the Alpine passes into Piedmont.

If this is right, the writer is René of Anjou or one of his captains, writing in August 1453 from Ceva to the commander of the troops coming over the Alps. The text says "du baili de Bartelemi Collon", not "du bailli et de"; the reading above supposes that a word was omitted. The leaf is in the Milanese archive in cipher, which suggests that the letter passed through, or was copied for, the Sforza chancery. None of this is on the leaf, and the year remains a hypothesis to be tested against the Milan–France correspondence of 1453.

# 7. Open questions

- The bow-tie sign in l. 5 and the day of the month in l. 10.
- The year, writer and recipient: the clear correspondence of René of Anjou and of the Sforza envoys with him in 1453 (ASMi, Potenze estere, Francia; Pontieri's edition) should be searched for a letter of August 1453 from Ceva.
- Whether the key appears in the Sforza register of ciphers (Cremona, Biblioteca Statale, ms. Albertoni 97), for instance among the keys with René of Anjou or his officers.

# 8. Data

The data file holds the second-pass transcription (one line per cipher line, with the sign labels explained), the key table, a decoding script and the raw decode. The transcription was made by one reader from the DECODE image; no blind second transcription exists.

# Acknowledgements

The images are those of DECODE (de-crypt.org; B. Megyesi and the DECODE team), photographed from the holdings of the Archivio di Stato di Milano.

# References

- G. B. Cavasola Pinea, "Ambigua presenza francese nei conflitti tra Genova e Finale: Rinaldo Dresnay ed i patti del 9 aprile 1449 e del 15 settembre 1458", Società Ligure di Storia Patria, biblioteca digitale (2012), pp. 101–119.
- "Colleoni, Bartolomeo", *Dizionario Biografico degli Italiani*, vol. 27 (Rome, 1982).
- CypherSolver project, *CATALOGUE.md* (entry 2645) and *targets/sforza1598*, https://github.com/dbourdeau/cyphersolver (accessed 22 December 2026).
- M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114. Record 5580, https://de-crypt.org.
- N. Machiavelli, *Istorie fiorentine*, book VI, ch. 31.
- E. Pontieri (ed.), *Carteggi diplomatici fra Milano sforzesca e la Francia*, vol. I (18 agosto 1450 – 26 dicembre 1456) (Rome, 1978) (not consulted).
