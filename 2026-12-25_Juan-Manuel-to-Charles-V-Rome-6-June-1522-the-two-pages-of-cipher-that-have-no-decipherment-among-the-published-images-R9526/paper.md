---
title: "Juan Manuel to Charles V, Rome, 6 June 1522 (Real Academia de la Historia, Salazar A-24, ff. 147–150; DECODE 9526): the two pages of cipher that have no decipherment among the published images"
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

Juan Manuel, the Emperor's ambassador in Rome, wrote to Charles V on 6 June 1522, a week after the imperial army took Genoa. The letter is almost wholly in cipher. It was deciphered in the Emperor's chancery at the time, and the code it uses has been reconstructed and published in recent years, so this is not a first decipherment. The DECODE database shows four images of the letter. One of them is the first page of the chancery's decipherment, which covers the first page of cipher and five lines of the second and stops in mid-sentence. The rest of the cipher, 45 lines on ff. 147v and 148r, has no decipherment among the images, and the letter is not in Bergenroth's *Calendar*. This paper reads that part with the published tables, after fixing the single signs against the chancery's own text. Of its 772 cipher tokens, 724 (93.8%) are read from the tables or from that alignment; 19 are of unsure reading, 16 are given a value from context only, and 13 are open. In the part read, the ambassador proposes to give the Emperor's galleys to a Spaniard taken prisoner at Genoa, whom the King of France will not ransom; by the description this is Count Pedro Navarro, though the code group for the name is not read. He reports that no money comes from Genoa or Naples, and sets out who should pay the army in Italy.

# 1. The letter and the record

DECODE record 9526 is "BRAH_Signatura-9/24_8": Madrid, Biblioteca de la Real Academia de la Historia, Signatura 9/24 (Colección Salazar y Castro, A-24), ff. 147–150, author Juan Manuel, status "Non-decrypted". It has four images, each of an opening of the volume.

| Leaf | Content |
|---|---|
| f. 147r | The letter, 27 lines of cipher |
| f. 147v | 24 lines of cipher, a line of filler signs, and two lines in clear |
| f. 148r | 26 lines of cipher with a few words in clear; "de Roma vi de Junio de xxii"; rubric |
| f. 148v | A postscript of four lines in clear |
| f. 149 | Blank, with the address panel and seal on the verso |
| f. 150r | Decipherment of the time, headed "Al Rey. De don Juan Manuel de Roma a vi de Junio 1522", 27 lines |

The decipherment on f. 150r gives the cipher of f. 147r and of the first five lines of f. 147v. Its last words are "puede venir con seguredad", in the middle of a sentence and at the foot of the page, so it went on. The verso of f. 150 is not among the images, and I have not seen it.

# 2. Earlier work

- **The chancery, 1522.** The decipherment that begins on f. 150r.
- **Bergenroth (1866).** His *Calendar* summarises Juan Manuel's letters of these weeks from the chancery decipherments. For 1–15 June 1522 it has one letter of his, no. 421 of 5 June (A-24, ff. 143–145). No entry cites ff. 147–150, so this letter is not calendared there. His Supplement volumes were not checked.
- **Kolosova (2017, 2024).** Her thesis and book reconstruct the ciphers of Charles V's Italian correspondence of 1521–1527 and edit 78 letters. The code used here is her "Cifra 1", the cipher of the Duke of Sessa and Juan Pérez. By two summaries of her list of letters, the only letters of Juan Manuel she edits are four of February and March 1521. I have not seen the list itself.
- **Tomokiyo (2025).** He noted that the DECODE records 9499–9529 are labelled "Non-decrypted" although the first page of the chancery decipherment is visible in most of them, rebuilt Juan Manuel's code of 1522 from those pages, and printed the deciphered opening of each letter, this one included ("Del-o de Genoua vuestra magestad esta a-vi-s-a-da …").
- **CypherSolver.** The key "KS4" for the Duke of Sessa's letters of 1523–24 (B. Dudout, on D. Bourdeau's base; MIT licence) is the same code. The repository has no reading of this record (commit 88df5c025, 25 December 2026).
- **A sister letter.** The letter of 19 May 1522 in the same volume (DECODE 9521) is in the same state, and its unglossed passage was read in the same way earlier on the same day (Prizmic 2026c).

No reading of ff. 147v–148r was found in any of these, on Zenodo, or in the issues and pull requests of that repository (searched 25 December 2026, 19:39–19:43 UTC).

# 3. Method

1. The chancery text of f. 150r was read first (section 4).
2. The cipher of f. 147r and of f. 147v, lines 1–5, was read beside it line by line. This fixes the single signs (file `signs.tsv`) and gives code groups a value from the chancery itself. Fifteen of the groups used below have their value from this alignment and are not in Tomokiyo's table: *nuc* galera, *fe* quisie-, *zul* agora, *bay* ia / ya, *dus* servi-, *jul* opinion, *bad* va, *vuc* causa, *pel* hasta, *gab* procura-, *yip* assi, *kit* mesmo, *dos* servicio, *coh* su santidad, *kiz* menester. Five of them (*fe*, *bay*, *bad*, *yip*, *coh*, and with them *fid* rey de Inglaterra, *cum* Suyços, *ben* viene, *cuq* tengo) were found afterwards in KS4 with the same values, which is a check on the alignment. The glossed page was aligned by eye and not transcribed token by token.
3. The cipher of f. 147v, lines 5–24, and of f. 148r was then transcribed, in two passes, the second at about 1.6 times the size of the images. It was read with Tomokiyo's table first, KS4 second, and third a working key from our readings of the Duke of Sessa's letters of 1523 (Prizmic 2026a, 2026b), which is the same code a year later. A group found in none of these was left open, or given a value from context and marked as such. Values from context are not counted as read.

The writer puts some words in clear inside the cipher lines. Filler signs follow most full stops, and two runs of filler stand between a pair of capital B signs.

# 4. The chancery decipherment (f. 150r)

> De lo de Genova v. mad. esta avisado segun dello me escriven, y por tanto yo no me alargo en esto, sino que cierto es aquello grandemente al proposito de su servicio, y tengo creydo que aquellos Adornos serviran lealmente por ser personas de bien y porque assi les cumple. Han querido los genoveses renderse otras vezes sin causa y agora acordaron de defenderse sin ella, assi que fue bien merecido dellos el daño que recibieron, ahunque [aun pensar?] no es tanto como ellos dizen. Yo quisiera que de alli fuera parte del exercito a Luca, porque se pudiera yr muy presto y se pusieran L o LX mil ducados; mas han querido tomar el camino de Monferrate por otras causas que no me han dicho, y agora no aprovechara amenazar a los de Luca porque el exercito estara lexos, y porque quiça estan concertados con v. mad., y assi haran los de Sena. Y no hablo en lo de Florencia hasta que se acerque a ella el visorrey de Napoles y saber con que viene. Escrivo a Prospero y al marques de Pescara y al abbad de Najera para que los soliciten que tengan de mano de v. mad. al marquesado de Monferrate por las causas que a v. mad. escrivo por esta otra carta; no se lo que querran hazer. Y de mi opinion v. mad. devria mandar que tuviessen assimesmo de su mano a Carpi, pero desto yo no les he escrito nada. V. mad. y el Rey de Inglaterra deven procurar en sostener a Suyços, como ya tengo escrito. Los de Genova dizen rehusan de tener las dos caravelas que yo escrevi que [se les?] pidiessen para llevar y traher correos de aca a España, pero es menester que lo hagan, que no gastaran en ello dos mil ducados cada año; y ahunque yo lo digo por el servicio de v. mad., tambien sera el papa servido. Yo escrivo a las galeras que se vayan luego a su santidad, y agora que es ganada Genova puede venir con seguredad

"Esta otra carta" is the letter of 5 June (Bergenroth, no. 421), which is on the marquisate of Montferrat.

# 5. The cipher of ff. 147v–148r

Words the writer left in clear are in braces. Square brackets hold a group that is not read, with its letters in italics, or a value from context only, with a question mark. A letter in square brackets inside a word is supplied.

> … a su [*huc*: plaze?]r. Estas galeras no se hallaron en lo [de] Genova, y aun [three unsure tokens] fue porque no quisieron hallarse en ello. No se la [*buc*]. Pero por las [*soc*]s que les han puesto otras vezes, y agora les ponen, seria yo de opinion que v. m. diesse cargo dellas a [*juz*], que alli fue [*hiq*: preso?], que quando determinare de servir {no creo que hara falta, y es muy [suficiente hombre?] para ello, y el lo hara de buena voluntad, y terna causa para ello}, porque el rey de Francia no lo ha de rescatar; y [*gif*: pues?] por no le aver rescatado el rey don Hernando se obligo a servir al rey de Francia, mas justo sera que sirva a v. m. faltandole el rey de Francia, siendo el español.
>
> Escrivenme de Genova que a causa del saco de la ciudad no han avido della dinero para la gente, que ha sido harto malo, en especial segun lo hazen de Napoles, que aun hasta agora no han enbiado del dinero del deposito de San Sever[…] sino [*ci*] mil ducados. Yo he buscado [*koh*: manera?] de enbiar algunos mas, ahunque son pocos, y luego espero enbiar el resto; y en lo demas procurara la presencia del visorey de aquel reyno, y enbiara recaudo al exercito.
>
> {Esta cibdad e tierra ha estado dias ha, e agora esta, para [alterarse?] cada dia por las diferencias e por […] [govierno?] que ay en ella.}
>
> Y quando el papa no oviesse recebido de v. m. otra {buena amistad} sino ave[l]la sostenido hasta agora en servicio de su santidad, no se con que gelo pueda pagar.
>
> De creer es que v. m. tiene pensado [*gem*: que?] gente quiere tener de esta que agora se paga en Italia, porque el rey de Francia publica {continuament} su venida en Italia, y despedir la gente seria conbidar a los franceses a venir, y sostener[la] es cosa inconportable para quien tiene otros […] sino gastos como tiene v. m. Figurase me que v. m. no puede escusar de pagar quarenta mil infantes españoles, y que el [*bao*] haga que la paga destos sea cierta y ordinaria como [*bao*] y [*rip*] en Italia; y que la gente alemana se deve pagar [*hit*: primero?] por el duque de Milan, [*gif*: pues?] tanto le toca, y despues por Florencia, Luca y Sena y Genova, y de todas las otras bolsas que se pudiere sacar dinero para esto, lo que no se puede hazer sin alguna [s]eguridad. De todo lo qual deven tener cargo y cuydado los [*rep*: embaxador?]es de v. m. y las [*jax*: persona?]s que v. m. diputare que esten con el duque de Milan y Florencia y Genova, porque en cada [*jun*: una?] de estas sera menester una [*jax*: persona?] de v. m.
>
> Y soy de opinion que con el [*rip*] se tenga alguna [*ran*] a [*koh*: manera?], porque el tiene menos respeto a Francia y mas respeto al [*mad*] del que tiene, [*gif*: pues?] es [*his*] del [*mad*]; y a los otros que assi mesmo son [*med*: tal?]es se deve hazer andar [*par*] derecho, porque ay bien que emendar en la fac[u]ltad destos. Todo lo qual pueden remediar, como digo, las [*jax*: persona?]s y [*rep*: embaxador?]es dichos. {De Roma, vi de Junio de xxii.}

The postscript on f. 148v, in clear:

> {Yo he despachado, en sabiendo la nueva de Genova, un correo con diligencia para que con ella se parta[n] e vayan las galeas a Barcelona a servir al papa en su venida, dexadas las otras cosas que se les digan. [Aqui van cartas de Sena para v. al.?]}

Notes on the reading.

- *se obligo*: spelled o-b-l-i-g-o. The single sign for *b* does not occur in the glossed part; it is taken from this word, from *buscado* and from *conbidar*.
- *don Hernando*: spelled do-n and six signs; the first, a large epsilon, is taken as *h* from the name.
- *saco de la ciudad*: the group *ban*; the 1523 key has *van* ciudad in "dentro de la ciudad".
- *San Sever[…]*: s-a-n, the group *dim* (se) and a group read *boc* (ver); what the deposit is I do not know.
- *gif*: three places, and "pues" fits each. It is a different group from *guf* (puede), which the letter also uses.
- *koh*: the chancery page of the letter of 19 May gives *kuh* manera (Prizmic 2026c); here the group reads *koh* in both places. I leave the value as a guess.
- *hiq*: written with a straight-tailed q. It is not *hig* (posible in the 1523 key). "Preso" is the sense.
- *rep*: the 1523 key has *rep* Duque de Ferrara, from a period clear. That does not fit a plural here ("los [*rep*]es de v. m."), so the value differs or one of the readings is wrong.
- *quarenta mil infantes*: the groups read *gom* and *mod*. Tomokiyo has *gum* quarenta; the 1523 key has *gom* quarenta and *mod* Infante, there the Infante Ferdinand. Forty thousand foot is more than the Emperor paid in Italy, so the number, the noun or both may be wrong. Do not quote this figure without a second look at the leaf.
- *fac[u]ltad*: f-a-c, an unsure sign, l-t-a-d.
- *alguna [s]eguridad*: the word begins with the starred sign that elsewhere stands for an initial *r*.
- f. 148r, lines 7–8 ("a venir, y sostenerla es cosa inconportable para quien") were read in the first pass only.

# 6. The prisoner

The man to whom Juan Manuel would give the galleys was taken "alli", at Genoa; he is a Spaniard; the King of France will not ransom him; and he bound himself to serve France because "el rey don Hernando" had not ransomed him. That is the career of Count Pedro Navarro: taken at Ravenna in 1512, left unransomed by Ferdinand the Catholic, in French service by 1515, and taken again at Genoa, which fell to the imperial army at the end of May 1522 (Rickard). Lope Hurtado's letter of 5 August 1522 in the same *Calendar* notes that "Navaro is taken prisoner". The code group for the name (*juz*) is in none of the tables, so the identification rests on the description and not on a reading of the name.

The advice was not taken, as far as his later life shows: Navarro was released after the Treaty of Madrid of 1526 and was with the French army in Italy again in 1527 (Rickard).

# 7. Counts

All counts are made by `check.py` from the transcription and value files in the data folder.

- Lines with cipher on ff. 147v (5–24) and 148r (1–26): 45. Tokens: 772 (442 code groups, 330 single signs), with 22 filler signs, 28 stop signs and 60 words in clear (55 read, 5 unsure).
- Read: 724 of 772, or 93.8%: 409 code groups (351 with Tomokiyo's value, 23 from the alignment of the glossed part, 23 with KS4's, 12 with a value from the 1523 working key) and 315 single signs.
- Not read: 48. Of these 19 are of unsure reading (4 groups, 15 signs), 16 groups have a value from context only (10 different groups), and 13 groups are open (10 different: *bao*, *rip* and *mad* twice each; *buc*, *soc*, *juz*, *ci*, *ran*, *his*, *par* once).
- The part read uses 149 different code groups; 139 have a value in the data file, 88 of them from Tomokiyo's table.

# 8. Limits

- This is not a first decipherment. The letter was read in 1522, and the code tables are Kolosova's and Tomokiyo's; KS4 is CypherSolver's.
- There is one transcription, by one reader. The 93.8% counts tokens of that transcription. A second, independent transcription would probably change some of it.
- The single signs were fixed by reading the glossed page beside the chancery text, not from a token-by-token transcription of that page. Two letters, *b* and *h*, are taken from the sense of the unglossed part.
- f. 150v was not seen. If the chancery decipherment continues there, it covers this part, and the reading above should be checked against it.
- Kolosova's list of letters was not seen, nor her book of 2024.
- The clear passages are in the writer's cursive hand and five words in them are unsure; the last sentence of the postscript is a guess.
- Print was checked in Bergenroth's volume II and by a web search only. Not checked: Gachard's *Correspondance de Charles-Quint et d'Adrien VI*, Sanuto, the *Colección de documentos inéditos*, and Martín de los Heros's life of Pedro Navarro, where a letter proposing his release might be cited.

# Acknowledgements

The manuscript belongs to the Real Academia de la Historia, Madrid, and was consulted through the DECODE database (B. Megyesi and colleagues). No image of it is reproduced here. The code tables used are those of S. Tomokiyo and of the CypherSolver project (B. Dudout, D. Bourdeau); the earlier reconstruction of the cipher is O. Kolosova's.

# References

- DECODE record 9526, <https://de-crypt.org/decrypt-web/RecordsView/9526>, accessed 25 December 2026.
- G. A. Bergenroth (ed.), *Calendar of State Papers, Spain*, vol. II, 1509–1525 (London, 1866), June 1522, 1–15: <https://www.british-history.ac.uk/cal-state-papers/spain/vol2/pp426-434>; August 1522: <https://www.british-history.ac.uk/cal-state-papers/spain/vol2/pp463-481>.
- O. Kolosova, *El lenguaje secreto de la diplomacia de Carlos V (1521–1527)*, doctoral thesis, Universitat de València, 2017 (TESEO O454374); *El lenguaje cifrado en tiempos de Carlos V (1521–1527)* (Salamanca: Ediciones Universidad de Salamanca, 2024), <https://doi.org/10.14201/0MX001>.
- S. Tomokiyo, "Correspondence in Cipher of Imperial Ambassadors Alonso Sanchez and Juan Manuel (1522)", Cryptiana, first posted 6 September 2025, <https://cryptiana.web.fc2.com/code/AlonsoSanchez.htm>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>, `targets/sessa1524/dudout/key_KS4.tsv` (B. Dudout, 29 October 2026), commit 88df5c025.
- M. V. Prizmic (2026a), "'The lesser evil, to avoid the greater': the Duke of Sessa's ciphered letter of 16 September 1523 on the eve of the conclave", working paper, <https://doi.org/10.5281/zenodo.25196630>.
- M. V. Prizmic (2026b), "Paying for the defence of Italy: the cipher passages of the Duke of Sessa's dispatches to Charles V of 11 June and 16 July 1523", working paper, <https://doi.org/10.5281/zenodo.25233281>.
- M. V. Prizmic (2026c), "Juan Manuel to Charles V, Rome, 19 May 1522 (Real Academia de la Historia, Salazar A-24, ff. 92–94; DECODE 9521): the cipher passage that has no decipherment among the published images", working paper, <https://doi.org/10.5281/zenodo.25639604>.
- J. Rickard, "Pedro Navarro, count of Oliveto, c.1460–1528", *History of War*, <https://www.historyofwar.org/articles/people_navarro_pedro.html>.
- M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in *Proceedings of HistoCrypt 2022* (Linköping, 2022), pp. 111–114.
