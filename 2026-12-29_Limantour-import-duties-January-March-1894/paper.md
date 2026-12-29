---
title: "Import duties, January–March 1894: a code cable of José Yves Limantour to Édouard Noetzlin (CEHM-Carso, CDLIV.Copiadores.Ministro-I.3.Libro7.501)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

On 9 April 1894 José Yves Limantour, Mexican Secretary of Finance, cabled to the Paris banker Édouard Noetzlin the import-duty receipts of the first three months of the year, the resulting shortfall, and a fall in the other customs revenues. The cable, copied in his letter book (CEHM-Carso, CDLIV.Copiadores.Ministro-I.3.Libro7.501), is in the one-part Noetzlin code held by the CypherSolver project. Its structure reads in full: each month is given as one million pesos plus one or two figures, followed by "donc déficit" and two figures, and then a list of the other duties that also fell. Most of the figures are not in the code lists and can only be placed between their alphabetical neighbours. The January total is fixed independently: *El Economista Mexicano* printed January 1894 import duties as $1,339,289.95, which fits the cable's one million plus 305,000 plus about 34,000. Of 36 words, 29 are read to a single value, 6 figures are read to a range, and one word stays open.

## 1. Source and prior work

The cable is CEHM-Carso, CDLIV.Copiadores.Ministro-I.3.Libro7, item 501, dated 9 April 1894 and headed "Noetzlin. Paris."[^1] It was read from the archive's page image; a second transcription made blind, by a reader who had not seen the code or the reading, agrees in every word. No images are reproduced here.

[^1]: <https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/Copiadores/Ministro-I/3/Libro7/501/CDLIV.Copiadores.Ministro-I.3.Libro7.501.0001.jpg>

The code is CypherSolver's target `noetzlin1907` (B. Dudout and others), whose lists come from cables of 1904–1908.[^2] Two other cables of the same week (Libro7.492 and .584) are read in a companion paper (Zenodo DOI 10.5281/zenodo.25749614). The project's research lane `research/hunt_2026-12-21/cehm` lists this cable as readable with the code, without a reading. Searches made on 29 December 2026 found no reading of it: the CypherSolver repository, catalogue, issues and pull requests; Zenodo; the AI Decipherment Register; and the web. "First full published reading" below means first as far as these searches go.

[^2]: <https://github.com/dbourdeau/cyphersolver>, commit b493608, files `key_1908.tsv` and `lists_1908_raw.tsv`.

## 2. The code and its figures

Code words and meanings stand in the same alphabetical order, so a code word not in the lists lies between the meanings of its neighbours. For figures this gives a range. In the *pa-* region the lists give, among others: *palan* 20,000; *palestine* 30,000; *palinodie* 36,000; *pantheisme* 87,000; *papetier* 100,000; *papyrace* 250,000; *paquets* 350,000; *parade* 500,000; *paralipse* 1,000,000. One correction to the lists is needed: the line "papetier palestine = 130,000" in the raw list is two entries, *papetier* = 100,000 and *palestine* = 30,000; read as one, it gives *palestine* = 130,000, which is out of order. Below 50,000 the figures run in steps of 1,000, roughly one to each word of a French dictionary, which allows a best guess inside some ranges.

Months have their own run of entries (*manille* = mois de Janvier; *maraicher* = 25 Février; *marcassite* = 2 Mars; *marius* = 31 Mars; *marmottage* = 3 Avril). The cable's *marbrure* and *marmiton* fall in it and stand for February and March. The percentages run *pauvrete* 1½ %, *pavanade* 2 %, *pavot* 3 %; *pavane* lies between 2 % and 3 %.

## 3. The cable

> Carlins coquillage manille paralipse paque palet marbrure paralipse papillaire marmiton paralipse papillon paleron donc cadence paradoxe pantheon auquel faut alacher caniche gemonies carlins de port consumo consulaires et pavane leviathan de coquillage estime leviathan Mars normal.

**French**, with figures not in the lists in square brackets:

Droits importation mois de Janvier 1,000,000 + [paque, about 305,000] + [palet, 31,000–35,000]; mois de Février 1,000,000 + [papillaire, over 100,000]; mois de Mars 1,000,000 + [papillon, under 250,000] + [paleron, 20,000–30,000]; donc déficit [paradoxe, 525,000–975,000] + [pantheon, about 88,000], auquel faut ajouter diminution [gemonies] droits de port, consumo, consulaires et [2 %] timbre de importation. Estime timbre Mars normal.

**English.** Import duties: January 1,000,000 + c. 305,000 + c. 34,000; February 1,000,000 + [over 100,000]; March 1,000,000 + [under 250,000] + [20–30,000]; hence a deficit of [525–975,000] + c. 88,000, to which must be added a [?] fall in port duties, *consumo*, consular fees and the 2 % stamp on imports. I estimate the March stamp as normal.

### Notes on the figures

- **January.** *El Economista Mexicano* of 24 February 1894 (p. 2) printed the import duties collected by the federal customs houses in January 1894 as $1,339,289.95, including an estimate of 11,000 for four customs houses whose returns had not arrived. With *paque* between 260,000 and 340,000 and *palet* between 31,000 and 35,000, only *paque* ≈ 305,000 and *palet* ≈ 34,000 reach that total. If Limantour's figure was not the same as the paper's, *paque* could be a round 300,000.
- **February and March.** The same paper's totals for February ($1,336,620.89) and March ($1,458,651.00) include export and port duties, so they do not fix *papillaire*, *papillon* or *paleron*. Taking out export and port duties at their July–December 1893 average (about 84,000 a month) puts February import duties at about 1.25 million, which fits *papillaire* near the top of its range. March would then be about 1.37 million, above what the cable's figures allow; either export duties were higher in March or Limantour's figure was provisional.
- **The deficit.** It is not measured against the run of 1893-94, whose import duties averaged about 1.33 million a month from July to December 1893 (*El Economista Mexicano*, 24 February 1894, p. 3); against that, the quarter shows little loss. It fits a comparison with the same quarter of 1892-93: January 1893 import duties were at least $1,644,045.45 (*El Economista Mexicano*, 11 February 1893, p. 1), so January alone fell by about 305,000. A deficit of 0.6–0.9 million on the quarter is consistent with that, which puts *paradoxe* most likely between 575,000 and 800,000.
- **The stamp.** The Ley del Timbre of 25 April 1893 set the stamp on import duties at 2 % (tariff no. 45), and it was still in force in 1894. So *pavane* is probably a second entry for "2 %".
- **gemonies** lies between *geline* = promptement and *genal* = proportion. Alphabetical order rules out "proportionnelle"; "prononcée" ("a marked fall") fits, but it is not proven.

## 4. Remarks

The cable gives Noetzlin, in Paris, the first hard figures on the fall in Mexican customs revenue in early 1894, two days after Limantour had pressed him to answer by cable rather than by letter (Libro7.492). The president's message of 1 April 1894 and Limantour's speech in the Chamber in May spoke of the "diminución de los productos de las Aduanas" without monthly figures; the cable supplies them.

Of the 36 words, 12 are in the code lists, 12 are in clear, and 5 more are fixed between neighbours to a single value (the two months, *déficit*, about 88,000 and 2 %): 29 words, or 81%, are read to a single value. Six figures are read to a range and one word is open. The figures could be settled from the Ministry's *Estadística Fiscal* for the third quarter of 1893-94, printed in Mexico in 1894, which was not found online.

## 5. Data

`words.tsv` gives every word with its value, status and evidence. `check.py` prints the counts and tests which pairs of *paque* and *palet* reach the published January total (`python3 check.py`; output in `check_output.txt`). The files are in the data archive of this record and at <https://github.com/markprizmic1-source/preprints>.

## References

1. CEHM-Carso, Colección José Y. Limantour (fondo CDLIV), Copiadores, Ministro I, 3, Libro 7, item 501 (see note 1).
2. CypherSolver, target `noetzlin1907` and research lane `research/hunt_2026-12-21/cehm`, <https://github.com/dbourdeau/cyphersolver>, commit b493608.
3. *El Economista Mexicano* (Mexico City), 11 February 1893, p. 1; 24 February 1894, pp. 2–3; 24 March 1894, p. 2; 21 April 1894, p. 2. Read in the Hemeroteca Nacional Digital de México.
4. Ley del Timbre of 25 April 1893, tariff no. 45, as printed in *Semana Mercantil*, 29 May 1893, p. 5 (Hemeroteca Nacional Digital de México).
5. M. V. Prizmic, "'Télégraphiez': two code cables of José Yves Limantour to Édouard Noetzlin, April 1894", Zenodo, 10.5281/zenodo.25749614.
