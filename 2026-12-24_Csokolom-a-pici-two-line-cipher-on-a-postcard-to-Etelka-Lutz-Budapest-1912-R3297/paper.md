---
title: "\"Csókolom, a pici ...\": a two-line cipher on a postcard to Etelka Lutz, Budapest, January 1912, with a proposed reading (DECODE 3297, Schrödel collection)"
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

A picture postcard to Etelka Lutz in Budapest, postmarked 4 January 1912 (Tobias Schrödel's collection; DECODE record 3297, HCPortal cryptogram 1114), carries two short lines in cipher, 17 signs in all. The vowels appear to be written in clear and the consonants replaced by figures and other signs. This note proposes a reading of the whole text in Hungarian: *Csókolom, a pici száját*, "I kiss your little mouth". The first word had already been suggested, as an unconfirmed guess, in the hcsolve repository; the second line is new. The reading is a proposal and not a proven solution. If the last two consonant signs differ, no consonant sign occurs twice, so the text cannot confirm its own key. If they are the same sign, the last word must be another, and *hátát*, "back", is the likeliest. I put the first line at about 85%, the last word as *száját* at about 50% and as *hátát* at about 20%; these figures are judgements, not measurements.

# 1. The card

The picture shows Cupid with a heart and two doves. The address, in ordinary Hungarian handwriting, is to "Őnagysága Lutz Etelka úrhölgynek, Budapest, Üllői út". The postmark is Budapest, "912 JAN 4". The sender is not named. The address side holds no cipher.

The cipher stands on the picture side, at the lower right:

```
3 o 2 o I o III , a
9 i c i x a 5 a 5 .
```

The I and the III have horizontal strokes at their ends, which I take as ordinary serifs. The last sign needs care. It looks like a 5 with a bar over it, but the body of the sign has no top stroke of its own, and the bar hangs where that stroke belongs. It may therefore be an ordinary 5. In the data file it is labelled *5b*.

# 2. The system

The signs *o*, *i* and *a* look like handwritten letters, and they fall where vowels would. Taking them as such leaves nine consonant signs: 3, 2, I, III, 9, *c*, *x*, 5 and the last sign. Hungarian writes some single sounds with two letters (*cs*, *sz*, *gy*), and one sign may stand for such a pair.

# 3. The first line

The pattern *?o?o?o?* with four different consonants fits 422 forms in a list of 645,350 Hungarian word forms; 70 of them end in *-m*. By far the commonest is *köszönöm*, "I thank you"; *csókolom*, "I kiss (you)", also fits. (Accents and umlauts are ignored in this count.) The signs do not decide between the two. For *csókolom* speak the picture and the continuation, "..., a", since *csókolom* takes an object: "I kiss the ...".

This gives 3 = *cs*, 2 = *k*, I = *l*, III = *m*. **These four values were proposed first in the hcsolve repository** (cryptogram 1114, 3 November 2026), as an unconfirmed hypothesis, and the credit for them belongs there. That note gives the same transcription and leaves the second line unread.

# 4. The second line

After "I kiss the/your" one expects a thing that can be kissed, in the accusative; with the possessive ending of polite address it ends in *-ját* or *-át*. I assume further that *c* is simply *c* and that no value of the first line comes back, since none of its signs does.

**If the last two consonant signs differ**, 344 pairs of words with a frequency of 50 or more fit the pattern. *Pici*, "little", is one possible first word. Among its partners in *-át* are *száját* (mouth), *haját* (hair) and *hasát* (belly). *Száját* goes best with *csókolom*, and *pici*, *száj* and *csókol* are found together in a Hungarian songbook. This is reading A:

> **Csókolom, a pici száját.** "I kiss your little mouth."

**If the last two are the same sign**, *száját* is impossible. Then only 14 pairs fit, and the one that gives sense after "I kiss" is reading B:

> **Csókolom, a pici hátát.** "I kiss your little back."

| sign | 3 | 2 | I | III | 9 | c | x | 5 | last | o, i, a |
|---|---|---|---|---|---|---|---|---|---|---|
| A | cs | k | l | m | p | c | sz | j | t | o, i, a |
| B | cs | k | l | m | p | c | h | t | t | o, i, a |

The shape of the sign favours B, usage favours A. I think A the more probable. The comma after *csókolom* is on the card, although neither reading needs it; it is a small point against both.

# 5. How sure it is

The usual test of a solution is that a sign met again has the same value. Here that test is not available: in A no consonant sign returns, and in B one does, once, by assumption. Nor have I found a rule behind the key, such as an order of the alphabet, that would give 3 = *cs* and 9 = *p*. III for *m*, with its three strokes, and 9 for *p*, its mirror image, may be meant as pictures of the letters, but that does not explain the rest.

What speaks for the reading is the fit of the vowels, the picture, the polite form, which agrees with the formal address, and the sense. The estimates in the abstract express this and no more. A second card in the same hand and cipher would settle the matter; none to this addressee was found among the 426 postcards whose names HCPortal lists.

# 6. Earlier work

On 24 December 2026 HCPortal gave the status of cryptogram 1114 as "Not solved". The CypherSolver catalogue lists the card without a reading. Apart from the hcsolve note on the first line, nothing was found in HCPortal's AI Decipherment Register, in the cipher-lab and historical-cipher-decipherment-lab repositories, on Zenodo or by web search.

# 7. Data

The data file holds the transcription, both keys, a script that applies them and counts the signs, the pattern search with its output, and a readme. The scans can be seen at HCPortal and are not reproduced here.

# Acknowledgements

The card belongs to Tobias Schrödel, who scanned his collection and made it available through DECODE and HCPortal. The word list is Hermit Dave's.

# References

- DECODE record 3297: M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114; <https://de-crypt.org>.
- HCPortal cryptogram 1114, <https://crypto.hcportal.eu/dashboard/cryptograms/1114>, accessed 24 December 2026.
- hcsolve, `ciphers/hcp-1114`, notes of 3 November 2026, <https://github.com/JOPPA5/hcsolve>.
- H. Dave, FrequencyWords, Hungarian list 2018, <https://github.com/hermitdave/FrequencyWords>.
- Hungarian songbook with the combination of words named in section 4: Magyar Elektronikus Könyvtár, <https://mek.oszk.hu/00200/00238>.
- T. Schrödel, "Cryptographic postcards", in *Proceedings of the 4th International Conference on Historical Cryptology, HistoCrypt 2021* (Linköping, 2021), pp. 131–136, <https://doi.org/10.3384/ecp183166>.
