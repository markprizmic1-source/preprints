---
title: "\"À tout prix te veux à moi\": 193 coded personal notices in *Le Journal* (Paris), 1900, that are not in earlier lists, read from the page images"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v5, 29 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
header-includes: |
  \usepackage{xurl}
---

# Abstract

The Paris daily *Le Journal* printed private messages in its "Petite correspondance" column, many of them in simple ciphers. CypherSolver's audit of 13 December 2026 lists 248 coded notices from 1900 with machine-shifted text. A sweep posted by Bryce Adams on 29 December 2026 reads several more from a sample of issues. Malcolm Werchota published readings of the "D. 11." notices on 22 December 2026. This paper adds the notices of 1900 that none of the three holds.

Every issue of 1900 in the newspaper's full text was searched, and every candidate in the column was read from a crop of the Gallica page image. **193 coded notices** in 124 issues are not in any of these lists. Seven more were found but are also in the Adams sweep (six) or in Werchota's collection (one); they are given in the data and not counted.

**177 of the 193 are read to 70% or more** by sense, **172 to 80% or more** and **155 to 90% or more**. A script re-applies each notice's key to its transcription and counts the printed words that the reading accounts for; on that test 123 of the 155 also reach 90% of their words. 6 notices are read in part (below 70%), and 10 not at all.

Almost all the keys are simple. Of the 172 notices read to 80% or more: a shift of one letter back in an alphabet without W (56), the whole notice written backwards (39), each word written backwards (25), other fixed shifts (15), a shift combined with reversed words (14), a set of six letter swaps (6), atbash (2) and scrambled letters (3). Three writers use keys recovered here by pooling their notices: "Gosse" (a full substitution alphabet, in which his recurring "Fugao" decodes as *je t'ad[ore]*), "E. U. B. M." (an alphabet shared with a notice CypherSolver lists unread) and "Cym." (a shift of two in a 24-letter alphabet with dummy letters). One writer announces his own key change in cipher: on 16 May 1900 "8 D." tells his correspondent that he will now "skip three letters instead of one", and gives *je t'aime* as "Mh X'dlph".

The notices are love letters, arrangements to meet, and quarrels. All transcriptions, keys, readings, English translations and code are in the data file.

# 1. The column

*Le Journal* (1892–1944) ran its personal column among the small advertisements, under the heading "Petite correspondance". In January and February 1900 the column appeared on Wednesdays and Saturdays; from about 24 February it was printed daily ("sera désormais publiée tous les jours"). Each notice opens with a signature: initials, a pseudonym ("Iris", "Néva", "Loches", "Nid") or a number ("16", "25 C.", "30 D.", "104"). Writers kept their signature for months, so their notices form series. The writer signing "16" alone has 34 new notices in 1900 (and more in the earlier lists), every one written backwards from the last letter to the first.

The writers were private people. No attempt was made to identify them.

# 2. Earlier work

- **CypherSolver** (D. Bourdeau and contributors), `research/audit_2026-12-13_french_shifts/`, 13 December 2026, checked at commit 94d63e5 (29 December 2026; the audit files are unchanged since 62b7de7).
  - `review.tsv` lists 853 *Le Journal* notices, 248 of them from 1900, each with its issue, its position in the text, the best Caesar shift and the shifted text. Further files publish harder keys (B.G.7, several substitutions, transpositions, and the El Biar 31 number alphabet).
  - The audit was made from the same text set used here.
  - **Test of overlap.** Each notice here was located in the OCR text of its issue and compared with the text positions of every CypherSolver row for that issue (`review.tsv`, `bg7.tsv`, `substitutions.tsv`, `transpositions.tsv`). None of the 193 falls inside a listed slice. 111 of them are in issues where CypherSolver lists other notices; those other notices are credited by number in `NOTES_1900.md` and are not counted here.
- **Bryce Adams** (with Gemini), CypherSolver issues #4886 (sweep of six Paris dailies) and #4918 (seven solutions), 29 December 2026. The sweep sampled 32 issues of *Le Journal* from 1899–1902; dbourdeau holds those papers for him in the CypherSolver catalogue until 12 January 2027.
  - Six notices found here are also in that sweep (10 February, 2 May and 18 October 1900): B. 301, B. J. M. and a "16" of 10 February; a "16" and an L. F. of 2 May; a "16" of 18 October. They are in the data file with that status and are **not counted**.
  - His "A. T. 2." notice of 19 July 1899 is in the same six-pair letter swap that the "T. 2" writer uses in 1900 (section 5). The key was found here independently from the 1900 notices, but his publication is earlier and is credited.
  - His key for L. V. 350 (a shift of 7 in the alphabet without W) is the key used here for the L. V. 350 notices of 30 November and 25 December; his key for A. E. F. T. Q. M. (1901) is the key used here for the same writer's 1900 notices. Both are credited to him.
- **Malcolm Werchota** published readings of 60 "D. 11." notices from *Le Journal* (1899–1902) on 22 December 2026 (https://github.com/werchota-ai/discoveries, `cipher-ads-paris-marseille-1893-1905`). One of them, 28 August 1900, is also read here (1900-08-t). I found his work only after version 4; his reading came first, and the notice is **not counted** as new.
- **Mark V. Prizmic**, 131 coded personal notices in *Le Journal*, 1902 (Zenodo 10.5281/zenodo.25751122). Same method, other year.
- **Other searches**, 29 December 2026 (about 03:00–03:40 UTC): Zenodo (twelve topic queries and searches by the names of active solvers, newest first), CypherSolver issues and pull requests ("Le Journal", "correspondance"), GitHub repository search, and the AI Decipherment Register on 28 December. Nothing else was found at that time; Werchota's collection was missed, and was found later the same day. GitHub-wide code search could not be run (no access). Zenodo 25693905 (L.-M. Lorin, transcriptions of small advertisements in the French press, 1878–1904) is still under embargo until 14 February 2027 and could not be checked for overlap.

# 3. Sources and method

**Text.** The OCR text of *Le Journal* comes from the dataset PleIAs/French-PD-Newspapers (Hugging Face). It holds 357 issues of 1900. Eight days are missing from it (4 January, 19 March, 19 April, 3 and 11 July, 11 August, 1 and 27 October), and those issues were not searched.

**Finding.** In each issue the column was located by the density of its usual words, and every line whose letters do not behave like French (by a trigram model from the same newspaper) was marked. The marked lines were sorted by eye, and the whole column of each issue was then read on the image, not only the marked lines.

**Reading from the image.** Each notice was placed on the Gallica page from the word positions of the ALTO text layer and cropped from the IIIF image. Requests were sent at most once a minute. Every transcription in `readings_1900.tsv` is from the image, not from the OCR. Two issues could not be fully imaged because of Gallica server errors (13 June, 11 December); the 13 June notice is read from the OCR and marked so.

**Keys.** For every notice the keys tried were: shifts of 1 to 25 in the alphabets of 26 letters and of 25 (without W), forwards and backwards; reversed alphabets; each word written backwards; the whole notice written backwards; shift and reversal together; and a hill-climbing substitution for the rest.

**Scores.**

- *By sense:* the share of the notice's content recovered, as judged in reading. This is the figure in the `pct` column, and the one behind the counts of 177, 172 and 155.
- *By word count:* `check.py` splits each transcription into words, applies the stated key to each, and counts a word as accounted for if the result, or the word as printed, appears in the reading. Plain words left out of a shortened reading count if they are ordinary French (a list from the same newspaper is supplied). The script reports 123 of the 155 at 90% or more, and lists the ones below 80%. Misprints and abbreviations are the usual reason a word fails.

# 4. Counts

| | Notices |
|---|---|
| Coded notices found in 1900 and read from the image | 200 |
| Also in the Adams sweep, not counted | 6 |
| Also in Werchota's collection, not counted | 1 |
| **New coded notices** | **193** |
| Read to 70% or more by sense | **177** |
| … of which 80% or more by sense | 172 |
| … of which 90% or more by sense | 155 |
| … of which also 90% or more by word count | 123 |
| Read in part (1–69%) | 6 |
| Not read | 10 |

By month (new / read to 70% / to 80% / to 90%): January 9 / 9 / 9 / 9, February 11 / 10 / 10 / 8, March 17 / 16 / 16 / 16, April 12 / 12 / 12 / 11, May 22 / 19 / 19 / 18, June 20 / 20 / 17 / 15, July 15 / 13 / 12 / 11, August 21 / 16 / 16 / 13, September 24 / 22 / 21 / 18, October 12 / 12 / 12 / 10, November 13 / 12 / 12 / 11, December 17 / 16 / 16 / 15.

The five notices at 70–79% are "Bel A." (9 June) and "Don" (19 and 29 June), abbreviated words written backwards whose expansions are likely but not certain; "Triel" (13 July), whose plain words are certain and two cipher words unread; and "Cym." (26 September), where two words decode to "keu [K]taimeu", probably *je t'aime*.

`check.py` recomputes every figure in this section from the table.

# 5. The keys

Keys of the 172 notices read to 80% or more:

| Key | Notices |
|---|---|
| Shift back one letter (mostly in the alphabet without W), for the whole notice or some words | 56 |
| Whole notice written backwards ("16", "61", "P.") | 39 |
| Each word written backwards ("Iris", "Néva", "E. A. L.", "LASS", "J. L.") | 25 |
| Other fixed shifts: 2 back ("M. A. C."), 3 ("30 D." after May), 4 back without W (the "Ro / Li" writer), 6 and 7 forward without W, 6 forward in 26 letters ("A. D. 25"), 1 forward | 15 |
| Shift back one letter and each word reversed (from July: "25 C.", "30 D.", "50 D.", "8. M. E.") | 14 |
| Full substitution alphabets ("Gosse"; "E. U. B. M.") | 7 |
| Six letter swaps a↔b, c↔e, d↔i, f↔o, g↔u, h↔y, short words left plain ("T. 2"; same key as A. T. 2., Adams) | 6 |
| Letters scrambled within each word ("83", "62 / B. C.") | 3 |
| Atbash, 26 letters ("V. D. 34 / Z. V. 52") | 2 |
| Shift 2 forward in a 24-letter alphabet without J and W, k y z as dummy letters ("Cym.") | 2 |
| Reversed alphabet without W, a = z ("B. 301") | 1 |
| Vowels written as their number in the alphabet, a = 1, e = 5, i = 9 ("Ary.", one word) | 1 |
| First letter of each word left out ("Mad. 25") | 1 |

`check.py` counts the Cym. key with the other fixed shifts (17) and the substitution, vowel-number and first-letter notices together as "other" (9).

**A key change announced in cipher.** On 16 May the writer "8 D." wrote in a shift of one: "Pour te dire choses trop personnelles, je sauterai trois lettres au lieu d'une. Ainsi pour dire je t'aime, je mettrai : Mh X'dlph." From then on the notices signed "30 D.", very likely the same writer, use a shift of three on 21 and 29 May for their most private words.

**Three keys recovered by pooling a writer's notices.**

- *Gosse.* One fixed substitution alphabet (cipher to plain a a, c i, e c, f j, g t, h r, i o, k u, m p, o d, p n, q s, r l, s v, t m, u e, v b, x x), found by a hill-climbing search that scores candidate alphabets on French four-letter sequences and on whole words, run on the series pooled together. The word "Fugao", which closes most of his notices and looks like a signature, decodes as *je t'ad[ore]*. The alphabet reads "Je t'ad[ore], je crois que je ne t'ai jamais tant aimée" (24 October) and, in an unsigned notice of 16 September, "suis jaloux même de tes sourires". It also opens CypherSolver's listed but unread Gosse notices 9797 and 10535 ("Offre tes bras et prends tout ton amant amoureux"); those are credited to their list and not counted.
- *E. U. B. M.* A second alphabet, found the same way, is shared by "E. U. B. M." (30 September) and CypherSolver's unread 10428 (N'J., 22 September): "Forcé aller avec parent … Saunier samedi"; "je t'adore, je t'appartiens".
- *Cym.* A shift of two forward in a 24-letter alphabet without J and W, with k, y and z inserted as dummy letters. Checked on all of Cym.'s notices from 1899 to 1901 ("Kcfqtcvlqpu" = adorations, 1899; "désolée, tout espoir nous revoir à jamais perdu", 1901). It reads the notice of 18 September ("Serai seule constant[e] 1, 2, 3 octo[bre]") and led to a further notice of 23 November that the search had missed: "Vis depuis 2 mois à cause conduite de mon fils … qui me tue. Pardonne."

# 6. Some readings

Square brackets expand abbreviations.

- **16** (10 March): "À tout prix te veux à moi ; suis comme un fou." (27 June): "Seul espoir de t'avoir à moi me fait revivre ; reviens vite, éloignement n'est plus possible." (18 July): "Aussitôt rentré dimanche, ai tout dit à parents au sujet incident ; ne veulent pas que je parte, disent tout s'arrangera … suis seul coupable, donnes-moi tous les torts ; pardon !"
- **Néva** (29 May), each word backwards: "Merci p[our] tél. Vais mont[agne] 5 juin à 15 sept. Irai Paris en descendant. Pens[e] à v[ou]s. Mil[le] bais[ers]."
- **Loches** (28 March), shift 1 on the private words: "Veux aussi trouver où tu es ; seule chose prat[ique] pour attendre visite … isol[é] et voir partout pour sortie."
- **25 C.** (25 August), shift 1 with reversed words: "C'est en ferm[ant] les yeux que l'on tombe. Croyez bien que, quoique je reste votre ami depuis que j'ai découvert la malheureuse erreur, je n'ai pas du tout l'intention de vous poursuivre malgré vous."
- **T. 2** (15 August): "Serai merc[redi] Cabourg. Écr[is] poste restante à mon nom. Jeudi 4 h. sur la plage."
- **N. N. N.** (3 November), shift 1: "C'est au moment d'une infinie tristesse qu'arrive rayon de joie. Mes larmes jaillissent de bonheur. T'aime plus que tout au monde."
- **V. D. 34 / Z. V. 52** (15 September), atbash: "Très inquiète. Partons Paris le vingt-deux. Donne nouvelles avant."
- **E. A. L.** (10 November), words backwards: "Mille fois merci chérie — mille baisers sur lèvres adorées de ma mignonne."

# 7. What is not read to 70%

16 notices, most of them in a few series (the 22 notices at 70–89% are listed in the table with the words still in doubt):

- **No key found:** "Triel" for its fully coded notices (CypherSolver also lists Triel notices without a reading; per-word shifts, single and pooled substitution, Vigenère, Beaufort, Porta and Gronsfeld keys of period 1 to 12, running through the text or restarting at each word, were tried; u and w never occur in the cipher letters, which suggests a reduced alphabet and a long or running key), "A. 51", "J. Bleuet", "J. P. A. T.", "EDD", "21." and "22.".
- **Mixed systems:** "A. B. R." on 5 September writes words in a shift of one and other words as pairs of numbers, probably from a book; "L 5" and its like mix letters and figures; the A. B. R. numbers never exceed 46 in the second place, which suggests a page and entry in a dictionary-like book.
- **Private abbreviations:** "Iris", "Don" and "Bel A." write abbreviated words backwards; the reversal is certain, many expansions are not.
- **One or two words, or a line cut at the edge of the crop.**

Their transcriptions are in the table for anyone to continue.

# 8. Limits

- **Scores by sense** are the reader's judgment; the word count is mechanical but lenient on plain abbreviations. Both are given.
- **Expansions** in square brackets are proposals, firm only where a series confirms them.
- **Completeness.** Eight days are missing from the text set. The finder works on OCR, so notices whose OCR is badly damaged may have been missed. The total is a lower bound.
- **Overlap.** The embargoed dataset of Lorin (Zenodo 25693905) could not be checked. GitHub-wide code search was not available.
- **Second readers.** The notices under 90% after v1 were given to two independent readers working from the transcriptions only; their proposals were taken only where a key, another notice of the same writer or the image supports them. The notices read to 90% in v1 were not re-read blind; `check.py` stands in for that check on the keys.
- **Images.** No newspaper images are reproduced. Every notice can be checked on Gallica from the identifier in the table.

# Versions

v5 (29 December 2026): Malcolm Werchota's earlier reading of the "D. 11." notice of 28 August 1900 is credited (section 2), and that notice is no longer counted as new. The counts are one lower: 193 notices, 177, 172 and 155. No reading has changed. v4: 10.5281/zenodo.25739241.

v4 (29 December 2026): "Don" of 29 June reaches 70% ("Imp. oub. p. pet. qch." read as one phrase, impossible to forget over such a little thing); 178 notices at 70% or more. The six notices below 65% are also given as a separate working note on GitHub.

v3 (29 December 2026): two more rounds with independent readers on the notices under 80%; the claim was also given at 70% (177 notices); "T. 2" of 22 September reaches 80% ("B." = à, "i a o" = d. b., the writer's closing *doux baisers*).

v2 (29 December 2026): further passes on the notices under 90%, two of them with independent second readers who had not seen the first readings, and re-reading of the page crops. The claim was made at 80% as well as 90% (172 and 156 notices). Keys recovered for Gosse, E. U. B. M. and Cym. (section 5). Three notices added that the first search had missed ("Ary.", 25 August; a "25 C." of 27 July and a Gosse notice of 19 October, found on wider crops) and one found through the Cym. key (23 November). v3: 10.5281/zenodo.25738945. v2: 10.5281/zenodo.25738325. v1: 10.5281/zenodo.25737316.

# Data

`Prizmic_2026_Le_Journal_1900_coded_notices_data_v5.zip`:

- `readings_1900.tsv` — the table, one row per notice (200). Columns: no, date, Gallica identifier, signature, transcription from the image, key, French reading, English translation, share read by sense, rating, status.
- `check.py`, `check_output.txt` — recompute the counts, test every key, give the word count.
- `fr_vocab.txt` — the French word list used by `check.py`.
- `wsub.py` — the word-aware substitution search; `pass.py` — lists unread words with near French matches.
- `KEY_CYM.md` — the Cym. key and its checks.
- `NOTES_1900.md` — notes by month, with the CypherSolver notices of the same issues.
- `tools/` — the code used to read the text set and find the column.
- `DATA_README.md`.

# References

- Adams, Bryce. "Leads: BnF Paris newspaper personal columns (Le Gaulois, Le Matin, Gil Blas, Le Journal)", CypherSolver issue #4886, and "New cipher with solution: BnF JOD-220 / JOD-209 …", issue #4918, 29 December 2026. https://github.com/dbourdeau/cyphersolver/issues/4886
- Bourdeau, D., and contributors. CypherSolver, `research/audit_2026-12-13_french_shifts/` (13 December 2026), commit 94d63e5. https://github.com/dbourdeau/cyphersolver
- *Le Journal* (Paris), 1900. Bibliothèque nationale de France, Gallica. https://gallica.bnf.fr
- Lorin, Louis-Marie. Transcriptions d'annonces de presse, 1878-1904. Zenodo, 27 December 2026 (files embargoed). https://doi.org/10.5281/zenodo.25693905
- Werchota, Malcolm. "Paris 1905": 252 coded advertisements in *L'Écho de Paris*, *Le Journal* and *Le Petit Marseillais*, 1893–1905. GitHub, werchota-ai/discoveries, `cipher-ads-paris-marseille-1893-1905`, commit 8f685c1, 22 December 2026. https://github.com/werchota-ai/discoveries
- PleIAs. French-PD-Newspapers (dataset). Hugging Face, dataset PleIAs/French-PD-Newspapers.
- Prizmic, Mark Vladimir. "Toi grandes ivresses exquises, moi inconsolable": 131 coded personal notices in *Le Journal* (Paris), 1902. Zenodo, version 3, 29 December 2026. https://doi.org/10.5281/zenodo.25751122
