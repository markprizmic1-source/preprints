---
title: "\"Non dubitate, per che a buona commissione\": seven cipher lines in a letter of the Pisan envoys Borgondio Leoli and Pietro Griffi to the Anziani, Rome, end of January 1495 (Archivio di Stato di Pisa; DECODE R1924, f. 80). The letter signs read, the code words not"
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

# Abstract

DECODE record 1924 holds eleven photographs of cipher letters of the Pisan envoys of 1495, kept in the Archivio di Stato di Pisa. Most of the leaves carry the chancery's own reading above the cipher words. The leaf numbered 80 does not: seven lines of cipher stand in a short letter from Rome, signed by Borgondio Leoli and Pietro Griffi at the end of January 1495, with nothing written over them. This paper gives a transcription and a reading of those seven lines.

The cipher has two layers. The first is an alphabet of signs with several forms for the common letters and single signs for doubled letters. Its values are known from the glossed leaves of the same record, so **this is not a first break of the cipher**. With it, 306 of the 311 cipher signs of f. 80 are read without doubt about the sign (98.4%), and 303 with no flag of any kind (97.4%).

The second layer is 24 short words and signs in ordinary letters (OL, rof, bion, hier, Ser, bram, Qui, nam, huc, gel, ut, ful, Aron, mast, ram and others), 21 of them different. They stand where the names of persons and powers must stand. **None of them is read.** The glossed leaves do not use them, and no list of them is among the photographs. The passage therefore reads as connected Italian with its names missing: someone left yesterday, another soon after with his companions; he has a good commission and will perhaps do something about Sarzana; one man will be removed and another is coming; open the letter and you will see that things go well.

To my knowledge these lines have not been read or printed before; the limits of that check are stated in section 6.

# 1. The letter

Archivio di Stato di Pisa; DECODE record 1924 ("Pisa"), image 1 of 11, right-hand page, numbered 80 in a later hand. DECODE gives no shelfmark. No image is reproduced here.

The letter is short. It opens in clear (my reading, abbreviations expanded):

> Magnifici domini mei observandissimi, commendatione premissa. Hieri vi scrivemo diffusamente et stimiamo [l'arete] havute, et vi demo longa notitia delle cose di qua.

Then come the seven lines of cipher, then two lines in clear that end "Et nos vobis commendamus. Rome die xx[ix] Januarii 1495", and the signatures "Borgundius Leolus et [one word] Petrus Griffus". The day is not certain: the numeral has three x and a last stroke that can be read as "xxix" or "xxxi".

Pisa counted the year from 25 March, nine months ahead of the common reckoning, so a Pisan January 1495 is January 1495 by the modern calendar. Charles VIII was then in Rome and left it on 28 January 1495. Borgondio Leoli was Pisa's envoy at Rome through the years of the revolt against Florence; Pietro Griffi (Petrus Gryphus) took his place there when he died; the Anziani's letter naming Griffi is dated 2 May 1503 among the documents printed in Studi storici, vol. VII.

A postscript of about ten lines follows the signatures. Its first half reads (one pass, doubtful words in brackets):

> Credamo che haverete havuto la [forma] della cifara mandatavi ultimamente, et secondo quella deciferate la [presente]; quando non fussi venuta, non [vedo] via alcuna saperne, perché non [è] però cosa che molto importi. L'altre lettere, in le quale ad longo vi habiamo scripto già son dui dì, però non mettemo in cifara, perché dubitavamo che voi non l'havessi ricevuta, et sarebbe stato troppo grave [...] che voi non l'havessi possute leggere. Aviserete se le lettere son capitate et così la cifara, perché crediamo che poche ne capitino ...

So the envoys had lately sent the Anziani a cipher, were not sure it had arrived, and had kept their long letters of two days before in clear for that reason. This matters for section 4: the cipher of f. 80 was new to its readers in Pisa.

# 2. What was known, and what is owed

- **DECODE** lists the record as a cipher of unknown type in graphic signs, with no key and no decryption.
- **The glossed leaves of the same record.** Images 2 to 4 (ff. 81 to 82v) hold one long letter of Leoli, begun "adi xvii" and closed in November 1495, signed "Servus Borgundius". The chancery wrote its reading above every cipher word. The alphabet used in this paper comes from those readings: 20 sign values were taken from 28 glossed words on f. 81 in my notes of 24 December 2026, and corrected on 25 December (the signs for d and t had been exchanged). F. Molard knew such leaves in 1889: "une bonne partie des documents ... est écrite en chiffres, mais comme l'interprétation est donnée en marge, la lecture n'en offre aucune difficulté".
- **CypherSolver** (D. Bourdeau and contributors) listed the record on 18 and 19 December 2026 and split it by leaf: f. 80 "open", ff. 81 to 83 glossed. It holds no transcription and no reading of f. 80 (commit be71b4104, 26 December 2026, 00:17 UTC).
- I found no printed text of this letter (section 6).

What is new here: the transcription of f. 80, the reading of its seven lines, the second forms and the doubled-letter signs that my list of 24 December did not have, and the notice that the letter carries a second layer of code words.

# 3. The alphabet

One sign stands for one letter. The common letters have two or three forms, used side by side in one word. Doubled letters have signs of their own. Words are divided by spaces, and a word may run over the line end ("dubi-tate"). The signs are described in words; `key.tsv` gives the count of each.

| letter | signs | | letter | signs |
|---|---|---|---|---|
| a | 9; 2 with a small raised o | | n | 8 |
| b | n | | o | o with a bar on top; upright cross with two bars |
| c | 7 | | p | 3 |
| d | a 6-like sign | | q | R |
| e | 2; 9 with a stroke under it | | r | pi |
| f | B (beta-like) | | s | tall 3; h with a stroke at the foot |
| g | a 5-like sign | | t | delta with a flag |
| h | phi-like sign | | u, v | y; two small o joined |
| i | p; x; y with a small raised o | | z | a z-like sign |
| l | 4 | | | |
| m | v | | | |

Doubled letters: Z with a bar = mm; 2 with a small raised a = nn; q with a barred tail = ss; f with a bar = tt. Two more are proposed from one word each: p with a barred tail = rr ("trarre") and an n with a third minim = bb ("abbiamo").

The values are fixed on f. 80 itself by whole words that leave no choice: non dubitate, buona commissione, forsi, qualche cosa, Sarzana, quanto vi abbiamo, busongna, principale, quasi dice, rimosso, l'altro viene, aprite la lettera, vederete, vanno bene.

# 4. The code words

Between the cipher words stand 24 words and signs written in ordinary letters, 21 of them different:

OL (twice), rof, a sign like two looped l with a stroke through them (twice), bion, a crossed K, hier, Ser (twice), bram, a raised P, Qui, nam, huc, gel, ut, mb, ful, an 8 struck through, ef, Aron, mast, ram.

They are not nulls. Each stands where the sentence needs a name: "sara con ..", "fara forsi con bram qualche cosa", "con OL quasi dice che .. anno", "da Ser non ci e aviso", "scrivo e a mast", "vederete che ram vanno bene". They are code words for persons and powers.

Pisan envoys are known to have used such words. In a letter of Tommaso Betti and Marcobaldo from Genoa, printed by Molard as no. XXXV under 28 September 1496 (its matter, the peace between the King and the League and the return of Novara, is that of autumn 1495), "castor urbs pluto" is glossed as the King of France and "Nephas" as the Florentines. The words of f. 80 are a list of the same kind.

**I cannot read them.** The glossed letter of November 1495 on ff. 81 to 82v spells every name out in the alphabet (Italia, Lombardia, Franza, franzesi, fiorentini, Vinegia, la liga, la Puglia) and has no code word at all. No list is among the eleven photographs. The postscript (section 1) shows that the cipher had just been sent to Pisa, so a list should once have existed there.

One guess is worth recording, and it is not counted anywhere. If the day of the letter is the 29th, then "OL si parti hieri" would fit Charles VIII, who left Rome on 28 January 1495. The same word comes back in "con OL quasi dice che .. anno ..". This is a guess from one date.

# 5. The reading

Code words are in square brackets. u and v, i and j are printed as the sense asks; nothing else is changed. A question mark marks a doubtful sign.

1. [OL] si parti hieri e pocho poi [rof] con li conpagni(?) e sara con
2. [ll] ad proibire [bion] e vedere se puo trarre(?) li [K] [hier] [Ser] non dubi-
3. tate per che a buona commissione fara forsi con [bram] qualche cosa
4. du Sarzana [P] [Qui] [nam] sequute quanto vi abbiamo(?) scitto e note male
5. [huc] con [gel] benche ci busongna [ut] principale con [OL] quasi dice che [ll] anno
6. gua tuotto [mb] da [Ser] non ci e aviso [ful] sara rimosso e l'altro viene [8/] e nostro
7. [ef] [Aron] scrrivo(?) e a [mast] aprite la lettera e vederete che [ram] vanno bene

In English, as far as it goes: [OL] left yesterday, and a little later [rof] with his companions, and he will be with [ll] to hinder [bion] and to see whether he can get the [K] [hier] [Ser]. Do not doubt, for he has a good commission; he will perhaps do something with [bram] about Sarzana. [P] [Qui] [nam] followed as we wrote to you, and note ill [huc] with [gel], although we need [ut] chiefly. With [OL] he as good as says that [ll] have ... all [mb]. From [Ser] there is no news. [ful] will be removed and the other is coming; [8/] is ours. To [ef] [Aron] I write, and to [mast]: open the letter and you will see that [ram] are going well.

The English is a guide only. Without the names, who does what is often open, and I do not build on it.

## Counts

| Line | Cipher signs | Doubtful sign | Clear sign, odd word | Code words |
|---|---|---|---|---|
| 1 | 43 | 1 | 0 | 2 |
| 2 | 36 | 1 | 0 | 5 |
| 3 | 48 | 0 | 0 | 1 |
| 4 | 44 | 1 | 2 | 3 |
| 5 | 47 | 0 | 0 | 5 |
| 6 | 50 | 0 | 1 | 4 |
| 7 | 43 | 2 | 0 | 4 |
| **All** | **311** | **5** | **3** | **24** |

- Read without doubt about the sign: 306 of 311 (98.4%). Read with no flag: 303 of 311 (97.4%).
- The code words are not in these counts. Counted with them, 303 of 335 units of the passage are read (90.4%), and the unread tenth holds every name.

## The flagged places

- Line 1: a blotted sign after "conpagni".
- Line 2: the fourth sign of "trarre" is a p with a barred tail, found only here. I take it for a doubled r by the model of the other barred signs.
- Line 4: "du" where "di" is expected, and "scitto" for "scritto"; the signs are clear. The second sign of "abbiamo" has three minims, against two for b; I take it for a doubled b.
- Line 6: "gua tuotto": the signs are clear (g u a, t u o tt o); "già tutto" or "guasto tutto" may be meant.
- Line 7: "scrrivo": a second pi stroke after the r, and the sign before "e" is an o without its bar.
- Ink blots that are not signs stand after "per" in line 3 and before "che" in line 7.

# 6. Limits

- One reader, two passes, from DECODE's photograph on a screen (4368 by 2912 pixels; the second pass at about 2.2 times). The second pass changed three words of the first ("trarre", "cosa", "abbiamo") and one code sign.
- The code words are unread, so the persons and the politics of the passage are not established here.
- The clear text of the letter is read in part only: the opening, the date line and the first half of the postscript. The day of the month and the first word before "Petrus Griffus" are not certain.
- The shelfmark is not given by DECODE and was not found.
- Print: I searched the full text of Molard's sixty letters (1889) and of Studi storici vols. VI to X (with Scaramella's and Volpe's Pisan studies) on the Internet Archive and found no letter of the envoys from Rome of January 1495. Both begin later (July and November 1495). The search ran on machine-read text of old print. M. Lupo Gentile's study of 1940 in the Bollettino storico pisano was not seen. An edition may exist that I have not found.
- Other readings: on 25 and 26 December 2026 I found none in CypherSolver (commit be71b4104), in its issues and pull requests, in GitHub repositories, on Zenodo, or by web search.

# 7. What would read the names

A letter of Leoli or Griffi from Rome of January or February 1495 with the chancery's reading in the margin, or the cipher list that the postscript says was sent to Pisa. Both would be in the Archivio di Stato di Pisa, among the letters to the Anziani.

# Sources

- DECODE database, record 1924: https://de-crypt.org/decrypt-web/RecordsView/1924 (login needed for the images). B. Megyesi and others, "Decryption of historical manuscripts: the DECRYPT project", Cryptologia 44 (2020), 545-559.
- F. Molard, "Soixante lettres ... relatives à l'histoire de Pise", Bulletin historique et philologique du Comité des travaux historiques et scientifiques, 1889, pp. 4-57 (the code words at no. XXXV).
- G. Scaramella, "Relazioni tra Pisa e Venezia (1495-1496)", Studi storici 7-9 (1898-1900); G. Volpe, "Intorno ad alcune relazioni di Pisa con Alessandro VI e Cesare Borgia (1499-1504)", Studi storici 6-7 (1897-98).
- CypherSolver, https://github.com/dbourdeau/cyphersolver, `research/vetting_2026-12-18_wave3` and `research/vetting_2026-12-19_wave4` (the split of R1924 by leaf).

# Data

`transcription.txt` (one token per sign), `key.tsv`, `check.py` and its output accompany this paper. `python3 check.py` recounts every number above. Licence: CC BY 4.0.
