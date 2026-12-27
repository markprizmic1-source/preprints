---
title: "\"Расследовали ли вы с этой точки зрения?\": Chicherin's cipher radiogram no. 113 to Litvinov, 17 January 1920, on a Finnish undertaking, read with the column order of dispatch 1586 (CAW-WBH I.301.8.653/1, p. 25 and 653/2, p. 83; CypherSolver catalogue 6214)"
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

On 17 January 1920, at 23:52, the Petrograd radio station sent Maxim Litvinov in Copenhagen a cipher radiogram: radio no. 76, Copenhagen series 146, indicator 66185, Chicherin's dispatch no. 113. Polish radio station no. 6 took it down. Its log survives in two copies in the Central Military Archive in Warsaw (CAW-WBH I.301.8.653): the Wilno teletype relay of 18 January (part 1, PDF p. 25) and the station's own typescript (part 2, PDF p. 83). No reading of it was found, and this paper gives the first, as far as checked.

The cipher is a single columnar transposition of Russian in Latin letters, of the kind used on this route in 1919–1920. The message is 185 letters long, written in rows of 20. The column order is the one CypherSolver recovered for Chicherin's dispatch 1586 of 16 December 1919 (indicator 42300). It is used here unchanged. I found it by testing the 128 orders held in the CypherSolver repository against the transcription: it alone gives Russian.

The text asks Litvinov whether he is sure that no provocation lies behind "the Finns' undertaking", whether it is fully guaranteed that "ours" stand behind it, says that there are suspicions in Moscow, and asks whether he has investigated from that point of view, demanding an immediate reply.

**Of 32 words, 20 are read letter for letter from the intercept (62.5%).** All 32 have a reading. Ten cells were lost in reception, so nine words can never be read in full from this log: the ceiling is 23 words (71.9%). Of the 185 cells, 168 (90.8%) carry a received letter that stands unchanged in the reading. Under the order, the text scores −2.319 on a Russian four-letter model; none of 999 random column orders (best −3.903) and none of 999 letter-shuffled streams (best −3.928) comes near (z = 11.6 and 11.4).

# 1. The copies

Both copies go back to one reception, that of Polish field radio station no. 6.

- **W**, CAW-WBH I.301.8.653/1, PDF p. 25: a Wilno military telegraph form, relay no. 3206 of 18 January at 21:20, addressed to the chief of radiotelegraphy of the General Staff in Warsaw. Typed strips: "ex de ptg nr 76 w 56 17/1 23.52 litwinoff copenhague = number onehundred fortysix sstop 66185 rilt 08", then the groups, then "66185 = 17 navary 1920 no 11.- = tschitscherin = dobrze slychac stop nr 6 stop 18/1 10/30 tel. sierz. Winiarski".
- **T**, CAW-WBH I.301.8.653/2, PDF p. 83: station 6's own typescript of the same reception, ending "66185 = 17. janvary 1920 nr. 113 = tschitscherin +++ … przesłano Hughesem dnia 18/1".

W is the Hughes relay of T's reception: both carry station 6's service note. Their shared errors therefore go back to the station's handwritten log. They differ where two typists read that log: T keeps a group that W drops (*iozev*), and the two disagree on o/e, u/n and j/h in eight groups. T's typewriter prints *o* as a filled dot; those are given as *o* here.

**The opening.** Both copies have "rilt 08" between the indicator and the first five-letter group. It stands where the first sent column should be (10 letters). Its letters r, i, l, t are exactly those that column must give in rows 0, 1, 3 and 4 (*uve**r**eny*, *pr**i**iatiem*, *v**l**polne* → *vpolne*, *ch**t**o*); row 2 needs *a*, and rows 5–9 are lost. I take r, i, l, t as received and the other six cells as unknown.

**The lost group.** W has 34 groups, T 35. With the ten cells of the first column the message needs 37 groups (185 letters), so one group is missing from both. Tried at every boundary, it fits best after *iiied* (score −2.319; the next placements, after *rvopl* and *iaaav*, give −2.475 and −2.521 and break words that read).

`transcription.txt` gives both copies group by group. No image is reproduced here.

# 2. Earlier work

- **The order.** CypherSolver (Dan Bourdeau and contributors) recovered the 20-column order of Chicherin's dispatch 1586 to Litvinov of 16 December 1919 from the ciphertext alone (`targets/chicherin1919no1586`). It is used here unchanged. It is the order *of another message*: dispatch 113 carries a different indicator (66185 against 42300), so the key was reused across indicators.
- **How it was found.** All 128 column orders of width 14 to 45 in the CypherSolver repository (commit 9f16294) were tried on the transcription, allowing one stretch of missing cells. The order of 1586 stood well above all the others. With the two missing stretches placed (section 1), it gives the text below.
- **This message.** CypherSolver lists catalogue 6214 as "open as far as checked". No reading of dispatch 113 was found in any of the following, last checked on 27 December 2026 at 04:41 UTC:
  - CypherSolver (commit 9f16294): catalogue, results, target notes; its issues and pull requests (searched for 6214, 66185, "Litvinov 113", "radio 76 Litvinov", *finnov*, *rassledovali*); the pull requests on the 1920 Copenhagen traffic (#1864, #2153, #2079, #3551) do not include it;
  - aaymeloglu/unsolved-ciphers, OrjanLax345/computational-philology-cryptanalysis, prinz-ai/historical-ciphers and D. Oranchak's misc-crypto-mysteries;
  - the HCPortal AI Decipherment Register (2,184 entries), Zenodo and the web.
- **Other copies.** CAW-WBH I.301.8.653 parts 1 and 2 were read page by page (130 pages each). No other reception or relay of radio no. 76 is in them.
- **Print.** No printed text of the telegram was found. *Dokumenty vneshnei politiki SSSR*, vol. II (1958), which prints Soviet diplomatic documents of 1919–1920, could not be consulted: no digitized copy was found, and its list of documents for January 1920 is unchecked. Lenin's letters of January 1920 to Chicherin (Collected Works) do not mention it. Grajek (HistoCrypt 2020, §4.11) finds no sign that the Polish service read this traffic at the time.

# 3. The cipher

The sender wrote the Russian text, in Latin letters, row by row into a grid of 20 columns, 9 full rows and a tenth row of 5 letters (185 = 20 × 9 + 5). The columns were sent whole, top to bottom, in this order of plain columns (zero-based):

`3 13 9 14 16 10 17 1 4 7 18 6 8 15 5 11 2 12 19 0`

Columns 0–4 hold 10 letters, the others 9. To decipher, the received stream is cut into columns in that order and the columns are put back in their places. `key.json` holds the order and the frame (first column and lost group); `check.py` rebuilds the grid from the two copies.

# 4. Controls

All numbers are recounted by `check.py`. The model is an interpolated letter-four-gram model built from CypherSolver's frozen Russian Wikipedia sample (`targets/stomoniakov1921`) and the readings and decryptions of its ROSSIA, Kopp, Chicherin, SALAMBO and VIOLET targets, transliterated as in the 1920 telegrams. The score is the mean natural-log probability per four-letter window; windows with an unknown letter are skipped. Dispatch 113 is not in the training text.

| Text | Score |
|---|---|
| The order of 1586, lost group after *iiied* | **−2.319** |
| 999 random width-20 orders, same stream | best −3.903, mean −4.486 (sd 0.187) |
| 999 letter-shuffled streams, same order | best −3.928, mean −4.516 (sd 0.192) |

The real text stands 11.6 and 11.4 standard deviations above the two sets of controls; no control reaches it. The controls test the order as a whole; they do not prove any single correction in the reading.

# 5. The text

The deciphered grid, with the letters chosen from W and T (? = no received letter; `check.py` prints it):

```
uverenylivychtozap?e
dpriiatiemfinnovne?k
ryv?etsiaprovokaeiia
vpolneligarantirovan
ochtozaetimstoiatnas
his?opzdesimeiutsiap
odo?ren?iasassledova
lil?vys?lvitechkizre
nii?otv?ttcncmedlenn
ost?p
```

Where the copies differ, the grid shows the copy named in `key.json`; a letter counts as received if it stands in either copy (in row 8, W gives the *o* of *tochki*).

Read, in the telegram's transliteration ([ ] marks a letter supplied or corrected):

> uvereny li vy chto za p[r]edpriiatiem finnov ne [s]kryv[a]etsia provoka[c]iia vpolne li garantirovano chto za etim stoiat nashi s[t]op zdes imeiutsia podo[z]ren[i]ia [r]assledovali l[i] vy s [eto]i tochki zrenii[a] otv[e]tt[e] n[e]medlenno st[o]p

In Russian (punctuation editorial):

> Уверены ли вы, что за предприятием финнов не скрывается провокация? Вполне ли гарантировано, что за этим стоят наши? Стоп. Здесь имеются подозрения. Расследовали ли вы с этой точки зрения? Ответьте немедленно. Стоп.

> "Are you sure that no provocation is hidden behind the Finns' undertaking? Is it fully guaranteed that our people stand behind it? Stop. There are suspicions here. Did you investigate from this point of view? Reply immediately. Stop."

**Count** (`words.tsv`, `check.py`): **32 words, 20 exact (62.5%)**: *uvereny, li, vy, chto, za, finnov, ne, vpolne, li, garantirovano, chto, za, etim, stoiat, nashi, zdes, imeiutsia, vy, s, tochki*. Nine words touch a lost cell; three more need a correction only (*provokaciia, rassledovali, nemedlenno*). Of the 185 cells, 174 have a received letter; 168 of them (90.8% of 185) stand unchanged in the reading, and 6 are corrected.

**The corrections.**

- *provoka[c]iia*: the log has *o*/*e* (W *jeano*, T *heane*) where *c* is needed; *otv[e]tt[e] n[e]medlenno* has *c* for *e* twice (*misic*, *cekan*). The station's log confuses *c* and *e* in both directions, a handwriting slip shared by both copies.
- *[r]assledovali*: the stream gives *sassledovali*. One letter, *s* for *r*, makes *расследовали*, "did you investigate", which the next words require; *s* and *r* are close in Morse (··· / ·−·) and in cursive. The other letters of the group (*misic*) read in their own rows.
- *s [eto]i tochki zrenii[a]*: the stream gives *s ? l v i tochki*. *С этой точки зрения* needs the lost *e* and two changes, *l* for *t* (an uncrossed handwritten *t*) and *v* for *o*. The other letters of both groups (*teilt*, *avtoo*) read in their own rows. This is the least certain word of the reading. The model cannot choose between it and other fillings; the choice rests on the Russian.

**Context.** The telegram names no person. In mid-January 1920 Jussi Railo, at the head of the Red Finns in Sweden, was pressing a "Northern War Plan": Red Finnish, Swedish and Norwegian volunteers to strike at Murmansk through northern Finland, in concert with the Red Army. He sent two aides to Karelia for talks with Red Finns and Bolsheviks, and Edvard Gylling judged the plan unrealistic (Kangaspuro, pp. 3–4, citing RGASPI f. 516, op. 2, d. 15, and Lackman 1991). Moscow's question whether "ours" stand behind "the Finns' undertaking" would fit such a scheme, reported through Litvinov in Scandinavia. This is a conjecture; the telegram itself does not say what the undertaking was.

# 6. Limits

- **One reception.** Both copies go back to station 6's log. Ten cells are lost, and the corrections cannot be confirmed letter by letter without a reception from another station.
- **The order is borrowed.** It is the order of dispatch 1586, applied to a message with another indicator. The controls show that it reads 113; the indicator rule that would predict it is not known.
- **Print unchecked.** *Dokumenty vneshnei politiki SSSR* II was not consulted. If it prints this telegram, this reading is not the first.
- **Context conjectural.** The link to Railo's plan is an inference.

# Data and acknowledgements

Data (`Prizmic_2026_Chicherin_radiogram_113_to_Litvinov_17_January_1920_6214_data_v1.zip`): `transcription.txt` (both copies, group by group), `key.json` (order and frame), `words.tsv`, `check.py` and `check_output.txt`. `python3 check.py` recounts the words and cells; `python3 check.py CS`, with CS a clone of the CypherSolver repository, also places the lost group and runs the controls.

The column order is CypherSolver's order for dispatch 1586 (`targets/chicherin1919no1586`), and the language model is built from CypherSolver's corpus, readings and decryptions; I thank Dan Bourdeau and the CypherSolver contributors. The scans are from the Wojskowe Biuro Historyczne (CAW, Warsaw), as archived by the Internet Archive.

**Sources.** CAW-WBH I.301.8.653, part 1, PDF p. 25 (https://web.archive.org/web/20200703161835id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_1.pdf#page=25) and part 2, PDF p. 83 (https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=83). CypherSolver, https://github.com/dbourdeau/cyphersolver (`targets/chicherin1919no1586`, catalogue 6214). M. Kangaspuro, "The Origins of the Karelian Workers' Commune, 1920–1923", https://conservancy.umn.edu/server/api/core/bitstreams/0f0aad67-c692-4059-9802-38df5b861735/content, pp. 3–4. J. Lackman, *Kommunistien salainen toiminta Tornion laaksossa 1918–1939* (1991). Grajek, "Documents of Polish-Soviet War of 1919–1920 Codebreaking", *HistoCrypt 2020*, https://ecp.ep.liu.se/index.php/histocrypt/article/download/158/114.
