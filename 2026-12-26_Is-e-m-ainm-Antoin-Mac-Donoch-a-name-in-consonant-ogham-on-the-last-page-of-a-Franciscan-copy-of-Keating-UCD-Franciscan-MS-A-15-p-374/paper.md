---
title: "\"Is é m'ainm Antoi[n] Mac Donoch\": a name in consonant ogham on the last page of a Franciscan copy of Keating's *Foras Feasa ar Éirinn* (University College Dublin, Franciscan MS A 15, p. 374)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 26 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

University College Dublin, Franciscan MS A 15 is a seventeenth-century copy of Geoffrey Keating's history of Ireland. Near the foot of its last page, p. 374, somebody added a line that begins in clear Irish, "my name is", and goes on in cipher. The catalogue description on Irish Script on Screen labels it "Cipher" and prints it as "Is é manm bhntdlng Mc c[ ]dlndlch", without a solution.

The cipher is *ogam consaine*, consonant ogham, in which pairs of consonants stand for vowels. The key is not mine: Francis O'Molloy printed it in Rome in 1677, and a key in Royal Irish Academy MS 23 K 34 agrees with it. With bh for a, dl for o and ng for i, the two cipher words give `antoi` and `onoch`. I read the hatched sign before the second word as a large D. The line then says:

> Is é m'ainm Antoi[n] Mac Donoch.
>
> "My name is Anthony MacDonogh."

All 15 clear cipher letters are accounted for. The D is read from its outline under the hatching and is the weakest step. The last letter of *Antoin* is not written. I have not identified the man.

**I am not a specialist in Irish palaeography. I found no earlier reading of the line, but two printed works that could contain one were not available to me (section 7), so I do not claim that it is read here for the first time.**

# 1. The line and its place

The manuscript was digitised by Irish Script on Screen; p. 374 is its image 386. No image is reproduced here.

According to the catalogue description, the volume is on paper, of the seventeenth century, and carries the dates 1638 (p. 27) and 20 May 1641 (p. 214). Notes at the front show it in the library of St Isidore's, the Irish Franciscan college in Rome, in July 1739. The last page has two Latin notes in praise of the book, each with a signature in Irish letters, and the words "S. Isidore" more than once.

The cipher line stands lower on the page, by itself. After it, and again above and below it, are short rows of small hooked strokes. The line is not dated.

# 2. Transcription

| No. | Written | Kind | Reading |
|---|---|---|---|
| 1 | is | clear | Is |
| 2 | é | clear | é |
| 3 | manm (end abbreviated) | clear | m'ainm |
| 4 | `bhntdlng` | cipher | antoi |
| 5 | Mc | clear | Mac |
| 6 | D (hatched over) + `dlndlch` | cipher | D + onoch |

I follow the catalogue's letters for both cipher words. The hand uses the insular forms of t, d and g. Read as ordinary roman letters, the same strokes look like c, a or o, and s, and that gives a different and useless text (*bhncolns*, *alnolch*). I made this mistake in an earlier attempt; it is recorded here because it is easy to repeat.

**The hatched sign.** The catalogue prints a small c and then a gap. On the image I see one sign and not two: a curl at the upper left, joined by a thin stroke to a closed, square bowl, which has been filled with crossing lines. The d's in the rest of the line are built in the same way, with a curl thrown back to the left and a closed bowl. I therefore take the sign as a large insular d. The rest of the surname is also lightly struck through.

# 3. The key

O'Molloy, himself a Franciscan, describes three kinds of ogham as methods of secret writing. Of the first he says (*Grammatica Latino-Hibernica*, p. 133):

> "vtebantur bh pro a, dl pro o. Similiter ft pro u, & sc pro e. ng pro i"

That is: they used bh for a, dl for o, likewise ft for u and sc for e, and ng for i. He then gives a memory verse and a worked example.

A nineteenth-century manuscript, Royal Irish Academy MS 23 K 34, has the same five values on p. 105, and adds five for diphthongs: mm for ea, ll for ia, bb for ua, cc for ao, pp for oi. The page is reproduced as figure 5 in Hayden and Stifter's article on the Minchin Manuscript, where the cipher and other names written in it are discussed.

| Pair | Stands for | O'Molloy 1677 | RIA MS 23 K 34 | Times used here |
|---|---|---|---|---|
| bh | a | yes | yes | 1 |
| dl | o | yes | yes | 3 |
| ng | i | yes | yes | 1 |
| ft | u | yes | yes | 0 |
| sc | e | yes | yes | 0 |

# 4. The reading

**bh · n · t · dl · ng = a n t o i.** *Antoin*, Anthony. The final n is missing. The writer may have dropped it, or he may have meant *Antoni* and let one n serve for two (`dl n ng`). Either way the name is the same.

**D · dl · n · dl · ch = D o n o ch.** After *Mac*, this is the surname usually written *Mac Donnchadha* or *Mac Donnchaidh* in Irish and MacDonogh, McDonagh or Donaghy in English. *Donoch* is a short spelling by sound. A comparable form is recorded for a member of another order: Fenning's register of Irish Dominicans at Lisbon gives "Madonoch" as a Portuguese writer's spelling for a Terence MacDonough of the seventeenth century.

The formula calls for a personal name at the first cipher word and a surname after *Mac*, and the key gives both, with no letter changed.

# 5. Could this be chance?

`check.py` recounts the following from `transcription.tsv` and `key.tsv`.

- The two cipher words have 15 clear letters and not one vowel letter.
- Ten of the 15 letters fall into five pairs of the key. The other five (n, t, n, c, h) are consonants and stand for themselves.
- When the letters inside each word are shuffled 200,000 times, five or more pairs appear in 58 shuffles (0.029%). No shuffle gives both readings.

The D is not part of these counts.

# 6. Who was he?

I do not know. Two web searches found no Franciscan called Anthony MacDonogh. The setting suggests a reader of the book at St Isidore's, but the line does not say so. O'Molloy is reported to have been sent to teach at St Isidore's in 1647, and he published this key in Rome thirty years later, so the cipher was known in that circle. That is a coincidence worth noting and not evidence for the writer or the date.

# 7. Limits

- One reader, working from the screen image.
- The D rests on the shape of a sign that was deliberately hatched over. Without it the surname is only "Mac [.]onoch", for which MacDonogh is still the natural completion.
- The rows of hooked strokes after the name and around the line are not explained. They may be pen trials.
- Not seen: M. Dillon, C. Mooney and P. de Brún, *Catalogue of Irish Manuscripts in the Franciscan Library, Killiney* (Dublin, 1969), in print; and D. Hyde, "Aguisín II", *Lia Fáil* 4 (1932), 170-173, which Hayden and Stifter cite for examples of this cipher in manuscripts. Either could contain a reading of this line.
- Searches on 27 December 2026 (UTC) found no other reading: CypherSolver (commit 9f1629461, with its issues and pull requests), eight other GitHub repositories of cipher work, the AI Decipherment Register of HCPortal, Zenodo, and the web.

# 8. What would settle it

A look at the hatched sign on the original or under other light; the two printed works above; and the lists of friars of St Isidore's for an Antonius MacDonogh.

# Sources

- Irish Script on Screen, Dublin Institute for Advanced Studies: University College Dublin, Franciscan MS A 15, images and catalogue description, note (h) on p. 374. https://www.isos.dias.ie/UCD/UCD_MS_A_15.html
- F. O'Molloy, *Grammatica Latino-Hibernica* (Rome, 1677), pp. 133-134. [Scan at the Internet Archive](https://archive.org/details/bim_early-english-books-1641-1700_grammatica-latino-hibern_omolloy-francis_1677)
- D. Hayden and D. Stifter, "Ogam, cryptography and healing charms in the nineteenth century: observations on 'The Minchin Manuscript'", *Proceedings of the Royal Irish Academy* 125C (2025), 1-44; fig. 5 for Royal Irish Academy MS 23 K 34, pp. 104-105. https://mural.maynoothuniversity.ie/id/eprint/19488/
- H. Fenning, *Irish Dominicans at Lisbon before 1700: A Biographical Register*, entry "MacDonough, Terence". https://dominicans.ie
- "Froinsias Ó Maolmhuaidh", Wikipedia, for O'Molloy's teaching at St Isidore's.
- CypherSolver catalogue of unsolved ciphers, [no. 3762](https://cyphersolver.com/solve/3762.html), which lists the line as open and pointed me to it.
- On another Irish note that uses the same cipher in part: M. V. Prizmic, "Mo deirc ré haistriug", working paper (25 December 2026), https://doi.org/10.5281/zenodo.25650189

# Data

`transcription.tsv`, `key.tsv`, `check.py` and its output accompany this paper. Licence: CC BY 4.0.
