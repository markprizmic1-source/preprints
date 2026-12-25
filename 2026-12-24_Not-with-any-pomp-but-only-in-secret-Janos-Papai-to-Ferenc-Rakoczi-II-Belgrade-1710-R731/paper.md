---
title: "\"Not with any pomp, but only in secret\": the cipher passages of János Pápai's letter to Ferenc Rákóczi II, Belgrade, 6 March 1710, deciphered from the text alone (MNL OL, G 15, Caps. H, Fasc. 226; DECODE R731)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v2, 24 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 6 March 1710 János Pápai, envoy of Ferenc Rákóczi II, wrote to the prince from Belgrade. The letter is in clear Hungarian except for six passages in drawn signs, which no key sheet known to me explains. This paper recovers the key from the cipher text alone. It is a simple substitution with 23 signs, in which groups of dots and bars are letters. Of 364 signs, 362 agree with the reading (99.5 per cent).

The passages carry the secret part of the letter. The grand vizier's answer is that Rákóczi's man may come to the Porte, "not with any pomp, but only in secret"; the pasha would help with munitions if Rákóczi besieged Szeged or Arad, provided a way is found so secret "that the German does not learn of it"; and the vizier is calling one of the envoys to Constantinople.

There is outside support. Rákóczi's answer to "your letter written on 6 March", printed by Thaly in 1874, sums it up in the same sense: the vizier wishes "our man to be sent up in secret", and it goes on to the affair of Omer Aga, who is named in the last cipher passage.

I have found no earlier modern decipherment. B. Láng's catalogue of Hungarian cipher letters (2015) describes one letter of this file as written in a different method, "made of signs", and says that it is not solved; that is almost certainly this letter. **One printed source remains unchecked: I have not seen the text of Benda's edition of Pápai's diaries (1963), only its table of contents, which does not list this letter.**

*Version 2 adds Láng's entry (section 2) and changes the limits to match. The key, the text and the counts are those of version 1.*

# 1. The letter

Magyar Nemzeti Levéltár, Országos Levéltár (MNL OL), G 15, Caps. H, Fasc. 226, pp. 31–33; DECODE record 731, three images. It is dated at Landor-Fejérvár (Belgrade) on 6 March 1710 and signed by Pápai. No image is reproduced here.

The cipher stands in six blocks inside clear sentences: three on the first page, two on the second and one on the third. In the data file they are divided into 16 pieces by line.

# 2. Earlier work

- The CypherSolver repository (D. Bourdeau and contributors) read eleven other letters of Pápai with his numeric envoy key (DECODE R580 and R581) and separated R731 from them as a different cipher. Its attempt on R731 of 21 September 2026 was closed unread: a tested solver found no Hungarian. Its notes say that the dot groups had been merged into one token and suggest that they might carry letters. That suggestion was right.
- **Láng's catalogue.** B. Láng's study of cipher use in early modern Hungary lists Pápai's letters of 1710 in this file as one entry (C.Rak.230–260, p. 322). The letters in number cipher have the solution written above the numbers. In one, which he cites as fol. 17–18, Pápai "uses another method, made of signs. This is not solved" (my translation). He notes that two letters of the file are printed, nos. 16 and 17 of Benda's edition. R731 is the only letter in drawn signs that CypherSolver found among Pápai's letters in DECODE, so I take Láng's note to mean this one. **The match is not proved:** CypherSolver gives R731 as pp. 31–33 of the file, and I have not reconciled that with Láng's folio numbers.
- No reading was found on 24 December 2026 in that repository's issues and pull requests, in J. Frąckiewicz's cipher repository, on Zenodo or on the web.
- Thaly's edition of Rákóczi's letter books (three volumes, 1873–1874) prints the prince's reply (section 5), not Pápai's letter. I searched the scanned text of these three volumes only, not the later volumes of the series.
- Márki's biography of Rákóczi reports a similar exchange about Szeged and Arad from another letter, by Gáspár Pápai, of 3 June 1710.
- The table of contents of Benda's edition lists 17 letters, none from Belgrade. I have not seen the volume, its notes, or its text of the report of 1709 and the diary of 1710.

# 3. The key

The images were transcribed again. Two things turned out to matter: each pattern of dots and bars was kept as a sign of its own, and the plain box was separated from the box with a tail. An annealing program with a four-letter model of Hungarian of the seventeenth and early eighteenth centuries then searched for the best substitution.

| sign | letter | sign | letter |
|---------------------------------------|------|---------------------------------------|------|
| *q* with a crossed descender | a | *m* with a bar under it | l |
| plus | b | *m* | r |
| two bars | c | *m* with a crossed descender | z |
| plain box | d | box with a tail | n |
| delta | e | three dots | o |
| double loop, crossed descender | f | three crossed strokes | p |
| bar, two dots above and two below | g | 9 | q |
| double loop, no cross | h | two dots | s |
| *pi* | i, j | short swash | t |
| small *s* or 5 | k | long swash | u, ü |
| two short strokes | m | three dots over a bar | v |
| star | y | | |

The accents and *ö* are not marked. Double letters are usually written out.

**Control.** With no information about the content, the program gives the right value for 21 of the 23 signs; the two it misses, *f* and *q*, are rare (three and one occurrences). The best result came back from each of three random seeds, with a score of −2.350 per group of four letters. Six shuffled copies of the same text, treated in the same way, reached at best −3.175.

# 4. The text

Cipher in italics, clear words in brackets. Accents and punctuation are mine. The clear words were read only as far as they frame the cipher; the rest of the letter is not edited here.

1. [A second matter:] *kivánkozik Rákócsi fejedelem embere* [a Fényes Portára, de nem valami] *pompával, hanem csak titkon*. [The third concerns] *arnótok Moldva feli* [való kiküldésekrűl. Ez a válasz:] *jöjön az az ember titk*[on].
2. [ő] *szembe juttat a fő vezírrel titkon; annál* [is] *insinuállya magát elsőben*.
3. [az] *arnót dolga is* [akkor igazodik ott el].
4. [az F. Portárul eddig lett] *talis qualis corespondentiáknak*.
5. [Emlékezem, ha] *Szegedet vagy Aradot megszálaná* [Felséged,] *munitióval segítene-i vagy sem;* [felelt: csak találjunk] *oly titkos modalitást, hogy a német meg ne tudgya, igenis*.
6. *Omer agá*[nak] *megírtuk, interim is munkálódgyik,* [mivel azon dologh véget hívattya] *le a vezír edgyikünköt Constantinápolban*.

In English:

1. The second: Prince Rákóczi's man wishes to come to the Sublime Porte, *not with any pomp, but only in secret*. The third is about sending out the Arnauts towards Moldavia. This is the answer: let that man come, in secret.
2. He will bring him before the grand vizier in secret; let him first introduce himself to him.
3. The affair of the Arnauts, too, will then be settled there.
4. ... the correspondence, such as it is, that there has been so far from the Porte.
5. I mentioned: if Your Highness besieged Szeged or Arad, would he help with munitions or not? He answered: only let us find a way so secret that the German does not learn of it, then yes.
6. We have written it to Omer Aga; meanwhile he too is at work, since it is for that matter that the vizier calls one of us down to Constantinople.

The two signs that do not agree with the edited text are the *s* of *Rákócsi*, which I count against the usual *Rákóczi*, and one *i* too many before *munkálódgyik*. Two further marks, a comma-like stroke and a blot, are not counted.

# 5. Rákóczi's reply

Rákóczi answered Pápai from Kisér on 25 March 1710 (Thaly 1874, no. 47, pp. 78–80). He had left all his cipher keys with Bercsényi and had to send Pápai's letter of 6 March there to be read; it came back "only yesterday". Three points of the reply match the letter as read here.

- He states its gist: the vizier wishes "our man" to be sent up in secret ("emberünk titkos felküldését kívánja").
- He says that the answer has overrun "the ten days". In the clear text of our letter Pápai asks, for the pasha, that the answer come within ten days.
- He adds that he has nothing to write about "the affair of Omer Aga", the man named in the sixth passage.

I came to the reply only after the key and the reading were finished. It is thus an independent check on the sense, though not on each letter. It also shows that the letter was deciphered in 1710; what was lost is the key, not the prince's knowledge of the contents. On 19 March he had thanked Bercsényi for sending Pápai's key, and added that the Turk now seemed to want to use the Hungarians as a tool against the emperor (no. 45).

# 6. Limits

- One reader made the transcription and the reading, and the final comparison was made with the words in view. There is no blind second reading.
- *Juttat a fő vezírrel* could also be divided *juttatá fő vezírrel* ("brought before the grand vizier").
- Who "he" is in passages 2 and 5 follows from the clear text, which I read as the pasha of Belgrade; the full letter should be edited to settle this.
- Láng's note shows that the sign letter of this file was unsolved to his knowledge in 2015. Benda's notes and his text of the diary of 1710 should still be consulted before this is called a first modern decipherment.
- "First" could in any case mean only first in modern times: the letter was read in 1710 (section 5).

# 7. Data

The data file holds the key, the transcription with the reading, a script that decodes the text and recounts the signs, its output and a readme.

# Acknowledgements

The images were consulted through the DECODE database. The separation of this letter from Pápai's numeric despatches, and the published record of a failed attempt, are owed to the CypherSolver project.

# References

- K. Benda (ed.), *Pápai János törökországi naplói* (Budapest: Szépirodalmi, 1963). Contents seen at <https://www.antikvarium.hu/konyv/papai-janos-papai-janos-torokorszagi-naploi-291743-0>.
- CypherSolver, `targets/papai1710` and `targets/papai1706`, <https://github.com/dbourdeau/cyphersolver>, commit 520ad61, 25 December 2026 UTC.
- DECODE record 731, <https://de-crypt.org/decrypt-web/RecordsView/731>.
- B. Láng, *Titkosírás a kora újkori Magyarországon* (Budapest, 2015), catalogue entry C.Rak.230–260, p. 322; read in the text deposited as his doctoral work for the Hungarian Academy of Sciences, <https://real-d.mtak.hu/922/7/dc_758_13_doktori_mu.pdf>.
- S. Márki, *II. Rákóczi Ferencz*, vol. 3 (Budapest, 1910), <https://mek.oszk.hu/05800/05832/>.
- K. Thaly (ed.), *II. Rákóczi Ferencz fejedelem leveleskönyvei*, vol. 3 (1710–1712), Archivum Rákóczianum I/3 (Budapest, 1874), <https://real-eod.mtak.hu/6913/>.
