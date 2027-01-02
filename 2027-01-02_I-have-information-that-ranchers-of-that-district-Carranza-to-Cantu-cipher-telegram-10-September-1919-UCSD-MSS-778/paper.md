---
title: "“I have information that ranchers of that district”: President Carranza’s cipher warning to Governor Esteban Cantú, 10 September 1919, which the governor could not read (UC San Diego, MSS 778, Box 42, Folder 13)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 2 January 2027"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

On 10 September 1919 President Venustiano Carranza sent Colonel Esteban Cantú, governor of the Northern District of Baja California, a telegram marked “very urgent”, most of it in cipher. Cantú answered twice that he did not have the key. The file, now at UC San Diego, holds no decipherment. The telegram is read here from the cipher alone. It warns Cantú that ranchers of his district are expecting a movement against his government, organised by one Rafael Silver, and that some officers of his own forces are thought to be involved. The cipher is the four-row sliding alphabet common in the Mexican Revolution, set to Z, W, U, P. Of 208 numbers, 195 (93.8%) are right as sent and 13 are mended as slips; the 38 words are all read, 26 of them exactly as sent. A Rafael Silver, later Cantú’s declared enemy and then chief of police at Mexicali, is known from a master’s thesis and is probably the man named.

## 1. The file

The papers are in the Baja California Government Documents Collection of UC San Diego (MSS 778, Box 42, Folder 13 in the digital record, Folder 14 in the finding aid), titled “Telegramas de Esteban Cantú y Venustiano Carranza”.[^1] The PDF has ten pages:

[^1]: <https://library.ucsd.edu/dc/object/bb8576754r>, marked “Public domain (MX)”. No image is reproduced here.

- **Pages 1–2.** Telegram no. 57, Palacio Nacional, México, 10 September 1919, to “Corl Esteban Cantú. Gobernador Dto Norte. Muy Urgente.” A note at the foot says it came by radio on the 11th.
- **Page 3.** Cantú to the President, Mexicali, 12 September (A.-80). He has received the cipher telegram of the 10th; not knowing the key it is in, he asks for it to be sent again in the key he has with the Ministry of War or with that of the Interior (Gobernación).
- **Pages 4–8.** Cantú to General Juan Barragán, chief of the presidential staff, 22 September (B.186), with a handwritten draft dated Tijuana. He asks him to tell the President that he cannot translate his cipher message “of the eleventh, which arrived here yesterday”, because the key is not the one he has with Gobernación.
- **Pages 9–10.** An unrelated letter to Barragán about twelve German sailing ships at Santa Rosalía.

The message “of the eleventh” may be the same telegram, which was received on that day and perhaps forwarded to Tijuana, or a second one that is not in the file. No answer to either request is in the file, so whether Cantú ever learned what the telegram said is not known from these papers.

## 2. The cipher

The telegram opens in clear, “Tengo informe de que, clave Sria de Gobernacion”, and then gives 208 two-figure numbers. So the sender named the key of the Ministry of the Interior, and Cantú, who had a key of that ministry, found that it was not the same.

The system is the one often called the Mexican army cipher disk. The numbers 01 to 00 stand in four rows, each holding the alphabet of 26 letters in order from a different starting letter, so that most letters have four numbers. Here:

| Numbers | Starting letter | Letter *a* | Numbers used in the telegram |
|:--|:--|:--|--:|
| 01–26 | 01 = *z* | 02 | 118 |
| 27–52 | 27 = *w* | 31 | 66 |
| 53–78 | 53 = *u* | 59 | 20 |
| 79–00 | 79 = *p* | 90 | 4 |

The key was found by trying all 456,976 settings of the four rows and scoring each text by the three-letter groups of Spanish. The five best settings all have Z, W and U in the first three rows. They score between −1628 and −1640 (Z W U P, adopted here, is fifth). The best setting that differs in one of those three rows scores −1696 (Z W Y C, which changes only the 20 numbers of the third row). The best result of the same search on 200 shuffled copies of the numbers is −1938, with a mean of −2043 (`search_output.txt`).

The fourth row is less firmly fixed, because only four of its numbers occur. 94 stands three times where the sense needs *e* (*esperando*, *en*, *que*), which makes 79 = *p*. The fourth number, 91, would then be *b* in *de*, and is counted as a slip. The score alone slightly prefers other letters for this row.

## 3. The text

> Tengo informe de que *rancheros de ese distrito están esperando movimiento en contra de ese gobierno, organizados por un individuo de nombre Rafael Silver, y suponiéndose que estén complicados algunos oficiales de las fuerzas que estén que usted tiene bajo sus órdenes.* Comunícolo a Ud. lo anterior para su conocimiento. Salúdolo afectuosamente. Venustiano Carranza.

“I have information that *ranchers of that district are expecting a movement against that government, organised by an individual named Rafael Silver, and it is supposed that some officers of the forces you have under your orders are implicated.* I communicate the above to you for your information. I greet you affectionately. Venustiano Carranza.”

Accents and punctuation are added. The words in italics are in cipher.

**Slips.** Thirteen numbers do not give the letter the sense needs:

| Word | As sent | Number | Gives | Needed |
|:--|:--|--:|:--|:--|
| ese | esec | 33 | c | nothing |
| esperando | espeiando | 10 | i | r |
| ese | eze | 30 | z | s |
| gobierno | gqbierno | 18 | q | o |
| organizados | organicados | 04 | c | z |
| un | sn | 20 | s | u |
| individuo | inoividuo | 73 | o | d |
| de | db | 91 | b | e |
| suponiéndose | suponiendosd | 62 | d | e |
| oficiales | oaicialei | 02, 10 | a, i | f, s |
| que | quo | 16 | o | e |
| usted | ested | 35 | e | u |

The typed numbers are clear on the scan at all these places, so the slips belong to the sending or the receiving of the telegram. None leaves the word in doubt. The phrase “las fuerzas que estén que usted tiene” is clumsy, but it is what the numbers give; the clerk may have begun one clause and gone on with another.

**The name.** The numbers give *rafaelsilvery*, with no slip. It is divided here as *Rafael Silver, y*, since the sentence needs *y*. A surname “Silvery” cannot be excluded from the numbers alone.

## 4. Rafael Silver

A Rafael Silver is known in the politics of the district at just this time. Farouk Ahmed Assad León’s master’s thesis on the Tijuana press describes the brothers William Clay (“Billy”) and Rafael Conrado Silver Favela, sons of William Silver, customs broker and United States vice consul at La Paz.[^2] In 1913 their father charged both with watching the government of the Northern District. Rafael was a constitutionalist, founded nationalist clubs, and was an enemy of Cantú; on 5 August 1920, as Cantú was losing power, he published an open letter against him at Calexico. By September 1920 he was chief of police at Mexicali, with Billy as his assistant.

[^2]: F. A. Assad León, *Política y prensa en Tijuana: Estudio de la primera época del semanario Labor, 1926–1934*, master’s thesis, Universidad Autónoma de Baja California, pp. 34–36 with notes 102–112, <https://repositorioinstitucional.uabc.mx/server/api/core/bitstreams/34c6c835-33a8-4f23-b60d-1e58dc952ef3/content>. Only part of the thesis was read, through an automated text extract.

He is probably the man of the telegram: the name, the place and the quarrel all agree. The telegram would then put his activity against Cantú a year before the open letter. The thesis, as far as it was read, does not mention a plot of 1919 or this telegram, and nothing found here shows that the report was true. It is also worth noting that the President was warning a governor with whom his own relations were poor against a man of the constitutionalist side.

## 5. Limits

The numbers were read by one reader from the enlarged scan, and checked against it a second time; there is no independent second transcription. The fourth row of the key rests on the sense of three words. The identification of Rafael Silver is probable, not proved. No other telegram in this key has been found.

## 6. Search for earlier readings

On 2 January 2027 the following were searched for the shelfmark, the names and the first numbers of the telegram: the CypherSolver repository (commit 8b9aebe27), with its issues and pull requests; Zenodo; the public repositories of fourteen other solvers (JOPPA5/hcsolve and NoAutopilot/cipher-lab could not be opened); the AI Decipherment Register; and the web. The page of George Lasry’s WWI Cipher Repository on the four-alphabet ciphers of the Mexican generals was read: its list of keys has none with the letters Z, W, U, P, and it names neither Cantú nor Baja California; its single messages were not searched. Nothing was found, so this is a first reading as far as could be checked. Not searched: the DECODE and HCPortal databases, the books and articles on Cantú’s government, the other papers of MSS 778, and the archives in Mexico, where a clear draft may survive.

The system itself is well known. Roberto Narváez has written on Mexican cryptosystems of the period,[^3] Nils Kopal has put it into CrypTool 2 with a solver, and many telegrams of 1914–1920 in other keys of the same kind are read in CypherSolver and in Lasry’s repository.

[^3]: R. Narváez, “On some Mexican cryptosystems from the beginning of the 20th century”, *Documenta & Instrumenta* 13 (2015), 107–132, <https://doi.org/10.5209/rev_DOCU.2015.v13.49742>.

## 7. Data

`telegram.txt` has the numbers, line by line; `reading.txt` the words. `python3 check.py` decodes the telegram and prints the counts and slips given here (`check_output.txt`). `python3 search.py 200` repeats the search for the key and the test on shuffled copies (`search_output.txt`), with the Spanish letter counts in `trigrams.tsv`.
