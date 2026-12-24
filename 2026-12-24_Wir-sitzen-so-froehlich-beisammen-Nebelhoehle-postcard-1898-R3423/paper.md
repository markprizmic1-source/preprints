---
title: "\"Wir sitzen so fröhlich beisammen\": a folk song in cipher on a postcard of the Nebelhöhle, 1898, deciphered from the text alone (DECODE record 3423)"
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

A picture postcard of the Nebelhöhle, sent in 1898 from Honau in Württemberg to the merchant Emil Beck in Reutlingen, carries seven pencilled lines of figures, letters and invented signs. Klaus Schmeh published it in 2018 as an open problem, and HCPortal lists it as not solved; DECODE notes it as shorthand. It is a simple substitution of German with 26 signs and no word division. I solved it from the cipher text alone.

The message opens with three lines of a well-known folk song, "Wir sitzen so fröhlich beisammen", continues in the writer's own words and ends with a greeting. Of 118 signs 114 are read (96.6 per cent), three of them with doubt. The last four, in a smudged corner, are not read; they probably belong to the sender's name.

# 1. The card

The card belongs to Tobias Schrödel (DECODE record 3423; HCPortal cryptogram 1112). It is headed "Gruss von der Nebelhöhle" and shows the cave near Reutlingen, Lichtenstein Castle and scenes of the Whitsun outing. The address, in pencil, is "Herrn Emil Beck, Kaufmann, in Reutlingen", with a street and number that Schmeh reads as Albstr. 58. The postmark is Honau (Württ.), the village below the castle: "31", an illegible month, "98". The records give January, which I cannot confirm from the stamp.

The cipher stands in the lower right corner of the picture side. Below it, in ordinary writing, is "Herzlichen Gruß", which a reader of Schmeh's blog, Norbert, made out, with a name that I read as L. Tretzler (uncertain). Two signs at the left edge, perhaps shorthand, are not read.

On 24 December 2026 HCPortal listed the card as not solved. It is not in the portal's AI Decipherment Register (2,184 entries), and no reading was found in the CypherSolver repository (which lists it as open, no. 5476), on Zenodo or on the web. The two comments under Schmeh's article concern the clear words only.

# 2. The solution

The signs were transcribed from the enlargement in Schmeh's article, and an annealing program with a five-letter model of modern German looked for the best substitution. Its best result already contained *und haben*, *lieb und*, *ihnen* and *dabei*. The remaining signs were settled by the sense and by going back to the image.

| sign | letter | sign | letter |
|--------------------------------------|------|--------------------------------------|------|
| arch with a point below | a | 9 (once like 8) | n |
| arch | b | ring | o |
| N-like sign with a long tail | ch | ring with a stroke above | ö |
| 1 with a long lead-in | d | loop with two horns | r |
| 1 | e | lying *s* | s |
| 2 with a tick below; once a looped *g* | f | the same with a stroke above | ß |
| dash | g | *c* joined to the sign for *ch* | sch |
| long bow | h | *c* joined to a tall stroke | st |
| two short strokes, = | i | open bow | u |
| P- or T-like sign | l | the sign for *i* with a stroke above | ü |
| cross | m | like *n* with a tail | w |
| cross with a stroke above | mm | 2 without a tick | z |

A stroke above a sign thus makes an umlaut or doubles the letter, and the signs for *sch* and *st* are built from a small *c* and a second sign.

# 3. The text

The lines as written, with the word divisions added:

> wir siezen so fröhlich / beisammen und haben / einander so lieb / und wünschen im frohen / gefühle daß es ihnen / auch dabei gefühl / es grihst sie herzlich m [....]

> *Wir sitzen so fröhlich beisammen und haben einander so lieb und wünschen im frohen Gefühle, daß es Ihnen auch dabei gefiel. Es grüßt Sie herzlich M. [....]*

"We sit so merrily together and hold each other so dear, and wish, in our happy feeling, that you had liked it here too. Warm greetings from M. [....]"

*Siezen* for *sitzen* and *grihst* for *grüßt* look like spellings by ear. *Gefühl* at the end of the sixth line has the same signs as in *Gefühle*, but the sentence asks for a verb. I take it for *gefiel*, perhaps a slip; the sign for *ü* differs from that for *i* only by the stroke above.

# 4. The song, and how sure the reading is

The first 72 signs are the opening of a folk version of August von Kotzebue's "Es kann ja nicht immer so bleiben" (1802, to a melody by F. H. Himmel): "Wir sitzen so fröhlich beisammen / und haben einander so lieb / und wünschen im frohen Gefühle / ach, wenn es doch immer so blieb". The Volksliederarchiv gives this version, and one of its printings, the *Feuerwerker-Liederbuch* of 1883, is older than the card. I have not seen the book itself. In Kotzebue's own text the lines run "und haben uns alle so lieb; / wir heitern einander das Leben". The writer of the card left the song after the third line and turned its wish towards the absent friend.

This is an outside check on the key. The song was recognised only after the letters had come out, and the signs agree with it letter for letter, except for the spelling *siezen*. The song uses 24 of the 26 signs; only those for *ß* and *st* lie outside it.

Three signs are marked doubtful. The first and third signs of *einander* are drawn like *d* and like an 8, and the song settles them. The sign for *st* occurs once. The four signs after the *m* and a point are smudged; they may be *b, ch, i, ch*, which gives no name.

The signs were read twice, the second time on enhanced enlargements, by one reader; there is no blind second transcription. The scan on DECODE was not compared.

# 5. Data

The data file holds the table of signs, the transcription, the checking script with the comparison to the song, its output and a readme.

# Acknowledgements

The card belongs to Tobias Schrödel, who made his collection available through DECODE and HCPortal, and through Klaus Schmeh's blog.

# References

- DECODE record 3423, <https://de-crypt.org/decrypt-web/RecordsView/3423>; M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", *HistoCrypt 2022* (Linköping, 2022), pp. 111–114.
- HCPortal cryptogram 1112, <https://crypto.hcportal.eu>, and AI Decipherment Register, <https://ai.hcportal.eu/register/>, accessed 24 December 2026.
- K. Schmeh, "An encrypted postcard from the Swabian Jura", *Cipherbrain*, 22 December 2018, <https://scienceblogs.de/klausis-krypto-kolumne/2018/12/22/an-encrypted-postcard-from-the-swabian-jura/>.
- T. Schrödel, "Cryptographic postcards", *HistoCrypt 2021* (Linköping, 2021), pp. 131–136, <https://doi.org/10.3384/ecp183166>.
- Volksliederarchiv, "Wir sitzen so fröhlich beisammen", <https://www.volksliederarchiv.de/wir-sitzen-so-froehlich-beisammen/>, and the version of 1883, <https://www.volksliederarchiv.de/1883-wir-sitzen-so-froehlich-beisammen/>; "Es kann ja nicht immer so bleiben", <https://www.volksliederarchiv.de/kann-nicht-immer-so-bleiben/>, accessed 24 December 2026.
