---
title: "\"Glaube nicht, daß der Postbote diese Karte lesen kann\": an unposted cipher card from Aulendorf, about 1917, read in full (DECODE 3472, Schrödel collection)"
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

A picture postcard of Aulendorf in Upper Swabia, in Tobias Schrödel's collection (DECODE record 3472, HCPortal cryptogram 1066), carries seventeen lines in invented signs. Both catalogues tag it "shorthand", and HCPortal lists it as not solved. It is not shorthand but a simple substitution in 25 signs, with words divided and with single signs for *ch*, *sch* and *eu*. All 419 signs are read; one is irregular in form. A man going on leave writes to "Werteste, liebste Fanny" about a meeting at Biberach and remarks that the postman will hardly be able to read the card. A search that was given only the sequence of signs and a German language model found the same 25 values in each of twelve runs.

# 1. The card

The picture side shows "Knotenpunkt Aulendorf a. d. Vogelschau", a bird's-eye view of the railway junction, signed by the artist Eugen Felle and dated 1916 in the picture. A card by Felle with the same title is in the TECHNOSEUM at Mannheim. The back bears the imprint "Vogelschaukarte. Verlag v. Carl Christl, Aulendorf" and the number 8572.

The message fills the left half of the back. On the right only "An" is written: there is no address, no stamp and no postmark. The card was therefore never posted as it stands, though it may have travelled in an envelope. The heading is in ordinary German handwriting: "Aulendorf, den", a wide gap, "17." The gap looks like a space left for day and month, so that "17" would be the year 1917. That is an inference; the card itself proves only that it is not earlier than 1916.

# 2. The script

Each letter has one sign, and the signs are not joined. Words are spaced, and a double stroke marks a word broken at the end of a line. The vowels *a*, *o* and *u* have modified forms with two strokes above; *ch*, *sch* and *eu* have signs of their own. Figure 1 shows the forms schematically, with the labels used in the data files.

![The 25 signs, redrawn schematically from the card. Above: value; below: label in the transcription.](signs.pdf){width=100%}

Three points of the key deserve a note.

- *ch* and *sch* are the same leaf-shaped loop, with and without a point inside.
- The sign for *ü* also serves for the *y* of *Fanny*.
- The sign for *f* also stands for *v* in *von*. This may be spelling by ear rather than a rule of the cipher.

*ß* does not occur: the writer uses the ordinary *s*. The commonest signs are those for *e* (57), *n* (41), *s* (36) and *a* (35). *p*, *j*, *q* and *x* do not occur; *Postbote* is spelled with *b*.

I do not know whether the alphabet was the writer's own or came from a book.

# 3. The text

Line by line, in the writer's spelling ("=" as on the card):

> 1 Werteste libste Fanny! / 2 da ich in den nächsten Tagen in / 3 Urlaub komme, so würde es mich ser freuen / 4 Wann du am Samstag nach Biberach ko= / 5 mmen würdest und wann es mier ann disem / 6 Samstag nicht möglich ist so komme ich am / 7 darauffolgenden Samstag. Glaube / 8 nicht, das der Bostbote dise Kar= / 9 te lesen kann. Hätte dich könen / 10 schon zweimal besuchen aber getra= / 11 ute mier nicht, dachte eben du / 12 bist mier böse und so ist es mit / 13 der Furcht. Was ich fragen / 14 will hast du auch das Brieflein / 15 von mier erhalten schlüsse nun / 16 nebst Grus und hoffe auf / 17 baldiges Widersehen

In standard spelling and punctuation:

> *Werteste, liebste Fanny! Da ich in den nächsten Tagen in Urlaub komme, so würde es mich sehr freuen, wann du am Samstag nach Biberach kommen würdest; und wann es mir an diesem Samstag nicht möglich ist, so komme ich am darauffolgenden Samstag. Glaube nicht, daß der Postbote diese Karte lesen kann. Hätte dich können schon zweimal besuchen, aber getraute mir nicht, dachte eben, du bist mir böse, und so ist es mit der Furcht. Was ich fragen will: Hast du auch das Brieflein von mir erhalten? Schließe nun nebst Gruß und hoffe auf baldiges Wiedersehen.*

"Most esteemed, dearest Fanny! As I am coming on leave in the next few days, I should be very glad if you would come to Biberach on Saturday; and if I cannot manage it this Saturday, I will come the Saturday after. I do not think that the postman can read this card. I could have visited you twice already, but did not dare to; I just thought you were angry with me, and so it is with fear. What I want to ask: did you also get the little letter from me? I close now with greetings and hope to see you again soon."

The message has no signature. *Urlaub* in or after 1916 suggests a soldier, but the writer does not say so, and nothing further identifies him or Fanny. Biberach lies on the same railway, north of Aulendorf.

The spelling is that of someone who writes as he speaks: *mier* (four times) for *mir*, *Bostbote* for *Postbote*, *wann* for *wenn*, *schlüsse* for *schließe*, *libste*, *disem*, *dise*, *ser*, *könen*. *B* for *p* is a common feature of Upper German spelling and suits the place.

# 4. How the text was found, and how sure it is

The way in was the first line. Its first word, with the pattern of repeated signs that *Werteste* has, gave five values, *liebste* and the frequent short words the next ones, and the rest followed. Three checks were made afterwards.

**Consistency.** A script compares every sign of the transcription with the key and the reading. All 419 agree. One sign is marked as doubtful, the first of *darauffolgenden*: it has an irregular form, perhaps a slip into an ordinary handwritten *d*. The word leaves no other value for it.

**A search without the key.** A simulated annealing search was given the sequence of signs, the word divisions and a model of German four-letter sequences made from eight books (3.2 million characters), in which *ch*, *sch* and *eu* count as single characters. It was told nothing about the key. Twelve runs from random starting points all ended at the same solution, and that solution agrees with the key of Figure 1 in all 25 signs and all 419 places. (The search gives *fannü* and *fon*, because it allows one value to a sign.) The text is therefore not the product of a hopeful eye. The check does not test the transcription itself.

**A blind test of the transcription.** From 356 separate pieces of ink in the message, 60 were drawn at random, shuffled and labelled without their context. Eight proved to be fragments of signs. Of the other 52 labels, 50 agree with the transcription (96%; 95% interval 87 to 99%). The two misses are an *i* taken for *n* and a single stroke of an *f* taken for *e*. The test was made by the same reader as the transcription; a second reader has not yet gone over the card.

# 5. Not shorthand

At a glance the slanting strokes and small loops do look like one of the German shorthand systems. The difference shows on inspection. In shorthand the signs of a word are joined, and vowels are often expressed by position or shading; here the signs stand apart, every vowel is written out, and one sign, the plain slanting stroke for *e*, makes up one seventh of the text. For other cards that carry the tag "shorthand" it is worth counting the separate signs first. Between 20 and 30 forms, recurring in unjoined groups, point to an alphabet.

# 6. Earlier work

On 24 December 2026 HCPortal gave the status of cryptogram 1066 as "Not solved". No reading was found in HCPortal's AI Decipherment Register (2,184 entries), in the CypherSolver, hcsolve, cipher-lab and historical-cipher-decipherment-lab repositories, on Zenodo or by web search.

# 7. Data

The data file holds the transcription, the key, the reading, the table of the blind test, the two scripts with their output, and a readme. The scans can be seen at HCPortal; they are not reproduced here.

# Acknowledgements

The card belongs to Tobias Schrödel, who scanned his collection and made it available through DECODE and HCPortal. DECODE is the work of B. Megyesi and her colleagues, HCPortal of E. Antal and his.

# References

- DECODE record 3472: M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114; <https://de-crypt.org>.
- HCPortal cryptogram 1066, <https://crypto.hcportal.eu/dashboard/cryptograms/1066>, and AI Decipherment Register, <https://ai.hcportal.eu/register/>, both accessed 24 December 2026.
- T. Schrödel, "Cryptographic postcards", in *Proceedings of the 4th International Conference on Historical Cryptology, HistoCrypt 2021* (Linköping, 2021), pp. 131–136, <https://doi.org/10.3384/ecp183166>.
- TECHNOSEUM, Landesmuseum für Technik und Arbeit in Mannheim, AVZ:1988/0273-0138 (PK-560), postcard "Knotenpunkt Aulendorf a. d. Vogelschau", Eugen Felle; <https://www.deutsche-digitale-bibliothek.de/item/V6REFJA2EPMQFTHYCOMOERL3OPUDQ7MP>.
