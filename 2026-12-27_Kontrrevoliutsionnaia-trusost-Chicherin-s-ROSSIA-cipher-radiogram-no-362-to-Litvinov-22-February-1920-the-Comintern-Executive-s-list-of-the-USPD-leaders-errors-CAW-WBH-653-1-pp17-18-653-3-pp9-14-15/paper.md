---
title: "\"Контрреволюционная трусость\": Chicherin's ROSSIA cipher radiogram no. 362 to Litvinov, intercepted 22 February 1920, relaying the Comintern Executive's list of the USPD leaders' errors. A first decipherment from three Polish receptions (CAW-WBH I.301.8.653/1, pp. 17–18, and 653/3, pp. 9, 14–15; CypherSolver catalogue 6220)"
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

On 22 February 1920 Polish radio intelligence took down a cipher radiogram from Moscow to Maxim Litvinov in Copenhagen: Chicherin's dispatch no. 362, Copenhagen series 248, indicator *ROSSIA 16875*. Three Polish stations received it, and all three copies survive in the Central Military Archive in Warsaw (CAW-WBH I.301.8.653): the Lwów fixed station (part 1, PDF pp. 17–18), field station no. 10 (part 3, pp. 14–15) and Kraków (part 3, p. 9). It has not been read before. This paper gives the first decipherment.

The telegram relays, in shortened form, the passage of the Comintern Executive's open letter of 5 February 1920 to the German workers, the KPD and the USPD that lists, point by point, the errors of the USPD leaders, "wavering between open social-treachery and communism". It runs from the end of that sentence through the seventh point and ends "[продолжение] следует" ("to be continued"). Dispatches 364 and 366 carry the rest of the letter.

The cipher is ROSSIA, a single columnar transposition of Russian in Latin letters. The indicator gives key 16 and a grid of 875 = 25 × 35 cells. The column order is the key-16 order of the CypherSolver rossia1920 edition (dispatch no. 6608), used unchanged. The three copies are collated letter by letter, and the received stream is placed in the grid with four reception events: one letter too many and three letters lost.

**Of 117 words, 84 (71.8%) are read from the copies:** 69 stand letter for letter in the collated text, and in 15 more every wrong letter is written correctly in at least one copy. Adding words whose wrong letters are look-alikes in the copies, or alternatives found by a blind re-reading, gives 96 (82.1%). Most remaining errors are identical in all three copies, so they were already in the transmitted text; they are mostly misread handwriting, not Morse slips. Counting slips that are common in other ROSSIA telegrams gives 102 (87.2%). Two words are unread. Of the 875 cells, 786 (89.8%) agree with the reading.

# 1. The copies

All three copies take the same broadcast: 209 groups, indicator 16875 spelled out at both ends, dispatch no. 362 at the foot.

- **L, Lwów fixed station**, I.301.8.653, part 1, PDF pp. 17–18: pencil, radio no. 1415, 209 groups, 22 February 1920, 06:20. `transcription_L.txt`. Jozef Krajčovič posted an independent transcription of this copy (CypherSolver issue #3551, CC BY 4.0); mine was collated with his, and they differ in 62 groups, almost all g/q and u/n.
- **S10, field station no. 10**, part 3, PDF pp. 14–15: ink on a ruled grid, no. 1428, 209 groups, 22 February, 16:20. The cleanest copy. `transcription_S10.txt`.
- **K, Kraków station**, part 3, PDF p. 9: pencil, Rad. 136, no. 209, 22 February, 21:40. It has gaps, which the operator marks with dashes. `transcription_K.txt`.

S10 and K were each read a second time, blind; the two readings agree on 90.7% and 93.1% of letters (`transcription_*_second.txt`). No image is reproduced here.

**Collation.** The S10 and K copies are aligned to L letter by letter (Needleman–Wunsch), and each position takes the majority letter. The result has 873 letters. It replaces 18 Lwów letters, and adds 5 letters that S10 and K both have and L lacks (among them the group *oltem*). That loss in L is why the key-16 order did not read the Lwów copy alone.

# 2. Earlier work

- **The cipher and the order.** CypherSolver (Dan Bourdeau and contributors) edits 31 ROSSIA telegrams from Moscow to Litvinov of February–May 1920 (`targets/rossia1920`), with their column orders in `keys.json`. The key-16 order of width 25 recorded there for dispatch 6608 is used here unchanged. It is not found here; the indicator names the same key.
- **This message.** CypherSolver's catalogue lists 6220 as open. In issue #3551 J. Krajčovič reported that the key-16 order does not read the Lwów copy, even with column shifts of up to ±12. No reading of no. 362 was found in any of the following (27 December 2026, last at 05:12 UTC):
  - CypherSolver (commit 9f16294): its files, issues and pull requests;
  - D. Oranchak's misc-crypto-mysteries, prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, OrjanLax345/computational-philology-cryptanalysis, NoAutopilot/cipher-lab, KubaFracek's lab, JOPPA5/hcsolve and y22t19053's repository;
  - the HCPortal AI Decipherment Register (2,184 entries), Zenodo (by topic and by solver name), GitHub code search and the web.
- **Neighbouring dispatches.** No. 364 (catalogue 6279, series 249, 653/3 p. 11) is decoded in CypherSolver's `targets/chicherin1920no364` and carries the following points of the same letter. No. 366 (catalogue 6280, series 250) carries the end; I published its decipherment earlier the same day (doi:10.5281/zenodo.25675575). No. 361 (catalogue 6278, series 247, 653/3 p. 8) probably carries the part before; it is not read.
- **Print.** The letter is printed in German in *Die Kommunistische Internationale* no. 9 (1920), with English extracts in J. Degras, *The Communist International 1919–1943: Documents*, vol. 1 (1956), pp. 74–80. Degras's extract has the sentence on the USPD leaders' "constant vacillation between the open social-treachery of the Noske type" and "the policy of the revolutionary proletariat, i.e. of communism", and the first three points (majority, terror, civil war; pp. 76–77). These agree with the telegram. Points 4–7 were not checked against the print. The Russian original was not found. The telegram's Russian wording and its cipher are not in print.

# 3. Order and frame

ROSSIA writes the text row by row into 25 columns and sends it column by column in the order of the key. Here each transmitted block of 35 letters is one plain column: block *k* is plain column *order[k]*.

The collated stream has 873 letters for 875 cells. The **frame** (`key.json`) states where each block starts in the stream:

- Blocks 0–7 start where they should.
- **One letter too many** in block 8, at row 12. From there the stream is read one letter later. The surplus letter (stream position 292, *a*) is not used.
- **Two letters lost** in block 13, at rows 29–30.
- **One letter lost** in block 23, at row 34.

Every received letter is used at most once. The three lost cells are left as unknown ("?") and are never counted as read.

**How the frame was found.** A first fit allowed each block a bounded shift (±10) with at most one change point, and searched under a Russian letter model. Run from scratch, it gives the real order a score far above shuffled streams and random column orders at the same effort (section 4, table 2). That fit left change points in the last rows, rows 30–34, where the model has little to go on, and it read some stream letters twice. The final frame removes those double readings: each letter that had been skipped goes back to the cell next to it. In two places this puts the expected letter in place: the *j* of продолжение in block 9, and *q i h* in blocks 20–21, which complete *agitacii* (written with *q*) and *krupnyh*. These end-row changes were made with the reading in hand. A refit of the whole frame towards the reading moves 766 → 777 letters into agreement. The same refit towards three misaligned copies of the reading moves none (51 → 51, 61 → 61, 45 → 45).

# 4. Controls

All numbers in this section are recounted by `check.py`, except table 2, which comes from `fit/run_controls.sh`. The model is a letter four-gram model (27 symbols) built by `mklm.py` from CypherSolver's Russian Wikipedia corpus (`targets/stomoniakov1921`), transliterated as in the telegrams, plus the rossia1920 decryptions. Scores are mean natural-log probabilities per window.

**Table 1. The order and frame against random alternatives** (`check.py`)

| Text | Score |
|---|---|
| Order of 6608 and the frame | **−3.092** |
| Same order, no frame | −4.863 |
| 999 random column orders, same frame | best −4.792, mean −5.045 (sd 0.081); z = 24.0 |
| 999 shuffled streams, same order and frame | best −4.875, mean −5.078 (sd 0.071); z = 27.8 |

Table 1 fixes the frame, which was fitted with this order, so it does not test the fitting. Table 2 does.

**Table 2. Blind refit from the bare stream** (`fit/refit_controls.txt`; same fitter and effort for every row: 4 restarts × 3,000,000 steps, offsets ±10, change penalty 0.002)

| Stream and order | Fitted score (with penalty) | Raw score | Change units |
|---|---|---|---|
| Real stream, order of 6608 | **−3.027** | **−2.963** | 32 |
| 5 shuffled streams, order of 6608 | best −3.891 | best −3.641 | 108–157 |
| Real stream, 10 random orders | best −3.878 | best −3.594 | 109–179 |

From the bare stream, the fitter finds a frame for the real order that scores far above anything it can find for shuffled letters or for wrong orders, and it needs about a quarter as many changes.

**The wrong letters.** The 69 wrong letters in words that have a reading behave like copying errors:

- 37 of them fall in the look-alike pairs. Shuffling the wrong letters against the expected ones gives 6.4 on average, and never more than 17 in 10,000 tries. The pairs come from where two independent readings of the same copies disagree (g/q, n/u, o/v, c/e, …; `key.json`).
- 32 wrong letters are identical in every copy, so they were in the transmitted text. 13 of these are look-alike pairs, against 2.4 by chance (maximum 9 in 10,000).
- They are not Morse slips. 18 differ by one dot or dash, against 16.4 by chance (p ≈ 0.37).

So the shared errors were made before transmission, most likely when the Moscow operator keyed from a handwritten cipher sheet.

**The ROSSIA tier.** Corrections that other readers made in 108 other ROSSIA and Chicherin telegrams (CypherSolver `targets/*/alignment.tsv`, received against read text: 2,184 letter substitutions; `rossia_sub_pairs.json`) give an independent list of common slips. The commonest are c/e, e/o, m/n, n/u, a/o, o/v, e/i and h/s. The threshold, at least 20 occurrences, was fixed before counting and gives 22 pairs. They add 6 words. 2,000 random sets of 22 pairs add 0.78 words on average and never more than 4.

# 5. The text

Read, in the telegram's transliteration (*q* = ь, *c* = ц/ч, *j* = ж; [ ] marks letters corrected from the copies; ⟨ ⟩ an unread stretch, as received; word division editorial):

> kolebliusc[ih]sia mejdu otkryty[m] so[ci]alp[r]edatel[q]stvom i kommunizmom stop pe[r]voe os[h]ibka tr[e]bovatq [c]toby revoliucionnyi avan[g]ard pred[v]aritelqno priobrel bolqshinstvo naroda p[r]i suscestvovanii naemnogo rabstva vtoroe oshibka voobrajatq [c]to sop[r]oti[v]le[n]ie eksploatatorov mojet b[y]tq podavl[e]n[o] b[e]z ⟨mascliai⟩ terrora tretie oshibka oplakivatq [g]rajdanskuiu voinu protiv eksploatator[ov] kotoraia vytekaet neiz[be]j[n]o iz [p]olitiki verhov [c]etvert[o]e oshibka skryvatq [c]to diktatura proletariata ozn[a]caet razbitq vdrebezgi vesq gosudarstvennyi burjuaznyi apparat piatoe lishq slep[y]e ne vidiat n[e]izbejnosti kriz[i]sa i razruhi preodoletq kotory[e] my doljny revoliucionnymi me[r]ami stop pugatq je eiu est[q] kon[t]r[r]evoliu[c]ionn[a]ia tr[us]ostq shestoe vrednyi [pr]edra[s]sudok podd[e]rjivatq burjuaz[n]u[i]u lojq svobody pe[c]ati ne raziasniatq neobhodimostq ekspropria[c]ii tipog[r]afii [i] buma[g]i to je o svobode sobr[a]n[i]i i sovesti s[e]dqmoe u nezavisi[m]cev [ne]t a[g]itacii za n[e]medlen[n]y[e] re[v]oliu[c]ion[n]ye mery zahvat kru[pn]yh imenii ⟨progoljc?e⟩ sledue

In Russian (punctuation and capitals editorial):

> … колеблющихся между открытым социал-предательством и коммунизмом. Первое: ошибка требовать, чтобы революционный авангард предварительно приобрел большинство народа при существовании наемного рабства. Второе: ошибка воображать, что сопротивление эксплоататоров может быть подавлено без [массового?] террора. Третье: ошибка оплакивать гражданскую войну против эксплоататоров, которая вытекает неизбежно из политики верхов. Четвертое: ошибка скрывать, что диктатура пролетариата означает разбить вдребезги весь государственный буржуазный аппарат. Пятое: лишь слепые не видят неизбежности кризиса и разрухи, преодолеть которые мы должны революционными мерами; пугать же ею есть контрреволюционная трусость. Шестое: вредный предрассудок — поддерживать буржуазную ложь свободы печати и не разъяснять необходимость экспроприации типографий и бумаги; то же о свободе собраний и совести. Седьмое: у независимцев нет агитации за немедленные революционные меры: захват крупных имений. [Продолжение] следуе[т].

> "… [the leaders,] wavering between open social-treachery and communism. First: the error of demanding that the revolutionary vanguard first win a majority of the people while wage slavery still exists. Second: the error of imagining that the exploiters' resistance can be crushed without [mass?] terror. Third: the error of lamenting the civil war against the exploiters, which follows inevitably from the policy of those at the top. Fourth: the error of hiding that the dictatorship of the proletariat means smashing the whole bourgeois state apparatus to pieces. Fifth: only the blind do not see that crisis and ruin are inevitable; we must overcome them by revolutionary measures, and to frighten [people] with it is counter-revolutionary cowardice. Sixth: the harmful prejudice of upholding the bourgeois lie of freedom of the press and of not explaining the need to expropriate the printing works and the paper; likewise for freedom of assembly and of conscience. Seventh: the Independents carry on no agitation for immediate revolutionary measures: seizure of the large estates. To be continued."

**Spelling.** *eksploatatorov* is the period spelling эксплоататоров. Ushakov's dictionary (1935–40) still refers эксплуататор to эксплоататор. *sledue* is not a slip: the encipherer cut the last letter to fill the grid, as in rossia1920 dispatch 9488, which ends "prodoljeuie sledue".

**Count** (`words.tsv`, `check.py`; 117 words):

| Tier | Words | Cumulative |
|---|---|---|
| Literal: the collated text has every letter | 69 | 69 (59.0%) |
| Attested: every wrong letter stands in at least one copy | 15 | **84 (71.8%)** |
| Look-alike: a copy has a letter that readers confuse with the expected one | 11 | 95 (81.2%) |
| Re-read: a blind re-reading of the copy names the expected letter as an alternative (*merami*) | 1 | 96 (82.1%) |
| ROSSIA slip: the wrong letter is a common slip in other ROSSIA telegrams | 6 | **102 (87.2%)** |
| Restored: needs a correction with no support | 13 | |
| Unread | 2 | |

Two blind targeted re-readings checked every remaining shared error in all three copies (`rereads_1.tsv`, `rereads_2.tsv`; 84 letter readings). They found the expected letter as an alternative reading in S10 for *merami* and *net* (*net* is already counted as a look-alike), and as Kraków's best reading in *imenii* (now literal under the final frame). Everywhere else the error stands in all three copies.

# 6. Limits

- **The shared errors.** 32 wrong letters are the same in every copy. No Polish reception can confirm them; a reception from outside Poland might.
- **The frame's last rows were set with the reading in hand.** The misaligned-crib refits and the one-use rule support them. On the language model alone, an earlier frame scores better (−3.004 against −3.092), but it reads 14 stream letters twice.
- **The ROSSIA tier is a judgement about the sender, not a reading of the copies.** The strict figure is 71.8%.
- **Points 4–7 were not checked against the printed letter.** The bracketed word *массового* and the end of point 5 rest on the letters and on the sense.

# Data and acknowledgements

Data (`Prizmic_2026_Chicherin_ROSSIA_radiogram_362_22_February_1920_6220_data_v1.zip`):

- the three transcriptions, and the second readings of S10 and K;
- `key.json` (order, frame, look-alike pairs, re-read decisions, ROSSIA threshold) and `words.tsv`;
- `rossia_sub_pairs.json`, `rereads_1.tsv` and `rereads_2.tsv`;
- `check.py` and `check_output.txt`, `mklm.py`;
- `fit/` (the fitter, its control script and output).

`mklm.py` and the language-model controls need a clone of the CypherSolver repository.

The column order is the CypherSolver rossia1920 edition's key-16 order, and the model corpus and the ROSSIA slip list come from CypherSolver's readings; I thank Dan Bourdeau and the CypherSolver contributors. I thank Jozef Krajčovič for his transcription of the Lwów copy (CC BY 4.0). The scans are from the Wojskowe Biuro Historyczne (CAW, Warsaw), as archived by the Internet Archive.

**Sources.**

- CAW-WBH I.301.8.653, part 1, PDF pp. 17–18: https://web.archive.org/web/20200703161835id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_1.pdf#page=17
- Part 3, PDF pp. 9, 14–15: https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=9
- CypherSolver, https://github.com/dbourdeau/cyphersolver (`targets/rossia1920`, `targets/chicherin1920no364`, issue #3551, catalogue 6220).
- *Die Kommunistische Internationale* 9 (1920).
- J. Degras (ed.), *The Communist International 1919–1943: Documents*, vol. 1 (London, 1956), pp. 74–80.
- M. V. Prizmic, "Решение Лейпцигского съезда" (no. 366), Zenodo, doi:10.5281/zenodo.25675575.
- D. N. Ushakov (ed.), *Толковый словарь русского языка* (1935–40), s.v. эксплуататор.
