---
title: "\"Toi grandes ivresses exquises, moi inconsolable\": 131 coded personal notices in *Le Journal* (Paris), 1902, that are not in earlier lists, read from the page images"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v4, 29 December 2026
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

The Paris daily *Le Journal* printed private messages in its "Petite correspondance" column, many of them in simple ciphers. CypherSolver's audit of 13 December 2026 lists 183 coded notices from 1902, with machine-shifted text. Malcolm Werchota published readings of the "D. 11." notices on 22 December 2026. This paper adds the ones that neither holds. A program run over the newspaper's full text for every day of 1902 marked 144 further candidates. Each was then read from a crop of the Gallica page image.

Of the 144 candidates, 5 turned out to be plain abbreviated French and 7 are repeats or parts of other notices. Three of the repeats (ads 15, 19 and 20) are reprints of a notice CypherSolver has already read. One more (ad 96) was read earlier by Werchota. That leaves **131 coded notices**. One of them (ad 35) could not be imaged.

**109 of the 131 are read to 90% or more** by a word count. The count removes every word that either of two independent readings marks as doubtful. On a stricter score, the lower of the two readers' own estimates by sense, 76 reach 90%.

Most keys are simple. **70 notices use one fixed shift**, usually back one letter in an alphabet without W. Others write the words or the whole notice backwards, swap the halves of each word, or replace vowels. Three key types do not appear in CypherSolver's list:

- a three-way letter interleave (ad 88);
- a mixed-alphabet substitution (ad 123);
- an alphabet of figures standing for letters (ads 125 and 128). These are the two figure notices of 25 and 29 October that the earlier work could not place.

The notices are love letters, arrangements to meet, and quarrels. All readings, transcriptions, doubtful words and code are in the data file.

# 1. The column

*Le Journal* (1892–1944) ran its personal column among the small advertisements, under the heading "Petite correspondance". Each notice opens with a signature: initials, a pseudonym ("Nice", "May", "Lotte", "Hélène") or a short code ("L.X.O.", "E.F.64", "D.11"). Writers kept their signature for months, so their notices form series.

On 17 December 1902 the column opened with an "Avis important": from then on the paper would refuse, in the "Petite correspondance" and every other rubric, notices whose text was made of words with no apparent meaning or of rearranged letters (Gallica bpt6k7626167s). None of the 131 notices here is later than 5 December 1902.

The writers were private people. No attempt was made to identify them.

# 2. Earlier work

- **CypherSolver** (D. Bourdeau and contributors), `research/audit_2026-12-13_french_shifts/`, 13 December 2026, checked at commit f4bbf4ce3b (27 December 2026).
  - `review.tsv` holds 931 notices, 853 of them from *Le Journal* (1895–1902) and 183 from 1902. Each row gives the issue, the position in the text, the best Caesar shift and the shifted text.
  - Further files publish harder keys: B.G.7 (repeating shifts 1, 3), several substitutions, three transpositions, and a number alphabet (El Biar 31).
  - The audit was made from the same text set used here. It deliberately keeps the notices out of the CypherSolver catalogue.
  - This paper uses CypherSolver's published B.G.7 key for ads 38 and 124 and credits it there.
  - The Lotte and "1900" notices (ads 45, 47, 49, 50, 55) are reprints of entries 9825, 9807 and 10281, which `review.tsv` lists but does not read; the shift test cannot open a vowel-only key.
  - Ads 15, 19 and 20 repeat notice 9669 ("Suis toujours tout à vous et davantage"), which CypherSolver reads. They are not counted as new.
- **Malcolm Werchota** published readings of 60 "D. 11." notices from *Le Journal* (1899–1902) on 22 December 2026 (https://github.com/werchota-ai/discoveries, `cipher-ads-paris-marseille-1893-1905`). One of them, 25 August 1902, is also read here (ad 96). I found his work only after version 2; his reading came first, and the notice is no longer counted as new.
- **Bryce Adams** posted readings of four of these notices on CypherSolver on 29 December 2026, two days after version 1 of this paper (27 December): ad 114, K. 7. (#4932); ad 97, Fil 13 (#4972); ads 125 and 128, "Slop" and "Lygie" (#5003). They were made independently from the page images, and the keys agree. The notices stay in the count, because this paper came first, but **two corrections are his**:
  - In the figure alphabet 1 is *p*, not *l*: the ten figures 1 to 0 spell the keyword PRATIQUESO, which he found. The letter *l* is written as itself and looks like a 1 in print. Ad 128 therefore has *pas* where versions 1 to 3 had "Las !".
  - In ad 114 "eftq" is *d'esp[oir]*, hope, not *désespoir*.
- **Other searches.** None found any reading of the notices counted here. They were made on 27 December 2026 (19:00–19:20 UTC, repeated at 23:20 UTC) and covered:
  - Zenodo, by topic and by solver name;
  - CypherSolver's issues and pull requests;
  - the repositories cipher-lab, historical-cipher-decipherment-lab, computational-philology-cryptanalysis, verified-archival-ciphers-oeis-2026 and misc-crypto-mysteries;
  - the AI Decipherment Register of HCPortal;
  - the web.
- **Related.** Zenodo 25125054 (Ji Ho Bae, 12 December 2026) treats the V.T.A. notices in *Le Figaro*, 1877. Zenodo 25693905 (Louis-Marie Lorin, 27 December 2026) is a dataset of transcriptions of small advertisements in the French press, 1878–1904, from Gallica. Its files are under embargo until 14 February 2027, so it could not be checked for overlap.

# 3. Sources and method

**Text.** The OCR text of *Le Journal* comes from the dataset PleIAs/French-PD-Newspapers (Hugging Face). It holds 4,326 issues from 1892 to 1904, and 364 of the 365 days of 1902.

**Finding.** `coded2.py` locates the column by its heading in 321 of the 364 issues; the other 43 have a damaged heading and were not searched. It then marks lines whose letter sequences do not behave like French, measured against a trigram model built from the news pages of the same issues.

- The program produced 1,033 candidates.
- 871 of them do not overlap CypherSolver's list. They were sorted by eye, and plain abbreviated notices were dropped.
- 144 remained: `candidates_1902.tsv`.
- As a test, the finder catches 169 of CypherSolver's 183 notices of 1902.

**Reading from the image.** Each notice was located on the Gallica page from the word positions of the ALTO text layer and cropped from the IIIF image at full resolution. Requests were sent at most once a minute.

- A second pass took wider crops for 29 notices whose first crop had missed or cut the text.
- Every transcription in `readings_1902.tsv` is from the image, not from the OCR.
- Ad 35 could not be fetched: Gallica returned server errors on three passes.

**Two further checks.**

1. **A blind second reading.** 118 notices were read again from the same crops without sight of the first readings, and then compared.
   - The two readings agree on 79 notices and differ in minor ways on 29.
   - Of the 10 material differences, 8 came from an error in the job list: it named the plain notice printed next to each coded one.
   - The second reading found the key of ad 88 and settled several words. The first reading settled others.
   - Its file is `independent_check_compare.tsv`.
2. **A search for the same writers' other notices**, 1900–1904, in the OCR text. Many writers reuse their own abbreviations and phrases, and their other notices settle doubtful words. For example, ads 52 and 97 close "tjvpf", which another notice of the same family spells out far enough to read as "toujours votre petite femme". Only proposals backed by another notice, or by the key itself, were taken.

**Scores.** Two scores are given for each notice.

- *Word count:* the share of the notice's words that neither reading marks as doubtful. The doubtful words are listed for each notice.
- *Strict:* the lower of the two readers' own estimates of how much of the sense is recovered.

The word count treats a plain abbreviation, such as "q." for *que*, as read. The strict score does not when its expansion is uncertain.

# 4. Counts

| | Notices |
|---|---|
| Candidates found | 144 |
| Plain abbreviated French, not cipher (39, 93, 113, 119; 79 probably plain Breton) | 5 |
| Reprints of CypherSolver 9669, already read (15, 19, 20) | 3 |
| Read earlier by Werchota (96) | 1 |
| Repeats or parts of another notice here (42, 43 = 41; 47 = 45; 50 = 49) | 4 |
| **Coded notices counted** | **131** |
| Read to 90% or more, word count | **109** |
| Read to 90% or more, strict | 76 |
| Below 90% (word count), including ad 35, not imaged | 22 |

`check.py` recomputes every figure in this section from the table.

# 5. The keys

| Key | Notices |
|---|---|
| Shift back one letter, alphabet without W (sometimes *z* for *a*) | 43 |
| Other fixed shifts (3 in 26 letters; 7, 9, 17, 18, 19 without W) | 18 |
| "Nice": shift back two without W, then each word reversed | 9 |
| Words written backwards (incl. vowel-less shorthand of "May") | 16 |
| Whole notice written backwards ("Hélène" and others) | 8 |
| "L.X.O.": each word's second half first, then the first half reversed | 9 |
| Vowels written as figures 1–5 (a e i o u) | 8 |
| Vowels moved on one letter, consonants unchanged ("Lotte", "1900") | 4 |
| B.G.7: add 1, 3 in turn, without W (CypherSolver's published key) | 2 |
| Figures for letters: 0 = o, 1 = p, 2 = r, 3 = a, 4 = t, 5 = i, 6 = q, 7 = u, 8 = e, 9 = s | 2 |
| Mixed alphabet (P.L.28) | 1 |
| Letter interleave in threes (L.C.40) | 1 |
| English words written backwards | 1 |
| Not read or no key found | 9 |

The family of a notice is taken from its reading by `check.py`. A notice that mixes plain words with cipher words is counted under its cipher.

**Three key types not in the earlier list:**

- *Interleave (ad 88, 10 August).* Reading letters 1, 4, 7 …, then 2, 5, 8 …, then 3, 6, 9 … gives "Aimée, pense sans cesse à toi, ai soif de tes baisers, meur[s] du désir de t'étreind[re]. À toi."
- *Mixed alphabet (ad 123, 22 October).* Cipher to plain: c n, d i, e o, f r, g p, h t, i a, k v, n d, o c, p l, q s, r e, v m, x j, y u, z q. It reads "Tes dern[ières] lett[res] me montr[ent] que tu ne m'aim[es] plus. Es-tu restée mienne ? Jure-le moi. Je suis mal[a]d[e], désesp[éré]. Je t'ad[ore]. Écr[is] vite." One letter is a printer's slip.
- *Figures for letters (ads 125 and 128, 25 and 29 October).*
  - Ad 125: "E[lle] a deviné allusions, ne me laisse plus lire tes lettres. Plus rien possible … Toi, grandes ivress[es] exqui[ses], moi inconsol[able]."
  - Ad 128: "Plus coura[g]e écrire, si tu ne lis pas. Mes ivresses, quelle ironie, mon aimé, vie brisé[e]." The first word, printed "1 1 7 9", is 1l79, *plus*. Checked again on the page.

# 6. Some readings

Square brackets expand abbreviations. Capitals in the data file mark words that were in cipher.

- **Hélène** (ads 100, 122, 127, 130, 134, 139, 141; September–November) writes whole letters backwards.
  - Ad 122: "Je ne suis jaloux que de tes larmes qu'il faut me garder toutes à boire, en décembre, à tes yeux d'étoile !"
  - Ad 127 arranges a meeting at the Gare de Lille through a messenger, "mon secrétaire, matelot caporal, pour qui tu seras Madame Sugny, ma sœur".
- **L.X.O.** (ads 51, 63, 71, 76, 78, 92, 94, 104, 115). Ad 115: "Mais si m[a] vie devenait nécessaire à t[on] repos je suis prêt, j'irai t'attendre là où n[o]s cœurs seront unis p[our] touj[ours].""
- **Shift 1.** Ad 103: "j[e] t'ai quitté p[our] la 1re fois absol[ument] découragée. Je n'ai pl[us] foi en n[otre] avenir." Ad 111: "Heur[eux] de t'av[oir] retr[ouvée] tendre et aimante." 
- **Lotte and "1900"** (ads 45, 49, 56; vowels moved on) correspond between Avignon and Bruxelles. Ad 45 asks for letters "à Bottreau, pl[ace] Puits des Bœufs, à Avignon".
- **Nice** (among others ads 34, 36, 40, 41, 44, 48, 60, 143, 144). Ad 48: "Suis à Dijon, de pl[us] en pl[us] malade … de la peine de m[on] pauv[re] cœur." Ad 144: "Fais b[ien] attention en ce moment … ne risque p[as] n[otre] avenir."
- **Baucis** (ad 77) writes English backwards: "Don't say adieu. Will go post all week until holidays August 7."

# 7. What is not read to 90%

- **No key found (5):**
  - ad 30, six words;
  - ad 62, A.Z.25, figure-prefixed groups, probably a private code;
  - ad 86, two cipher words (szj, gqgfuhkl);
  - ad 129, C.5, shift 7, at 83%: two groups (1113, kpajhia) are not read;
  - ad 35, not imaged.
- **Private shorthand of one writer (6):** ads 21, 27, 72, 81, 87, 97. The cipher (vowels as figures) is fully undone, but abbreviations such as "rec. gr. p.", "tim" and "c4mr" are not spelled out in any of the family's 25 or so notices of December 1901 to March 1903 found in the OCR.
- **One or two words, or a line cut at the edge of the scan (11):** ads 24, 37, 38, 41, 69, 73, 84, 85, 95, 106, 140.

Their doubtful words are listed in the table.

# 8. Limits

- **Expansions.** The abbreviations are the writers' own. Expansions in square brackets are proposals, firm only where the series confirms them.
- **The word-count score** counts an abbreviation as read once its letters are certain. The strict score is lower for that reason. Both are given.
- **Completeness.** 43 issues with a damaged column heading were not searched. The finder misses about 8% of CypherSolver's notices, so the 1902 total is a lower bound.
- **Overlap.** The embargoed dataset of Lorin (Zenodo 25693905) could not be checked for overlap.
- **Images.** No newspaper images are reproduced here. Every notice can be checked on Gallica from the issue identifier in the table.

# Data

`Prizmic_2026_Le_Journal_1902_coded_notices_data_v4.zip`:

- `readings_1902.tsv` — the table. Columns: notice number, date, Gallica identifier, transcription from the image, reading, first-reading score, second-reading score, strict score, status, word-count score, doubtful words.
- `candidates_1902.tsv` — the 144 candidates with their OCR text and position.
- `check.py`, `check_output.txt` — recompute the counts and test each key on a sample.
- `dsh.py`, `lxo.py` — shift and L.X.O. tools.
- `get.py`, `coded2.py` — text extraction and the finder.
- `independent_check_blind.tsv`, `independent_check_compare.tsv` — the blind second reading and the comparison.
- `DATA_README.md`.

# Versions

v4 (29 December 2026) credits Bryce Adams's independent readings of ads 97, 114, 125 and 128 (section 2) and takes two corrections from them: the figure 1 is *p* in ads 125 and 128, and ad 114 has *d'espoir*. The counts have not changed. v3: 10.5281/zenodo.25751122.

v3 (29 December 2026) credits Malcolm Werchota's earlier reading of ad 96 (section 2) and no longer counts that notice as new. The counts are one lower: 131 notices, 109 and 76. No reading has changed. The abstract now gives the repeats as 7, as in the table (it said 6). v2: 10.5281/zenodo.25700850.

v2 (27 December 2026) adds the paper's notice of 17 December 1902 refusing coded notices (section 1). Nothing else changed from v1 (10.5281/zenodo.25700804).

# References

- Adams, Bryce. CypherSolver issues #4932, #4972 and #5003, 29 December 2026. https://github.com/dbourdeau/cyphersolver/issues/5003
- Bourdeau, D., and contributors. CypherSolver, `research/audit_2026-12-13_french_shifts/` (13 December 2026), commit f4bbf4ce3b. https://github.com/dbourdeau/cyphersolver
- *Le Journal* (Paris), 1902. Bibliothèque nationale de France, Gallica. https://gallica.bnf.fr
- Werchota, Malcolm. "Paris 1905": 252 coded advertisements in *L'Écho de Paris*, *Le Journal* and *Le Petit Marseillais*, 1893–1905. GitHub, werchota-ai/discoveries, `cipher-ads-paris-marseille-1893-1905`, commit 8f685c1, 22 December 2026. https://github.com/werchota-ai/discoveries
- PleIAs. French-PD-Newspapers (dataset). Hugging Face, huggingface.co, dataset PleIAs/French-PD-Newspapers.
- Bae, Ji Ho. Research archive for the V.T.A. notices in *Le Figaro*, 1877. Zenodo, 12 December 2026. https://doi.org/10.5281/zenodo.25125054
- Lorin, Louis-Marie. Transcriptions d'annonces de presse, 1878-1904. Zenodo, 27 December 2026 (files embargoed). https://doi.org/10.5281/zenodo.25693905
