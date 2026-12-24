---
title: "\"Ślachcic polski ma doku[menta]\": two cipher lines in a news letter to the Grand Marshal of Lithuania, 21 February 1748 (Archiwum Narodowe w Krakowie; DECODE R7466, \"Krakow_UNK_1\")"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 24 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

A Polish news letter of 21 February 1748 to the Grand Marshal of Lithuania, kept in Kraków and listed by DECODE as an unidentified cipher, contains two lines in cipher. The first ends in a burnt hole. This paper gives their key and their text.

The cipher exchanges letters in pairs (a–o, i–l, m–w and so on). Seven of the pairs are proved in both directions inside the two lines themselves. All 51 surviving signs are read; of the 10 cipher words, 8 are whole and 2 are cut by the hole, where about eleven to fourteen signs are lost. The lines read: "ślachcic polski ma doku[...]nia, woiewoda kaliski mu one przysłał" ("the Polish nobleman has docu[...]; the Voivode of Kalisz sent them to him").

To my knowledge this is the first decipherment of these lines.

# 1. The letter

Archiwum Narodowe w Krakowie, DECODE record 7466 ("Krakow_UNK_1"), archival pp. 613–616; two images. Page 613 holds the letter, headed "Jaśnie Oświecony Mości Książę Dobrodzieju" and addressed at the foot to the "JO Xże JMC Marszałek WWXL", the Grand Marshal of the Grand Duchy of Lithuania; in 1748 that office was held by Paweł Karol Sanguszko. It is dated "21 Febr. 1748" and signed with a name that I read, with the pencil note at the head of the page, as Łubieński. Page 616 carries a docket: "Listy różne do JO Xcia Jmci Marszałka WWXL od różnych pisane". The clear text is court news: the carnival, with "opery, komedye y reduty", English and Muscovite auxiliaries, the envoys at Aix-la-Chapelle, French designs "contre la Hollande". A burnt hole at the right edge has taken the ends of several lines. No image is reproduced here.

# 2. Earlier work

- **DECODE** describes the record as a cipher of unknown type, with no key and no decryption.
- **CypherSolver** (D. Bourdeau and contributors) lists it as catalogue 449, "unidentified cipher letter", 1748, unread.
- No other reading was found on 24 December 2026 in CypherSolver's issues and pull requests, in J. Frąckiewicz's cipher repository, on Zenodo or on the web.

# 3. The key

The cipher is written in ordinary letters, with two special signs: an *l* with a bar across the top, and two uprights with a long bar. Letters change places in pairs:

| a–o | b–c | d–u | e–f | h–z | i–l | k–ł | m–w | n–q | p–y | r–x |
|---|---|---|---|---|---|---|---|---|---|---|

The barred *l* is the Polish *ł*. The sign of two uprights is *s*; its partner does not occur (its shape suggests *t*). Seven pairs are proved both ways in the text, because both letters of the pair occur as cipher signs: a–o, d–u, h–z, i–l, k–ł, m–w and p–y, that is 14 of the 19 signs. In the other four pairs only one letter occurs.

The key was found from two phrases that fit the repeated signs, *ślachcic polski* and *woiewoda kaliski*. Their ten letters showed the pairing, which then gave five values not used in finding it (h, k, p, w and the final *d*); with those, the rest read.

# 4. The two lines

Before line 1 stands the clear word "Postaremuż" ("as before"); after line 2 the clear text goes on "Więcey n[ie mogę] wyrazić" ("more I cannot say").

| line | cipher as written | read | sense |
|--|--------------------|--------------------|--------------------|
| 1 | S i o b z b l b y a i S ł l w o u a ł d [hole] | ślachcic polski ma doku[...] | the Polish nobleman has docu[...] |
| 2 | q l o m o l f m a u o ł o i l S ł l w d a q f y x h p S k o ł | [...]nia, woiewoda kaliski mu one przysłał | [...]; the Voivode of Kalisz sent them to him |

In the cipher column, S stands for the sign of two uprights with a long bar. In *waiewoda* and at the end of *przysłał* the writer left the clear letter (o, ł) where its partner should stand. "Dokumenta" fits the letters, the plural *one* (them) and the length of the hole, but the word after it, ending in *-nia*, is lost.

# 5. Limits

- One reader made the transcription and the reading. The two lines are short; the reading rests on the pairing, which is proved inside the text for seven pairs.
- The hole cannot be read by anybody; about eleven to fourteen signs are lost.
- Who "the Polish nobleman" is, who the voivode of Kalisz was in February 1748, and which Łubieński wrote the letter are not settled here.
- The clear text of the letter is not edited here.

# 6. Data

The data file holds the transcription of the two lines (one label per sign), the key, a script that decodes the lines and counts signs, pairs and words, its output and a readme.

# Acknowledgements

The images were consulted through the DECODE database.

# References

- CypherSolver, `CATALOGUE.md` entry 449, <https://github.com/dbourdeau/cyphersolver>, commit f363a9c, 24 December 2026.
- DECODE record 7466, <https://de-crypt.org/decrypt-web/RecordsView/7466>.
