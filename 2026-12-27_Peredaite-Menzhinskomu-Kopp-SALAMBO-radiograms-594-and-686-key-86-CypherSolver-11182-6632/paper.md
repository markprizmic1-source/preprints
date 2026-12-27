---
title: "\"Peredaite Menzhinskomu\": Viktor Kopp's SALAMBO radiograms no. 594 (27 November 1920) and no. 686 (8 December 1920), a Cheka warning and a Comintern request from \"Thomas\", read with a newly recovered key 86 (CAW-WBH I.301.8.660/1, p. 22, and I.301.8.660/5, pp. 80–81; CypherSolver catalogue 11182 and 6632)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 27 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

The Soviet mission in Berlin sent Moscow two SALAMBO cipher radiograms under the same key, 86. Polish radio intelligence took both down; the copies are in the Central Military Archive in Warsaw.

- **No. 594, 27 November 1920.** 118 letters. Typed copy on I.301.8.660, part 1, PDF p. 22.
- **No. 686, 8 December 1920.** 283 letters. Handwritten copy on I.301.8.660, part 5, PDF pp. 80–81. Its heading says *povtoriaem nash 594*, "we repeat our no. 594".

No order for key 86 was known. **I recovered it from no. 686 alone:** a 19-column order. **The same order then reads no. 594**, a separate encipherment with a different grid. The two texts agree in 104 of the 118 cells they share.

No. 594 is a Russian note. No. 686 repeats it and adds a German message:

- **The note.** "Pass on to Menzhinsky that Baumen and Meerovich Knotman, from Poland, were let into Russia by us under the surnames Limger [or Finger] and Kofman."
- **The addition.** "The following in German: Comrades Zinoviev, [...], Bukharin! Please let me know by telegraph whether you agree to my journey to you for a discussion. Thomas."

Menzhinsky headed the Special Department of the Cheka. "Thomas" was the cover name of Jakob Reich, who ran the Comintern's Western European Secretariat in Berlin.

**Count.** Of the 43 words of no. 686, 38 are read (88.4%), 4 are surnames as decoded, and one name is unread. 35 letters of my transcription by eye are corrected, nearly all look-alikes in this hand. Within the stretch that no. 594 also carries, no. 594 confirms 9 of the 12 corrected letters and supports the uncorrected letter in none.

As far as I could check, these are the first readings of both messages and the first key for SALAMBO key 86.

# 1. The copies

**No. 686** (I.301.8.660, part 5, PDF pp. 80–81). A Toruń reception form in a neat hand.

- **Heading:** "de bln nr 128 w 75 9/12, tschitscherin mosk, funkspruch nummer 686 provtoriaem nasch 594 stop salambo vosem schest dva vosem tri stop".
- **Body:** 57 groups. Two have only four letters, *nsim* (group 31) and *omil* (group 35), so 281 letters stand on the sheet against the 283 of the indicator.
- **Closing:** "86283 kopp".
- **The transcription.** It was made from the page images inside the archive's PDF, at about three times their resolution. The copyist puts a breve over every *u* and none over *n*; that settles most *u*/*n* pairs.

**No. 594** (I.301.8.660, part 1, PDF p. 22, lower message). A typed copy.

- **Heading:** "berlin nr. 255 w. 44 29. 11. ... funkspruch nr. 594 vo 27 nov. salambo wosem szest odin odin wosem stop".
- **Body:** 24 groups, 118 letters, which is exactly the length that its indicator 86118 gives.
- **Closing:** "66118 kopp".

No image is reproduced here.

# 2. Earlier work and searches

- **The system.** SALAMBO is a single columnar transposition of Russian in Latin letters. The indicator gives a key number and the number of letters.
- **CypherSolver** (Dan Bourdeau and contributors) has read many SALAMBO wires of November–December 1920 and holds their orders by key number. Its notes give the spelling of these wires: W for ю, Q for ь, J for ж, H for х, C for ц. Its read Kopp wires write щ as *sc* (*soobscaet*, *pomosc*, *tovarisc*). I use those conventions here.
- **This message.** CypherSolver's catalogue lists 11182 (no. 594) and 6632 (no. 686) as open. The 11182 entry says that no order is known for 86118.
- **Searches before publication** (27 December 2026, 03:56–04:10 UTC). I found no reading of either message and no order for key 86 in:
  - CypherSolver's files (commit 9f1629461), issues and pull requests;
  - D. Oranchak's misc-crypto-mysteries (commit dbacf13);
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, OrjanLax345/computational-philology-cryptanalysis and y22t19053/verified-archival-ciphers-oeis-2026;
  - the AI Decipherment Register;
  - Zenodo (18 queries, by subject and by solver);
  - the web.
- **Print.** A. Nowak's study of Kopp's reports (2025) and V. L. Chernoperov's article on the NKID and the Comintern in Germany do not print either telegram. Not searched: *Dokumenty vneshnei politiki SSSR*, vol. III; *Sovetsko-germanskie otnosheniia*; the published Comintern papers.

# 3. The key

**The search.** No order for key 86 was held anywhere. I searched widths 12–32 on no. 686 by simulated annealing over column orders, with a letter-trigram model built from CypherSolver's read 1920 SALAMBO and ROSSIA texts. A letter-shuffled copy of the message served as the control.

- Width 19 alone separated from the control.
- Its first decryptions showed German words as well as Russian, so I reran the search with a mixed Russian and German model. It converged on one order:

  wire block for plain columns 0–18 = **9 0 6 5 13 15 16 7 1 10 2 11 3 12 18 17 14 8 4**.

**The grids.**

- **No. 686:** 283 = 19 × 14 + 17, so the first 17 columns hold 15 letters and the last two hold 14. That is the best of all 171 ways of choosing the two short columns.
- **No. 594:** 118 = 19 × 6 + 4, so its columns are cut differently. Its ciphertext is a different arrangement of the plaintext, and no. 594 is an independent test of the order.

**Controls** (`check.py`; the model is built from CypherSolver only):

| Test | Result | 1,000 random 19-column orders |
|---|---|---|
| No. 686, eye transcription, letter score | 21.4 (z = 8.8) | mean −184.2, sd 23.4, best −109.8; none at or above |
| No. 594 as transcribed, letter score | 17.9 (z = 6.9) | mean −80.9, sd 14.3, best −39.7; none at or above |
| No. 594 against no. 686's text, cells that agree | 104 of 118 | mean 8.8, at most 33 |
| No. 686 eye transcription against its final text, cells that agree | 248 of 283 | mean 24.0, at most 79 |

# 4. Corrections

The final text of no. 686 needs 35 letters different from the eye transcription (`corrections.tsv`):

- **30 look-alike letters** in this hand: c/e (7), i/c (3), o/s (3), a/o (3), n/m (2) and one each of g/q, x/z, l/t, n/u, i/l, v/r, c/t, s/x, v/w, m/u, p/f, y/j.
- **Two swapped letters.** Group 7 shows *...owm* where the text needs *...omw*. A small *e* stands above its third letter; read as an inserted sixth letter, it destroys the whole text, so the group has five letters.
- **One a for s** in group 31 (*naims* for *nsim*), which gives *nami*. No. 594 has *nami*.
- **The two missing letters:** *nsim* + *s* (in *sleduwscee*), *omil* read *oniie* (in *Genossen*, *Mitteilung*, *ob Sie*).

**The test from no. 594.** No. 594 carries the first 118 cells of the same text. 12 corrected cells of no. 686 fall in that stretch:

- no. 594 has the corrected letter in **9**;
- the eye letter in **none**;
- a third letter in 3.

The look-alike corrections are therefore real. They are reading or copying errors, not letters chosen to fit.

# 5. The text

No. 686 as decoded from the corrected transcription, in rows of 19 (x is the word and name separator of these wires):

```
peredaitexmenjinsko
muxchtoxbaumenxixme
erovichxknotmanxizx
polqshixnamipropusc
enyvxrossiwxpodfami
liiamixlimgerxixkof
manxabzacsleduwscee
ponemeckidvoetochie
genossenxsinowjewxi
opicxbucharinxbitte
umtelegraphischemit
teilungobsiemitmein
erreisezueuchzwecks
besprechungeinverst
andenseidxthomasx
```

No. 594 as decoded from its transcription, uncorrected:

```
peredaitexmenjinskv muxehtoxbaumnnxixme eroviehxknotmanxirx
poloshixnamipropnsc eugvxrossidxpodfami leiamitfingerxixkof manx
```

Read ([...] marks an unread word; capitals and punctuation are editorial):

> Передайте Менжинскому, что Баумен и Меерович Кнотман из Польши нами пропущены в Россию под фамилиями Лимгер [no. 594: Фингер] и Кофман. Абзац. Следующее по-немецки двоеточие:
>
> Genossen Sinowjew, [*iopic*], Bucharin! Bitte um telegraphische Mitteilung, ob Sie mit meiner Reise zu euch zwecks Besprechung einverstanden seid. Thomas.

> "Pass on to Menzhinsky that Baumen and Meerovich Knotman, from Poland, were let into Russia by us under the surnames Limger [Finger] and Kofman. Paragraph. The following in German: Comrades Zinoviev, [...], Bukharin! Please let me know by telegraph whether you agree to my journey to you for a discussion. Thomas."

**Count** (no. 686, `words.tsv`): **43 words**.

- **38 read (88.4%):** 15 letter-perfect from the eye transcription, 23 with one or more corrected letters.
- **4 surnames as decoded:** *Baumen*, *Knotman*, *Limger*, *Kofman*.
  - *Knotman* and *Kofman* come out the same in both messages.
  - *Baumen* is *baumnn* in no. 594.
  - *Limger* is *finger* in no. 594. A handwritten *f* and *l*, and *m* and *n*, are easily confused, so either may be right.
- **1 unread:** *iopic*, a name between Zinoviev and Bukharin. No. 594 does not carry the German part.

With the surnames, 42 of 43 (97.7%).

# 6. Notes

- **Two messages.** No. 594 is the Russian note alone. Eleven days later no. 686 sent it again and added a German message, passed on in Kopp's cipher with its signature.
- **"Thomas".** This was the cover name of Jakob Reich, head of the Comintern's Western European Secretariat in Berlin. The request to Zinoviev and Bukharin fits him. It asks the Comintern leadership in Moscow to approve his journey there for a discussion.
- **Menzhinsky.** V. R. Menzhinsky was then head of the Special Department of the Cheka. He was among the leaders who read Kopp's reports from Berlin in the autumn of 1920 (Chernoperov).
- **"Nami propushcheny".** The note tells the Cheka that two men from Poland had been let into Russia "by us", under other names. It does not say who "we" are: the mission in Berlin, or the sender of the note.
- **The people.** I have not identified Baumen, Meerovich Knotman, Limger or Finger, or Kofman. A Latvian minister, Z. Meierovics, appears as "Meerovich" in other Soviet wires of 1920–21. Here "Meerovich" stands before "Knotman" and reads as a patronymic, so this is probably not he.

# 7. Limits

- **One reader** made both transcriptions, the corrections and the reading.
- **Each corrected word rests on its own look-alike letter.** No. 594 tests only the first 118 cells.
- **The German part survives in one copy only.**
- **The surnames** are given as decoded and are not verified.
- **Not searched:** *Dokumenty vneshnei politiki SSSR*, vol. III; *Sovetsko-germanskie otnosheniia*; Comintern documents on Reich; the Cheka's records; and the repositories of all recent CypherSolver contributors beyond the six named in section 2.

# 8. Data

The data file holds:

- `transcription_eye.txt`, `transcription_corrected.txt` and `corrections.tsv` (no. 686);
- `transcription_594_p22.txt`;
- `key.json` and `decryption.txt`;
- `words.tsv`;
- `check.py` with its output. The script recounts every number above; its letter model is built from a clone of CypherSolver.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660:
  - part 1, PDF p. 22, <https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=22>;
  - part 5, PDF pp. 80–81, <https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=80>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entries 11182 and 6632; read SALAMBO, ROSSIA and Kopp targets of 1920; commit 9f1629461, 27 December 2026. MIT licence.
- A. Nowak, "The Road to Rapallo: Germany in the Soviet Russia's Policy in the Light of Viktor L. Kopp's Reports for Georgy V. Chicherin from 1920–1921", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60/3 (2025), 99–132, <https://rcin.org.pl/ihpan/Content/248163>.
- В. Л. Черноперов, "Дуализм отношений НКИД РСФСР и Коминтерна на германском направлении в 1920–1921 годах", <https://elib.bsu.by/bitstream/123456789/322611/1/chernoperov.pdf>.
- "Jakob Reich ('Comrade Thomas'): The First Years of the Communist International", *Revolutionary History* 5/2, <https://www.marxists.org/history/etol/revhist/backiss/vol5/no2/reich.html>.
- M. V. Prizmic, "'Proshu nemedlenno nachat' zakupku knig': Chicherin's SALAMBO radiogram no. 11116 to Kopp" (2026), doi:10.5281/zenodo.25670873; "'Britanskie voiska ni morskie sily ne predprimut'" (SALAMBO radiogram no. 485, 2026), doi:10.5281/zenodo.25670875.
