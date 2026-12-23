---
title: "\"Zobia pasata da matina\": a cipher letter of Antonio da Romagnano to Francesco Sforza on the coup of Thonon, 12 July 1462, read with its key (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 52)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 22 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

A letter of twenty-eight lines and a subscription, written entirely in cipher, is kept in the Archivio di Stato di Milano (Carteggio Visconteo-Sforzesco, cart. 1598 no. 52; DECODE record 5526). The DECODE database and the catalogues that list it give no key, reading, writer or date. Its key is in the Milan key register now in Cremona (Biblioteca Statale, ms. Albertoni 97, f. 123v), headed "Mediolani die xvij Maij 1462. Cum d. Antonio de Ro[magna]no". With that key the whole letter reads: of 1,087 cipher signs, every one has a value, 6 forms are doubtful and 5 are the writer's slips.

The letter is addressed to a prince, in context Francesco Sforza, duke of Milan, and dated "Ex Sancta Uictoria die xij Iullii". It is signed "Antonius cancelarius" followed by the sign for the Duke of Savoy. The year is 1462. Most of it is a report of the coup by which Philip of Savoy, later called Philip Lackland, seized his father's ministers at Thonon. "Last Thursday morning", at sunrise, Philip rode into Thonon with the count of Gruyère and many gentlemen and went straight to the castle and to the chamber of the lord of Varax, the marshal, who was killed there and had his throat cut. Giacomo di Valperga, the chancellor, and his son Aluixe were seized, bound and led away on two horses, "no one yet knows where", and "his" house and goods were put to the sack. The writer had this from an eyewitness. In 1462, 12 July fell on a Monday, so the Thursday meant is 8 July. That gives the coup a day, which the printed relation of it does not.

The letter adds news from France. Louis XI wants Maria of Savoy at his court and means to marry her to the son of the count of Saint-Pol, "a practice of messer Giacomo [Valperga] in despite of Your Lordship". The king is at Amboise near Tours and is fitting out an armada "to send to Valenza in favour of the King of Aragon". He has told the writer's messenger that he means to be in Lombardy before Michaelmas. Dunois has been at Lyon for some days, and the duchess of Orléans has had "a fine son", the future Louis XII, born on 27 June 1462.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598 no. 52**, DECODE record 5526 (image IMG_R5526_I30600_P, 1832 × 1685 pixels).

- **Layout.** One leaf with twenty-eight lines of cipher and a subscription line, also in cipher. The writer leaves a space between words.
- **Clear writing.** Only three things are in clear: the figure ".xij." of the date, and the raised ending "re" of the abbreviation S^re^ (*signore*), which occurs four times. The figure and the four endings make the five places in clear that the data file counts.
- **Cut-off line.** A line above the first is cut off at the upper edge of the image; only the feet of a few signs show, and it is not read here.

No image of the letter or of the key is reproduced here or in the data file.

The key is in the register of Milanese cipher keys of the 1450s to the 1470s that is now **Cremona, Biblioteca Statale, ms. Albertoni 97**, DECODE record 2853 (image IMG_R2853_I19331_P133, left page = f. 123v). The sheet is headed "Mediolani die xvij Maij 1462. Cum d. Antonio de Ro^no^", with the ending -no raised. The day could also be read xxvij. I read the name as Ro[magna]no.

# 2. Earlier work

**Catalogues and repositories.**

- The DECODE record gives no key, reading or date.
- The CypherSolver catalogue lists the record without a reading, under entry 2645.
- I searched the CypherSolver repository's files, issues and pull requests (to commit 29581e9, 23 December 2026), Zenodo, and the open web on 22 December 2026, and found no reading, key or claim for it.

**Printed sources.**

- The coup of Thonon is described in an anonymous French relation, printed by L. Ménabréa in 1859 and again by E. Bollati in 1877. Neither prints or mentions this letter.
- The first volume of B. de Mandrot's *Dépêches des ambassadeurs milanais en France* (1461–1463) has nothing on Thonon, Varax or Romagnano in 1462.

**Not seen.** I have not seen the works most likely to use the Milanese despatches on these events:

- F. Gabotto, *Lo Stato sabaudo da Amedeo VIII ad Emanuele Filiberto* I (1892);
- M. C. Daviso di Charvensod, *Filippo II il Senzaterra*;
- E. Colombo, *Iolanda duchessa di Savoia* (1894).

One of them may cite a clear copy or a decipherment of the time; see § 9.

# 3. The key and the cipher

The sheet of f. 123v has 162 entries:

| kind of entry | entries on the key | used in this letter |
|---|---|---|
| letters (21: *a*–*z* without *j*, *k*, *v*, *w* and *y*; *u* serves for *v*) | 48 | 43 |
| syllables of two letters (*ab* … *ox*) | 70 | 45 |
| double letters (*bb* … *tt*) | 11 | 3 |
| words (*che*, *como*, *non*, *perche*, *quando*, *qua*, *que*, *qui*, *la Signoria Vostra* …) | 12 | 9 |
| names (the Pope, the Emperor, the kings of France, Aragon and England, King René, King Ferrante, Duke John, the dukes of Savoy, Orléans, Burgundy and Modena, the marquis of Montferrat, Venice, Florence, Genoa) | 16 | 4 |
| nulls | 5 | 5 |
| all | 162 | 109 |

Most letters have two or three signs, built on a long-tailed *b*-like stroke. The strokes are told apart by marks: a bar at the top of the ascender, a crossed ascender or tail, ticks up or down on the tail, a dot above or below, a small letter raised over the tail or set beside it, or a figure joined to the tail. The syllables are drawn from four other families of signs, the words from a *q*-like sign with marks, the names from a *d*-like sign with marks, and the nulls from rings. The labels used in the data file describe each sign in ASCII (for example `B+` = *b* with a bar and cross at the top; `b^o` = *b* with a raised *o*; `p-^e` = the syllable sign *et*).

Two forms differ between the key and the letter. The key's word sign for *qua* is drawn like a 7, while the letter writes a plain *q*. In the letter, the raised *o* is often left open and looks like *c*; I read it as *o* throughout.

# 4. How it was read

The letter was matched to the key sheet by the shapes of its signs, among the Albertoni 97 sheets of the early 1460s. Both were then read sign by sign from the DECODE images, at four to ten times magnification, and each sign was given one label. The key table gives one value to each label, and a short script decodes the transcription with that table, one value for each sign, with no language model and no guessing. The script's output is printed in the data file. What I have added in § 5 is capitals, accents, punctuation, *v* for consonantal *u*, the expansion of the name signs and of S^re^, and the few letters the writer left out.

# 5. Text

Cipher is printed in roman type; *italics* mark the writer's clear. [ ] is a letter supplied, or the value of a name sign; ( ) expands an abbreviation. The numbers are the lines of the leaf.

(1–2) Illust[r]issime princeps, io me recomando a la Signoria Vostra. Et como essa à piacere sapere de le cosse occurente, (3–6) sapia la Signoria Vostra como zobia pasata da matina lo ilustre Filipo monsegnor de Savoia, acompagnato del conte de Gruere e da molti altri gentilomini, al levare del sole intrò in lo loco de Tonono, (6–9) et recta via se n'andò al castelo, et desmontato che fu andò a la camera del S(igno)*re* de Varax, et lì per alcuni fu morto le dicte S(igno)*re* de Varax, et li fu taliata la gola. (9–11) Posa fu piglato et impersonato meser Iacobo de Valperga et so figlolo Aluixe, et menati fora ligati sussa dui cavali, a quale loco non se sa ancora. (11–13) Et questo ho per persona qui era in lo dicto loco et qui vidi ligati; et sua casa et roba misa a sacomano.

(13–18) Item c[r]edo la Signoria Vostra sapia como [Re de Franza] ha voluto havere la ilustre madamisela Maria de Savoia, et como ho per uno mio messo, qui è venuto de Franza, che [Re de Franza] la vole maritare al figlolo del S(igno)*re* de Sancto Paulo, qui se dice esser grando S(igno)*re* in Franza, et se ten que [Re de Franza] habia complito dicto matrimonio. Et questa fu pratica de meser Iacobo in dispecto de la Signoria Vostra.

(18–21) Item lo [Re de Franza] è in Amboixa apreso a Torx, et fa armata grosa per mandare a Valenza in favore del [Re de Aragona]. Et lo [Re de Franza] ha dicto al mio messo che infra Sancto Michaele vole esser in le parte de Lombardia.

(21–22) Ulterius credo la Signoria Vostra sapa como monsegnor de Dunois venè in queste parte, et za più iorni è in Lione; non mena però granda compagnia.

(23) Item ho litera d'Ast como madama del [Duca d'Orliens] ha habiuto uno belo figlolo.

(24–27) Item è rimasto uno altro mio messo cum lo [Re de Franza]; e quando haverò altro certo de Franza et de Savoia, ne farò avissata la Signoria Vostra, la quale non se maruegla se più tosto non ho rescricto a la Signoria Vostra, perché aspectava havere nove certe. Non altro, salvo iterum me recomando a la Signoria Vostra, la quale Dio preserva. (28) Ex Sancta Victoria die *.xij.* iullii.

(29) E(xcellentie) D(ominationis) servitor Antonius cancelarius [Duca de Savoia].

**Notes on the text.**

- **Words the writer left short.** l. 1: *illustissime*. l. 13: *cedo*, written c + *ed* + o.
- **Signs whose value is not the one the word needs** (slips):
  - l. 11: *ancoca*, the syllable *oc* for *or*.
  - l. 17: *complus o*, the syllable *us* for *it*.
  - l. 21: *momsegnor*, *om* for *on*.
  - l. 22: *eompagnia*, the *e*-sign for the *c*-sign, which differs from it only by the bar.
- **The writer's word divisions kept:** *a compagnato* (l. 4), *a preso* (l. 18).
- **Abbreviation sign written twice.** In ll. 25 and 27 the writer puts *la* in cipher before the sign for *la Signoria Vostra*.
- **Spellings.** *Torx* is Tours. *Le dicte S^re^* (l. 8), *que* (l. 17) and *qui* for *chi* (ll. 12, 15, 16) are the writer's Piedmontese or French habits.
- **Subscription.** The expansion of *E. D.* is a guess.

# 6. Translation

Most illustrious prince, I commend myself to Your Lordship. As Your Lordship likes to know what is happening, be it known to Your Lordship that last Thursday morning the illustrious Philip, monseigneur of Savoy, with the count of Gruyère and many other gentlemen, entered the town of Thonon at sunrise and went straight to the castle. When he had dismounted he went to the chamber of the lord of Varax, and there the said lord of Varax was killed by some of them, and his throat was cut. Then messer Giacomo di Valperga and his son Aluixe were seized and imprisoned, and led out bound on two horses, to what place is not yet known. This I have from a person who was in that place and who saw them bound. And his house and goods were put to the sack.

Item, I believe Your Lordship knows that [the King of France] has wanted to have the illustrious mademoiselle Maria of Savoy. I have it from a messenger of mine, who has come from France, that [the King] means to marry her to the son of the lord of Saint-Pol, who is said to be a great lord in France, and it is held that [the King] has concluded the said marriage. This was a practice of messer Giacomo, in despite of Your Lordship.

Item, [the King of France] is at Amboise near Tours, and is fitting out a large armada to send to Valenza in favour of [the King of Aragon]. And [the King of France] has told my messenger that before Michaelmas he means to be in the parts of Lombardy.

Further, I believe Your Lordship knows that monseigneur de Dunois came into these parts and has been at Lyon for several days now; he does not bring a large company, however.

Item, I have a letter from Asti that madame [of the Duke of Orléans] has had a fine son.

Item, another messenger of mine has stayed with [the King of France]. When I have anything more certain from France and from Savoy I will let Your Lordship know of it. May Your Lordship not wonder that I have not written back sooner: I was waiting for certain news. Nothing else, save that I commend myself again to Your Lordship, whom God preserve. From Santa Vittoria, 12 July.

Your Excellency's servant Antonius, chancellor of [the Duke of Savoy].

# 7. Commentary

## 7.1 Date

The letter gives day and month, but no year. The year 1462 follows from three things:

- the key sheet is dated in May 1462;
- the coup at Thonon, in which the chancellor Valperga was seized and the marshal Varax killed, is of July 1462;
- Louis, son of Charles duke of Orléans and Marie of Cleves, later King Louis XII, was born at Blois on 27 June 1462. That is the "fine son" of whom the writer had a letter from Asti, a city of the duke of Orléans.

In the Julian calendar, 12 July 1462 was a Monday. "Zobia pasata", last Thursday, is therefore 8 July 1462, and the letter was written four days after the coup. Santa Vittoria is probably Santa Vittoria d'Alba in Piedmont, some 220 km in a straight line from Thonon.

## 7.2 The coup at Thonon

The relation printed by Ménabréa and Bollati tells the story from Philip's side.

- **Before the coup.** Philip, holding a command over the king of France's troops at Asti, left Asti and rode into Savoy. At a place it calls "Talain" he met the count of Gruyère and the lords of Yolan and Escoran. He had already sent the bastard of Rochechouart with a few archers to Thonon, where the duke and duchess were staying with the chancellor Valperga, the marshal Varax and the marshal de Seyssel. His men gathered at La Chapelle, half a league from Thonon.
- **The night at La Chapelle.** They spent a night there, and the enterprise nearly broke up when word came that the chancellor was lodged in the castle.
- **The morning.** At about four in the morning they rode into Thonon. In the castle Varax was killed by the bastard of Rochechouart. Valperga and his son Louis, lord of "Ropoul", were taken and led out of the castle by ten or twelve archers, and the archers plundered Varax's chamber. Valperga was led to Morges, condemned and drowned in the lake; his son was held by the count of Gruyère.

The letter agrees with the relation in all that both tell:

| the letter | the relation |
|---|---|
| at sunrise | at about four in the morning, from half a league away |
| the count of Gruyère and many gentlemen | Gruyère, Yolan, Escoran and some eighty to a hundred horse |
| straight to the castle and to Varax's chamber | the same |
| Varax killed "by some of them" | killed by the bastard of Rochechouart |
| Valperga and his son Aluixe taken and led out bound | Valperga and his son Louis taken and led out by archers |
| "his" house and goods put to the sack | the archers plunder Varax's chamber |

It adds three things:

- Varax's throat was cut;
- the prisoners were led out bound on two horses;
- the coup was on a Thursday.

The relation gives no day. The *Dizionario biografico degli Italiani*, in its article on Louis I of Savoy, gives 11 July 1462 for Valperga's death in the lake. That fits a coup on 8 July. The letter of 12 July does not yet know where the prisoners were taken.

One date in Bollati's notes is hard to fit. He dates Philip's departure from Asti to 6 July 1462, from an account of Vagnone ("recessit dominus a supradicta civitate d'Ast pro eundo Thaurinum die sexta mensis iullii"). If the coup was at dawn on Thursday 8 July, Philip would have had to ride from Asti by Turin over an Alpine pass to the shore of the Lake of Geneva, some 300 km or more, meet his allies at "Talain" and spend the night of 7 July at La Chapelle. That is hardly possible. There are three ways out:

- the account's date belongs to another journey;
- the relation's sequence is compressed;
- the letter's informant was wrong about the day.

The letter was written four days after the event, by an official of the duke of Savoy, from the report of a man who had seen the prisoners bound. I give its day as the best evidence I have, and leave the conflict open until the Savoy accounts and Gabotto's narrative can be checked.

## 7.3 The other news

**Maria of Savoy.** Maria, daughter of Duke Louis, was the sister of Louis XI's queen, Charlotte. The letter says that the king had wanted to have her at his court and meant to marry her to the son of the count of Saint-Pol. The writer calls this "a practice of messer Giacomo [Valperga] in despite of Your Lordship". Why it was to Sforza's despite, he does not say. In the event Maria married the count himself, Louis de Luxembourg, in 1466, and her sister Margaret married his son Pierre the same year.

**The armada.** The king's armada "to send to Valenza in favour of the King of Aragon" belongs to the French help for John II of Aragon against the Catalan revolt, agreed at Bayonne in May 1462. Whether "Valenza" is Valencia or Valence on the Rhône, where troops could gather, the letter does not show.

**The king's plans.** The writer's messenger found the king at Amboise. The king told him that he meant to be in Lombardy before Michaelmas, 29 September.

**Dunois.** The Bastard of Orléans had been "in these parts", at Lyon, for several days with a small following.

## 7.4 The writer

**What the evidence shows.** The key sheet names its correspondent as "d. Antonio de Ro^no^". The letter is signed "Antonius cancelarius" and the sign for the Duke of Savoy. This is Antonio da Romagnano, the Piedmontese jurist who served the dukes of Savoy as chancellor. His dislike of Valperga shows in the letter: he blames the French marriage for Maria on Valperga's practice. The letter shows him with two messengers of his own in France, one of whom stayed at the king's court. It also shows him in correspondence with Asti and writing to Sforza in a cipher made for him in Milan in May 1462.

**What remains open.** In July 1462 the chancellor of Savoy was Valperga; the relation calls him "chancellier de Savoye". How Romagnano could sign as chancellor at the same time I leave open (an earlier tenure, or another chancery), until the biography in the *Dizionario biografico degli Italiani* and Gabotto can be checked.

# 8. How much is read

The counts come from the data file and are recomputed by `check.py`.

| | count |
|---|---|
| cipher signs | 1,087, in 350 written words |
| letter signs | 787 |
| syllable signs | 230 |
| double-letter signs | 13 |
| word signs | 35 |
| name signs | 9 |
| nulls | 13 |
| places in clear | 5 (the date figure and four raised endings) |
| sign types used | 109 of the key's 162 |
| signs without a value | 0 |
| doubtful forms | 6 |
| slips | 5 |

**Doubtful forms** (the value is the one the word needs, but the form is unclear):

- l. 6, the *c* of *loco*;
- l. 8, the *p* of *per*;
- l. 8, the *d* of the second *de*;
- l. 11, the *u* of *dui*;
- l. 16, the *l* of *Paulo*;
- l. 22, the *g* of *granda*.

# 9. Limits and open questions

- **One reader.** The transcription was made by one reader and has not been checked by a second.
- **The cut-off line.** The line cut off at the top of the image is not read.
- **The date.** The conflict between the letter's Thursday 8 July and the departure from Asti on 6 July in Vagnone's account (§ 7.2) is not resolved.
- **Works not seen.** Gabotto's *Stato sabaudo*, Daviso di Charvensod's *Filippo II il Senzaterra* and Colombo's *Iolanda* are among the works most likely to use the Milanese despatches of 1462 on Savoy. One of them may cite this letter, or a clear copy or decipherment of it kept with the correspondence from Savoy.
- **First decipherment.** Until those works are seen, the claim that this is a first decipherment rests on the catalogue and web searches of § 2 and on Mandrot.
- **The writer's office.** Romagnano's office in July 1462 (§ 7.4) needs checking.

# 10. Data

The data file holds:

- the transcription of the letter, one row per line of the leaf;
- the key table of f. 123v, with the labels and their values;
- the decoding script and its output;
- a script that recounts every number in § 3 and § 8 and the weekday of § 7.1;
- a readme.

# Acknowledgements

The images are served by the DECODE database of B. Megyesi and her colleagues. The letter is kept by the Archivio di Stato di Milano, and the key register by the Biblioteca Statale di Cremona. The CypherSolver catalogue of D. Bourdeau and its contributors lists the letter as unread.

# References

- DECODE records 5526 and 2853: M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114; <https://de-crypt.org>.
- CypherSolver project, *CATALOGUE.md* (entry 2645), commit 29581e9, accessed 22 December 2026, MIT licence: <https://github.com/dbourdeau/cyphersolver>.
- L. Ménabréa, *Chroniques de Yolande de France, duchesse de Savoie, sœur de Louis XI. Documents inédits* (Paris and Chambéry, 1859), pp. 251 ff.: "Relation de la manière que Philippe de Savoye … fit enlever de Thonon … le marquis de St-Sorlin, seigneur de Varax … et Jacques de Valpergue, chancelier de Savoie".
- E. Bollati, "La ribellione di Filippo senza Terra narrata da un contemporaneo", *Miscellanea di storia italiana* XVI (1877), pp. 445–513, at pp. 465–467 and n. 1 on p. 465.
- *Dizionario biografico degli Italiani* 66 (2006), s.v. "Ludovico I di Savoia, duca di Savoia".
- B. de Mandrot, *Dépêches des ambassadeurs milanais en France sous Louis XI et François Sforza*, I (Paris, 1916), searched in the Internet Archive text.
- Not seen: F. Gabotto, *Lo Stato sabaudo da Amedeo VIII ad Emanuele Filiberto* I (Turin and Rome, 1892); M. C. Daviso di Charvensod, *Filippo II il Senzaterra*; E. Colombo, *Iolanda duchessa di Savoia* (*Miscellanea di storia italiana* XXXI, 1894).
