---
title: "\"Co piszę cytryną\": cipher lines that point to lemon-juice writing in a letter of a mother to her son, Warsaw, 12 August [1764?] (Archiwum Narodowe w Krakowie; DECODE R7467, \"Krakow_UNK_2\")"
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

A letter in French and Polish kept in Kraków, headed "12 Au: à Varsovie à onze heures de Nuit" and listed by DECODE as an unidentified cipher (record 7467), holds four lines in a cipher of letters and numbers. This paper gives their transcription, their key and their text.

The lines are Polish, with a last line in French. They tell the addressee that under the cipher lines, "written with lemon", he will find good advice, which the writer wishes him to heed, "for you can trust the heart of a mother who loves us so"; the French line adds "Elle ne cherche que votre bien". The Polish text that follows the cipher on the page is in a grey, spread ink unlike the rest. It is very likely the lemon-juice writing the cipher speaks of.

Of the 31 cipher groups, 19 are read, 11 are probable or read in part, and 1 is open: 30 of 31 are read or probable (97%); 61% are read without doubt.

**The key is not new.** It is the cipher of two letters of Józef Paulin Sanguszko to his mother, Barbara Sanguszkowa (DECODE R7532 and R7533), whose key Andrew Beling's group rebuilt and published on 12 December 2026. I found the key of R7467 from its own text before I knew of that work; 19 of its values agree with theirs sign for sign. What is new here is the reading of this letter, the separation of two signs that their transcription writes as one (b and m), and the notice of the lemon-juice text. To my knowledge these lines have not been read before.

# 1. The letter

Archiwum Narodowe w Krakowie, DECODE record 7467 ("Krakow_UNK_2"); two images; the pages are numbered 1211 to 1213. No image is reproduced here.

The letter opens in French: "J'ai cru mon fils que vous me demandiez des conseils pour les suivre, mais je vois tout le contraire par la lettre que vous venez de m'écrire, et par votre marche précipitée pour vous rendre ici." The writer tells her son to go back to "Lubar:tow" and wait there until she calls him. After the French come the cipher lines, then a long passage in Polish, in the feminine ("nie radziłam ci przyjechać"), on the signing of the confederation, the beginning of the election, the Bishop of Kraków, "X. Wo. Rusk." and "X. Pod. Kor.", who wants "se faire proclamer Roi".

The pages I saw carry no year and no signature. Lubartów was the seat of Barbara Sanguszkowa, née Dunin (1718–1791). The cipher is the one her son Józef Paulin used to her (section 2), and one of his letters in it, dated 13 July, asks her when he should come to Warsaw. I therefore take the letter to be hers, to that son, of 12 August 1764, in the interregnum before the election of Stanisław August. This is an inference from the place, the cipher and the matter; I have not compared hands or found the letter in the literature.

# 2. Earlier work, and what is owed to it

- **DECODE** lists the record as a cipher of unknown type, cleartext French, with no key and no decryption.
- **CypherSolver** (D. Bourdeau and contributors; MIT licence), target `sanguszko444`: Andrew Beling, with AI agents, rebuilt on 12 December 2026 a table of 23 values from a pencil decipherment that lies beside DECODE R7532, and read with it 73 of 99 groups of R7532 and R7533 (Archiwum Sanguszków, teka 408/17). Brice Dudout had pointed out the pencil decipherment on 29 October 2026. **R7467 is in the same cipher.** Their table and mine agree in 19 values: 45 p, 88 r, k o, n s, a ę, 36 z, 18 n, f a, r y, b i, 8 e, 4 c, w d, 6 h, h t, 2 ą, e l, 69 u, 23 k. They also suspected 14 = ł, which R7467 bears out.
- I reached the key of R7467 from its own text on 25 December 2026 (section 3) and saw their table only in the check before publishing. I state this for the record of method, not as a claim to the key: the key is theirs by date.
- R7467 is not named in their folder. On 25 December 2026 I found no reading of it in CypherSolver (commit 88df5c0), in its issues and pull requests, in J. Frąckiewicz's cipher repository or on Zenodo.

# 3. The cipher

Signs are Latin letters and numbers, one sign for one letter. Seven two-digit numbers are single signs (14, 18, 23, 36, 45, 69, 88); other digits stand alone. The writer puts a dot after a number where the next sign is a digit. Slashes divide groups; a group is mostly a word, and twice a word is cut in two.

| sign | value | | sign | value | | sign | value |
|---|---|---|---|---|---|---|---|
| f | a | | b | i | | 88, y | r |
| g (9 with a looped tail) | b | | 23 | k | | x, 7, n | s |
| 4 | c | | e | l | | h | t |
| w | d | | 14 | ł | | 69 | u |
| 8 | e | | G (ornate 9), 9 (plain) | m | | p | v, w |
| 1 | f ? | | 18 | n | | r | y |
| 6 | h | | k | o | | 36 | z |
| a | ę | | 45 | p | | o | q |
| 2 | ą | | | | | | |

**How it was found.** Two groups share four signs in a different order (w k g 88 8 and g f 88 w 36 k). Of all pairs of Polish words that fit, *dobre* and *bardzo* are far the most frequent. That gave seven letters; *cytryną*, *piszę*, *życzę* and *które* followed. The French line was not used and reads at once with the key: it confirms 8, g, 18, 4, 6, 88 and h.

**Two signs where the earlier table has one.** The sign like a 9 has three forms in R7467. With a looped tail it is b (*dobre*, *bardzo*, *bien*). In an ornate form with a double bowl it is m (*matki*, *może[s]z*); a plain 9 with a straight tail stands once, where *tym* is wanted. The published transcriptions of R7532 and R7533 write one sign, g = m. That is why they give *wlumowli*, *odemrano*, *zamrali* and *przemiera*, which with b are *w Lubowli*, *odebrano*, *zabrali* and *przebiera*. I have not seen the images of those two letters; the forms should be checked there.

**Differences that stay open.** The earlier table has 1 = b. In R7467 the sign 1 stands once, in "u 1 a c", where *ufać* (to trust) fits the sense and *ubać* is no word. One of the two readings of this sign is wrong, or the sign has two forms.

# 4. The text

One row is one group between slashes. Sure words are plain; probable ones are marked "prob."; letters I supply are in square brackets.

| group | signs | read | |
|--|-----------------------|-----------------|------|
| L1.01 | A 69 | ? u | open |
| L1.02 | 36 f 88 | zar. | prob. |
| L1.02b | 45 k w | pod | prob. |
| L1.03 | h r 9 | tym | prob. |
| L1.04 | 4 k | co | |
| L1.05 | 45 b 7 36 a | piszę | |
| L1.06 | 4 r h 88 r 18 2 | cytryną | |
| L1.07 | f 8 f 45 b x f 18 8 | a e a pisane | prob. |
| L1.08 | 36 18 f h | zna[y]- | prob. |
| L2.09 | w 36 b 8 x 36 | -dziesz | |
| L2.10 | w k g 88 8 | dobre | |
| L2.11 | 88 f w r | rady | |
| L2.12 | 23 h k 88 8 | które | |
| L2.13 | 4 b | ci | |
| L2.14 | g f 88 w 36 k | bardzo | |
| L2.15 | 36 r 4 36 a | życzę | |
| L2.16 | x 14 69 | słu- | prob. |
| L3.17 | 4 6 f 4 | -chać | prob. |
| L3.18 | G k 36 8 36 | może[s]z | prob. |
| L3.19 | 69 1 f 4 | ufać | prob. |
| L3.20 | x 8 y 4 69 | sercu | |
| L3.21 | h f 23 | tak | |
| L3.22 | 23 k 4 6 f b 2 4 r | kochaiący | |
| L3.23 | 18 f n | nas | prob. |
| L3.24 | G f h 23 b | matki | prob. |
| L4.25 | 8 e e 8 | elle | |
| L4.26 | 18 8 | ne | |
| L4.27 | 4 6 8 88 4 6 8 | cherche | |
| L4.28 | o 69 8 | que | |
| L4.29 | p k h y 8 | votre | |
| L4.30 | g b 8 18 | bien | |

Running text:

> [?]u zar. pod tym co piszę, cytryną a e a pisane zna[y]dziesz dobre rady, które ci bardzo życzę słuchać, bo może[s]z ufać sercu tak kochaiący nas matki. Elle ne cherche que votre bien [...]

"[Here?] right under what I write, written with lemon [...], you will find good advice, which I very much wish you to heed, for you can trust the heart of a mother who loves us so. She seeks only your good."

Notes. L1.02b is written above the line and replaces a struck group. In L2.12 the first sign and the first 8 are written over; in L2.16 the 4 of 14 has a curl on top; in L4.27 the second 6 is doubtful. "zar." is taken as short for *zaraz*. Line 4 stands under a ruled stroke and goes on under an ink blot. The grammar wants *kochaiącey*; the signs give *kochaiący*.

# 5. What the lines say about the letter

**Lemon juice.** The cipher lines tell the reader where to look: under them, in writing done *cytryną*, with lemon. On the image the Polish passage that follows the cipher is in a grey, spread ink, while the French and the cipher are in sharp black ink. Lemon juice is the commonest of the old invisible inks and turns brown when the paper is warmed. I take the grey passage to be that writing, made visible by the first reader. I have seen a grey-scale image only; the original or a colour image would settle it.

**Who wrote the cipher lines.** They speak of the mother in the third person: "the heart of a mother who loves us so", "Elle ne cherche que votre bien". So they may be by a second person, a brother or sister of the addressee, who added them to the mother's letter and vouched for her advice. I did not compare the hand of the cipher with the French. This is open.

# 6. Limits

- **The key is not a first.** See section 2.
- One reader made both transcriptions, from the DECODE image shown in a browser, in two sittings on one day. No second reader has seen it.
- 19 of 31 groups are read without doubt. The 11 probable groups are: *zar.*, *pod*, *tym* (the plain 9), *a e a pisane* (three clear signs before *pisane* that make no word; they may name who wrote the lemon text), *zna[y]* (the last sign is like h = t), *słu|chać* (14 = ł stands once here), *może[s]z* (a struck sign stands where the s should be), *ufać* (the sign 1 once), *nas*, *matki* (the ornate 9). The first group is open: a large sign like A before u; *Tu* (here) would fit, but the sign is not the t of the key.
- The year 1764, the writer and the addressee are inferred, not shown. The year 1733 is not ruled out by what I read of the clear text.
- I did not check the printed literature on Barbara Sanguszkowa, in particular A. Jakuboszczak, *Sarmacka dama. Barbara Sanguszkowa (1718–1791) i jej salon towarzyski* (Poznań 2008), for this letter.
- The clear French and Polish text of the letter is not edited here.
- The remark on the b and m of R7532 and R7533 rests on the published transcriptions, not on their images.

# Data

The data folder holds the sign-by-sign transcription, the key, and `check.py`, which decodes the transcription with the key and recounts every number given above.

# References

- Bourdeau, D., and contributors. *CypherSolver* (GitHub repository `dbourdeau/cyphersolver`, MIT licence), target `sanguszko444`: "Sanguszko to Sanguszkowa, catalogue 444", work directed by A. Beling, 12 December 2026; notes of B. Dudout, 29 October 2026. Seen at commit 88df5c0 (25 December 2026).
- Megyesi, B., Esslinger, B., Fornés, A., Kopal, N., Láng, B., Lasry, G., de Leeuw, K., Pettersson, E., Wacker, A., and Waldispühl, M. "Decryption of historical manuscripts: the DECRYPT project." *Cryptologia* 44 (2020), 545–559. DECODE records 7467, 7532, 7533.
