---
title: "“Télégraphiez”: two code cables of José Yves Limantour to Édouard Noetzlin, April 1894 (CEHM-Carso, CDLIV.Copiadores.Ministro-I.3.Libro7.492 and .584)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

The ministerial letter books of José Yves Limantour, Mexican Secretary of Finance, are kept in the Colección Limantour of the Centro de Estudios de Historia de México (CEHM-Carso). Volume 7 of the first series of his copybooks holds copies of cables sent in April 1894 to Édouard Noetzlin, the Paris banker with whom he corresponded on government finance. Two of them, of 7 and 14 April 1894, are read here with the Noetzlin code held by the CypherSolver project, whose lists were recovered by B. Dudout and others from cables of 1904–1908. The code is one-part: code words and meanings stand in the same alphabetical order, so a code word missing from the lists can be placed between its neighbours. The cable of 14 April reads in full: "Reçu dépêche. Répondrai télégraphiquement dans quelques jours." The cable of 7 April reads: "Attendre lettre fait perdre temps, vu que [about the end of May] faudra savoir à quoi s'en tenir. Télégraphiez." Of its ten code words, six are in the lists and four are fixed between their neighbours; one of these, a date, is known only to lie between 16 May and June.

## 1. Source and prior work

The cables are CEHM-Carso, CDLIV.Copiadores.Ministro-I.3.Libro7, items 492 (dated 7 April 1894) and 584 (14 April 1894), copied in the letter book under the heading "Noetzlin. Paris." and marked "Pase".[^1] They were read from the archive's page images. A second transcription of every code word was made blind, from the same images, by a reader who had not seen the code or the readings; the two agree in every word. No images are reproduced here.

[^1]: <https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/Copiadores/Ministro-I/3/Libro7/492/CDLIV.Copiadores.Ministro-I.3.Libro7.492.0001.jpg>, and the same address with 584.

The code is CypherSolver's target `noetzlin1907`.[^2] The project's research lane `research/hunt_2026-12-21/cehm` (`held.json`) lists both items as readable with that code, without a reading. Searches made on 29 December 2026 found no reading of either cable: the CypherSolver repository, catalogue, issues and pull requests (the catalogue lists other Limantour–Noetzlin cables, of 1900–1908); Zenodo; the AI Decipherment Register; and the web. "First full published reading" below means first as far as these searches go.

[^2]: <https://github.com/dbourdeau/cyphersolver>, commit b493608 (29 December 2026), files `key_1908.tsv` and `lists_1908_raw.tsv`.

## 2. The code

The lists of 1904–1908 give a value for most code words of these cables. Where a code word is not listed, its place in the alphabet fixes its meaning between those of its listed neighbours, because the meanings run in the same order. Dates and months form their own run inside the alphabet (*manille* = mois de Janvier, *matereau* = 16 Mai, *meloplaste* = le mois de Juin), and the words between them that are written in clear do not break it. Verb forms pair with verb forms (*alacher* = ajouter, *alacherai* = ajouterai), which gives *satinerai* from the listed *satiner* = répondre télégraphiquement.

The lists date from ten years after these cables. That the 1894 cables read with them, word after word, shows that the code did not change in its essentials.

## 3. The cables

### 3.1 Libro7.584, 14 April 1894

> Goguenard satinerai dans giboyeurs democrites.

**French.** Reçu dépêche. Répondrai télégraphiquement dans quelques jours.

**English.** Received your cable. I shall reply by telegraph in a few days.

Four code words, all in the lists (*satinerai* through *satiner*); *dans* is in clear.

### 3.2 Libro7.492, 7 April 1894

> Appiecer docteur fait piloter laiteux major maxillaire faudra savoir girondin homelie traire oisellerie.

**French.** Attendre lettre fait perdre temps, vu que [vers la fin de Mai] faudra savoir à quoi s'en tenir. Télégraphiez.

**English.** Waiting for a letter loses time, since by [about the end of May] we shall have to know where we stand. Telegraph.

Ten code words and three in clear (*fait*, *faudra*, *savoir*). Six code words are in the lists: *appiecer* = attendre, *docteur* = lettre, *piloter* = perdre, *laiteux* = temps, *major* = vu que, *traire* = tenir (listed as *trair*). Four are fixed by their neighbours:

- *girondin* lies between *girofle* = quinzaine and *girouette* = quoique, so "quoi".
- *homelie* lies in the run of "se" entries (*homard*, *hommard* = se; *homographe* = ne se), so "s'en".
- *oisellerie* lies between *oiselier* = télégraphier ce qui se passe and *oisillon* = télégraphiez si pouvez, so "télégraphiez", alone or with a short complement.
- *maxillaire* lies in the run of dates between *matereau* = 16 Mai and *meloplaste* = le mois de Juin. Its distance from each suggests the end of May or 1 June; the exact day is open.

The three middle words give the set phrase *savoir à quoi s'en tenir*, "to know where one stands", which confirms them together.

## 4. Remarks

The subject of the exchange is not named in these two cables. The first asks Noetzlin to answer by cable rather than by letter, since a decision is needed by about the end of May; the second, a week later, acknowledges a cable and promises an answer in a few days. A third cable in the same book (Libro7.501, 9 April 1894) gives monthly import-duty receipts for January to March 1894. Its words read, but most of its figures can only be placed between neighbouring values in the lists, so it is left for a later version, once the monthly receipts of that quarter can be checked in the *Estadística Fiscal* of 1894.

Of the 23 words of the two cables, 19 are in the lists or in clear, and 4 are fixed between neighbours; 22 are read to a single value and one, a date, to a range of about two weeks.

## 5. Data

`words.tsv` gives every word with its value, status and evidence. `check.py` prints the counts (`python3 check.py`; output in `check_output.txt`). The files are in the data archive of this record and at <https://github.com/markprizmic1-source/preprints>.

## References

1. CEHM-Carso, Colección José Y. Limantour (fondo CDLIV), Copiadores, Ministro I, 3, Libro 7, items 492 and 584 (see note 1).
2. CypherSolver, target `noetzlin1907` (B. Dudout and others) and research lane `research/hunt_2026-12-21/cehm`, <https://github.com/dbourdeau/cyphersolver>, commit b493608.
