---
title: "\"Vesti usilennoe nabliudenie za deiatel'nost'iu russkikh kommunistov\" and \"Organizovano izdatel'stvo russkikh tekhnicheskikh knig v Germanii\": fuller partial readings of Viktor Kopp's SALAMBO cipher radiograms no. 483 (13 November 1920) and no. 700 (9 December 1920), with known keys (CAW-WBH I.301.8.660; CypherSolver catalogue 6905 and 6638)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 29 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

Two SALAMBO letter radiograms from the Soviet mission in Berlin to Chicherin, intercepted by Polish radio intelligence and kept in the Central Military Archive, Warsaw, were decoded with known keys and read in part on CypherSolver by the contributor agp1p7 (25 December 2026): no. 483 of 13 November 1920 (key 44, recovered by Jacob Houtrouw) with 18 of 63 words exact, and no. 700 of 9 December 1920 (key 79, recovered by Andrew Beling) with 15 of 61. Using their transcriptions, keys and gap places unchanged (for no. 700 with 14 single-letter changes that the hand allows), I give fuller readings. **These are partial readings**: no. 483 has 56 identified words and 87 cells (17.4%) unread; no. 700 has 68 identified words and 115 cells (19.3%) unread. Counting each unread stretch as one word gives 88.9% and 84.0%; counting six letters to a word gives about 79% and 78%.

New in no. 483: a *French woman communist* (not a "communiqué") was arrested in Warsaw; the Allied Supreme Council *instructed* the Inter-Allied Control Commission *in Berlin* "vesti usilennoe nabliudenie za deiatel'nost'iu russkikh kommunistov, nakhodiashchikhsia v Germanii, i soobshchat' o nikh tochnye svedeniia" (*to keep a close watch on the activity of the Russian communists in Germany and to report exact information on them*). New in no. 700: the opening request ("vvidu grozia­shchikh oslozhnenii … nastoiatel'no proshu razreshit' vyezd … dlia raboty v … komitete", *in view of threatening complications … I urgently ask permission for the departure of … to work in the … committee*), the gifts "for Moscow and Petrograd children", a postscript for Lezhava, the German scientists, and the sender's office: "predsedatel' Nauchno-tekhnicheskogo otdela Fedorovskii", *chairman of the Scientific-Technical Department, Fedorovskii*.

# 1. The radiograms and what is owed

| | no. 483 | no. 700 |
|---|---|---|
| Date, route | 13 Nov 1920, Berlin → Chicherin, signed Kopp | 9 Dec 1920, Berlin → Chicherin, signed Kopp |
| Archive | CAW-WBH I.301.8.660/7, PDF pp. 40–41 (Toruń 2707) | I.301.8.660/5, PDF pp. 98–99 (Toruń 5064) |
| Indicator | 44500: key 44, 500 letters | 79595: key 79, 595 letters |
| Key (not mine) | 25 columns, CypherSolver `moscow1920no521` (J. Houtrouw, issue #3691) | 25 columns, `chicherin1920no7423` (A. Beling) |
| Transcription, first reading | `salambo1920no483` (agp1p7, PR #3840) | `salambo1920no700` (agp1p7, PR #3879), two lost groups placed after groups 59 and 108 |
| Catalogue | 6905 | 6638 |

No image is reproduced. The language statistics for the controls are CypherSolver's general Russian text sample (`targets/stomoniakov1921`). What is new here: the readings below, the 14 letter changes for no. 700, the counts and the translations.

**Checks of what was taken over.** For no. 483 I re-read p. 40 blind; it agrees with agp1p7's copy wherever the key can tell (my h-for-k variants all score worse under the key). For no. 700 a full search of the two five-letter gaps over all 585 × 585 positions, of other gap sizes and of the place of the letter missing from the four-letter group "geue", returns agp1p7's places; every single swap of two columns in Beling's order scores worse. **Controls** (general-text 4-grams, 1,000 random orders of the same columns): no. 483 z = 14.1, no. 700 z = 16.9.

# 2. No. 700: letter changes

Fourteen letters of the transcription are changed, each because the change raises the fit of the whole decryption and the hand allows it: u→n (6 places; this receiver marks *u* with a breve and an unmarked *u*-shape is an *n*), x→s (3), v/r (2), l→e, g→q, a→o. They are listed in `key_700.json` with their positions. Seven of them (the six u→n and the x→s in group 78) were compared with the scan and fit what is written; the other seven are allowed by the hand but were not confirmed one by one.

# 3. Readings

Transliteration as sent: *q* = ь, *w* = ю, *sc* = щ, *x* = separator. Brackets are unread; their letter counts are in `check_output.txt`.

**No. 483.**

> x [—]komu x ot x Skipeka [—] peredana stenograficheskaia zapiska doklada tov. x [—] x sdelannogo im v x CIK x [—] otnositelqno kakogo-to amerikanskogo dogovora v x Sibiri x stop tov. x Chicherinu x ot x Skipeka x francuzskaia komunistka x [—] x [—] x arestovana vo Varshave x gde nahoditsia [55 letters] kompartii stop verhovnyi sovet poruchil kontrolqnoi komissii x Antanty x nahodiasceisia v x Berline x vesti usilennoe nablwdenie za deiatelqnostqw russkih komunistov nahodiascihsia v Germanii x i soobscatq o nih tochnye svedeniia

*English.* … from Skipek […] a stenographic record of the report of comrade […], made by him in the Central Executive Committee, about some American treaty in Siberia, has been handed over. Stop. To comrade Chicherin from Skipek: a French woman communist, […], has been arrested in Warsaw, where she is […] of the Communist Party. Stop. The Supreme Council has instructed the Control Commission of the Entente in Berlin to keep a close watch on the activity of the Russian communists in Germany and to report exact information on them.

The name "Skipek" is read the same way twice. The six-letter name after "doklada tov." could be *Lenina* (the American treaty in Siberia fits the Vanderlip concession of autumn 1920), but four of its six letters would need repair and it is left unread. The 55-letter stretch after "nahoditsia" opens with letters that fit *vydaiushch-* ("prominent"), which I could not continue.

**No. 700.**

> vvidu groziascih oslojnenii [22] nastoiatelqno proshu razreshitq vyezd [9] dlia raboty v x [10] komitete [21] x Berlinu [1] x [6] x beret s soboi podarki dlia moskovskih i petrogradskih detei stop proshu srochnogo otveta v neobhodimosti otvetitq x [13] x abzac pripiska dlia x Lejave x mnoi organizovano izdatelqstvo russkih tehnicheskih knig [2] Germanii x pristupleno [11] obzorov nauki i tehniki za poslednie gody i tehnicheskoi biblioteki dlia [11] organizovatq [2] vo sviazi s germanskimi uchenymi [6] zaprosy prosby napravliatq na imia x [1] Koppa x predsedatelq nauchno-tehnicheskogo otdela x Fedorovskii

*English.* In view of threatening complications […] I urgently ask permission for the departure of […] to work in the […] committee […] Berlin […]; he is taking with him gifts for the children of Moscow and Petrograd. Stop. I ask for an urgent answer; if necessary, answer […]. Paragraph. Postscript for Lezhava: I have organized a publishing house for Russian technical books in Germany; [work has] begun on […] reviews of science and technology of recent years and on a technical library, for which […] to organize […] in contact with German scientists. […] Inquiries and requests are to be addressed to Kopp. Chairman of the Scientific-Technical Department, Fedorovskii.

The office is the Scientific-Technical Department (NTO) of the Supreme Economic Council; the 20 cells *nauxbuotlkuilseskogo* read *nauchno tehnicheskogo* letter for letter in length, and the signature *fldorooskik* reads *fedorovskii* with three repairs. Whether this is N. M. Fedorovskii is not settled here.

# 4. Counts (check.py)

| | no. 483 | no. 700 |
|---|---|---|
| identified words | 56 (18 as received, 38 repaired) | 68 (23 as received, 45 repaired) |
| unread stretches / letters | 7 / 87 (17.4% of cells) | 13 / 115 (19.3%) |
| share, stretch = one word | 88.9% | 84.0% |
| share, 6 letters = one word | 79.4% | 78.0% |
| CypherSolver reading (25 Dec), exact words | 18 of 63 | 15 of 61 |

# 5. Limits

These are partial readings, published because the identified parts are new and of historical interest; the unread stretches are reception damage that neither the keys nor the scans resolve. Each reading was made by one reader and not checked by a second. Prior art was searched on 29 December 2026 (UTC): CypherSolver (clone, issues, pull requests), the repositories of D. Oranchak, OrjanLax345, NoAutopilot/cipher-lab and prinz-ai, Zenodo, the AI Decipherment Register. Not checked: printed editions of Kopp's reports (Nowak 2025; Chernoperov) and of NTO documents.

# References

- CypherSolver (D. Bourdeau and contributors), <https://github.com/dbourdeau/cyphersolver>: `targets/salambo1920no483`, `salambo1920no700` (agp1p7), `moscow1920no521` (J. Houtrouw), `chicherin1920no7423` (A. Beling); catalogue entries 6905, 6638.
- Central Military Archive, Warsaw, CAW-WBH I.301.8.660, parts 5 and 7 (PDFs published by the archive, 2020).
