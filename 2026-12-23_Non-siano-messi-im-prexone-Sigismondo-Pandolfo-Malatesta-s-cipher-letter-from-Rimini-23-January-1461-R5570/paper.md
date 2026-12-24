---
title: "\"Non siano messi im prexone\": Sigismondo Pandolfo Malatesta's cipher letter from Rimini, 23 January 1461, and its postscript, identified and read with their key (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 nos. 96 and 94; DECODE R5570 and R5568)"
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

DECODE record R5570 is a letter of thirty-one lines written wholly in cipher after the two clear words "Spectabilis vir". The record gives it no writer, date, key or reading. This paper identifies it and reads it.

- **The letter.** It is a letter of Sigismondo Pandolfo Malatesta, lord of Rimini, dated in cipher "Rimini, die vigesima tertia ianuarii 1461" and signed in cipher "Sigismundus Pandulfus de Malatesti".
- **The postscript.** The third slip of DECODE record R5568, headed "post scripta" in clear, is in the same cipher and on the same matter. I take it for the postscript of this letter.
- **The key.** The key is in the Milan chancery's register of cipher keys (Cremona, Biblioteca Statale, ms. Albertoni 97, f. 116v), on a sheet dated at Milan on 10 January 1461 and headed "with the magnificent lord Sigismondo Pandolfo Malatesta". The letter itself says that Sigismondo's chancellor Sagramoro "has left a cipher" with the addressee.
- **The reading.** Lines 2 to 29 of the letter and the five lines of the slip hold 1,024 cipher signs. 41 are nulls. Of the 983 that carry text, 979 have a reading (99.6%); 8 of those readings are marked doubtful, and 4 signs are not read.

Sigismondo answers an offer of Francesco Sforza, duke of Milan, to mediate between him and Pope Pius II. He accepts, says he has sent his own man, and fears that this man will be treated like "the others, who were put in prison". The postscript asks the duke to see that his envoys to the pope "are not put in prison, but are safe".

**This is not a first account of the letter's content.** G. Soranzo cited a letter of Sigismondo to Cicco Simonetta of this date from the Milan archive in 1911 and gave its gist in one sentence. He printed no text, and did not say whether he read the cipher original, a decipherment of the time or a clear copy. What is offered here is the identification of the two DECODE pieces, the key, and the text.

# 1. The documents

**The letter.** Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598 no. 96; DECODE record R5570 (one image, 1590 × 1686 pixels).

- One page of thirty-one lines. Line 1 opens with "Spectabilis vir" in clear; everything after it is in cipher, except the figures "1461" in line 28.
- Line 1 after the clear words, and lines 30 and 31, are filler (§ 3). At the foot, to the right, stands a mark made of a circle between two crosses.
- Two signs are under ink blots (lines 3 and 17).

**The slip.** ASMi, Carteggio Visconteo-Sforzesco, cart. 1598 no. 94; DECODE record R5568 (one image, 1803 × 1751 pixels). The image shows three separate pieces. The third, at the foot, is a slip of five short lines that begins "post scripta" in clear and goes on in cipher. The first two pieces are in other ciphers and are not treated here.

**The key.** Cremona, Biblioteca Statale, ms. Albertoni 97, f. 116v; DECODE record R2853, image P125, left page. The register is the one studied by Cerioni (1970). The sheet is headed, in abbreviated Latin, "M[edio]l[an]i x Jan. 1461. Cum M[agnifi]co d[omino] Sigismundo Pandulfo de Malatestis".

Cart. 1598 is a box of undated and unassigned cipher pieces of the Sforza chancery. No image of the letter, the slip or the key is reproduced here or in the data file.

# 2. Earlier work

**Soranzo.** G. Soranzo, *Pio II e la politica italiana nella lotta contro i Malatesti* (1911), chapter IV, section "Vani tentativi di accordo", tells how Sigismondo's agents sent to Rome in December 1460 were jailed without an audience; how, on the duke of Milan's advice, he sent another at the start of January and had no news of him; and how he then wrote to Sforza asking him to prevent such treatment. His note cites, from the Milan archive: a letter of Sigismondo to Simonetta, the duke's secretary, dated from Rimini on 23 January 1461 (the scan I used reads "Rimini 23, 21 Gennaio 1461", so a second date may be meant, for this or for the next piece); a letter of Sagramoro to the duke; and the duke's letter to Sigismondo from Milan in February 1461.

The letter read here has that date, that place, that writer and that matter. I take it for the letter Soranzo cites, or its cipher original. He gives no shelfmark beyond the series, prints no text, and does not mention a cipher. I do not know whether a decipherment of the time or a clear copy lies in the series he used.

**Catalogues and repositories.** Searched on 23 December 2026:

- DECODE: records R5570 and R5568 have no writer, date, key or transcription.
- The CypherSolver repository (clone of that day, commit 5fcfb5c): R5570 appears only in the catalogue entry for the cart. 1598 letters (entry 2645). The first slip of R5568 is read there under another key (target *gradi1461*), with the note that slips 2 and 3 are in other ciphers. There is no issue or pull request for R5570 and none for a Sigismondo letter of 1461.
- Zenodo: no record for this letter.
- The web: I found no edition of the letter.

**Not seen.** The ASMi series from which Soranzo cites (his "Carteggio generale"); P. J. Jones, *The Malatesta of Rimini and the Papal State* (1974); L. Tonini, *Storia civile e sacra riminese*, vol. V; Cerioni's own account of this sheet. Any of these may print or describe the text.

# 3. The key

The sheet of f. 116v has these parts. The data file `table.tsv` lists every sign used in the letter with a description, its value and its number of uses.

- **Alphabet.** Most letters have two or three signs: Latin letters and figures used for other letters (4 and 7 for *c*, L and m for *h*, r and R for *n*, q and s for *m*), and made-up signs (a circle with a dot for *i*, a trident for *t*, a circle on a cross for *z*). The letter uses 41 of them for 21 letters. There is a sign for the syllable *con*.
- **Doubles.** A row headed "Duple" gives one sign each for double consonants. The letter uses five: *ll* (k), *ss* (a v with dots), *ff*, *nn* and *cc*.
- **Nulls.** A row headed "Nihil importantes" lists signs without value. The letter uses four of them 40 times (a barred k, an o with a long stroke through it, phi, and ss), and I count one comma-like stroke in line 6 with them. The same row adds a rule: whatever stands between two given marker signs means nothing. Line 1 after "Spectabilis vir" and lines 30–31 are such spans. They are not transcribed sign by sign and are not in the counts.
- **Word signs.** Two columns give signs for powers, persons and common words. The letter uses four: a barred A with a small o for the duke of Milan (8 times), a cross for the pope (3), N for *perché* (1), and a sign I take for *ambassatore* (2; doubtful, see § 7).
- **The writer's mark.** The last entry of the list is "d. Sigismundus Pandulfus etc.", with a circle between two crosses. The same mark stands at the foot of the letter.

One use is not on the sheet as far as I read it: the trident, one of the two signs for *t*, stands alone for *et* (15 times; inside words it is *t* 4 times).

# 4. How it was read

**Finding the writer.** The letter was first transcribed without a key (one reader, about 1.6 times magnification). A simulated-annealing search for a homophonic substitution with nulls, scored with a letter 5-gram model of Italian, gave broken Italian with "rimini", "1461" and "sigismundus pand..." near the end. That pointed to the sheet of f. 116v, and the values the search had found agreed with the sheet for about thirty signs.

**Reading with the sheet.** The letter and the slip were then transcribed again against the sheet's own stock of signs, line by line, with the look-alikes kept apart: the o with a stroke to the right (*a*), to the left (*e*) and through it (null); q (*m*), q with a barred tail (*o*) and q with a curled tail (*d*); the round 3 (*a*) and the flat one (*t*); k (*ll*) and barred k (null). The search was not used for any reading in this pass.

**Doubtful places.** The places marked doubtful in that pass were looked at again at 2 to 2.5 times magnification on 23 December 2026. Four were settled:

- line 10, "udito" (one sign, not two);
- line 23, "questo" ends in the barred q, so that "questo | messo" joins lines 23 and 24;
- line 24, "adzò" (*acciò*, "so that");
- slip line 3, "possano".

The rest are in § 7.

**The control.** The key was not fitted to the letter. It comes from the register, where it is dated and named, and the letter names its writer in the same words as the sheet's heading. With the sheet's values the text is continuous Italian from line 2 to the signature, and the date line is Latin.

# 5. The text

Cipher is resolved; the word signs are in square brackets. [..] marks a sign not read; (?) marks a doubtful reading; nulls are left out. Spelling is as written, with u and v set by sense and with word division, capitals, accents and punctuation added. A stroke | marks a new line of the page.

> Spectabilis vir [clear, then filler].
>
> Spectabilis tanquam frater. È ritornato | a mi [..] Sagramoro et ha me referito la bona di|spositione de quello nostro illustreissimo e(?) | [Duca] verso de mi, et como se è offerto volere | esser mezano cum [Papa] et operarse che Sua | Sanctità me tenga per servo, et che [Duca] | prima che fesse tale opera voliva sent|ire la mia voluntà et haverne resposta. | Hora, udito da Sagramoro li conforti del [Duca], | et considerato che a mi è debito et natura|le cosa esser servo del [Papa], io so conten|to che [Duca] faza tale opera, et da mi non manca|rà mai che non gli sia vero [..][..]ono vicario, | né già mai è mancato, como sa quello nostr|o illustrissimo [Duca], ch(?)e tucte le cose ho | facte per essere [..] questo, secondo Sua C|elsitudine me ha ricordato et comenda|o. Et così ho mendato el mio a(?) [ambassatore?], ma dubito n|on gli sia facto de quelli honori che fo | facto a li altri, che fonno messi im prex|one. Et [perché] dicto Sagramoro me ha dicto che | ve ha lassato una cifara, derizo q(?)uesto | messo a voi, adzò diciate questa mia | intentione al [Duca] et siate caxone far|lo spazare; et per lo advenire ve darò de qu|este et de l'altre factighe. Rimini, | die vigesima tertia ianuarii 1461. | Sigismundus Pandulfus de Malatesti. | [filler; the mark]
>
> *The slip:* Post scripta [clear]. Ricordate al [Duca] che proveda che li m|[ei?] mando a [ambassatore?] al [Papa] non siano messi im prex|one, ma stiano sic(?)uri, ch'a possano dire le n|ostre raxone et fare qua(?)nto pare al | [Duca] ch'io faccia.

**In English.**

> Worthy sir, as a brother. Sagramoro has come back to me and has reported the good will of our most illustrious [Duke] towards me, and how he has offered to be go-between with the [Pope] and to work so that His Holiness may keep me as his servant; and that the [Duke], before doing so, wished to hear my mind and have an answer. Now, having heard the [Duke]'s encouragement from Sagramoro, and considering that it is my duty and a natural thing to be the [Pope]'s servant, I am content that the [Duke] should do this; and on my side it shall never fail that I be to him a true [and good?] vicar, nor has it ever failed, as our most illustrious [Duke] knows, for all that I have done was in order to be so, as His Highness has reminded and urged me. And so I have sent my [ambassador]; but I fear he will not be shown the honours that were shown to the others, who were put in prison. And because Sagramoro has told me that he has left you a cipher, I send this messenger to you, so that you may tell the [Duke] this intention of mine and see that he is sent on his way quickly. For the future I shall give you more of these labours and of others. Rimini, 23 January 1461. Sigismondo Pandolfo Malatesta.
>
> Postscript. Remind the [Duke] to see to it that those of mine whom I send [as ambassadors] to the [Pope] are not put in prison, but are safe, so that they can state our case and do whatever the [Duke] thinks I should do.

# 6. Commentary

**The writer and the date.** The date line and the signature are in the cipher and need no argument. The key sheet is dated in Milan thirteen days before the letter.

**"Una cifara".** Sigismondo writes to the addressee because "Sagramoro has told me that he has left you a cipher". The register sheet of 10 January 1461 is that cipher, entered in Milan while Sagramoro was there, and this letter is probably its first use. Sagramoro Sagramori was Sigismondo's chancellor and his envoy at Milan (Soranzo, passim).

**The addressee.** The letter does not name him. He is a "spectabilis vir" addressed "as a brother", he is at the duke's court, he keeps the ciphers, and he is asked to speak to the duke. Soranzo's citation names Cicco Simonetta, the duke's first secretary and head of the chancery that kept the register of keys. The reading agrees with that; it does not prove it.

**The matter.** The letter is Sigismondo's formal answer to Sforza's offer of mediation with Pius II, which Soranzo reports from the duke's side: through Sagramoro the duke let Sigismondo know that he was ready to help him obtain grace from the pope and had instructed his ambassadors in Rome. Sigismondo's words here are those of a papal vicar: it is "debito et naturale cosa" for him to be the pope's servant, and he has never failed to be his "vicario".

**The prisoners.** "The others, who were put in prison" are the agents sent to Rome in December 1460, who by Soranzo's account were jailed without being heard. The letter and the slip both turn on the fear that the next envoy will fare the same.

**The slip.** The slip names no writer and has no date. It is in the same cipher, with the same word signs for the duke and the pope; it uses the same spelling "im prexone"; and its request is the one the letter leads up to. It is kept two numbers away from the letter in the same box. I take it for the postscript that travelled with the letter. That it belongs to another letter of Sigismondo's of the same weeks cannot be ruled out.

# 7. Doubtful and unread places

Not read (4 signs):

- **Line 3**, one sign under a blot between "a mi" and "Sagramoro".
- **Line 14**, two signs between "vero" and "ono". The sense wants "vero et bono vicario". The first sign is an omega with a long stroke, which is not the plain omega of the sheet (*g*). The second has the shape of the sign for *d*, not of either sign for *b*.
- **Line 17**, one sign under a blot between "essere" and "questo".

Doubtful (8 readings and one null):

- **Line 4**, the last sign, read *e*; it may be a null.
- **Line 16**, "che": the middle sign is a plain h, which by the sheet is *g*. I take it for the writer's slip.
- **Line 19 and slip line 2**, the word sign after "el mio a" and after "mando a". It ends in a long s and an r with a flourish, as the sheet's sign for "Ambassatore" does, but it begins with a stroke that the sheet does not show. In both places the letter *a* stands before it. A name of a place, such as Rome, would suit that; I did not find one on the sheet. The sense is the same either way: Sigismondo has sent his man to the pope. The *a* of line 19 is marked doubtful with it.
- **Line 23**, the first sign of "questo" is nearer to the sheet's b (*r*) than to its sign for *q*.
- **Line 27**, one of the three nulls before "Rimini" is unclear.
- **Slip line 3**, the *c* of "sicuri"; **slip line 4**, the *a* of "quanto".

At the start of the slip's second line three signs have a line through them. They read *e i* and a third sign, and with them the text is "li mei". They are not in the counts.

# 8. What is new, and what is not

- **Not new:** that Sigismondo wrote from Rimini on 23 January 1461 to the duke's secretary about the treatment of his envoys in Rome. Soranzo said so in 1911.
- **New, as far as the searches of § 2 go:** that DECODE R5570 is that letter, or its cipher original; that the third slip of R5568 goes with it; that its key is f. 116v of the register; and the text itself, with Sigismondo's acceptance of the duke's mediation in his own words.
- **Not claimed:** that this is the first decipherment. The duke's chancery read the letter in 1461, and Soranzo may have read a decipherment or a clear copy.

# 9. Limits

- **One reader.** The transcription was made by one reader and has not been checked by a second.
- **The filler.** The spans in line 1 and lines 30–31 were identified by their marker signs and not transcribed.
- **The sheet.** The values were read from the DECODE image of the register. The lower part of the list of word signs was not read, since the letter did not call for it.
- **Printed sources.** The works named in § 2 as not seen may hold the text. If one does, this paper remains the link between that text, the cipher original and the key.
- **The slip.** Its tie to the letter rests on cipher, wording and matter, not on a physical join.

# 10. Data

The data file holds the transcription sign by sign (`transcription.tsv`), the table of signs (`table.tsv`), a decoding script with its output, a script that recounts every number in this paper, and a readme. The numbers in the abstract and in § 3 are those printed by `check.py`.

# Acknowledgements

The images are served by the DECODE database of B. Megyesi and her colleagues. The letter and the slip are kept by the Archivio di Stato di Milano, and the key register by the Biblioteca Statale di Cremona. The key is the Milan chancery's own. The CypherSolver catalogue of D. Bourdeau and its contributors lists the letter as unread; the Italian texts used for the letter model in the first step come from that repository.

# References

- L. Cerioni, *La diplomazia sforzesca nella seconda metà del Quattrocento e i suoi cifrari segreti*, 2 vols (Rome, 1970).
- CypherSolver project, *CATALOGUE.md* (entry 2645) and *targets/gradi1461*, commit 5fcfb5c, accessed 23 December 2026: <https://github.com/dbourdeau/cyphersolver>.
- DECODE records 5570, 5568 and 2853: M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114; <https://de-crypt.org>.
- G. Soranzo, *Pio II e la politica italiana nella lotta contro i Malatesti (1457–1463)* (Padua, 1911), chapter IV, "Vani tentativi di accordo" (used in the scan at archive.org; page numbers not given because the scan's text layer does not carry them reliably).
- Not seen: P. J. Jones, *The Malatesta of Rimini and the Papal State* (Cambridge, 1974); L. Tonini, *Storia civile e sacra riminese*, vol. V.
