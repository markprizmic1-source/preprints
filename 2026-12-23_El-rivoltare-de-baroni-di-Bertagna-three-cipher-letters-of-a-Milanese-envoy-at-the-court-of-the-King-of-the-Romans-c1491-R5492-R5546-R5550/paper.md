---
title: "\"El rivoltare de' baroni di Bertagna\": three cipher letters of a Milanese envoy at the court of the King of the Romans, about 1491, read from the text alone (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, nos. 18, 72 and 76; DECODE R5492, R5546, R5550)"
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

DECODE records R5492, R5546 and R5550 are three unsigned and undated letters in one cipher: 58 lines, 1,790 signs, no word division, no key and no reading in the record. This paper finds the key from the text and reads the letters in part.

The cipher gives one sign to a letter, with two to four signs for the common letters, word signs for *che*, *non*, *per*, *et* and for the person addressed, and eight sign forms that mean nothing. Of the 62 sign forms, 49 have a value here. Of the 1,614 signs that carry a value, 1,452 stand in words that are read (90.0%; 89.5% if eight one-sign slips inside read words are counted as unread). By letter: R5550 92.0%, R5546 91.1%, R5492 84.4%.

The writer is an envoy of the Duke of Milan at the court of the King of the Romans. In R5550 he reports on men "che vengono da questa impresa de Zenoa", fears that a "praticha" will be accepted by the King after those men have been with "Madama de Burbona", names "miser Obie[t]o" and "el governatore", and begs: "V. Ex. per cosa del mondo ... nomini me, che io saria disfacto". In the postscript R5546 he fears that the King's affairs will not be as lucky this year as last: "el rivoltare de' baroni d[i] Bertagn[a] fa che 'l zogo vinto ritornar ... perduto", and there is news that "Monsignore de Libreto" is in Brittany. In R5492 he writes of an audience, of what "questi signori" say in "[que]sta dieta" for and against the Duke, of "la presa de Nantes", and of the public report that the Duke "haveva facto l'homagi[o] al Re de Franza", with "quanta indignatione et molestia" for "[q]uesta natione".

**A partial reading by one reader, not checked by a second. What is not settled:** the writer is not identified and no letter is dated. The names place the letters in the Breton war of Maximilian against Charles VIII, **about 1491, and R5492 most likely during the royal diet of Nuremberg in the spring of 1491; that is my inference** (the list from which I worked had "c. 1516"). 162 signs are unread, and three lines of R5550 and several stretches of R5492 give no sentence. **Of the 46 sign labels corrected after the first transcription, 32 were corrected from the sense of the word alone**, mostly in pairs of signs that I cannot tell apart safely on the image (h with one or two bars, the plain and the dotted psi, the plain and the crossed 8). I have found no earlier reading; of the print for 1491 only the Calendar of State Papers, Milan, has been looked at.

# 1. The documents

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598**, a box of undated and unassigned cipher pieces of the Sforza chancery. No image is reproduced here or in the data file.

| DECODE | no. | what it is | lines | signs |
|---|---|---|---|---|
| R5550 | 76 | two pages, all in cipher: 27 lines and 6 lines. An interlinear insertion in line 12 with a note in the left margin | 33 | 1,055 |
| R5546 | 72 | a slip headed "post scripta" in clear, then 7 lines of cipher | 7 | 248 |
| R5492 | 18 | one page, the upper left corner torn away, so that lines 1 to 10 begin inside the line. 18 lines of cipher with one passage struck through, then six lines in clear, and "Idem ut in litteris" at the foot | 18 | 487 |

The three are in three different hands with the same stock of signs; one key reads all three, with the differences set out in section 3.

**The clear lines of R5492** (read at low magnification, to be checked): "In questa dieta se dice che lo Re obtenerà X^m^ persone per la impresa de B[er]tagna, et cum epse se crede anderà M. Zorzo Everstein, in modo che cum una bona somma de Inglesi et Spagnoli, quali se dice che li serano, se fa conto che poterano stare in campagna contra Francesi; tutta volta non se ne po ben intendere el vero nisi finita la dieta, quale se crede [...] anchora uno quindeci giorni al meno. Rac[omando]mi sempre alla Ex. [V.]"

# 2. Earlier work

Searched on 23 December 2026, before the first look at the images and again before this paper was written:

- DECODE: the three records have no author, date, key or transcription.
- The CypherSolver repository (clone of that day, commit 4dd5b59): the three records stand only in the open catalogue entry for the cart. 1598 letters and, as "clear letters with cipher passages", in the notes of its target `sforza1598`. No target folder; searches of its issues and pull requests for 5492, 5546 and 5550 give nothing on these records.
- Zenodo: no record for "R5492", "R5546" or "R5550".
- The web: nothing on these pieces.
- Calendar of State Papers, Milan, 1491 (nos. 435 to 450): one piece from Nuremberg, of 1 June 1491, a copy of a letter to Giovanni Bentivoglio on the King of the Romans and Brittany (no. 439). It is not one of these letters. Erasmo Brasca, often the Milanese envoy to Maximilian in later years, writes from France in August to October 1491 (nos. 440 to 447).

**Not seen:** Deutsche Reichstagsakten, Mittlere Reihe, vol. 4 (the assemblies of 1491 to 1493), which may print or cite Milanese reports from the diet; the ASMi series Potenze Estere, Alemagna, where a clear copy or a decipherment of the time may lie; Calvi's and later work on the Sforza and Maximilian. **A clear copy or a printed text would change the claim of this paper.**

# 3. The cipher and how it was found

**Transcription.** Every sign was given a label, line by line. A stroke like a small crossed tail follows a quarter of all signs. It is not a sign: d, m, n and h never stand without it, and with x, r, f, q, t, R, 4 and 6 it makes a second sign (x is c but x with the tail is l; R is z but R with the tail is *che*). Tail and letter were therefore taken as one label.

**The break.** The three letters together were given to a simulated annealing search for a substitution with several signs to a letter, scored on a model of five-letter sequences built from 1.27 million letters of Italian, with a term that holds the letter frequencies near those of Italian. Five of eight runs ended at the same score, and their decode of R5550 had Italian in it: *questa impresa*, *tengo per certo*, *sforzeromi*, *in ogni modo*, *tempi d'inverno*. The same program solves a control of the same size, 1,850 letters of a letter of 1472 under 61 signs with 8% of the signs made wrong.

**By hand.** The rest came from words. *tengo per certo* is followed by one sign and a clause, so that sign is *che*; a second sign with a double tail gives *non* (*non reesca*, *se non che temo*). Four signs fall out wherever a word is whole without them: *or[9]atore*, *niuna [9] altra*, *po[6]tuto*, *qu[o+o]esto*. A T-shaped sign stands five times where the person addressed is the subject: "ma [T] per cosa del mondo ... nomini me", "però [T] provederà", "disi che [T] haveva facto l'homagi[o] al Re de Franza". I print it V. Ex., after "alla Ex." in the clear lines of R5492; it could be another form of address or "el Duca".

**The key** (labels are explained in `DATA_README.md`; the full table with counts is `key.tsv`):

| letter | signs | | letter | signs |
|---|---|---|---|---|
| a | `d/` `D` | | n | `n/` `n//` `b^o` |
| b | `3` | | o | `m/` `m//` |
| c | `x` `-c` `π` | | p | `7` `8+` |
| d | `y` `X` | | q | `+` `PP` |
| e | `Q` `q` `q/` `q+` `4/` | | r | `w` `P` `I` |
| f | `t` `t/` | | s | `o` `4` |
| g | `8` `s` | | t | `h/` `H` `h` |
| h | `h1` | | u, v | `f` `f/` |
| i | `r` `r/` | | z | `R` |
| l | `x/` `Y` | | ll | `b^c` |
| m | `t^a` `t^c` | | | |

Word signs: `R/` che, `R//` non, `Pp` per, `N` et, `T` the person addressed. Nulls: `9`, `6`, `6/`, `ii`, `o+o`, `p`, `b/`, `b^u`. Without a value: `n`, `b`, `x//`, `h^u` and one sign at a hole.

**The three hands differ.** In R5492 `P` is q (*P f* = *qu*) and `PP` and `b^o` are nulls; that hand also uses far more nulls (82 of 487 signs). In R5546 the sign I label `9` is sometimes that scribe's q; I have kept it a null, so *s[e]rà* in its last lines is spelled *sra* in the decode.

**Weak points of the key.** (1) `H` and `h1`, `y` and `Y`, `8` and `8+`, `4` and `3` are pairs of look-alikes. Where I could not see the difference I chose the label by the word; `corrections.tsv` lists all 46 changed labels, 14 from a second look at the image and 32 from the sense alone. (2) `T`, `Pp`, `N`, `π`, `b^c` rest on five occurrences or fewer each. (3) No key sheet has been matched: Cremona, ms. Albertoni 97 (DECODE R2853) ends before these years, and I have not searched the later keys of cart. 1597 for this sign stock.

# 4. The text

Word division, capitals, accents and punctuation are mine; u and v are set by sense. [ ] encloses letters I supply or correct; [...] is a stretch not read (the signs have values but give no word I accept); *che*, *non*, *per*, *et* and V. Ex. are also written with their word signs. The line-for-line reading with every unread sign is `reading.txt`.

**R5550.** Cum dicti che vengono da questa impresa de Zenoa [...] che [...] et [...] correro, quale vene sempre di per [...] diligentia in principio [...]tra novitate. Però io tengo per certo che [...] non [...] partiti per fare novitate di là, maxime per haverni tanti altri indicii che ho scripto [...] da praticha che elli non li fano dubio, perché non reesca che la sia mo asceptata da lo Re; e non ne so altro, se non che temo che, esendo ell[i] stati nel venire da Madama de [B]urbona co[m]unicarli tuto, elli gli [...] habino tirata; che in tale caso pochi di qua li contradiriano. Sforzeromi int[e]ndere quello ne seguirà et avisarò n[e] volando. Ma V. Ex. per cosa del mondo, in fare le provisione che li parerano necesarie, [...] nomini me, che io saria disfacto. Se questa praticha de' esere segura, che elli hano havuto a dire, el saria forza che elli haves[...] guadegnat[...] miser Obie[t]o o el governatore, a mio iudicio; tutavolta [...] ne so altro, ma penso ben che niuna altra cosa havese potuto fare cambiare lo oratore regio de venire a V. Ex. da Zenoa, che se era invitato, se [...] qualche novo partito [...] che li fo dato speranza. Però V. Ex. provederà et [...] stare advertito che in ogni modo, se costoro non cambieno [...] natura, etiam che 'l partito [...], che doverano es[se]re più presti in questo che in le altre cose, maxime a questi tempi d'inverno.

*In English, as far as it is read.* With the said men who come from this enterprise of Genoa [...] a courier, who always comes [...] diligence. But I hold it certain that [...] have not left to make any stir over there, above all because I have so many other signs of it, which I have written [...] of a dealing which they do not doubt, because it will not fail to be accepted now by the King. I know no more of it, except that I fear that they, having been with Madame de Bourbon on their way to tell her everything, have drawn [her into it?]; and in that case few here would speak against them. I shall try to learn what follows and shall report at once. But Your Excellency, for nothing in the world, in making the provisions that seem needful, [must] name me, for I should be undone. If this dealing is to be safe, as they have been heard to say, they would have had to win over [...] messer Obietto or the governor, in my judgment; still I know no more, but I do think that nothing else could have made the King's envoy change his mind about coming to Your Excellency from Genoa, to which he was invited, unless some new offer [...] of which he was given hope. So Your Excellency will provide and [...] be on guard that in any case, if these men do not change their nature, [...] they will be quicker in this than in other things, above all in this winter weather.

**R5546** (after "post scripta"). Io temo che le cose de questo Re, che l'habino ad esere questo ano sì felice che quelli del pasato; e 'l rivoltare de' baroni d[e] Bertagn[a] fa che 'l zogo vinto ritornar che perduto [...]. È un'altra nova, che Monsignore de Libreto [...] in [Be]rtagna, il che se s[e]rà, che se [...], s[e]rà de gran momento.

*In English.* I fear for this King's affairs, whether they will be as lucky this year as in the year past; and the turning of the barons of Brittany makes the game that was won a lost one [...]. There is other news, that Monsignor d'Albret [...] in Brittany; if that is so [...] it will matter greatly. (The sense of the first sentence needs a negative that I do not find in the signs.)

**R5492.** [...] de la audiencia mi a [...] è [...] proceduta da [...] piacere per queste [...] che [...] de le quale sono cer[...]ato che per questi signori [in que]sta dieta ne sono dicte quelle molte [...] per e contra V. Ex. [...] del Re de Franza, che [...] e li [...] e de la presa de Nantes fu [...] secundo mi è dicto [...] che publicamente disi che V. Ex. haveva facto l'homagi[o] al Re de Franza et che li dava [...] ducati et obligata si mandar di qua [...] ad ogni sua richiesta, in mo[d]o che [...] potria dir quanta indignatione et molestia ne [...] presa per [q]uesta natione.

*In English.* [...] of the audience [...] of which I am [assured?] that by these lords in this diet many [things] are said of it, for and against Your Excellency [...] of the King of France [...] and of the taking of Nantes [...] as I am told [...] that it was said in public that Your Excellency had done homage to the King of France and gave him [...] ducats and was bound to send [...] at his every call, so that one could [hardly] say how much anger and annoyance this nation has taken at it.

# 5. Date and persons: inference, not proof

- **Brittany.** "La impresa de B[er]tagna" for which "lo Re" is to raise ten thousand men at a diet, with English and Spanish help against the French; "el rivoltare de' baroni di Bertagna"; "Monsignore de Libreto" (Alain d'Albret) in Brittany; "la presa de Nantes". These belong to the last phase of the Breton war. Maximilian, King of the Romans, called a royal diet to Nuremberg for 13 March 1491, and was pressed there by the attack of Charles VIII on Brittany (see the references). The general histories put the fall of Nantes to the French, through Albret, in March 1491; I have not checked that date against a source. **R5492, written during a diet that was to last "another fortnight at least", most likely belongs to Nuremberg, spring 1491.**
- **R5550** ends "a questi tempi d'inverno", so it is a winter letter: 1490-91 or 1491-92. R5546 says "questo ano" against "quelli del pasato" and may stand early in a year. I do not know whether the three were sent together; R5546 is a postscript to a letter that is not named.
- **Genoa.** R5550 opens with men "che vengono da questa impresa de Zenoa" and names "miser Obie[t]o" and "el governatore". Genoa was under Milan in these years with a ducal governor, and Obietto Fieschi was a leader of the Genoese exiles; I offer these two identifications as likely, not as shown. "Madama de Burbona" is Anne of France, lady of Beaujeu and Duchess of Bourbon, who governed for Charles VIII.
- **The homage.** R5492 has the diet angry at a report that the Duke had done homage to the King of France, with a payment in ducats and a promise of service. The letter does not say for what; Genoa is the natural guess.
- **The writer** is an envoy who has audiences, hears the princes at the diet and writes "Racomandomi sempre alla Ex." He is not named. "M. Zorzo Everstein" of the clear lines is a captain of the King (Georg von Ebenstein?), not identified here.

# 6. What is open

- R5550 line 2 after *de Zenoa*, the first words of line 3, parts of lines 4, 6 and 8, and line 27; R5546 the end of line 4 and parts of lines 5 and 6; R5492 the torn beginnings of lines 1 to 10, the numbers before *ducati* (line 13), the end of line 14 and the struck passage of line 13.
- The negatives: R5550 "[...] nomini me" and R5546 "che l'habino ad esere" need a *non* that I do not see; the sign before *nomini me* may be the double-tailed `R//` and not `R/`.
- *asceptata* (R5550 line 10) is what the signs give; I take it for *acceptata*.
- The value of `T`, and whether `H` is one sign with two values or two signs.
- A second transcription by another reader, above all of R5492.
- The key sheet, the writer, the dates.

# 7. Data

`transcription.tsv` has every sign of the three letters with record, line and position; `key.json` and `key.tsv` the key with the per-record differences and the count of each sign; `reading.txt` the reading line for line, with unread stretches in braces and one-sign slips in square brackets; `corrections.tsv` the 46 labels changed after the first pass and on what ground; `decode.py` prints the letters the key gives; `check.py` tests that the reading is exactly what the key gives for the transcription and recounts every number in this paper. Transcription and reading were made by one reader from the DECODE images at 0.5 to 2 times magnification on 22 and 23 December 2026; lines 1 to 15 of R5550 and lines 1 to 4 of R5546 were read a second time with the key in hand, the rest once, with second looks at single places.

# References

- DECODE database, records 5492, 5546, 5550: https://de-crypt.org/decrypt-web/RecordsView/5550
- Megyesi, B., et al. (2020). Decryption of historical manuscripts: the DECRYPT project. *Cryptologia* 44(6), 545–559.
- CypherSolver repository: https://github.com/dbourdeau/cyphersolver (clone of 23 December 2026, commit 4dd5b59); its file `targets/it1583/asl1883.txt` and Italian decryption files were the text for the letter model.
- Calendar of State Papers and Manuscripts in the Archives and Collections of Milan, 1385–1618, ed. A. B. Hinds (London, 1912), 1491, nos. 435–450: https://www.british-history.ac.uk/cal-state-papers/milan/1385-1618
- Historische Kommission bei der Bayerischen Akademie der Wissenschaften, list of the imperial assemblies 1486–1518 (Deutsche Reichstagsakten, Mittlere Reihe): the royal diet of Nuremberg, called by King Maximilian on 17 February 1491 for 13 March. https://www.historischekommission-muenchen.de/fileadmin/user_upload/dateien/abteilungen/Deutsche_Reichstagsakten/RTA_Mittlere_Reihe/ListeReichstage1486-1518.pdf
