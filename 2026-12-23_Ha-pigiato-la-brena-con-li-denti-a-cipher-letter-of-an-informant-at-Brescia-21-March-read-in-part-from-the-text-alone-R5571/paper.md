---
title: "\"Ha pigiato la brena con li denti\": a cipher letter of an informant at Brescia, 21 March, on the young lord, \"Madona\" and a move against Bologna, read in part from the text alone (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 97; DECODE R5571)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 23 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

DECODE record R5571 is one page headed "copia", 37 lines of drawn signs without word division, with no key and no reading in the record. This paper finds the key from the text and reads the letter in part.

The cipher gives one sign to a letter, with two to five signs for the common letters, word signs for *con*, *per*, *che* and *non*, and one null. Of the 54 sign forms, 48 have a value here. Of the 1,637 signs that carry a value, 1,379 stand in words that are read (84.2%; 83.6% if eleven single signs read against their key value are counted as unread).

The letter is dated "Brixie, xxi martii", without a year. The writer thanks his correspondent for news, which he has passed to "l'amico", asks to be told "continuamente de qu[e]lo sucederà de dì in dì", and reports what the friend concludes: that things have been quiet until now by the grace of God and the goodwill of the peoples, but that it will not stay so, because "'l figliolo ... ha vera[mente] pigiato la brena con li denti e 'l vorà vivere a suo modo"; that those who "credevano esere el tuto al governo del stato se trovano malcontenti"; that opinions differ on whether he will break "contra Milano"; that on the other side infantry and men-at-arms are being raised, for which reason "confortano Madona a la guera"; and that "alcuni digono il se fa pensero de andare contra Bologna".

**A partial reading by one reader, not checked by a second. What is not settled:** no person is named in what is read and the year is not in the text; **March 1467 (Galeazzo Maria Sforza, his mother Bianca Maria, and the gathering of Bartolomeo Colleoni's forces) is my inference** and has not been checked against any source. 258 signs are unread, 37 of them in line 6. **Five signs have two values each in my key (n or a; f or qu; g or s; m or n; r or ra), and I chose between them by the sense of the word**: for at least one of them two different signs are probably hidden under one label that I cannot tell apart on the image. I have found no earlier reading; print has not been searched.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598, no. 97**, in a box of undated and unassigned cipher pieces of the Sforza chancery. DECODE R5571, one image. A small word at the head reads "copia"; 37 lines of about 46 signs follow, the last short, with a sign like a paraph below. Four signs in line 8 are struck through and are left out here. No image is reproduced here or in the data file.

The signs are drawn, not written letters: angles like a 7 (plain, with a ring or a wave above, with a foot at the left), brackets open to the left and to the right, an upturned T, uprights, single and double bars, dashes with dots, a caret, a pi, digits, and pairs of slanting strokes.

# 2. Earlier work

Searched on 23 December 2026, before the first look at the image and again before this paper was written:

- DECODE: the record has no author, date, key or transcription.
- The CypherSolver repository (clone of that day, commit 4dd5b59): R5571 stands only in the open catalogue entry for the cart. 1598 letters. No target folder; searches of its issues and pull requests for R5571 give nothing.
- Zenodo: no record for "R5571".

**Not seen:** any printed edition or study of Milanese correspondence from Brescia or about Colleoni for 1466-67; the ASMi series Potenze Estere, Venezia, where the clear original or a decipherment of the time may lie; the loose key sheets of cart. 1591 and 1597 (DECODE R5235 and following), which have not been compared with this sign stock. **A clear copy, a printed text or the key sheet would change the claim of this paper.**

# 3. The cipher and how it was found

**First transcription and the break.** Every sign was given a label, line by line. A simulated annealing search for a substitution with several signs to a letter, scored on a model of five-letter sequences of Italian with a term that holds the letter frequencies near those of Italian, gave nothing while the pair of slanting strokes was treated as a divider. With that pair taken as a sign (it is i) the first run gave Italian: *governo del stato*, *se trovano malcontenti*, *contra Bologna*.

**Second transcription.** The first decode read only in pieces, because three signs had one label: the plain 7 (e), the 7 with a foot (o) and an angular zigzag (u, v). The whole letter was transcribed again at 1.75 times magnification, a third of a line at a time, with these kept apart. On the way several values changed: the L with a ring is l, the infinity sign is r, the upright with a dot is p, the bracket with a dot is c, three uprights are *che*.

**The key** (labels are explained in `DATA_README.md`):

| letter | signs | | letter | signs |
|---|---|---|---|---|
| a | `%` `-.` `=`* | | n | `=`* `L~`* |
| b | `T` | | o | `F` `7o` `7~` |
| c | `iT` `].` | | p | `2` `|.` `|o` |
| d | `A` `[` | | q, qu | `2o` `8`* |
| e | `7` `]` `E` | | r | `q` `oo` `ooo`* |
| f | `M` `8`* | | s | `3` `9`* |
| g | `)` `9`* | | t | `6` |
| h | `10` | | u, v | `Z` `K` `#` |
| i | `//` `LL` `P` `o+o` `B` | | x | `L` |
| l | `-` `Lo` | | m | <code>&#124;</code> `L~`* |

Word signs: `2 9` con, `2 -` per, `|||` che, `~` non. Null: `=3` (three bars). Without a value: a chain of four small rings, a chain of rings with dashes, a pair of short dashes in line 2, a crossed sign in line 33, and a sign at a hole. Signs marked * have two values.

**Weak points of the key.** (1) The starred signs. `=` is n in most places and a in many (*gratia*, *facto*, *recordati*, *avisare*, *Madona*); `8` is f (*fantarie*, *conforma*, *fin*, *fora*) and qu (*quelo*, *quele*, *queste*); `9` is g (*meglio*, *gratisimi*) and s (*promisso*, *sucederà*). At 1.75 times I see no difference of shape. The count script accepts either value, so **the choice is by sense**; with two signs so common, this is the main weakness of the number in the abstract. (2) `o+o`, a pair of small rings joined by a stroke, is i in *il* and *gli*, but stands where the sense wants t in *dati*, *inteso*, *demonstration* and *certa*: two signs are probably under this label. Those four are among the eleven single signs read against the key. (3) `~` reads *non* in *nondimeno*, *non pono*, *non pare*, *non se sa*, but does not fit in six other places. (4) The transcription was made by one reader; the second pass was not compared sign by sign with the first.

# 4. The text

Word division, capitals, accents and punctuation are mine; u and v are set by sense. [ ] encloses letters I supply or correct; [...] is a stretch not read. The line-for-line reading with every unread sign is `reading.txt`; spellings such as *qulo*, *qusto*, *comuicati*, *pnsare* are what the signs give.

Ho recevuto la vost[r]a [...] io in[t]eso li avisi me haviti da[t]i; li ho comu[n]icati con l'amico [...] i ha havuti gratisimi [...] regratia, pregandovi che me vogliati avisa[r]e conti[n]uamente de qu[e]lo sucederà de dì in dì [...] sar[à] per ti tenuto secrecto. Ve sarà facto demonstra[t]ion [...] sar[ò] pi[ù] contento [...] sarà bon [...] cosa di qu[e]lo scrivi. Ti l'amico è certo, recordati fidelmente, pensando de dire el vero; ma lui conclude [...] ben le cose sono [...] tran[q]uile per più [...] fin mo', [...] cosa se atribuise a la gratia de Dio [...] a la gran benivolentia ha [...] con li populi; nondimeno non pono p[e]nsare così in l'avenire: non [...] è 'l figliolo e [...] sopra ha vera[mente] pigiato la bre[n]a con li denti e 'l vorà vivere a suo mod[o] [...] iungendo ancora [...] fin mo' el sente [...] gli è de le [...] asai in qu[e]la [c]orte [...] gli ne de qu[e]le i credevano es[s]er [...] el tuto al governo del stato [...] se trovano malcontenti, vedendo se [...] per esere [...] ha cura di facti soi [...] aspictarano in tempo. Circa qu[e]lo scriv[...] a avisare qu[e]lo [...] vole fare [...] non tante [...] e 'l fa o[g]ni dì; dico il non se sa [...] vero il dar l[i] dinari [...] scrive [...] pochi dinari che qu[e]lo voglia fare. Sono varie o[p]inione: chi di[c]e e il romp[e]rà contra Milano; [per] qu[e]sto non pare virisimile a molti [...] molti raso[ne] [...] e chi dici si fa [...] se ha da l canto de là [...] se vocifera il se fa provision [...] per fantarie asai, per [...] gente d'arme, per se fa venir e qu[e]lle i sono fora del paisi; per i[l] che confortano Madona a la guera. Per qu[e]sto conforma più a li homini; alcuni digono il se fa pensero de andare contra Bologna ad instantia de [...] per con favore de [...] gli sono inimicisimi. Per qu[e]sto ancora ha [...] li rasone [...] fa conto d'esere infin de la [...] che de qu[e]ste cose non se pò dare vero iudicio fin [...] se vederà [...] li efecto. [I]o stare su l'aviso; per in[ten]dendo alcuna cosa cer[t]a ve ne avisar[ò] [...] vogliati fare el simil[e], che a mi de qu[e]lo acaderà de dì in [d]ì [...] non poresti fare cosa più grata a la [...] me ha promisso de mandarvi [...] al presente qu[e]lo gli [...] a domand[a]re [...] meglio farà [...] la venire, facendo vui [...] ha spera[...]. Brixie, xxi martii.

*In English, as far as it is read.* I have received your [letter] [...] I have understood the news you gave me; I have passed it to the friend [...] who was very glad of it [...] thanks, and begs you to keep me told of what happens from day to day [...] it will be kept secret by you [or: for you]. [...] As to what you write, the friend is sure of you; remember [me] faithfully, meaning to tell the truth. But he concludes that although things have been quiet for a long time until now, which is put down to the grace of God and to the great goodwill he has with the peoples, one cannot think it will be so in future: the son [...] has truly taken the bit between his teeth and will live in his own way [...] there is much [...] in that court [...] those who believed they were everything in the government of the state find themselves discontented, seeing themselves [set aside?] [...] he minds his own affairs [...] they will wait for their time. As to what [...] to report what he means to do [...] I say that the truth is not known about the giving of the money [...] little money, whatever he may want to do. Opinions differ: some say he will break against Milan; that does not seem likely to many, for many reasons [...] From over there it is rumoured that provision is being made for a good deal of infantry and for men-at-arms, and that those who are out of the country are being brought in; for which reason they urge Madonna to war. [...] some say that a move against Bologna is being thought of, at the instance of [...] with the favour of [...] who are their bitter enemies. [...] no true judgment can be given on these things until the effect is seen. I shall stay on watch, and on learning anything certain I shall tell you [...] please do the same, for what happens here from day to day [...] you could do nothing more welcome [...] has promised to send you now what [...] Brescia, 21 March.

# 5. Date and persons: inference, not proof

- **The place.** Brescia was Venetian. A man there who gathers news about a ruler's court, about Milan and about soldiers being raised, and who sends it in cipher to a correspondent with whom he has a common "amico", is an informant of the Milanese side or of someone close to it. That the piece lies in the Sforza chancery, marked "copia", fits a deciphered or copied intercept as well as a letter received; I cannot tell which.
- **The year.** "'l figliolo" who has taken the bit between his teeth and will live his own way; men who thought they ran the state and are now discontented; "Madona", whom some urge to war; doubt whether "he" will break against Milan; troops gathering and talk of a move on Bologna. This reads like the first year of Galeazzo Maria Sforza (duke from March 1466), who within about a year pushed aside his mother Bianca Maria and his father's counsellors, with Bartolomeo Colleoni, whom the duke held to be a dangerous enemy, gathering forces in Venetian territory west of Brescia before the campaign that ended at Molinella, near Bologna, on 25 July 1467, where Bologna stood with Milan and Florence. **That would make the date 21 March 1467. It is an inference from the content.** If it is right, "he" who may break against Milan is Colleoni, and "Madona" may be Bianca Maria; but the same words could be made to fit another young lord, and no name is read.
- **The persons.** Writer, correspondent and "l'amico" are not named in what is read. Line 35 begins with a group that may be a name (*icorl*).

# 6. What is open

- Line 6 (37 signs), the middle of line 1, and parts of lines 9, 12, 16 to 20, 23, 24, 29, 30 and 36.
- Whether `=`, `8`, `9` and `o+o` are each two signs; a look at higher magnification at the places listed in section 3 would settle it.
- The five signs without a value, two of which stand where a name or title is expected (after *con favore de l[...]*, after *vui*).
- A second transcription by another reader.
- The year, the persons, the key sheet, and whether a clear text survives.

# 7. Data

`transcription.txt` has every sign, line by line, with the labels explained in `DATA_README.md`; `key.json` the allowed values of each sign; `reading.txt` the reading line for line, with unread stretches in angle brackets and single signs read against the key in square brackets; `check.py` tests that every line of the reading can be spelled from the transcription with the key and recounts the numbers of this paper. Transcription and reading were made by one reader from the DECODE image on 23 December 2026, the first pass at about 1.2 times and the second at 1.75 times magnification.

# References

- DECODE database, record 5571: https://de-crypt.org/decrypt-web/RecordsView/5571
- Megyesi, B., et al. (2020). Decryption of historical manuscripts: the DECRYPT project. *Cryptologia* 44(6), 545–559.
- CypherSolver repository: https://github.com/dbourdeau/cyphersolver (clone of 23 December 2026, commit 4dd5b59); its Italian text files were the text for the letter model.
- For the general course of events only, not checked against sources: Wikipedia, "Sforza Maria Sforza" (Bianca Maria as adviser to Galeazzo Maria and her removal after about a year), "Battle of Molinella" (25 July 1467); exhibition panels on Medea Colleoni held in the repository of the Università degli Studi di Milano (air.unimi.it), for the duke's view of Colleoni as an enemy.
