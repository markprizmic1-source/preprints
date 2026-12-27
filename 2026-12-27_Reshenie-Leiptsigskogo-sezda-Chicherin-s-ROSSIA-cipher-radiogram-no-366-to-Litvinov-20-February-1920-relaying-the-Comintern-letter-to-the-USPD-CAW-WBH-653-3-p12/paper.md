---
title: "\"Решение Лейпцигского съезда\": Chicherin's ROSSIA cipher radiogram no. 366 to Litvinov, 20 February 1920, relaying the end of the Comintern Executive's letter to the USPD. A first decipherment (CAW-WBH I.301.8.653/3, p. 12; CypherSolver catalogue 6280)"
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

On 20 February 1920 the People's Commissariat for Foreign Affairs in Moscow sent Maxim Litvinov in Copenhagen a cipher radiogram numbered 366, signed by Chicherin. Polish radio intelligence took it down, and its only known copy is in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.653, part 3, PDF p. 12). It has not been read before. This paper gives the first decipherment.

The telegram relays, in shortened form, the end of the Comintern Executive's letter of 5 February 1920 to the German Independent Social Democrats (USPD) on their Leipzig congress. It continues dispatch no. 364, which CypherSolver has decoded (`targets/chicherin1920no364`). The letter itself was printed in 1920 in German, and later in French and English. The telegram is the version sent by wire to Litvinov, in the commissariat's own Russian wording.

The cipher is ROSSIA, a single columnar transposition of Russian in Latin letters. The closing indicator, *sem piat dva deviat* (7529), gives key 7 and a grid of 529 = 23 × 23 cells. The column order is the key-7 order already recovered by the CypherSolver rossia1920 edition from dispatch 279 of 13 February 1920. It was not found here: it is taken from there because the indicator names the same key.

**Of 76 words, 36 are read letter for letter from the intercept (47.4%).** The other 40 are read with corrections: the operator who took the message by ear misheard letters, so most words carry one or two wrong letters. No word is left unread. 88.4% of the received letters stand unchanged in the reading. Under the order, the text scores −1.030 on a Russian four-letter model. None of 999 random column orders (best −1.629) and none of 999 letter-shuffled streams (best −1.650) comes near. When the frame is refitted blind for each order, the real order (−1.404) still beats all 40 random orders (best −1.557; section 4).

# 1. The copy

The radiogram fills PDF p. 12 of the Warsaw file, a pencil sheet of field radio station no. 10 (L.dz. 51/N, 22 February 1920).

- **Heading:** "Ze st. msk do oxe", radio no. 1418, 135 words, handed in 22 February at 15:15. Address: "representative of russian governement Litvinoff Copenhagen extremely urgent". Series "number two hundred fifty". Indicator "rossia vosem piat deviat".
- **Body:** 107 cipher groups in eight ruled columns: 13 full rows of eight and three groups in a fourteenth row.
- **Closing:** "sem piat dva deviat stop february twenti 1920 nr 366 tchitcherin = pleasse".

The opening indicator is garbled (*vosem piat deviat*, three numerals). The closing one, *sem piat dva deviat*, has the form of a ROSSIA indicator: key 7 and 529 cells. The 107 groups hold 538 signs. Two groups have six letters (r3c2 *zeluvs*, r10c2 *uhbseo*; r7c2 *giusce* has six strokes as well). Four signs could not be read (`?`).

**Transcription.** `transcription.txt` gives the groups row by row. The scan was read twice, independently, and the two readings were collated letter by letter. The second reading found the last group of row 14, *ulest*, missed in the first, and confirmed *vvsog* (r1c8) and the two six-letter groups. Where the two readings differ on a stroke this clerk writes in two ways (m, n and u; c and e; r and z), the reading that gives Russian under the order was taken. Two letters of r11c3 come from the second reading (*eivme* for *eivnc*). No image is reproduced here.

# 2. Earlier work

- **The cipher and the order.** CypherSolver (Dan Bourdeau and contributors) edits 31 ROSSIA telegrams from Moscow to Litvinov of February to May 1920 (`targets/rossia1920`), with their column orders in `keys.json`. Dispatch 279 of 13 February (catalogue 6243) has the indicator ROSSIA 7805: key 7, 805 cells. Its order, of width 23, is the one used here, unchanged. The orders recur between telegrams with the same key number, as the edition notes, so I tried it first.
- **The previous part.** Dispatch 364 (catalogue 6279, radio 1417, series 249, 653/3 p. 11, indicator 9870) is decoded in CypherSolver's `targets/chicherin1920no364` with a key-9 order (38 of 120 words exact there). Its text ends "[считает] желательным | продолжение следует" ("[considers it] desirable | to be continued"). No. 366 opens with "вступить в переговоры" ("to enter into negotiations"). The two join without a gap. (CypherSolver's `catalogue.json` still lists 6279 as open.)
- **This message.** CypherSolver lists catalogue 6280 as open: the ROSSIA digits differ between head and foot, and no reading was found. No reading of no. 366 was found in any of the following (27 December 2026, last at 03:59 UTC):
  - CypherSolver (commit 9f16294): its files, issues and pull requests;
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, OrjanLax345/computational-philology-cryptanalysis and D. Oranchak's misc-crypto-mysteries;
  - the HCPortal AI Decipherment Register (2,184 entries), Zenodo, GitHub code search and the web.
- **Second copy.** None was found. Pages 9, 11 and 13–15 of the same part carry the neighbouring traffic: series 248 (no. 362), radio 1417 (no. 364) and radio 1419, which also bears series 250 but has another text. CypherSolver's survey of part 3 and its record index list no other copy of radio 1418.
- **Print.** The letter that the telegram relays is printed. In German it is "An alle Arbeiter Deutschlands, an die Reichszentrale der KPD und an den Parteivorstand der USPD … anläßlich des Beschlusses des Leipziger Kongresses", Moscow, 5 February 1920, signed Zinoviev (*Die Kommunistische Internationale*, no. 9, 1920). English extracts are in J. Degras, *The Communist International 1919–1943: Documents*, vol. 1 (1956), pp. 74–80. A French text is in *Bulletin communiste*, no. 10 (20 May 1920). The Russian original was not found. The content of no. 366 is therefore known from print. The telegram, its cipher and its Russian wording are not.

# 3. The frame

ROSSIA writes the Russian text, in Latin letters, row by row into a grid of 23 columns and sends it column by column in the order of the key. Here the grid is 23 × 23. To decipher, the received stream is cut into 23 columns of 23 letters and the columns are put back in their places.

The received stream does not fit the grid as it stands: it has 538 signs for 529 cells, and some letters were lost or added in reception. The **frame** (`key.json`) states how each cell takes its letter from the stream:

- **One letter lost** in row 1, groups 4–5. An unknown letter is inserted before stream letter 18.
- **Six letters too many** around *aivsv srsog vvsog* (row 1, groups 6–8), where the clerk seems to have written a stretch twice in garbled form. From grid position 28 the stream is read six letters later.
- **The three six-letter groups** each carry one letter too many (positions 80, 247 and 362).
- **The end.** The stream runs three letters past the grid; the last letters belong to the closing indicator.
- **Two local slips.** At positions 461–469 and 242–246, the clerk wrote one letter too many and dropped one a few letters later.

The frame was fitted by searching these changes under a Russian letter model, and keeping the local slips only where they also improved agreement with the reading. `check.py` rebuilds the grid from the transcription and the frame and checks it cell by cell.

# 4. Controls

All numbers are recounted by `check.py`. The model is an interpolated letter-four-gram model built from 261,857 letters: the Russian of CypherSolver's own readings, transliterated as in the 1920 telegrams, and the Latin decryptions of its ROSSIA, Kopp, Chicherin and SALAMBO targets. The score is the mean log₁₀ probability per four-letter window; windows with an unknown letter are skipped.

| Text | Score |
|---|---|
| The frame with the order of 6243 | **−1.030** |
| The same order, no frame changes | −1.719 |
| 999 random width-23 orders, same frame | best −1.629, mean −1.731 (sd 0.036) |
| 999 letter-shuffled streams, same order and frame | best −1.650, mean −1.752 (sd 0.031) |
| Order of 6243, frame refitted blind from the bare transcription | −1.404 |
| 40 random orders, each given its own refitted frame | best −1.557, mean −1.610 (sd 0.032) |

The real text stands about 20 standard deviations above both sets of 999 controls (z = 19.7 and 23.2).

The frame was fitted with this order, so the first two controls do not test the fitting itself. The last two rows do. The same greedy search (up to nine changes of −2 to +6 letters, at every second position, no use of the reading) was run from the bare transcription for the real order and for each random order. The real order reaches −1.404; no random order comes near (z = 6.5). That run is slow and is done by `python3 check.py CS --refit 40`.

The controls test the order and the frame as a whole. They do not prove any single correction in the reading.

# 5. The text

The deciphered grid (`grid.txt`; ? = unknown cell; *x* is the telegram's separator):

```
vstupitqvperetovorgskaj
doipartieizaiavliaiusce
ioyotovnostipornatqsort
orgminternacianalomprig
lasbaetpeedstaviteleiet
ihpartiipribytqoirossiu
xnomyoekazgvaemggaotsot
rudnictslvaspravimivojd
iemiuezaoisimcev?lotget
istovstoppriv?tstvuiare
shenieleipcigskogosiezd
aorazrevesovtorgiintern
acionalomiprigaashaiade
pegaciunrzavisimcevdlia
peregovoeolkomitetavere
nctorastuscaiarevoliuei
onnostqihmasstol?netihv
partiukosuetineniusxhom
in?crnomepredlagaetp?re
dotgnrabocimyermausi?bs
ujvatqetototvetnasti?ok
ihdobraniahtrebova?olve
tovotvosdeinezavis?mcev
```

Read, in the telegram's transliteration (word division editorial; [ ] marks letters supplied or corrected, { } a received letter dropped):

> vstupitq v pere[g]ovor[y] s kajdoi partiei zaiavliaiuscei o [g]otovnosti por[v]atq so [v]tor[y]m internaci[o]nalom priglas[h]aet p[r]edstavitelei etih partii pribytq [v] rossi[i]u x no my o[t]kaz[y]vaem[si]a ot sotrudnic[he]s[t]va s pravimi vojdi[a]mi [n]eza[v]isim[yh] [i] lo[n]getistov stop priv[e]tstvuia reshenie leipcigskogo siezda o razr[y]ve so vtor[ym] internacionalom i prig[l]ashaia de[l]egaci[iu] [ne]zavisimcev dlia peregovo[r]o[v] [s] komitet[om] [u]veren c[h]to rastuscaia revoliu[c]ionnostq ih mass tol[k]net ih {v}parti[i]u k ob[ie]dineni[i]u s x [k]om in[te]rnom x predlagaet p[e]redo[vym] raboc[h]im [g]erma[ni]i [o]bsuj[d]atq etot otvet na s[h]i[r]okih [s]obrani[i]ah trebova[tq] o[t]vetov ot vo[j]dei nezavis[i]mcev

In Russian (punctuation and capitals editorial):

> [Исполком считает желательным] вступить в переговоры с каждой партией, заявляющей о готовности порвать со Вторым Интернационалом; приглашает представителей этих партий прибыть в Россию. Но мы отказываемся от сотрудничества с правыми вождями независимых и лонгетистов. Стоп. Приветствуя решение Лейпцигского съезда о разрыве со Вторым Интернационалом и приглашая делегацию независимцев для переговоров с Комитетом, уверен, что растущая революционность их масс толкнет их партию к объединению с Коминтерном. Предлагает передовым рабочим Германии обсуждать этот ответ на широких собраниях, требовать ответов от вождей независимцев.

> "[The Executive considers it desirable] to enter into negotiations with every party that declares its readiness to break with the Second International; it invites representatives of these parties to come to Russia. But we refuse cooperation with the right-wing leaders of the Independents and the Longuetists. Stop. Welcoming the decision of the Leipzig congress on the break with the Second International, and inviting a delegation of the Independents to negotiate with the Committee, it is confident that the growing revolutionary spirit of their masses will push their party to union with the Comintern. It proposes that the advanced workers of Germany discuss this answer at broad meetings and demand answers from the leaders of the Independents."

The bracketed opening comes from no. 364 (section 2).

**Count** (`words.tsv`; the separator *x* is not counted): **76 words**, of which **36 exact (47.4%)** and 40 corrected. Exact words include *vstupitq, kajdoi, partiei, zaiavliaiuscei, etih, partii, pribytq, pravimi, reshenie, leipcigskogo, siezda, internacionalom, rastuscaia, mass, predlagaet, etot, otvet*; the rest of the 36 are short words (*v, s, o, so, no, my, ot, i, ih, k, na, dlia*, and the telegraph word *stop*). Of the 526 received letters inside words, 465 (88.4%) stand unchanged in the reading.

**What rests on the print.** Three passages were read with the printed letter in hand:

- *no my o[t]kaz[y]vaem[si]a* (received *oekazgvaemgga*) and *[i] lo[n]getistov* (received *? lotgetistov*). Degras: "We decisively reject any co-operation with the right-wing leaders of the Independents and the followers of Longuet." The German has "Wir lehnen aber entschieden jede Mitarbeiterschaft … ab".
- *na s[h]i[r]okih* (received *na sti?okih*) rests on the letters only. The print says "open" (*öffentlichen*) meetings.
- *[s] komitet[om]* (received *komiteta*) is not in the print, which has the delegation invited simply "to negotiate".

All the other corrected words agree with the printed text.

**Where the telegram differs from the print.** It leaves out the passages on frontier difficulties, on extending the Third International, and on the "bourgeois swamp". It drops "final" before "break". Where the print has union with the KPD "under the common banner of the Communist International", the telegram has union "with the Comintern"; *xhom in?crnom* reads cleanly as *Kom-internom*, so this is the telegram's own abridgement. The telegram also writes the refusal of cooperation in the first person ("но мы отказываемся"), where the rest of the text speaks of the Executive in the third person. The French text of 1920 leaves that sentence out altogether.

# 6. Limits

- **One copy.** The 40 corrected words carry one to six misheard letters each, mostly on clear ink: they are slips of reception, not of transcription. They cannot be confirmed letter by letter without a second copy.
- **The frame was fitted on this message.** The controls show that the order and the frame together read; they do not prove each local change.
- **Corrections were chosen with the print in hand** in the three passages named above. Elsewhere the print only confirms readings made from the letters.
- **The opening indicator** (*vosem piat deviat*) is not explained.

# Data and acknowledgements

Data (`Prizmic_2026_Chicherin_ROSSIA_radiogram_366_20_February_1920_6280_data_v1.zip`): `transcription.txt`, `key.json` (order and frame), `grid.txt`, `words.tsv` (each word with the letters received, the reading, exact or corrected, Russian, and notes), `check.py` and `check_output.txt`. `check.py` needs a clone of the CypherSolver repository for the order and the model corpus.

The column order is the CypherSolver rossia1920 edition's order for dispatch 279 (catalogue 6243), and the model is built from CypherSolver's readings and decryptions; I thank Dan Bourdeau and the CypherSolver contributors. The decoding of no. 364 is theirs as well. The scan is from the Wojskowe Biuro Historyczne (CAW, Warsaw), as archived by the Internet Archive.

**Sources.** CAW-WBH I.301.8.653, part 3, PDF p. 12 (https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=12). CypherSolver, https://github.com/dbourdeau/cyphersolver (`targets/rossia1920`, `targets/chicherin1920no364`, catalogue 6280). *Die Kommunistische Internationale* 9 (1920), scan at https://www.marxists.org/history/international/comintern/ci/old_series/v01-n09-1920-CI-grn-goog-r2.pdf (PDF pp. 160–173). J. Degras (ed.), *The Communist International 1919–1943: Documents*, vol. 1 (London, 1956), pp. 74–80. *Bulletin communiste* 10 (20 May 1920), https://www.marxists.org/francais/inter_com/1920/02/independants.htm.
