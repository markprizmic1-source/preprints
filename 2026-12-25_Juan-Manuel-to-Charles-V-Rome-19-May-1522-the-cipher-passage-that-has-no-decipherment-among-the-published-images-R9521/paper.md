---
title: "Juan Manuel to Charles V, Rome, 19 May 1522 (Real Academia de la Historia, Salazar A-24, ff. 92–94; DECODE 9521): the cipher passage that has no decipherment among the published images"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 25 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
header-includes: |
  \usepackage{needspace}
linkcolor: blue
urlcolor: blue
---

# Abstract

Juan Manuel, the Emperor's ambassador in Rome, wrote to Charles V on 19 May 1522 partly in cipher. The letter was deciphered in the Emperor's chancery at the time, and the code it uses has been reconstructed and published twice in recent years, so this is not a first decipherment. The DECODE database shows three images of the letter. One of them is the chancery's decipherment, but that page covers only the cipher of the first page of the letter. The cipher passage on the second page, eleven lines, has no decipherment among the images. This paper reads that passage with the published tables, after fixing the single signs against the chancery's own text of the first page. Of its 171 cipher tokens, 151 (88.3%) are read from the tables or from that alignment; 11 are of unsure reading, 7 are given a value from context only, and 2 are open. The passage says that the ambassador paid the Apostolic Chamber a hundred ducats for authenticated copies of the deeds of the census and investiture of Naples, and reports what he had heard of a request by the new Pope, Adrian VI. The letter is not in Bergenroth's *Calendar*.

# 1. The letter and the record

DECODE record 9521 is "BRAH_Signatura-9/24_3": Madrid, Biblioteca de la Real Academia de la Historia, Signatura 9/24 (Colección Salazar y Castro, A-24), ff. 92–94, author Juan Manuel, status "Non-decrypted". It has three images, each of an opening of the volume.

| Leaf | Content |
|---|---|
| f. 92r | The letter, 30 lines: lines 1–18 and 20–26 in cipher with words in clear between; line 19 and lines 27–30 in clear |
| f. 92v | Lines 1–10 in clear; lines 11–22 in cipher with two clear inserts; "de Roma a xix de mayo de xxij"; rubric |
| f. 93 | Blank, with the address panel and seal on the verso |
| f. 94r | Decipherment of the time, headed "Al Rey. De don Juan Manuel de xix de mayo 1522", 27 lines, ending with the note "Claro" |

The decipherment on f. 94r gives the cipher of f. 92r and stops where the clear text of the letter begins. It says nothing of the cipher on f. 92v. Whether it continues on f. 94v I cannot say: that page is not among the images.

# 2. Earlier work

- **The chancery, 1522.** The decipherment on f. 94r.
- **Bergenroth (1866).** His *Calendar* summarises Juan Manuel's letters of these weeks from the chancery decipherments (nos. 408, 410, 414, 417 and others). No entry of May 1522 cites ff. 89–104 of A-24, so this letter is not calendared there. His Supplement volumes were not checked.
- **Kolosova (2017, 2024).** Her thesis and book reconstruct the ciphers of Charles V's Italian correspondence of 1521–1527 and edit 78 letters. The code used here is her "Cifra 1", the cipher of the Duke of Sessa and Juan Pérez. By two summaries of her list of letters, the only letters of Juan Manuel she edits are four of February and March 1521. I have not seen the list itself.
- **Tomokiyo (2025).** He noted that the DECODE records 9499–9529 are labelled "Non-decrypted" although the first page of the chancery decipherment is visible in most of them, rebuilt Juan Manuel's code of 1522 from those pages (184 entries), and printed the deciphered opening of each letter, this one included ("Creo que auran passado seguras las postas que he despachado").
- **CypherSolver.** The key "KS4" for the Duke of Sessa's letters of 1523–24 (B. Dudout, on D. Bourdeau's base; MIT licence) is the same code. It has no reading of this record (repository at commit 88df5c025, 25 December 2026).

No reading of the f. 92v passage was found in any of these, on Zenodo, or in the issues and pull requests of that repository (searched 25 December 2026).

# 3. Method

1. The chancery text of f. 94r was read first.
2. The cipher of f. 92r was transcribed and laid beside it line by line. This fixes the single signs (Table 1) and gives 53 code groups a value from the chancery itself. Forty-three of the 53 agree with Tomokiyo's table or with KS4. Nine are in neither: *bet* xvi, *gef* mes, *xap* canpo, *xar* camino, *rex* toma, *nuc* galera, *tet* collegio, *pch* favor, *kuh* manera. One differs: *vim* is "una" here ("como va una parte del exercito") and "cierta" in Tomokiyo's table.
3. The cipher of f. 92v was then transcribed and read with Tomokiyo's table first and KS4 second. A group found in neither was left open, or given a value from context and marked as such.

The alignment also corrected my reading of the chancery hand in five places, since the cipher spells the words out: *adereçara* (a-de-r-e-c-a-r-a), *de ir a venir*, *poniendoles sospechas* (p-o-ni-en-do-le-s sospecha-s), *saneargelas* (s-a-n-e-a-r-g-e-la-s) and *desseavan*.

| Sign label | Value | Fixed by | Sign label | Value | Fixed by |
|---|---|---|---|---|---|
| A | a | *auran* | C | c | *Carmona*, *conozco* |
| N | n | *auran*, *ternan* | M | m | *Carmona* |
| R | r | *auran*, *seguras* | Z | z | *conozco*, *hazer* |
| S | s | *seguras*, *cosas* | Y | y | *doze y xvi*, *ayna* |
| G | g | *seguras*, *hago* | B | b | *Barcelona*, *buscan* |
| U | u | *auran* | F | f | *defender* |
| D | d | *dire*, *entendiendo* | P | p | *poniendoles* |
| I | i | *dire* | H | h, i | *hiziera* |
| E | e | *dire*, *saneargelas* | T | t | *letras*, *assiento* |
| O | o | *assiento*, *conozco* | L | l | not met as a single sign on f. 92r |

Table: Single signs, as fixed on f. 92r against the chancery text. Several letters have two or three shapes; the data file gives one label per value.

# 4. The chancery decipherment (f. 94r)

Abbreviations are expanded in square brackets.

> Creo que havran passado seguras las postas que he despachado a doze y a xvi deste mes, que hasta agora no tengo nueva de otra cosa, y por esto no dire lo que en estas letras [scrivi?]. V. m[agesta]d es avisada, segun del canpo he sabido, del assiento que tomaro[n] los de su m[agesta]d con los franceses de Carmona, y como ba una parte del exercito a Genova. Y porque todos me scriven la necessidad que hay para ello delas galeras, y yo la conozco muy bien, he les scripto que bayan alla, pues es su camino para Barcelona; y segun entiendo aquello se despachara y luego, y ternan harto t[iem]po de yr a venir con el papa, porque agora tornan a dezir que no partira tan ayna. Esto de Genova es cosa tan conveniente al servi[ci]o de su m[agesta]d quanto podria dezir. Ello y todo lo al spero en Dios que adereçara como V. m[agesta]d lo dessea, porque para el bien de la christiandad tengo por cierto que es la mayor parte, o el todo, hazerse bien las cosas de su m[agesta]d. Yo ando entendiendo como suelo, sin cessar, en enbiar dinero al canpo.
>
> Los florentines y seneses bienen contra Renzo de Chery y los otros que fuero[n] contra ellos, los quales no se pueden deffender sino con maneras que buscan para deffenderse con favor del collegio y de otros, poniendoles sospechas; y yo hago lo que puedo por saneargelas, y los malos car[dena]les hazen lo que pueden en contrario. Que hiziera[n] si las cosas de Francia fueran como ellos las desseavan.
>
> Claro.

"Carmona" is Cremona. One word stays in doubt, at the end of the first sentence: the cipher has there a group (*rob*) that is in neither table. Where the chancery wrote "dinero al canpo" the cipher has the group for *exercito*.

# 5. The passage on f. 92v

The clear text before it (f. 92v, lines 1–10, read once at lower magnification) says that the Apostolic Chamber complained that it had not been paid its dues for the deeds of the census and investiture of Naples; that the ambassador never gave it anything, thinking its claim weak, though it spoke of 1,500 ducats; "pero porque no se quexasen, y mas por…". The cipher follows. Words the writer left in clear are in braces. Square brackets hold a group that is not read, with its letters, or a value from context only, with a question mark.

> … no pudiessen dezir los ma[l]dichos [*slim* .] que quedava algo por hazer en esto, de [*zog*] me cohechar dellos agora de cient ducados; y assi {me dieron unos traslados autorizados que ellos llaman sumtos, que dizen que valen tanto como bulas}. Yo no creo que valen mas de estos cient ducados que les hize dar. {Y luego enbie a Napoles las dichas escrituras.}
>
> He sabido que el papa escrivio a los [*bic*: venecianos?] que le [*hep*: prestas?]sen la [*ned*: galeaça?], y que agora gela daria[n]. Esto [*cil*: supe?] [*nex*: oy?] del cardenal Pisano, que lo dixo a quien me lo refirio. Pareceme que el papa negocia las cosas de la mar como las de la [*cos*: tierra?]. Mas no tengo olvidado lo que V. Md. me mando escrivir cerca dello {para quando} el papa [*big*: venga?]. {De Roma a xix de mayo de xxij.}

Notes on the reading.

- *los ma[l]dichos*: the cipher spells m-a-d-i-c-h-o-s. The *l* is supplied.
- *me cohechar*: spelled c-o-*he*-c-h-a-r, with the code group for "he" inside the word. The group before "me" (*zog*) is open, so the construction of the clause is not settled; the sense, that the officials got a hundred ducats out of him, is borne out by the next sentence.
- *sumtos*: the *sumptum* of the Roman curia, an authenticated copy.
- *cardenal Pisano*: spelled P-i-s-a and the group for "no". Probably Cardinal Francesco Pisani, a Venetian; this rests on the name alone.
- *a quien*: written with the groups for "aqui" and "en".
- *refirio*, *olvidado*, *cerca*: 8 single signs in these words are of unsure reading, and so is one sign in line 11; they are counted as unsure, not as read.
- *no tengo*: the two groups look like *lor* and *cug*; I take them for *ler* (no) and *cuq* (tengo), both in Tomokiyo's table. Counted as unsure.
- The second paragraph depends on five groups that are in neither table (*bic*, *hep*, *ned*, *cil*, *nex*). The values in brackets are guesses from the sentence and from Bergenroth's summary of the letter of 16 May (no. 414), which mentions the Pope's galleass. They are not counted as read.

# 6. Counts

All counts are made by `check.py` from the transcription and value files in the data folder.

- Cipher lines on f. 92v: 11. Tokens: 171 (101 code groups, 70 single signs), with 12 nulls and 35 words in clear.
- Read: 151 of 171, or 88.3%: 90 code groups (71 with Tomokiyo's value, 16 with KS4's, 1 from the alignment of f. 92r, 2 from the chancery decipherment of the next letter in the same cipher, DECODE 9526) and 61 single signs.
- Not read: 20. Of these 11 are of unsure reading (2 groups, 9 signs), 7 groups have a value from context only, and 2 groups are open.
- The passage uses 55 different code groups.

# 7. Limits

- This is not a first decipherment. The letter was read in 1522, and the code tables are Kolosova's and Tomokiyo's; KS4 is CypherSolver's.
- There is one transcription, by one reader, from crops at about 1.7 times the size of the DECODE images. The 88.3% counts tokens of that transcription. A second transcription would probably change some of it.
- f. 94v was not seen. If the chancery decipherment continues there, it covers this passage, and the reading above should be checked against it.
- Kolosova's list of letters was not seen, nor her book of 2024.
- The clear text of the letter (f. 92r, lines 27–30; f. 92v, lines 1–10) was read once and is only summarised here. It concerns a ship from Seville seized at Livorno and the goods on it sent to Naples for Rodrigo Niño.
- Print was checked in Bergenroth's volume II only.

# Acknowledgements

The manuscript belongs to the Real Academia de la Historia, Madrid, and was consulted through the DECODE database (B. Megyesi and colleagues). No image of it is reproduced here. The code tables used are those of S. Tomokiyo and of the CypherSolver project (B. Dudout, D. Bourdeau); the earlier reconstruction of the cipher is O. Kolosova's.

# References

- DECODE record 9521, <https://de-crypt.org/decrypt-web/RecordsView/9521>, accessed 25 December 2026.
- G. A. Bergenroth (ed.), *Calendar of State Papers, Spain*, vol. II, 1509–1525 (London, 1866), May 1522: <https://www.british-history.ac.uk/cal-state-papers/spain/vol2/pp419-426>.
- O. Kolosova, *El lenguaje secreto de la diplomacia de Carlos V (1521–1527)*, doctoral thesis, Universitat de València, 2017 (TESEO O454374); *El lenguaje cifrado en tiempos de Carlos V (1521–1527)* (Salamanca: Ediciones Universidad de Salamanca, 2024), <https://doi.org/10.14201/0MX001>.
- S. Tomokiyo, "Correspondence in Cipher of Imperial Ambassadors Alonso Sanchez and Juan Manuel (1522)", Cryptiana, first posted 6 September 2025, <https://cryptiana.web.fc2.com/code/AlonsoSanchez.htm>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>, `targets/sessa1524/dudout/key_KS4.tsv` (B. Dudout, 29 October 2026), commit 88df5c025.
- M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in *Proceedings of HistoCrypt 2022* (Linköping, 2022), pp. 111–114.
