---
title: "\"O inimigo concentra-se em Orense\": five code telegrams to the Portuguese Minister of the Interior, June 1911, read with the Diccionario Cryptographico of 1890 and a recovered page rule (Museu da Presidência da República, Arquivo António José de Almeida, CX213)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 24 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

Five telegrams of 19 to 30 June 1911 from the civil governors of Vila Real and Viana do Castelo and from Luz Almeida at Chaves to the Minister of the Interior, António José de Almeida, carry 118 groups of four or five figures among words in clear. No reading is written on them. This paper reads 113 of the 118 groups (96%; 98 of the 102 different groups).

The code book is the printed *Diccionario Cryptographico* (Lisbon, 1890), a list of about 22,000 words, phrases, syllables and places on pages of 100 numbered rows, in which the users write their own page numbers. That Portuguese ministries used this book, each time with another way of numbering the pages, was shown by joaocpst-code in December 2026 for telegrams of 1903, 1910 and 1913. The rule of June 1911 is new. In a group d1 d2 d3 d4 d5 the row is 10·d4 + d1; the page is (100·d5 + 10·d3 + d2 − 249)/2 when d5 is 3 to 7, and 100 + 10·d3 + d2 − 79 when d5 is 1; a group of four figures a b c d has row 10·c + a and page 10·d + b − 79. It was found from three anchors: the group that separates sentences (the book's "Ponto final"), and two pencil glosses of the ministry on sister telegrams ("conspiradores", "Verin").

The telegrams belong to the weeks before the first monarchist incursion from Galicia. The governor of Viana passes on a report from Monção: "O inimigo concentra-se em Orense, ponto escolhido [para] operações, para marchar [pela] raia secca [em] direcção [a] Braga", counting on "o auxilio de povoações que atravessar", with "carabinas [de] repetição, diversos systemas [de] pistollas, automaticas e metralhadora", and meaning to cross the frontier "custe o que custar ... até trinta [do] corrente". The governor of Vila Real reports cheers for "Monarchia e Dom Manuel" in the villages near Chaves, a Montalegre frontier "só guarnecida [por] postos [da] guarda fiscal ... doze kilometros" apart, and a request to arrest "Padre Alfredo Nunes Duarte" of Carapinha.

**What is not settled. One reader; no second reader has checked the transcription or the look-ups. Five groups are open: one gives no page under the rule (39099), and four give words that do not fit and look like slips of the senders (97793, 07525, 11485 twice). The rule is empirical: it fits every group that was looked up, but why the page numbers run in three stretches is not explained. In the list of places the Viana telegram counts the pages two lower than the Vila Real and Chaves telegrams; this is inferred from two groups. The persons named (Coronel Bastos, Padre Alfredo Nunes Duarte, Fidalgo, Pio) are not identified in any other source. The ministry deciphered at least two of the telegrams at the time, on separate sheets that were not found; printed editions of the minister's papers were not searched.**

# 1. The documents

Museu da Presidência da República, Lisbon, Arquivo António José de Almeida, box CX213, seen in the museum's online archive (www.arquivo.museu.presidencia.pt) on 24 December 2026. All five are received telegrams on tape pasted to the printed form of the Lisbon central station.

| Record | Reference | Sender, number, date | Groups | Read |
|--|----|------------------------|--|--|
| 56795 | CX213/0059 | Civil governor of Vila Real, no. 927, 19 June 1911, two sheets | 55 | 55 |
| 56784 | CX213/0048 | Luz Almeida, Chaves, no. 691, 26 June 1911 | 4 | 3 |
| 56799 | CX213/0063 | Manuel Pires Gil, civil governor of Viana do Castelo, no. 1240, 27 June 1911 | 34 | 34 |
| 56791 | CX213/0055 | Civil governor of Vila Real, no. 1489, 29 June 1911 | 17 | 14 |
| 56790 | CX213/0054 | Civil governor of Vila Real, no. 1535, 30 June 1911 | 8 | 7 |

The 34 groups of the Viana telegram include three that are struck out on the tape; they spell *cou-cei-ro* (section 4). Records 56790 and 56795 carry a pencil note that they were deciphered on a separate paper ("decifrado em papel aparte"). I did not find those papers: the archive's search returns nothing for them, and none of the descriptions of the 100 records of the box (56737 to 56836) names one.

# 2. Earlier work

- **The book.** joaocpst-code identified the *Diccionario Cryptographico* (Lisbon, 1890) as the code book of Portuguese official telegrams and found three page rules: for telegrams of Hintze Ribeiro (1903) and of the Count of Sabugosa (1903 to 1910) and for twelve telegrams of civil governors of 1913 (CypherSolver issues #3314, #3315 and #3318, 23 December 2026; folders `hintze1903`, `sabugosa1910`, `evora1913` of github.com/dbourdeau/cyphersolver). Without that work this paper would not exist. None of those rules reads the telegrams of June 1911.
- **The telegrams.** They are entry 11999 of the CypherSolver catalogue (added 22 December 2026), which calls them unread. The notes of that search (`research/hunt_2026-12-22/mpr`) gave me the record numbers, the two glossed sister telegrams used below, and the observation that the telegrams of April, June and August-September 1911 do not share their values. They give first and last groups only; the transcriptions here are mine.
- **Search for a reading.** On 24 December 2026 (16:25 to 17:20 UTC) I found no reading of these telegrams in the CypherSolver repository (commits 564616f and 2cc8684), in its issues and pull requests, on Zenodo, or by web search. Printed editions were not searched.

# 3. The code and how it was found

## 3.1 The book

The *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890; Google Books id zNuWr_gIfCoC) has 214 pages of words, phrases, names and syllables and 22 yellow pages of places (printed pages 217 to 238; 215 and 216 are blank). Every page has 100 rows numbered 00 to 99 and a blank "Pag. ____" at its head. The instructions tell the correspondents to write their own page numbers there, from any starting number; a group is then a page number and a row.

## 3.2 Shape of the groups

Among the 118 groups, 111 have five figures and 7 have four. In the five-figure groups the second figure is odd in all but one, and the fifth is 1, 3, 4, 5, 6 or 7 in all but one. The four-figure groups all end in 8 or 9. So the figures do not stand in the natural order of page and row.

## 3.3 Three anchors

1. **The full stop.** 11845 stands seven times between sentences in the Vila Real telegrams ("... ser fio 11845 espero ...", "... hoje 11845 todavia ..."). The book has "Ponto final (.)" on page 166, row 41.
2. **Conspirador.** On record 135931 (Chaves, 8 July 1911) the ministry wrote "conspiradores" in pencil over a group whose correction strip reads 95633; the same group stands three times in the telegrams here, twice before "s". The book has "Conspiradôr" on page 58, row 39.
3. **Verin.** On record 135874 (Chaves, telegram no. 539) the groups 85666 65186 are glossed "verin". The book has the syllables "ve" (page 208, row 68) and "rim" (page 183, row 86).

In all four groups the row is 10·d4 + d1. The other three figures, read as the number L = 100·d5 + 10·d3 + d2, are 581, 365, 665 and 615 for pages 166, 58, 208 and 183: page = (L − 249)/2. I fixed the rule on the first two anchors and it then gave the two syllables of the third.

## 3.4 The other two forms

The rule above gives no page when d5 is 1, or for four figures. Sense and the book settle both:

- d5 = 1: "ordene 49101 imediata" and "consta 29111 s repetição" are page 40, rows 04 and 12, "Capturar. Captura" and "Carabina" (the next row is "Carabina de repetição"). With 03071, 23081, 83081 (page 24: "Automatico", "Com o auxilio de", "Avaliar") the page is 100 + 10·d3 + d2 − 79.
- Four figures a b c d: 4428 opens two telegrams before "Chaves" and is page 5, row 24, "Administr. do concelho"; 9638 is page 7, row 39, "Agente secreto". The page is 10·d + b − 79 and the row 10·c + a.

So the page numbers written in these offices ran from 80 on page 1 to 119 on page 40, and from page 43 on they are the odd numbers from 335. I have no explanation for the break, and pages 1 to 4 and 41 to 42 do not occur.

## 3.5 The places

In the Vila Real and Chaves telegrams the printed page of a place is the number from the rule plus 2: the two blank pages are not counted, as in the rule found for the Sabugosa telegrams. This gives Chaves, Lisboa, Madrid, Montalegre and Valle Passos, each where a place is wanted. In the Viana telegram the same reckoning gives Reinosa and Chaumont; without the 2 it gives Orense and Braga. I take it that the Viana office had numbered the blank pages. This rests on two groups.

## 3.6 Check

Each of the 102 different groups was looked up on the image of its page. `key.tsv` gives group, page, row and entry; `check.py` applies the rule to every group, compares with the table and counts. 98 groups give an entry that fits its place. The entries are whole words that the sender completed in clear ("95633 s", conspiradores), phrases ("O inimigo concentra-se em", "Custe o que custar", "Não me parece", "Com o auxilio de"), names (Alfredo, Nunes, Duarte, Bastos, Manuel) and syllables.

# 4. The texts

Words from the book are in capitals, as the book prints them; the rest is the clear text of the tape. [ ] marks an open group. `decode.txt` has the same with page and row for every group.

**19 June 1911, Vila Real (56795).** ADMINISTR. DO CONCELHO CHAVES diz que AGENTES DE POLICIA CHEGADOS Galvão Castellãos SOUBERAM que FIDALGO de FORNO PIO e outro ESTIVERAM ALLI SERRA AVALIAR DISTANCIAS povoações. PASSAGEM recebidos VIVAS MONARCHIA e DOM MANUEL. CREANÇAS povoações dizem PADRES assim LHES ensinam. Como V. Exa. TEVE OCCASIÃO VERIFICAR CORONEL BASTOS NÃO ME PARECE ter COMPETENCIA para GRANDIOSO MOMENTO. Toda FRONTEIRA MONTALEGRE só GUARNECIDO POSTOS GUARDA FISCAL alguns DISTANCIADOS uns DOS OUTROS DÔZE KILOMETROS. Necessario me parecia ESCOLHER ou lançar VISTA OFFICIAL CONSULADO para ORGANISAR FORÇAS RESISTENCIA tendo além CAPACIDADE TECHNICO SERENIDADE indispensaveis.

*The administrator of Chaves says that police agents who came to Galvão and Castelãos learned that Fidalgo of Forno(s), Pio and another had been in the hills there judging the distances between the villages. As they passed they were met with cheers for the Monarchy and Dom Manuel. The village children say the priests teach them so. As Your Excellency had occasion to see, Colonel Bastos does not seem to me equal to a great moment. The whole Montalegre frontier is held only by posts of the fiscal guard, some of them twelve kilometres from one another. I thought it necessary to choose an officer to organise the forces of resistance, one with the technical capacity and the calm that are needed.* ("Fidalgo de Forno Pio" and "lançar vista official consulado" are certain as entries and uncertain in sense.)

**26 June 1911, Chaves (56784).** Peço mande carta chorografica fronteira Minho Trás-os-Montes. Communicam [39099] alguns CONSPIRADORES partiram CONGRESSO MADRID. Lembre passes Angelo. Luz Almeida.

*Please send a map of the Minho and Trás-os-Montes frontier. They report [...] some conspirators have left [for the] Congress [at] Madrid. Remember the passes. Angelo.* (An international Eucharistic congress met in Madrid in late June 1911; I have not checked this against a source.)

**27 June 1911, Viana do Castelo (56799).** Do administrador Monção recebi um relatorio cujos principais pontos são seguintes: O INIMIGO CONCENTRA-SE EM ORENSE, ponto escolhido OPERAÇÕES para MARCHAR RAIA SECCA DIRECÇÃO BRAGA [struck out: COU CEI RO], conta COM O AUXILIO DE povoações que atravessar. ARMAMENTO CONSPIRADORES consta CARABINAS repetição, diversos SYSTEMAS PISTOLLAS, AUTOMATICAS e METRALHADORA. Affirma-se (e creio bem) CONSPIRADORES TRANSPÔR fronteira CUSTE O QUE CUSTAR e ainda com SACRIFICIO SUAS FORÇAS até TRINTA CORRENTE. É muitissimo conveniente ESTABELECER Peneda POSTOS FORÇAS para IRRADIAR sobre povoações proximas e VIGIAR incessantemente INT RIM e. Governador civil Manuel Pires Gil.

*From the administrator of Monção I have a report whose main points are these: the enemy is gathering at Orense, the point chosen for operations, to march along the dry frontier towards Braga; he counts on the help of the villages he passes. The conspirators' arms are said to be repeating carbines, pistols of several makes, automatics and a machine gun. It is said, and I believe it, that the conspirators will cross the frontier whatever it costs, even with the loss of their forces, by the 30th of this month. It is most advisable to set posts of troops at Peneda to cover the villages near by and to watch [Entrimo?] without pause.* The struck-out syllables are the name Couceiro, begun and given up. INT + RIM + "e" may be Entrimo, the Galician village opposite Peneda; that is a guess.

**29 June 1911, Vila Real (56791).** ADMINISTR. DO CONCELHO CHAVES pede V. Exa. ordene CAPTURA imediata da PADRE ALFREDO NUNES DUARTE [07525] freguesia CARAPINHA d'concelho TABOA, procedendo busca minucioza casa, APPREHENSÃO CORRESPONDENCIA [11485]. Administrador levante auto declarações ouvindo pessoas terra sobre ideas PADRE [11485]. Este assumpto lyga-se PRISÃO irmão d'aquelle vindo VALLE PASSOS.

*The administrator of Chaves asks Your Excellency to order the immediate arrest of Father Alfredo Nunes Duarte [...] of the parish of Carapinha, district of Tábua, with a thorough search of the house and seizure of letters. The administrator should take sworn statements from people of the place on the priest's opinions. This matter is linked to the arrest of his brother, who came from Valpaços.*

**30 June 1911, Vila Real (56790).** Dos documentos consta que teem BASTANTES [97793]s e por isso entendo que não vão já para LISBOA sem proceder averiguações quanto aos restantes e de que estes podem porventura ser fio. Espero AGENTES SECRETOS que COMMANDANTE POLICIA Lisboa me prometteu mandar hoje. Todavia cumprirei ordens V. Exa. se dignar-se dar-mas.

*The papers show that they have many [accomplices?], and so I think they should not go to Lisbon yet, before inquiries are made about the rest, to whom these may be the thread. I am waiting for the secret agents whom the commander of the Lisbon police promised to send me today. I shall however carry out Your Excellency's orders if you will give them.*

# 5. What is open

| Group | Telegram | The rule gives | Remark |
|---|--|------|------------|
| 39099 | 56784 | no page (L = 909) | The tape has 39099 beyond doubt. Ten other readings of the group were tried on the pages; none fits. |
| 97793 | 56790 | p. 64 row 99, Cumpre | "Cumplice" is row 90 of that page (07793). The first figure on the tape is 9 or 3, not 0. |
| 07525 | 56791 | p. 154 row 20, Official marinheiro | "Parocho" is p. 159 row 20 (07625). |
| 11485 (twice) | 56791 | p. 146 row 81, Montado | Stands where a full stop (11845) belongs. |

Also open: the reason for the three stretches of page numbers; the two page counts in the list of places; the identity of the persons; the separate decipherments of the ministry, which would test this reading; the telegrams of April and of August-September 1911, which have other page numbers and which I did not try.

# 6. Data

`transcriptions.txt` (the five telegrams), `key.tsv` (102 groups with page, row and entry), `decode.txt`, `check.py` and `check_output.txt`. No image of the telegrams or of the book is included.

# References

- *Diccionario Cryptographico especialmente coordenado para a correspondencia official*. Lisbon, 1890. Google Books, id zNuWr_gIfCoC.
- Museu da Presidência da República, Arquivo António José de Almeida, PT/MPR/AAJA/CX213/0048, 0054, 0055, 0059, 0063 (records 56784, 56790, 56791, 56795, 56799); sister telegrams, records 135874, 135931 and 56785. https://www.arquivo.museu.presidencia.pt
- joaocpst-code. Solutions for catalogue 406, 410 and 4509-4520. CypherSolver issues #3314, #3315, #3318, 23 December 2026. https://github.com/dbourdeau/cyphersolver
- CypherSolver. Catalogue entry 11999 and `research/hunt_2026-12-22/mpr`. https://github.com/dbourdeau/cyphersolver
