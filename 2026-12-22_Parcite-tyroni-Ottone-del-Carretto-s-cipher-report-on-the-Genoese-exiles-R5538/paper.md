---
title: "\"Parcite tyroni\": Ottone del Carretto's cipher report on the Genoese exiles, Morsasco, 31 October [1455], read with the key of Tommaso da Rieti (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 64)"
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

A Latin letter of thirty-nine lines in the Archivio di Stato di Milano mixes clear text and cipher (Carteggio Visconteo-Sforzesco, cart. 1598 no. 64; DECODE record 5538). The DECODE database and the catalogues that list it give it no key, reading, writer or date. Its cipher is that of a key in the Milan key register now in Cremona (Biblioteca Statale, ms. Albertoni 97, f. 62r), headed "Mli die xxiiii maii 1455, cum sp. d. Thoma Reatino". Part of the sheet agrees with the letter sign for sign; the rest of the values were fixed from the letter. The text now reads continuously: of 940 cipher signs, 839 are letters, 88 are nulls, and only one sign is not read.

The letter is signed "Otto", in cipher, and dated in cipher "ex Muresasco die ultimo Octobris". The writer apologises for his cipher: "Si quid erratum erit parcite tyroni" ("if anything is wrong, forgive a beginner"). He is Ottone del Carretto, later Francesco Sforza's ambassador in Rome, here on a secret round among the Genoese exiles in the hills behind Genoa:

- **The Adorno and Spinola.** At Capriata he met Barnaba Adorno, who called Raffaele Adorno and Gian Antonio Spinola to the castle of Silvano. They were "much comforted": they want nothing more than to return home with the duke's favour.
- **Pietro Spinola.** A messenger went to Pietro Spinola at Sassello, where he had fled for talks with Bartolomeo and Gabriele Doria and for fear that the Genoese or the doge would have him arrested.
- **The meeting.** The exiles would meet and conclude with Pietro, referring any disagreement to the duke. The duke should tell "lord Gian Filippo" that an understanding with them would please him.
- **The Doria.** The Doria were pressing "a practice begun with the duke of Calabria", in vain, since neither Giovanni del Carretto nor the Spinola party favoured it.

The conclusion was expected within six days. The year is not written; the key of May 1455 and Ottone's embassy in Rome from August 1456 point to 31 October 1455.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598 no. 64**, DECODE record 5538 (image IMG_R5538_I30619_P, 1773 × 1905 pixels).

- **Layout.** One page of thirty-nine lines, in Latin. The writer passes back and forth between clear and cipher, often within a word ("Sil-" in clear, "-uani" in cipher).
- **Clear text.** The address, "Magnifice et prestans domine", and much of the connecting text are in clear. Line 18 is wholly in clear.
- **Cipher.** The names, the places, the date and the signature are in cipher.

No image of the letter or of the key is reproduced here or in the data file.

The key is on **Cremona, Biblioteca Statale, ms. Albertoni 97, f. 62r**, DECODE record 2853 (image IMG_R2853_I19331_P72, right page; the page is also DECODE record 9813). It is headed "Mli die xxiiii maii 1455, cum sp. d. Thoma Reatino": Milan, 24 May 1455, with the *spectabilis* lord Tommaso of Rieti, that is Tommaso Moroni da Rieti, one of Francesco Sforza's diplomats.

# 2. Earlier work

**Catalogues and repositories.**

- The DECODE record gives no key or reading.
- The CypherSolver catalogue lists the letter among the unread letters of cart. 1598 (entry 2645).
- A CypherSolver test screened it, with records 5536, 5539 and 5540, against another key (the Rome key of 1455). The test found that none of the four is in that key (`targets/rome1455/test/followup_2026-12-10/KEYSHEET_SCREEN.md`).
- On 22 December 2026 I searched the repository's files, issues and pull requests (to commit 29581e9, 23 December 2026), Zenodo and the open web, and found no reading, key or claim for this letter.
- Two CypherSolver solutions read later letters of the duke *to* Otto del Carretto in Rome, in another cipher (issues 2568 and 2569, records 5448, 5449, 5486, 5487 and others).

**Printed sources.** The biography of Ottone del Carretto in the *Dizionario biografico degli Italiani* takes up his career with his embassy in Rome from August 1456. It does not mention this mission.

# 3. The key and the cipher

The cipher has:

- **Letters.** One to three signs for each letter. Most are built on a *p*-like stroke with marks: a bar above or at the foot, a stroke across the stem, a raised letter, a dash ending in a tick or a loop, a dot above or below. Others are ligatures and figures (*oo*, *do*, *t* with a dash, 6, 7, 8).
- **Double letters.** Three signs, for *ss*, *tt* and *rr*.
- **Words and names.** Signs for words (three made on a long *s*), and signs for the Genoese and for the doge of Genoa.
- **Nulls.** Thirteen forms of null (lambdas, an H, a *g* with a dash, *o-p-o*, *o-d-o* and others), which the writer scatters freely: 88 of the 940 signs are nulls.

**How far the sheet agrees.** The second row of the sheet of f. 62r, the double letters and the nulls agree with the letter sign for sign. In the first row the forms for *a b c d f g h i l m o p u x* agree in design. Those for *e n r s t* are drawn a little differently in the letter. For example, the letter writes *r* as a dash with a dot above and *s* as a dash with a dot below, where the sheet has dots above and below for *r*. The values of the data file's key table were therefore fixed from the letter itself, with the sheet as a guide. They give continuous Latin.

**Values taken from the sense.**

- The three word signs on a long *s* are read from the sense as *que*, *quod* and *que*; the sheet's row of words has *qua, que, quo, che, como, quod, per, non*.
- The two name signs (a *b* with a crossed ascender ending in 7, and in *o*) are read as *Ianuenses* and *dux Ianue*. The sheet has these values for the same forms without the cross-stroke.

# 4. How it was read

The letter was transcribed sign by sign from the DECODE image, and the clear text was copied as it stands. A short script decodes the transcription with the key table, one value for each sign. Its output, with the clear text between « », is in the data file. The edition below adds capitals, punctuation and the expansion of abbreviations, and corrects the writer's two slips.

# 5. Text

The writer's clear text is printed in *italics*; the deciphered text is in roman. [ ] marks a letter supplied. The numbers are the lines of the leaf.

(1) *Magnifice et prestans domine. Heri summo mane* applicui Capriate, *ubi inveni* magnifi-(2)cum *d.* Bernabam Adurnum, *cui retuli que a* principe *h[ab]ueram. Statim convo-(3)cavit d.* Rafaele et *d.* Iohane Antonio Spinula *in ca*stro (4) *Sil*uani. Dixi que erant dicenda, *quibus valde* consolati sunt; (5) *nihil est enim* quod *magis* optent q[u]am cum principis nostri (6) *benivolentia et beneficio in* patrie di*tionem redire. Et ut* eius votis (7) satis*faciant, miserunt statim* numtium ad *d.* Petrum (8) Spinulam, *ut significet ubi* secrete convenire *possimus,* (9) *ut* inteligat a me que ipsi intelexerunt. Est (10) enim ipse *d.* Petrus *in loco* Saseli, ubi *preteritis* (11) *his diebus confugerat ut haberet* sermonem cum *d.* Bartolomeo (12) *et* Gabriele de Auria, *tum etiam quia* timebat (13) ne [Ianuenses] *vel* [dux Ianue] *eum* detineri facerent, *ut fuerant* (14) *inter*minati, *quia dicunt eius causa* prede *datos eorum* stipendiatos (15) *quos in suo presidio* duxerat Ianuam *proximis his diebus, petuntque eorum* iactur[e] (16) satis *fieri. Creditur tamen concedent* salvum conduc*tum* standi in (17) Aquis *ut solitus est. Habito itaque* sermone cum ipso *d.* Petr[o], (18) *capient ordinem inter se ut vel omnes vel pars ipsorum nomine omnium supranominatorum* (19) *qui bene sunt* de acordio conveniant in unum locum, *ut* (20) *ipse ab his petit, et capiant cum eo conclusionem. Et si aliquid erit in quo* non (21) possint esse de acordio, remittent ad prin-(22)cipem. *Sperant tamen facile congruent, quia et hii et ille id summe cupere* (23) *videntur. Interim persuadendum est* principi *ut commonefaciat* dominu[m] (24) Iohanem Philipum *sibi* gratissimum fore *si cum his* (25) conclusionem *et* inteligentiam capiet. *Ego curavi* (26) horum animos *ita* disponere ut ab *omni alia* pratica desi-(27)stant. *Et licet aliqui, videlicet illi* de Auria, *summe nittantur ut* prati[ca] (28) cepta cum duce Calabrie succedat, *tamen omnis* (29) *eorum opera frustatoria est, maxime cum eis non faveat* dominus Ioha-(30)nes de Careto nec *pars* Spinula, *sine quibus quamvis in* Sao[n]a (31) parum potest, *ubi illi principaliter eorum faciunt fundamentum.* Spero (32) *rem hanc* ita dirigere quod *omnia* fient principis (33) nutu. *Hec omnia* notificavi *d.* Ioani *de* Carreto, *qui omnibus* (34) *summe* gratus est *et hac in re plurimum potest. Habita conclusione,* (35) *que* infra dies sex *habebitur, statim* ad principem convo-(36)labo, cui interim hec *notificabitis, et eius optatissime* (37) gratie me comendabitis. Ex Muresasco, die ultimo (38) Octobris.

(39) *Si quid erratum erit parcite tyroni.* Otto.

**Notes on the text.**

- **Corrections of the writer's slips:**
  - l. 4, *consolati*, written with the *e*-sign for *c*;
  - l. 11, *sermonem*, with *i* for *m*.
- **Other places:**
  - l. 1, the *n* of *magnificum* has a *g* written over it;
  - l. 30, the third sign of *Sao[n]a* is not read;
  - after *omnia* in l. 32 a word is struck through.
- **Spellings kept as written:** *qam* (l. 5), *numtium* (l. 7), *nittantur* (l. 27), *frustatoria* (l. 29) and *Careto* beside *Carreto* (ll. 30, 33).
- **Working readings in the clear text:** *convocavit* (ll. 2–3) and *videlicet* (l. 27).

# 6. Translation

Magnificent and excellent lord. Yesterday, very early, I reached Capriata, where I found the magnificent messer Barnaba Adorno, and told him what I had had from the prince. At once he called messer Raffaele and messer Giovanni Antonio Spinola to the castle of Silvano. I said what was to be said, and they were much comforted by it; for there is nothing they wish more than to return to the rule of their country with the goodwill and favour of our prince.

To do as he wishes, they at once sent a messenger to messer Pietro Spinola, to say where we might meet in secret, so that he may hear from me what they have heard. For messer Pietro is at Sassello, where he had taken refuge in these past days to talk with messer Bartolomeo and Gabriele Doria, and also because he feared that [the Genoese] or [the doge of Genoa] would have him arrested, as they had threatened. They say that it was his fault that their soldiers, whom he had taken to Genoa as his escort a few days ago, were plundered, and they ask to be made good for their loss. It is believed, however, that they will grant him a safe-conduct to stay at Acqui, as he usually does.

When they have spoken with messer Pietro, they will arrange among themselves that all of them, or some in the name of all those named above who are agreed, shall meet in one place, as he asks of them, and come to a conclusion with him. If there is anything on which they cannot agree, they will refer it to the prince. They hope, however, to agree easily, for both these and he seem to want it above all things. Meanwhile the prince should be persuaded to let lord Gian Filippo know that it will please him greatly if he comes to a conclusion and an understanding with these men.

I have taken care so to dispose their minds that they give up every other practice. Some, namely the Doria, are striving with all their might that the practice begun with the duke of Calabria should succeed. But all their work is in vain, above all since lord Giovanni del Carretto does not favour them, nor does the Spinola party, without whom he can do little even in Savona, where they chiefly build their hopes. I hope to steer this matter so that everything is done at the prince's nod.

All this I have told messer Giovanni del Carretto, who is most welcome to everyone and can do a great deal in this matter. When the conclusion is reached, which will be within six days, I will fly at once to the prince; meanwhile you will let him know of this, and commend me to his most desired favour. From Morsasco, the last day of October.

If anything is wrong, forgive a beginner. Otto.

# 7. Commentary

## 7.1 Writer, addressee, place and date

**The writer.** The writer signs "Otto" and calls himself a beginner in cipher. He tells Giovanni del Carretto everything, and expects to report to the prince in person. He is Ottone del Carretto, son of Oddonino and brother of Pietro, bishop of Alba. According to the *Dizionario biografico degli Italiani*, Francesco Sforza sent him as ambassador to Calixtus III in Rome from August 1456, and he served the duke there for years afterwards. Morsasco lies near Acqui, in the upper Monferrato. Capriata, Silvano, Sassello and Acqui all lie in the hills between the Po plain and Genoa, where several of the exiled families had castles.

**The addressee.** He is not named. He is close to the duke ("cui interim hec notificabitis"), and the cipher is the one made in May 1455 for Tommaso da Rieti. He is probably Tommaso himself, or Cicco Simonetta.

**The year.** The letter cannot be earlier than the key of 24 May 1455. If Ottone was in Rome from August 1456, the last day of October that fits best is 31 October 1455.

## 7.2 The persons

- **The exiles.** Barnaba Adorno (briefly doge in January 1447), Raffaele Adorno (doge 1443–1447) and the Spinola were exiles from the Genoa of the doge Pietro Fregoso (1450–1458).
- **"Lord Gian Filippo".** Probably Gian Filippo Fieschi, of the great family of the eastern Riviera.
- **Giovanni del Carretto.** Probably the marquis of Finale.
- **The duke of Calabria.** Ferrante of Aragon, son and heir of King Alfonso, bore that title, and so did René of Anjou's son John. The letter does not show which of them the Doria were dealing with.

What the letter adds is a moment in Francesco Sforza's dealings with the Genoese opposition: his envoy brings the Adorno and Spinola to promise to give up "every other practice" and to settle with Pietro Spinola under the duke's direction.

# 8. How much is read

The counts come from the data file and are recomputed by `check.py`.

| | count |
|---|---|
| cipher signs | 940 |
| letter signs | 839 |
| double-letter signs | 6 |
| word and name signs (*que* 2, *quod* 2, *Ianuenses*, *dux Ianue*) | 6 |
| nulls (13 forms) | 88 |
| sign not read | 1 |
| passages in clear between the cipher | 82 |
| sign types | 62 |
| doubtful forms (one of them the sign not read) | 6 |
| slips | 2 |

**Doubtful forms:**

- l. 1, the *g* of *magnificum*;
- l. 16, the *t* and *a* of *standi*;
- l. 30, the unread sign of *Sao[n]a*;
- l. 31, the *p* of *potest*;
- l. 32, the *r* of *principis*.

# 9. Limits and open questions

- **One reader.** The transcription was made by one reader and has not been checked by a second.
- **Where the key table rests on the letter.** The values of five letters, of the word signs on a long *s* and of the two name signs rest on the letter and on the sense, not on the sheet alone.
- **The year.** 1455 is an inference from the key and from Ottone's career.
- **Identifications.** "Lord Gian Filippo", Giovanni del Carretto and the duke of Calabria are identified only as probable.
- **Not checked.** I have not checked the Genoese correspondence of the duke (ASMi, *Potenze estere*, Genova) for 1455 or the studies of Genoa under Pietro Fregoso. These may hold a clear copy or a summary of this letter, or Ottone's later report.
- **First reading.** The claim of a first reading rests on the searches of § 2.

# 10. Data

The data file holds:

- the transcription of the letter, one row per line of the leaf;
- the key table as used, with a description of each sign;
- the decoding script and its output;
- a script that recounts every number in § 3 and § 8;
- a readme.

# Acknowledgements

The images are served by the DECODE database of B. Megyesi and her colleagues. The letter is kept by the Archivio di Stato di Milano, and the key register by the Biblioteca Statale di Cremona. The CypherSolver catalogue of D. Bourdeau and its contributors lists the letter as unread, and its key-sheet screen records a negative test of it against another key.

# References

- DECODE records 5538, 2853 and 9813: M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114; <https://de-crypt.org>.
- CypherSolver project, *CATALOGUE.md* (entry 2645) and `targets/rome1455/test/followup_2026-12-10/KEYSHEET_SCREEN.md`, commit 29581e9, accessed 22 December 2026, MIT licence: <https://github.com/dbourdeau/cyphersolver>; issues 2568 and 2569.
- *Dizionario biografico degli Italiani*, s.v. "Del Carretto, Ottone" (online at treccani.it).
