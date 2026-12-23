---
title: "The ministers' code of 1717: seven French despatches of 1717–1718 among the Blenheim intercepts, read with a key in the British decipherers' volume (British Library, Add MS 61574 and Add MS 32263; DECODE R8075, R8078, R8080, R8081, R8086, R8087, R8088)"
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

The volume of intercepted correspondence British Library Add MS 61574, one of the Blenheim Papers, holds English copies of the letters that French diplomats in the North sent to the abbé Dubois in 1717 and 1718. Many of the copies have the plain text written over the cipher numbers, but some were left bare. This paper reads the cipher in seven of the bare ones: a letter of the comte de Rottembourg from Berlin (6 November 1717), three letters of the comte de La Marck from Lund (22 September, 14/15 December and 19 December 1717), two of Jean-Baptiste Poussin from Hamburg (7 and 11 March 1718) and one of the abbé du Bourg from Vienna (2 February 1718).

The key is column III of a printed key form, filled in by hand, in the British decipherers' volume of French keys (Add MS 32263 ff. 4–5; DECODE R7539). Its sample box is headed "Marck et Iberville". I rebuilt a table of 310 numbers from that column, from the plain text written over sibling letters in Add MS 61574, and from the context of the seven letters. With it, 1,945 of the 2,038 cipher groups of the seven letters have a value, 9 are nulls and 84 (4.1%) have none. Of the groups with a value, 356 rest on values found from context alone.

The cipher passages concern the Northern War in its last years. La Marck reports his talks with Baron Goertz. Charles XII would sacrifice part of the duchies of Bremen and Verden, by a pure and simple cession, to be reconciled with George I, but Goertz would not raise the matter with his master unless George sent someone to Sweden. La Marck urges that George accept French mediation at once and take part of the duchies in full property, or the whole only under a form of pledge or resale (*rétrovendition*). Rottembourg reports that Goertz is said to have formed the project of a separate peace between Sweden, the Tsar and Prussia, and a step of the court of Vienna that might make him seem to be turning towards the Emperor. Poussin writes on General Ducker's escape to London and the frigate that was to carry him to Gothenburg, du Bourg on news from Constantinople that the Turks were disposed to make peace.

These readings are not first decipherments in an absolute sense. The British decipherers held the key and almost certainly read the letters at the time, and Dubois's office deciphered the originals on receipt. I have not found either decipherment, nor any modern printing of these cipher passages.

# 1. The documents

**British Library, Add MS 61574.** This is vol. CCCCLXXIV of the Blenheim Papers, in the series of intercepts (Add MS 61569–61574). The Library's catalogue describes the volume as intercepted correspondence of 1716–1718, mostly in French. Ff. 121–189 are letters to the abbé Dubois, most of them marked as copies and as partly in cipher. The seven letters read here are:

| DECODE | writer, place, date | folios | images | cipher groups |
|---|---|---|---|---|
| R8078 | [Rottembourg], Berlin, 6 Nov. 1717 | not noted | 5 | 200 |
| R8075 | La Marck, Lund, 22 Sept. 1717 | 123–124 | 4 | 252 |
| R8081 | La Marck, Lund, 14/15 Dec. 1717 | 154–155 | 5 | 549 |
| R8080 | La Marck, Lund, 19 Dec. 1717, "Duplicata" | 151–153 | 5 | 604 |
| R8086 | du Bourg, Vienna, 2 Feb. 1718, "Copie" | 173 (catalogue) | 3 | 139 |
| R8087 | Poussin, Hamburg, 7 March 1718 | 179 | 4 | 103 |
| R8088 | Poussin, Hamburg, 11 March 1718 | not noted | 4 | 191 |

Each copy is in clear French, with the confidential passages in cipher numbers. R8080 says "le 19e Xbre 1717", that is December; the DECODE record gives 19 October. R8080 refers back to La Marck's "dernière lettre du 14e de ce mois", and the docket of R8081 reads "Lunden 15 Dec 1717". DECODE gives 22 June 1717 for R8075; I read 22 September, which fits its subject, the exchange of Gyllenborg and Jackson. For R8087 DECODE gives 1 March; I read the 7th. The writer of R8078 is not named on the copy (DECODE: "Rottembourg(?)"): the letter is from Berlin and speaks of "le Roy son maître" and of La Marck's last letter, as the French envoy at Berlin would.

- R8080 f. 152v is not among the DECODE images, so one page of that letter is missing here.
- Pages are blurred by camera shake in R8081 (P1), R8087 (P4) and R8086 (P1).

No image of a letter or of the key is reproduced here or in the data file.

# 2. Earlier work

**Catalogues and repositories.** I searched these on 23 December 2026:

- The CypherSolver catalogue (commit 4b89634) lists "Châteauneuf, La Marck and d'Iberville: the twelve despatches with no over-written plaintext (BL Add MS 61574 (DECODE R8052, R8054, R8068, R8070, R8075, R8078, R8080, R8081, R8086–R8088))" among letters readable with keys in hand, because plaintext is written over the cipher in 26 sibling records. It gives no reading of them.
- B. Dudout's target `iberville1717` in the same repository reads three letters of Louis XV to d'Iberville in the same volume (R8071–R8073) with a different table, the King's (pull requests #3022 and #3120).
- GitHub issues and pull requests, Zenodo and the open web give no reading, key or claim for any of the seven letters.

**What I have not seen.** The decipherments of the time are the main gap:

- The British decipherers' key sheet refers to "Marck et Iberville, Vol. II p. 163", so decipherments of La Marck's letters were entered in a book of theirs. Decipherers' copies in the State Papers (TNA, SP 78 France; SP 107, intercepts) were not searched.
- The French originals, deciphered in Paris, should be in the Archives des Affaires étrangères, Correspondance politique (Suède, Prusse, Hambourg, Autriche, 1717–1718). I have not seen them.
- I have not checked the histories most likely to use these letters: J. F. Chance, *George I and the Northern War* (1909); C. Nordmann, *La crise du Nord au début du XVIIIe siècle* (1962).

The content of these passages may therefore be known, in summary or in full, from the French originals or the British decipherments. What is new here is the key's identification for these letters and the reading of the cipher in the copies.

# 3. The key

**The sheet.** DECODE R7539 is British Library, Add MS 32263 ff. 4–5. That volume is the decipherers' collection of French keys, 1653–1783 (DECODE R7537–R7687). The sheet is a printed form numbered 1 to 1000, in blocks of 100. It is filled in by hand for three tables at once, headed "C.r I | C.r II | C.r III".

- **The margin.** The right margin of image P3 reads "1716 / 1717", "Le Roi Louis XV et Monsr d'Huxelles avec Monsr d'Iberville, Vol. II. 38 to 49", "A Triple Cypher", and "The Hague Cypher, Châteauneuf avec Mr d'Iberville, Vol. II p. 163, Principal".
- **The sample box.** It has one column for each table. Over column III it reads "Marck et Iberville, Vol. II p. 163", with the samples 28 de, 46 de, 9 a, 40 la, 2 et, 7 que, 152 ne, 140 and 203 pas, 90 les, 417 en, 80 des.

**Column III is the table of these letters.** Its values agree with the plain text written over the sibling letters R8076 (a letter whose cover is headed "Chiffre de Correspondance entre les Ministres"), R8077, R8079 and R8084. Examples: 26 au, 61 Comte, 71 Paix, 107 Ordre, 134 Sa Majesté, 149 le Roy, 196 Britannique, 197 Czar, 223 par, 288 avec, 350 France, 363 de Suède, 383 une, 433 d'Angleterre, 459 Prince, 544 Monsieur, 575 Baron. I call it the ministers' code.

**Reading the sheet.** A value for the number *n* is written in the band from the printed label *n*−1 down to just above the label *n*. All the anchors from the sample box and the glosses fit this rule. Where a value is measured by eye and no gloss anchors it, it can be one row off.

**The table.** The working table in the data file has 310 numbers, each with its source:

| source | numbers |
|---|---|
| G: the plain text written over the sibling letters | 135 |
| K: the key sheet, column III | 49 |
| K+G: both | 35 |
| K+C: the key sheet and the context of these letters | 4 |
| C: the context of these letters only | 87 |
| all | 310 |

Three are nulls (250, 342 and 471: blanks on the key, standing at the ends of runs), 2 are not read (164 and 178), and 3 are doubtful (29, 60, 136). The values are syllables, letters, a few whole words (*Ministres*, *négociation*, *Propositions*, *intérêts*) and names (*le Roy*, *Sa Majesté*, *Britannique*, *d'Angleterre*, *de Suède*, *de Danemark*, *Czar*, *Prusse*, *Vienne*, *l'Empereur*). Numbers above 600 are rare; 709 and 923 each occur once.

**Conflicts.** Three numbers need two values in different letters, or a value the sheet does not have:

- 124 is *bord* in R8078 (d'a-bord) but must be *ts* in R8075 (es-pri-ts), probably a copyist's slip for 421 *ts*;
- 236 is *able* in R8078 (préjudici-able) but *ab* in R8081 (ab-so-lu-ment);
- 107 is *Ordre* on the key and in the glosses, but R8078 needs *le* there (109).

# 4. How it was read

Every cipher number of the seven letters was transcribed from the DECODE images, line by line, at three to eight times magnification. The table gives each number one value. A short script decodes the transcription with the table, one value for each number, with no language model; its output is in the data file. In § 5, I have added word division, accents, capitals and punctuation, and the letters a copyist left out (in square brackets).

The table was built in four passes, and the readings were made with it as it grew:

1. the samples and the glossed letters, with the key as a guide;
2. the key cells, read one by one;
3. R8078 in context, checked against the images;
4. the six other letters.

The 87 context values are the weak point of the reading (§ 7).

# 5. The cipher passages

Cipher text is printed in roman type, clear text in *italics*. [ ] encloses a letter supplied or a note; a number in brackets is a group without a value. Only the cipher passages and the clear words that frame them are given. The letters' clear parts are summarised.

## 5.1 R8078: [Rottembourg], Berlin, 6 November 1717

The clear text opens with the court of Moscow after the Tsar's departure. Then:

- *... pourvu qu'on luy évitât* de la part de celle de Vienne le reproche d'avoir sollicité son admission dans la triple alliance.
- *L'on ajoute qu'il a formé* avec les [164] le projet d'une Paix particulière entre le Roy son maître, [le] Czar et le Roy [de] Prusse. [107 *Ordre* is written for *le*. *Particulière* is written par-qui-cu-li-è-re, 406 *qui* for 405 *ti*.]
- *... que je ne puis croire qu'ils ne* couvrent quelque mystère pour faciliter les veues de la Cour de [164] et pour rendre suspects les puissances qui auroient intérêts de s'y opposer. *Il est certain que le succès ne pourroit en estre* que préjudiciable aux intérêts de Sa Majesté Britannique en [434].
- *Cette démarche de la Cour de Vienne pourroit* faire croire que ce n'est pas en ce pays-ci que Monsieur de Go[ertz] d'abord a commencé à se tourner du côté de l'Empereur.
- *[La Marck] marque seulement que* les résolutions sont suspendues à la Cour de Suède jusqu'à l'arrivée de Monsieur de Goer[tz], qui y est attendu avec impatience. [*Arrivée* is written with *ri-ve* twice.]

The number 164 occurs twice and is not on the key: "Moscovites" and "Moscovie" fit both places. The gloss of R8084 gives *Scanie* for 434, but here the context wants "Allemagne", British interests in Germany, that is in Bremen and Verden.

## 5.2 R8075: La Marck, Lund, 22 September 1717

The clear part tells of the exchange of Gyllenborg and Jackson. Goertz has been freed in Holland, and Jackson taken to Gothenburg with his papers. Then:

- Au reste, le Sieur Jackson, avant son départ, a fulminé contre la durée de son arrest et a dit qu'il saura le dépeindre à son retour en Angleterre de façon qu'il espère de porter son maître à en tirer [69 *caus*, raison?].
- J'espère que le Sieur Ja[ck]son a[ura fait] ... [173] ... [301]xion en chemin sur [410] [170] de travailler plustost à réunir qu'à aigrir les esprits des Rois d'Angleterre et de Suède, changera la résolution qu'il dit avoir prise de pousser et animer le Roy son maître ...
- *Mais si* par hasard, [386] et tout[e] espérance, vous voyez qu'il exécute son dessein et veuille pour y réussir rapporter les [cho]ses différemment de ce qu'elles sont, *j'ay esté bien aise de* vous [369]r du [173], afin que, en qualité d'ami commun, on empêche du côté de la France que les affaires qui commencent à prendre un train de réunion ne s'aigrissent pas davantage.

## 5.3 R8081: La Marck, Lund, 14/15 December 1717

P1 is blurred; its first lines decode only in pieces.

- ... l'empressement que le Baron Goertz [458] pour envoy secret d'une personne? de la part de Sa Majesté Britannique ... de priver la France de la connoissance et direction des affaires entre le Roy de Suède et Sa Majesté Britannique, *en faisant que* ces Princes s'[432] [285]sent [entendissent?] directement l'un ar [284] l'autre sans se servir de l'intervention de la France. *Encore car ne croyez vous pas, Monsieur,* qu'il fut plus convena[564] de ... [432 is *Angleterre* in the table.]
- ... Sa Majesté Britannique par la veue de ses ... du risque qu'il court de voir conc[532]re la Paix entre la Suède et une partie de ses ennemis? à son exclusion, d'accepter sans perdre de temps la médiation de la France, *et de prendre aussy en même tems* le parti ou de se contenter de la propriété d'une partie des duchés de Brême et Verden, ou de la totalité simplement à titre d'[238]ment ou de rétrovendition. *Mais il faudroit que* tout cela se fit incessamment et que je fusse [158]-it-fi-se-tz tost pour en faire usage avant qu'il y eût rien de conclu entre [297] et le Roy de Suède.
- *Je laisse à votre prudence et sagesse, Monsieur, à juger si les idées ont quelque fondement ou si vous croyez qu'elles méritent attention. Tout ce que je puis avoir l'honneur de vous dire est que* [36] qu'il m'est absolument (written *able*-so-lu-ment) im[470] [impossible] de travailler ici actuellement pour les intérêts de Sa Majesté Britannique tant que je ne rec[89] [recevrai?] aucune autre Proposition de sa part que je puisse appuyer et faire valoir, *ayant obtenu jusqu'à présent* tout ce que je [352] [337]r du Roy de Suède, en le portant à con[340]ir [consentir] déjà depuis plusieurs mois à se réconcilier par préférence avec celuy de tous ses ennemis? *dont il se croit* f plus [513]fensé, *et même à se déclarer que* pour y parvenir il ha[u]roit (sic) se résoudre à sacrifier une partie des duchés de Brême et Verden par une cession pure et simple; mais si Sa Majesté Britannique aimoit mieux, ce dont je [354] à voir le tout sur le [452]e [pied?] d'[386] [238]ment, et que je le sache au plus vite, avec apparence de [490] pour la satisfaction de Sa Majesté Britannique. *Cela me paroitroit plus* convena[564] de [322] façon ha l'[299] et la dignité de la France que si la Paix se [173]soit directement entre l'Angleterre et la Suède.

## 5.4 R8080: La Marck, Lund, 19 December 1717

- *Depuis ma dernière Lettre du 14e de ce mois* j'ay et celle [53 2 82: j'ay eu?] une très longue conférence avec le Baron de Goertz sur les intérêts de Sa Majesté Britannique à la Paix du Nord, et comme je suis averti que les négociations entre la Suède et le Czar vont leur train, j'ay voulu tirer quelque ouverture pour une négociation avec le Roy d'Angleterre. Mais ce Ministre m'a dit qu'il ne voyoit aucun moyen présentement de porter son maître à une négociation avec Sa Majesté Britannique, à cause du mécontentement où il est de voir qu'à pré[sent] ... Il m'a encore dit il y a plusieurs mois qu'il pourroit se résoudre à sacrifier une partie des duchés de Brême et Verden pour parvenir à une réconciliation avec Sa Majesté Britannique, que *je l'avois si souvent assuré le* souhaitter pareillement de son côté. Cependant [311] [469]lement il n'[224] en d[ev]oit plus cla-le-r de rien; mais même il ne voyoit pas que le Roy d'Angleterre eût [160] accepté la médiation de la France ...
- *... que le Ministre luy faisoit voir* peu d'envie de la part de Sa Majesté Britannique à rentrer en bonne intelligence avec luy, et que le second luy donnoit un juste lieu de croire que Sa Majesté Britannique, au préjudice de l'amitié et liaison où elle est avec la France, ne che-r-ra-it [cherchoit?] qu'à ménager l'Empereur pour se le rendre favorable, en vérité qu'il n'osoit rompre la glace sur tout cela [au]près du Roy de Suède, à [224] que Sa Majesté Britannique ne luy en donnât les moyens en envoyant ici une personne?
- *Comme j'ay eu l'honneur de vous le marquer,* lequel ledit Baron promet d'appuyer de tout son crédit. *Mais comme il pourroit arriver que* Sa Majesté Britannique auroit de la peine à se résoudre d'envoyer quelqu'un, je crois avec quelque [328]-n'-de-au [fondement?] que si elle voul[oi]t prendre le par[ti] ... [f. 152v is missing]
- ... le Roy de Suède n'exi[226] plus de secours contre [192] et qu'il n'en demande que contre ceux de ses autres ennemis? qui ne voudront pas entendre à la Paix, en vertu de l'alliance qui subsiste entre l'Angleterre et la Suède. *On compte icy que* cela d[ev]roit apporter une facilité à la réunion entre le Roy de Suède et Sa Majesté Britannique, puisque ce dernier Prince auroit peut-être [332] [172] d'[493]ta[237] à porter la nation [493]e de se [477]r contre le Czar par la perte du commerce d'Archangel, que cela leur auroit causé pen quelque [550]nes, au lieu que l'exécution de l'alliance contre les autres alliés du Nord n'apporte pas au fe-contre [au contraire?] pareil dommage.

The letter is signed in clear "le Comte de la Marck" and dated "à Lunden le 19e Xbre 1717". *À [224] que ... ne luy en donnât* asks for "à moins que", but 224 occurs only twice and I leave it unread.

## 5.5 R8087: Poussin, Hamburg, 7 March 1718

The clear text is on the "affaire du Général Ducker" and the English frigate in the river at Lübeck. The verso (P4) is blurred, so lines 3–6 of its cipher are doubtful:

- Il est certain, Monsieur, que le Général Ducker a un passeport du Roy d'Angleterre ... et qu'il est [101] le en [457] où il doit prendre des [293]... pour son passage en Suède ...
- ... les apparences est ant [estant] que les [27] de la Paix entre le Roy de Suède et le Czar sont déjà réglées. ["Préliminaires" would fit 27.]

## 5.6 R8088: Poussin, Hamburg, 11 March 1718

- Vous aurez peut-être su avant moi l'arrivée du Général Ducker à Londres. Il a écrit ici qu'il estoit arrivé le premier de ce mois, qu'il ne s'arrêteroit que quatre à cinq jours, et que le Roy d'Angleterre luy donnoit une frégate pour le porter à Gottembourg. Le Roy de Danemark a envoyé des Ordres à son Ministre à Londres de le réclamer. Ce Prince a encore quelque peine à croire que l'évasion de son pri[s]onnier ait esté concertée avec le Roy d'Angleterre. *[Il] commence à craindre néanmoins que les Anglois et les Hollandois ne l'abbandonnent ...*
- Quelques personnes regardent la fermeté du Roy d'Angleterre comme une [472]x-té dont ce Prince veut se servir pour se détacher du Roy de Danemark et faire sa Paix séparée avec la Suède.

The group before *pri-on-ni-er* is written 359 (*ga*) or 353 (*son*), the 3 and 9 over each other; the transcription has 359, and I read 353, *de son pri[s]onnier*. *Arrivé* is written ar-*être*-vé (435 for *ri*). *Fermeté* is written fer-mé-e and *s'arrêteroit* s'-ar-re-e-roit. "Prétexte" would fit, with 472 for *préte*.

## 5.7 R8086: du Bourg, Vienna, 2 February 1718

P1 is blurred, and its five cipher lines decode only in places ("que le Roy de", "pour les"). P3 reads:

- ... Ministres ne m'a parlé de [322] de couver[t]e, mais [155] on dit à celuy de qui le ti[ent?] [556] [65] [192] l'avis que la France au[r]oit changé de résolution, apparemment sur les avis qu'elle a reçu de Constantinople que les Turcs est[258] [estoient?] disposez à faire la Paix.

The peace meant is the one between the Emperor and the Turks, concluded at Passarowitz in July 1718.

# 6. What the letters add

**Bremen and Verden.** La Marck's letters of December 1717 show the terms on which Goertz, in Charles XII's name, would talk of a reconciliation with George I. Charles would sacrifice part of the duchies of Bremen and Verden by a pure and simple cession, but Goertz would not break the ice with him unless George sent someone to Sweden. La Marck's own advice is that George accept French mediation at once and content himself with part of the duchies in full property, or with the whole only under a form of pledge or resale (*rétrovendition*). Sweden no longer asked for help against [192], only against those of its other enemies who would not make peace.

**France's place.** La Marck fears a direct settlement between London and Stockholm "sans se servir de l'intervention de la France", and says that he can do nothing for George's interests without new proposals. These letters went to Dubois, the architect of the Anglo-French alliance, and the British copied them.

**Berlin.** Rottembourg's letter, between the court of Vienna and Goertz, bears on the Swedish-Russian talks of the winter of 1717–1718 that led to the congress of Åland. Poussin's letters on Ducker's flight bear on the Danish fear of a separate British peace with Sweden.

These are summaries of what the readings say. I have not compared them with the histories of the Northern War (§ 2).

# 7. Limits

- **The decipherments of the time.** They were not searched for (§ 2). Until they and the French originals are seen, these readings are the first modern readings of the cipher in these copies, and nothing more.
- **Context values.** 87 of the table's 310 values, and 356 of the 1,945 groups with a value, rest on context alone. A context value that fits one place may be wrong. Those that fit two or more places (for example 310 *per*: "sans perdre de temps", "la perte du commerce") are firmer.
- **One reader.** The numbers were transcribed by one reader, once. A blot or a 3/9 or 1/7 confusion changes a value.
- **Blurred pages.** R8081 P1, R8087 P4 and R8086 P1 are blurred. R8080 f. 152v is not on DECODE.
- **The key sheet.** It was read by eye; values for numbers that no gloss anchors may be one row off (§ 3).
- **Unread numbers.** 65 distinct numbers in these letters are not in the table, and 164 and 178 are in it but not read.

# 8. Counts

All counts come from the data file and are recomputed by `check.py`.

| letter | runs | groups | with a value | nulls | without a value | value from context only |
|---|---|---|---|---|---|---|
| R8078 | 6 | 200 | 195 | 3 | 2 | 35 |
| R8075 | 4 | 252 | 241 | 2 | 9 | 38 |
| R8080 | 5 | 604 | 587 | 0 | 17 | 119 |
| R8081 | 4 | 549 | 520 | 0 | 29 | 101 |
| R8087 | 2 | 103 | 93 | 2 | 8 | 14 |
| R8088 | 2 | 191 | 187 | 2 | 2 | 25 |
| R8086 | 2 | 139 | 122 | 0 | 17 | 24 |
| all | 25 | 2,038 | 1,945 | 9 | 84 | 356 |

"Without a value" counts the groups whose number is not in the table (79) and those in the table but not read (5). The letters use 367 distinct numbers; 302 of them are in the table.

# 9. Data

The data file holds:

- the transcription, number by number, one row per line of the copy (one row per run for R8078);
- the table of 310 numbers with the source of each value and notes on the doubtful ones;
- the decoding script and its output;
- a script that recounts every number in §§ 3 and 8;
- a readme.

# Acknowledgements

The images are served by the DECODE database of B. Megyesi and her colleagues. The manuscripts are kept by the British Library. The CypherSolver catalogue of D. Bourdeau and its contributors lists these letters; B. Dudout's work on the King's table of the same volume is cited in § 2.

# References

- British Library, Add MS 61574 (Blenheim Papers, vol. CCCCLXXIV), catalogue record 040-001950571, <https://searcharchives.bl.uk/catalog/040-001950571>.
- British Library, Add MS 32263 ff. 4–5 (DECODE R7539).
- DECODE records 7539, 8075, 8076, 8077, 8078, 8079, 8080, 8081, 8084, 8086, 8087 and 8088: M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114; <https://de-crypt.org>.
- CypherSolver project, *CATALOGUE.md* and `targets/iberville1717` (B. Dudout, pull requests #3022 and #3120), commit 4b89634, accessed 23 December 2026, MIT licence: <https://github.com/dbourdeau/cyphersolver>.
- Not seen: J. F. Chance, *George I and the Northern War* (London, 1909); C. Nordmann, *La crise du Nord au début du XVIIIe siècle* (Paris, 1962); TNA SP 78 and SP 107; Archives des Affaires étrangères, Correspondance politique, Suède, Prusse, Hambourg and Autriche, 1717–1718.
