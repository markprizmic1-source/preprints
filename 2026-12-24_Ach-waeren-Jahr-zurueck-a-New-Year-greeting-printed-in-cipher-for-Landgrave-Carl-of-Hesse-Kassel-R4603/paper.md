---
title: "\"Ach! wären Jahr zurück\": a New Year greeting printed in cipher for Landgrave Carl of Hesse-Kassel (Hessisches Staatsarchiv Marburg, 4 d Nr. 1220; DECODE R4603, HCPortal 520)"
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

A printed sheet in a Marburg file of cipher keys carries six lines and a closing line in cipher, above a German New Year rhyme in clear. This note gives the text and the system.

The cipher lines are three rhyming couplets in German that lament the passing years and pray for more of them for "Broder Carl", and a Latin motto, *Omnis enim mutatio periculosa*. "Carl" with the Hessians ("Catten") is Landgrave Carl of Hesse-Kassel, who reigned until 1730. The text uses nine separate alphabets, one for each line or part of a line. All 56 words (266 letters) are read; two letters are doubtful.

To my knowledge this is the first published decipherment. **The national catalogue of eighteenth-century German prints (VD18) could not be consulted, so a printed solution of the time cannot be excluded.**

# 1. The sheet

Hessisches Staatsarchiv Marburg, 4 d Nr. 1220, a file described as cipher keys for French correspondence of Landgrave Karl's time. The folded sheet has *DEO ET PATRONIS* on one page. The other has a woodcut of two putti with a crown, the letters *AS*, six lines of cipher words divided by commas, the letters *AD*, one more line of cipher, and in clear:

> Und diesen Wunsch zum Neuen Jahr, / Kan Gott alleine machen wahr.

There is no date, name or printer. DECODE gives 1715 to 1750, HCPortal "around 1715". No image is reproduced here.

# 2. Earlier work

- DECODE (record 4603) and HCPortal (cryptogram 520, "Not solved") give no reading.
- CypherSolver (D. Bourdeau and contributors) noted the sheet on 18 December 2026 as "not solved or tested here".
- No reading was found on 24 December 2026 in CypherSolver's issues and pull requests, in J. Frąckiewicz's cipher repository, on Zenodo, on the web, or in the digital library of the Kassel university library (searches for "Deo et patronis" and "Neujahr").

# 3. The text

> Ach! wären Jahr zurück und bliebe nur ein Schatten \
> Von mir, o Broder Carl, und meinen treuen Catten! \
> So ist es ungewiss, nicht wissende ob morgen \
> Ein Hessen Unterthan werd schlaffen ohne Sorgen. \
> Ach Gott! ach grosser Gott! setz Jahre zu den Jahren, \
> Lass Hessen Hessen seyn und sonst nichts zu befahren.
>
> Omnis enim mutatio periculosa.

In English, roughly: "Ah, were years turned back, and only a shadow remained of me, O brother Carl, and of my faithful Hessians! So it is uncertain, not knowing whether tomorrow a Hessian subject will sleep without cares. Ah God, great God, add years to the years; let Hesse be Hesse, and nothing else to fear. For every change is dangerous."

Punctuation, capitals and umlauts are mine, following the print where it marks them. *Bliebe* is printed with five letters (*blibe*). *Broder*, with d, is certain.

# 4. The system

| no. | start | cipher | text | end |
|---|----|------------------------|------------------------|---|
| 1 | ki | sri, asdlf, qsid, xydyrh, yfe, puqpl, fyd, lqf, griskklf | ach wären jahr zurück und blibe nur ein schatten | 4 |
| 2 | ph | evi, wxn, v, knvypn, qfnz, miy, wpxipi, lnpmpi, qfllpi | von mir o broder carl und meinen treuen catten | 4 |
| 3a | mw | gp, fgr, dg, mocdqfgg | so ist es ungewiss | 8 |
| 3b | kh | beskz, tehhdbyd, wm, nwupdb | nicht wissende ob morgen | 5 |
| 4 | fo | ord, wovvod, gdaonawfd, tonm, vuwhfkkod, xwdo, vxnpod | ein hessen unterthan werd schlaffen ohne sorgen | 7 |
| 5 | zn | mbx, einn, mbx, efippdf, einn, pdnc, vmxfd, cg, kdz, vmxfdz | ach gott ach grosser gott setz jahre zu den jahren | 9 |
| 6 | ay | fkll, abllbt, abllbt, lbot, itp, lrtlh, tvxahl, ui, dbzkambt | lass hessen hessen seyn und sonst nichts zu befahren | 5 |
| 7a | oz | vaixy, pixa | omnis enim | 4 |
| 7b | yn | qoahadw, igudfovwnh | mutatio periculosa | |

- "Start" and "end" are the two letters and the digit that stand round each segment. Each segment is a simple substitution with its own alphabet. i and j are one letter.
- The first two letters of each segment are not text. They are run into the first word (*Kisri* = ki + sri). They probably name the alphabet, but I found no rule that links them to it.
- The digits have no text value. They close a segment, and in lines 3 and 7 they mark the change to a new alphabet inside the line.
- Marks over some letters show the umlaut (*wären*, *zurück*) or stand over u and o.

**Checks.** The words were solved by their patterns and lengths. In each segment every cipher letter keeps one value and every plain letter one sign. The three rhymes (Schatten and Catten, morgen and Sorgen, Jahren and befahren) and the regular six-foot line were not used in solving and came out right.

# 5. Who speaks, and to whom

"Broder Carl" and "my faithful Hessians" suit a Hessian prince speaking to his brother. Carl succeeded his elder brother Wilhelm VII, who died in 1670, so the verses may put words in the mouth of the dead brother; that would explain the "shadow". The prayer to add years, and the fear of change, suit Carl's old age and so a date in the 1720s. **Both points are inferences.** The meaning of *AS* and *AD* is not known to me.

One lead for the author: J. E. E. Bessler ("Orffyreus"), who lived in Hesse-Kassel under Carl's protection and was fond of ciphers, addressed yearly verse greetings to him; the Kassel library holds one of 1728 (2° Ms. Hass. 83b[33). Nothing on this sheet names him, and I have not compared the sheets.

# 6. Limits

- One reader made the transcription and the reading; there is no blind second transcription.
- 53 of the 266 letters use a sign that occurs only once in its segment, so they rest on the word alone.
- Doubtful letters: l in *Lass* (or *Dass*) and f in *befahren* (or w, *bewahren*).
- VD18, the archive's own finding aid beyond the title of the file, and the Kassel collection of poems to Carl were not consulted.

# 7. Data

The data file holds the transcription by segments, a script that tests the substitutions, prints the nine alphabets and recounts the numbers, its output and a readme.

# Acknowledgements

The sheet was read from the public scan of the HCPortal; the record was consulted in the DECODE database.

# References

- CypherSolver, `research/leads.json`, <https://github.com/dbourdeau/cyphersolver>, commit 42676d5, 25 December 2026 UTC.
- DECODE record 4603, <https://de-crypt.org/decrypt-web/RecordsView/4603>.
- HCPortal, cryptogram 520, <https://api.hcportal.eu/api/cryptograms/520>.
- Universitätsbibliothek Kassel, 2° Ms. Hass. 83b[33, <https://www.deutsche-digitale-bibliothek.de/item/QBC7FO5VC3QZPOPQQ2JB3APCH3LMMHCK>.
