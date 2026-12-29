---
title: "\"Tsena offerirovannoi bumagi dvadtsat' tri marki za kilo\": a fuller reading of Viktor Kopp's SALAMBO cipher radiogram no. 513 of 18 November 1920 on monotype paper for the Soviet printing industry, with a known key (CAW-WBH I.301.8.660, part 7, pp. 29–30; CypherSolver catalogue 6900)"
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

The Polish radio-intelligence files of 1920 in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.660, part 7) hold the intercepted copy of SALAMBO letter radiogram no. 513 of 18 November 1920, Berlin to Chicherin, signed Kopp (indicator 21356: key 21, 356 letters). The key is not mine: the 26-column order of key 21 was recovered by Craig Vander Galien's group (CypherSolver `salambo1920no546`), and the message was transcribed, decoded and read in part by the CypherSolver contributor agp1p7 (`salambo1920no513`, 25 December 2026: 11 of 39 words exact, five passages doubtful).

Using their transcription and key unchanged, I read the doubtful passages. **Of 49 words, 47 are identified (95.9%)**: 13 come out letter for letter, 34 need one or more letters repaired or restored (mostly one-dot or one-dash Morse slips), and 2 stay unread (a surname and one seven-letter word). The new passages are the representatives' demand ("nastaivaiut na nemedlennoi zakupke", *insist on the immediate purchase*), the second delegate's name (Mikhailov), a third man (Kharin), and the whole closing clause: **"tsena offerirovannoi bumagi dvadtsat' tri marki za kilo, telegrafiruite, pokupat' li"** — *the price of the paper on offer is twenty-three marks a kilo; telegraph whether to buy.* This is not a first decipherment; it is, as far as I have checked, the first complete reading.

# 1. The radiogram

CAW-WBH, Naczelne Dowództwo Wojska Polskiego, Oddział II, I.301.8.660, part 7, PDF pp. 29–30 (Toruń reception 2814, Berlin relay "nr 151 w 93 20/11", "funkspruch nummer 513 vom 18 november 1920", boxed "salambo", spoken indicator "dva odin tri piat schest stop", signed "kopp"). No image is reproduced here. CypherSolver catalogue no. 6900.

# 2. What was known, and what is owed

- **Key.** The 26-column SALAMBO order of key 21 (family 21): CypherSolver `targets/salambo1920no546/key.json` (Craig Vander Galien, pull request no. 2274, 14 December 2026). The interchangeable tail pair of that order was settled on this message by agp1p7 (below).
- **Transcription, layout and first reading.** CypherSolver `targets/salambo1920no513` (agp1p7, pull request no. 3828, 25 December 2026): 356 cells with 15 lost (`?`), the key applied unchanged, and a reading of the subject (monotype paper, 100,000–250,000 marks) with 11 of 39 words exact and five doubtful spans, among them the passage read here as *nastaivaiut na nemedlennoi* and the closing price clause.
- **Language statistics** for the control: CypherSolver's general Russian text sample (`targets/stomoniakov1921/ru_wiki_corpus.txt.gz`).

What is new here: the readings of the doubtful passages, the word-by-word count, and the translation. I did not re-transcribe the forms; every letter used is agp1p7's.

# 3. Key and decryption

Rows of 26, columns sent whole. Plain column for each wire block, in sending order (0–25): 1, 3, 18, 21, 16, 4, 13, 23, 0, 25, 7, 15, 20, 5, 11, 24, 10, 14, 17, 2, 9, 12, 22, 8, 6, 19. With the 15 lost cells in agp1p7's places the key gives, row by row (`?` lost):

```
peedstavitelickntralgnoooh  omitesapokigrafickeskekpro
izvoa?tvxnellcexixm?haikvv  xtakjekomandirovanm?isndax
harinxuostoovawtnon?mellen  noizokupkcmonotipno?bumegi
vkoliehestvedostato?hnomet  iamesiacrnoiilidvuh?eoiakk
noipotrebnostisiops?mmagok  azaotstaaodvuhsotpi?tiaesi
atitjsiaekmaroastop?enaper  ferieovamnoibnmogid?oasatg
trenark?zakikoteleg?afirui  teyokay?tql?xkoppx
```

**Control.** With the general-text model only, the key's decryption scores −5.058 a letter (mean log10 4-gram); 1,000 random orders of the 26 columns score −5.762 on average (s.d. 0.054, best −5.591): z = 13.0.

# 4. Reading

The transliteration is the one the senders used: *q* = ь, *w* = ю, *sc* = щ, *x* = word separator. Below, each line gives what the key gives, then the reading; capitals in the reading mark a repaired letter.

| key gives | reading | key gives | reading |
|---|---|---|---|
| peedstaviteli | pRedstaviteli | dvuh?eoiakknoi | dvuhMeSiaCHnoi |
| ckntralgnooo | cEntralQnoGo | siop | sTop |
| homitesa | KomiteTa | s?mma | sUmma |
| pokigrafickeskek | poLigraficHeskOG | gokaza | ZAkaza |
| proizvoa?tvx | proizvoDStvA | ao | Do |
| nellce | [unread] | pi?tiaesiati | piAtiDesiati |
| m?haikvv | mIhaiLOv | tjsiaek | tYsiaCH |
| m?isnda | [unread] | maroa | maroK |
| uostoovawt | NAstAIvawt | ?ena | Cena |
| no | nA | erferieovamnoi | OFferiRovaNnoi |
| n?mellennoi | nEmeDlennoi | bnmogi | bUmAgi |
| zokupkc | zAkupkE | d?oasatg | dVADCatQ |
| monotipno? | monotipnoI | tre | trI |
| bumegi | bumAgi | nark? | MarkI |
| koliehestve | koliChestve | kiko | kiLo |
| dostato?hnom | dostatoChnom | teleg?afiruite | telegRafiruite |
| etia | DLia | yokay?tq | PokUPAtq |
| mesiacrnoi | mesiacHnoi | l? | lI |

(The table lists the repaired and unread words; the exact words are in the full text below and in `check_output.txt`.)

**Full reading** (Latin, as sent; brackets = unread):

> predstaviteli centralqnogo komiteta poligraficheskogo proizvodstva [……] x i x Mihailov x takje komandirovan[…] x Harin x nastaivawt na nemedlennoi zakupke monotipnoi bumagi v kolichestve dostatochnom dlia mesiachnoi ili dvuhmesiachnoi potrebnosti stop summa zakaza ot sta do dvuhsot piatidesiati tysiach marok stop cena x offerirovannoi bumagi dvadcatq tri marki za kilo telegrafiruite pokupatq li x Kopp

**Russian:** Представители Центрального комитета полиграфического производства [……] и Михайлов, также командирован[…] Харин, настаивают на немедленной закупке монотипной бумаги в количестве, достаточном для месячной или двухмесячной потребности. Стоп. Сумма заказа от ста до двухсот пятидесяти тысяч марок. Стоп. Цена оферированной бумаги двадцать три марки за кило. Телеграфируйте, покупать ли. Копп.

**English:** The representatives of the Central Committee of the Printing Industry, [……] and Mikhailov, and Kharin, also sent [here?], insist on the immediate purchase of monotype paper in a quantity sufficient for one or two months' needs. Stop. Amount of the order from one hundred to two hundred and fifty thousand marks. Stop. Price of the paper offered: twenty-three marks a kilo. Telegraph whether to buy. Kopp.

# 5. Counts

Counted by `check.py` over the reading aligned letter by letter to the key's output. Separators *x* are not counted.

| | words | share |
|---|---|---|
| exactly as the key gives them | 13 | 26.5% |
| identified with repaired letters | 34 | 69.4% |
| unread | 2 | 4.1% |
| **identified** | **47 of 49** | **95.9%** |

Of the 335 letters in identified words, 266 (79.4%) are given unchanged by the key. The repairs are of the kind this traffic shows throughout: Morse letters one dot or dash apart (e/i, a/w, r/k, t/m, n/a, s/h) and the receiver's cursive look-alikes.

**The price clause.** The 22 cells *d?oasatgtrenark?zakiko* read *dvadcatq tri marki za kilo* with 13 letters as given, 2 lost cells and 7 repairs (o/a, a/d, s/c, g/q, e/i, n/m, k/l, each one or two Morse elements apart). The weakest single reading is *pokupatq li* (10 cells: 5 as given, 2 lost, 3 repaired); it is the natural close of a request for instructions, but another short verb phrase cannot be excluded.

# 6. Notes on the text

The Central Committee of the Printing Industry is the body of Soviet printing works under the Supreme Economic Council; the purchase is of paper for monotype composing machines. Kopp had a standing role in Soviet purchases in Germany in November 1920 (his nos. 409, 422 and 491 of the same weeks concern money transfers, goods acceptance in Hamburg and excavators). I have not identified the delegates; "Harin" stands as written.

# 7. Limits of the check

Prior art was searched on 29 December 2026 (UTC): a fresh CypherSolver clone and its issues and pull requests; the repositories of D. Oranchak, OrjanLax345, NoAutopilot/cipher-lab and prinz-ai; Zenodo; the AI Decipherment Register. Only the CypherSolver work credited in section 2 bears on this message. Not checked: printed Soviet and Polish editions of 1920 trade documents.

The reading was made by one reader and has not been checked by a second. The forms were not re-transcribed.

# References

- CypherSolver (D. Bourdeau and contributors), <https://github.com/dbourdeau/cyphersolver>: `targets/salambo1920no513` (agp1p7, PR #3828), `targets/salambo1920no546` (C. Vander Galien, PR #2274), catalogue entry 6900.
- Central Military Archive, Warsaw, CAW-WBH I.301.8.660, part 7 (PDF published by the archive, 2020).
