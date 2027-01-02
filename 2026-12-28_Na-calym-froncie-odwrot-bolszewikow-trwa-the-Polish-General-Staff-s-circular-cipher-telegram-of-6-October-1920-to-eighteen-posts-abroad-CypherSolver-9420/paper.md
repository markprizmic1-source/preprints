---
title: "„Na całym froncie odwrót bolszewików trwa”: the Polish General Staff's circular cipher telegram of 6 October 1920 to eighteen posts abroad, read with a known key (CAW-WBH I.301.8.640, part 3; old CypherSolver catalogue 9420)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 2"
---

# Summary

An outgoing cipher telegram of the Polish General Staff, dispatch 45983 (register Sz. No. 45834/II) of 6 October 1920, survives as a typed office copy in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 3, PDF page 51). It went to Paris, London, Rome, Vienna and fourteen other posts abroad. It is in the four-figure staff code *Kod St I*. Craig Vander Galien and later contributors to CypherSolver rebuilt the code's table (target `kodst1920`). The telegram is sent in five-figure groups; the code units are recovered by dropping the indicator and cutting the rest into fours (target `kodst1920b`). Read with the published table, with values from earlier papers and with some new values, it gives the General Staff's news for its posts abroad in the last week of the war:

* the Bolshevik retreat goes on along the whole front; at Orany the Lithuanians <..> our <..>;
* on the proposal of the League of Nations commission, hostilities on the Lithuanian front, from the Prussian border to <..>liszki ([Kiemieliszki]?), have been ordered to stop;
* at the Riga conference, with agreement reached on the main points, an armistice <..> until <..> October;
* the military attachés are to stop recruiting volunteer units for the Polish army, since the present [situation] removes the need.

Of 125 code units, 90 (72.0%) have a value of grade A or B in the published key. With values published earlier, 106 (84.8%) are read; with the new values, 114 (91.2%). Eleven are open and none is counted as a conjecture. By whole words, 57 of 68 (83.8%) are read.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks listed below did not cover that site. By the dates he gave to CypherSolver (`research/ww1ciphers_lasry_2026-12-30/requests.md`), his readings of the following went online on 28 December 2026 at 14:03 UTC, before they appeared here; **the first published readings are therefore his**: 9420: /m/1545. The source of each value used here is named in the values file.

**Status.** This is not a first decipherment of the code. As far as checked, no reading of this telegram was found. The checks covered CypherSolver's files to commit e4a8eb43 (28 December 2026, 22:16 UTC), its issues and pull requests, a GitHub-wide code search for the opening groups and the register numbers, Zenodo and web searches. CypherSolver lists the sheet as a hold, "needs transcription" (`research/audit_2026-12-13_kodst/holds.tsv`). Its sweep of 13 December describes it by its opening groups with "no interlinear decipherment or associated reading identified" (`research/sweep_2026-12-13_octoberposts/README.md`). The printed collection *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III (1964), the published documents of the Riga peace talks and the Piłsudski Institute's fonds 701 have **not** been searched, so no priority is claimed.

# The document

| Cat. | Dispatch | Register | Date | To | Part, PDF p. | Units |
|---|---|---|---|---|---:|---:|
| 9420 | 45983 | 45834/II | 6 Oct 1920 | Paris, London, Rome, Vienna and 14 other posts | 3, 51 | 125 |

The catalogue number is an old one: CypherSolver withdrew the entry from its open count on 13 December 2026. The sheet was read from contrast-enhanced crops of the WBH scan and checked group by group against an independent machine reading (tesseract); every disagreement was settled on the image. One group is struck out on the sheet before *65617*; it is left out, as the office left it out.

# Method

On each sheet the ten digits of the code are replaced by a permutation (Vander Galien's model). All 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The acceptance rule is a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded and their grade A/B hits counted.

| Text | Digit order | Margin | Above best shuffle | Key A/B hits | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9420 | 3718945062 | 190.1 | 288.2 | 90 | 32 (0/2000) |

**Counting.** A unit is counted as read in three cases:

* *Key*: its key value is grade A or B.
* *Others*: its value was published earlier and fits here. These are key values of grade C accepted in earlier papers, and values from the author's companion papers on other telegrams of this code; each source is named in `values.tsv`.
* *New*: the value is new and at least two independent places support it.

Conjectures and open units are not counted. Separators count as units but not as words. A word counts by its weakest unit.

| Text | Units | Key | Others | New | **Read** | **%** | Conj. | Open | Words read | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9420 | 125 | 90 | 16 | 8 | **114** | **91.2** | 0 | 11 | 57/68 | 83.8 |

**New values** (evidence in `values.tsv`): *Lig-* (7981; *komisji Ligi Narodów* here and in three other sheets of the same file), *winn-* (7091; *attachés wojskowi winni*), *zan* (1388; *zan-ie-cha-ć*, a key value of grade C), *wy* (2108) and *klucz* (3706; *wy-klucz-a*), *-sk-* (5967; *li-te-w-sk-im*), *-anie* (9677; *wstrzym-anie*) and *-ono* (5641; first proposed in the author's parallel work on sheet 9376, *zarządz-ono*).

The place name after *do* (units 56–62, <..> <..>-li-sze-k) is not counted as a read word: its first units are open. *Kiemieliszki*, on the Wilno front, is a conjecture.

# The text

[ ] = conjecture, not counted; <..> = unread unit; ( ) = ending supplied.

**9420** (6 October 1920, circular to the posts abroad).
Na całym froncie odwrót bolszewików trwa. Pod Oranami Litwini <..> <..>owali nasze <..>. Zgodnie z wnioskiem <..> komisji Ligi Narodów nakazano wstrzymanie kroków wojennych na froncie litewskim – od granicy pruskiej do <..> <..>liszek. Na konferencji w Rydze <..>ono: wobec osiągniętego <..> porozumienia w <..>ch zasadniczych, <..> rozejm do dnia <..> października. Attachés wojskowi winni zaniechać akcji formowania oddziałów ochotniczych dla armji polskiej, gdyż naogół obecna [sytuacja] wyklucza tę potrzebę.

*Along the whole front the Bolshevik retreat goes on. At Orany the Lithuanians <..> our <..>. In accordance with the proposal of the <..> commission of the League of Nations, hostilities have been ordered to stop on the Lithuanian front, from the Prussian border to <..>liszki. At the conference in Riga it was <..>: as agreement has been reached on the main <points>, <..> an armistice until <..> October. The military attachés are to stop recruiting volunteer units for the Polish army, since the present [situation] in general removes the need.*

The League of Nations' military control commission was at work on the Polish–Lithuanian front in early October 1920. In Riga the preliminary peace and armistice were signed on 12 October, and the armistice came into force on 18 October. This circular of 6 October reports the agreement on the main points, with the date left in the unread unit 8210; it may be a number, but its value is not settled here. The last sentence ends the recruiting of volunteers through the posts abroad. A circular of 12 October in the author's companion paper (9419, „Militpologne”) stops visas for Russian volunteers.

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 3: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later).
* Values from the author's companion papers of 28 December 2026 on other telegrams of the code (markprizmic1-source/preprints; Zenodo, including 10.5281/zenodo.25730215 and 10.5281/zenodo.25731557), each named in `values.tsv`.

# Data

The data files are `telegrams.txt` (transcription with the digit order and word divisions), `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives the order with CypherSolver's `fit.py` and recounts every number in this paper.
