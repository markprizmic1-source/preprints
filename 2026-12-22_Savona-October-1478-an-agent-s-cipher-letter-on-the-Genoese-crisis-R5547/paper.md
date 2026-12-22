---
title: "Savona, October 1478: an agent's cipher letter to the Duke and Duchess of Milan on the Genoese crisis, deciphered without a key (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 73)"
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

Among the unread cipher letters of the Sforza chancery in the Archivio di Stato di Milano is a long letter, almost wholly in cipher, addressed to "Ill.mi principes et ex.mi domini" (Carteggio Visconteo-Sforzesco, cart. 1598 no. 73; DECODE record 5547). It has no key, no decipherment and no name of the writer. This paper gives a first decipherment.

The cipher is a word-divided substitution with homophones for the vowels and a few word signs. It was broken from the ciphertext alone. A first transcription of the 32 cipher lines (about 1,890 signs) was given to a word-aware hill-climbing solver with an Italian language model, and three independent runs converged on the same key. The values were then checked word by word.

The letter is dated in cipher and clear at Savona, [..] October 1478, and is addressed in the plural to "Vostre Excellentie", that is, to Bona of Savoy and Gian Galeazzo Maria Sforza. It reports from the Riviera on the Genoese crisis between the Milanese defeat of August 1478 and Battista Fregoso's election as doge on 25 November:

- [messer] Battista [Fregoso] has entered [..] with some men, and a Iacomo da Campofregoso has been seized and is said to have confessed the terms agreed with the Duke and Duchess: Battista to hold the government of Genoa, with a provision of 50,000 lire, and the Sforza to keep the Castelletto and the other fortresses of the Rivieras;
- a great bombard called "Alfonsina", said to throw seven *cantara* of stone, has reached Genoa, and another, "San Zorzo", is expected;
- a galley waits at Civitavecchia for the Archbishop of Genoa;
- five men have deserted from the castle, whose garrison has no money; the writer has sent word into the castle by a religious allowed in to say Mass.

A postscript reports, on the word of "il Datario", that money is being sent so that "messer Roberto" (probably Roberto Sanseverino) and another will come into Lombardy to stir it up, promising exemption from taxes.

About 93% of the word positions are read. The rest, and several signs that the first transcription merged, are marked. The reading is a first reading, to be checked against the image by a second reader.

# 1. The document

**Archivio di Stato di Milano (ASMi), Carteggio Visconteo-Sforzesco, cart. 1598 no. 73**: DECODE record 5547 (image IMG_R5547_I30632). One leaf, about 1,736 × 1,913 px in the DECODE scan. The opening "Ill.mi principes et ex.mi d[omi]ni" is in clear. It is followed by 28 lines of cipher, a date partly in clear ("[..] oct. 1478"), four lines of cipher postscript and the subscription "Servitor fidelissimus etc." with no name.

A slip with a different, numerical cipher is attached at the foot of the image. It is not part of this letter and is not read here.

DECODE gives the record no date, writer, recipient or decipherment (placeholder date 1450). The CypherSolver project places the leaf in its "sign family Z" of cart. 1598 (catalogue entry 2645), whose status on 22 December 2026 is "Nothing read": a contributor's ciphertext-only decodes cover R5297, R5480, R5509, R5533 and R5543, and "the other 33 records of this group are not covered". Searches on 22 December 2026 found no reading of R5547 in that repository (files, issues and pull requests), on Zenodo or on GitHub. Printed editions of the Sforza correspondence for 1478 and the chronicle edited by Pandiani (*Annales Genuenses ab anno 1476 ad annum 1478*) were not checked; a contemporary deciphered copy in print therefore cannot be excluded.

The DECODE images are not in the public domain and are not reproduced here.

# 2. The cipher and how it was read

The cipher is a substitution for single letters, written with word spaces, with two or three signs for the common vowels and a few word signs. The first transcription distinguishes 39 sign forms in 446 words. Some of these labels proved to cover two different signs that look alike at the resolution of the scan (see below).

The letter was read from the ciphertext alone:

1. The 32 lines were transcribed sign by sign from enlarged views of the DECODE image, in labels of the transcriber's own.
2. The transcription was given to a hill-climbing solver that scores a candidate key by Italian quadgrams over letters and word spaces, by the frequency of the resulting words, and by the fit of the letter counts. The language model was built from fifteenth-century chancery Italian. No crib was used.
3. Three runs from different random keys converged on the same key (score −11,284.7 each).
4. The decode was then read word by word. Where one label proved to stand for two signs, each word was allowed to choose between the two values, the choice being made by an Italian word list and quadgram score; the result was checked by sense.

**Table 1. The key (values from the solver, checked by sense)**

| Sign (transcription label) | Value | Sign | Value |
|---|---|---|---|
| `7`, `8`, `9` | a (`9` alone: the word *a*) | `u` (2-like) | e |
| `%` (per-cent-like) | o | `r` (Gamma-like) | i |
| `x` | u | `v` | n |
| `k` | r | `b` | t |
| `g` | c | `4` (q-like) | s |
| `&` | s | `R` (crossed R) | m |
| `D` (D-shaped o) | p | `O` (o with a bar) | q |
| `+` | g | `#` (crossed triple bar) | l |
| `3` | f | `J` (hook) | z |
| `E` (barred E, alone) | *et* | `.b.` (dotted) | *messer*(?) |
| `xku u4^bru` | *Vostre Excellentie* (abbreviated) | | |

Merged labels. The label `d` covers two signs: a round *d* with a curved, barred ascender (*l*) and a bowl with a straight stem (*d*); the label `o` stands for *h* in most words but for *b* in *Baptista*; `b` stands for *t* and, in a few words, *d*. These are noted in the transcription; a second transcription should separate them.

The cipher yields plain chancery Italian with Lombard and Ligurian spellings (*Zenoa*, *San Zorzo*, *gravezze*) and one Latin quotation.

# 3. Edition

Line numbers follow the leaf (1–28 letter, 29–32 postscript). Word division is the writer's. Capitals, apostrophes and punctuation are added. `[..]` marks a word or group not read; `(?)` a doubtful reading; `[x]` a supplied letter or word. Text in braces is in clear in the original.

> {Ill.mi principes et ex.mi domini}
>
> 1 [..] per essere [..] andato al Zenoa a levato de-\
> 2 [..] per suspecti non li ho possuto dire quello mi haveno scripto Vostre Excellentie per\
> 3 la sua ultima letera de [..] presente [..] como sarano inteso Vostre\
> 4 Celsitudine: [messer] Baptista è intrato in [..] cum qualque [..] persone, et si è preso\
> 5 uno Iacomo da Campofregoso [..], quale dicono havere confessato a dicto [messer] Baptista\
> 6 havevano facti cum Vostre Excellentie di tenere il governo di Zenoa cum [..] a San\
> 7 Francesco a la Citadella(?), et cum provisione di cinquanta milia libre, et Vostre Excellentie\
> 8 tenesseno Castelletto et tute le altre forteze de le riviere per il [..]\
> 9 [..] al populo, e sia inanimato alla impresa [..] prima per non volere per niente\
> 10 el dicto [messer] Baptista governi al nome di Vostre Excellentie, quale dicono a cum\
> 11 quanto [..] liberamente al ogniuno; tamen sempre li pareria essere\
> 12 mal tractati, dicendo fra loro: "Maior est iniquitas mea quam ut veniam\
> 13 merear." [..] havevano continua guerra col [..] Catalani, cum quali hanno\
> 14 al l'altro modo bona pace. Al Zenoa è gionta una bombarda grossa, quale si\
> 15 chiama Alfonsina, quale dicono trare septe cantara de petra, et la aspectano\
> 16 qui cum un'altra chiamata San Zorzo, cum uno capitanio [..] chiamato Palermo(?).\
> 17 Et dicono che una galea è a Civitavecchia, quale aspecta l'arcivescovo di Zenoa,\
> 18 quale dicono rumpirà ogni(?) designo di Vostre Excellentie; ma prego Dio [che] rumpa più presto\
> 19 il loro. Dal castello [..] ne sono già fugiti cinque [..] avante [..]\
> 20 cugino, doi quali hanno dicto al [..] che li compagni non hanno denari [..]\
> 21 non voleno stare più al stentare la vita senza denari. Ho inteso questo,\
> 22 ho scripto [..] in castello per advisarli del tuto, et etiam che Vostre Excellentie li\
> 23 manterano denari, et già li haveriano mandati se li fusse stata la via; [..] dicte\
> 24 [..] mando per uno religioso, quale ha licentia aliquando andarli al dire messa.\
> 25 [..] se bene considerate le cose, Vostre Excellentie consigliano il facto, et li pare\
> 26 a mi comandano se per me è da fare più una cosa che un'altra, ch'io non mancharò\
> 27 mai de exponermi ad ogne impresa possibile, pur ch'io possa fare mio debito\
> 28 verso Vostre Excellentie, al quale mi ricomando. Saone, die [..] {oct. 1478}.
>
> 29 Il Datario, quale è qui, ha dicto che lo agente(?) di Casanova vene mandato dal\
> 30 [..] cum provisione de denari per dare al [messer] Roberto(?) et a [messer] [..],\
> 31 adciò [che] venirano in Lombardia al turbare quello paese, cum promettere\
> 32 di farli exempti da le gravezze; et prego Vostre Excellentie stiano provedute.
>
> {Servitor fidelissimus etc.}

Notes. 1: the opening words are not read; "Zenoa" is clear. 4: *Celsitudine* is read from a partly merged group. 7: *Citadella* is uncertain. 12–13: the quotation is Genesis 4:13 (Vulgate), Cain's words. 16: the captain's name decodes as *padermo*; *Palermo* is a guess. 18: *ogni* is read from *oine*. 28: *Saone* (Savona) and *die* are in cipher; a word after *die*, probably the day, is struck through; *oct.* and *1478* are in clear. 29: *agente* is read from *aente*.

# 4. Translation

"[..] because [..] has gone to Genoa, [..] raised(?) [..]. Because of suspicions I have not been able to tell him what Your Excellencies wrote to me in your last letter of [..] present [..]. As Your Highnesses will have heard, [messer] Battista has entered [..] with some [..] men, and a certain Iacomo da Campofregoso has been seized, who, they say, has confessed to the said [messer] Battista [the terms] they had made with Your Excellencies: to hold the government of Genoa, with [..] at San Francesco and the Citadel(?), and with a provision of fifty thousand lire, and that Your Excellencies should hold the Castelletto and all the other fortresses of the Rivieras for the [..] [..] to the people; and he is encouraged in the enterprise [..], first because they will on no account have the said [messer] Battista govern in the name of Your Excellencies, who, they say, [..] freely to everyone; yet they would always think themselves ill-treated, saying among themselves: 'My iniquity is greater than that I may deserve pardon.' [..] they had continual war with the [..] Catalans, with whom they otherwise have good peace.

A great bombard has arrived at Genoa, called the Alfonsina, which they say throws seven *cantara* of stone, and they expect it here with another called San Zorzo, with a captain [..] called Palermo(?). And they say that a galley is at Civitavecchia waiting for the Archbishop of Genoa, who, they say, will break every design of Your Excellencies; but I pray God to break theirs sooner.

From the castle [..] five have already fled [..] cousin; two of them have told the [..] that the men have no money [..] and do not want to stay any longer, wasting their lives without money. Having heard this, I have written [..] into the castle to tell them everything, and also that Your Excellencies will keep them in money and would already have sent it if there had been a way; [..] I send by a religious who has leave now and then to go there to say Mass. [..] If, having well considered things, Your Excellencies advise the deed, and it please you to order me whether I am to do one thing rather than another, I shall never fail to expose myself to any enterprise that can be done, so long as I can do my duty towards Your Excellencies, to whom I commend myself. Savona, the [..] of October 1478.

[Postscript.] The Datary, who is here, has said that the agent(?) of Casanova was sent by the [..] with a provision of money to give to [messer] Roberto(?) and to [messer] [..], so that they will come into Lombardy to stir up that country, promising to make them exempt from taxes; and I pray Your Excellencies to be on guard."

# 5. How much is read

The edition has about 424 word positions. Of these, 28 are not read (`[..]`, some of them groups of more than one word) and five are doubtful. About 93% of the word positions are therefore read, almost all of them as ordinary Italian words that the key produces without emendation. The doubtful places cluster where the first transcription merged two signs.

# 6. Commentary

**Date and place.** The letter is dated at *Saone*, Savona, in October 1478; the day is struck through. It therefore falls between the Milanese defeat before Genoa on 7 August 1478, after which Prospero Adorno governed the city for the second time, and Battista Fregoso's seizure of power: he forcibly removed Adorno and was made doge on 25–26 November 1478 (Brunelli 1998).

**Recipients.** The plural address (*principes*, *Vostre Excellentie*, *Vostre Celsitudine*) fits the regency of Bona of Savoy for her son Gian Galeazzo Maria Sforza (1476–1480).

**Content.** The letter describes the Milanese understanding with Battista Fregoso before his coup: Battista to govern Genoa with a provision of 50,000 lire, the Sforza to keep the Castelletto and the fortresses of the Rivieras. The capture and confession of a "Iacomo da Campofregoso" are not mentioned in the secondary sources consulted for this paper. The Castelletto, still held for Milan, has a garrison without pay, and the writer is in touch with it through a religious who says Mass there. The bombard "Alfonsina" may take its name from Alfonso, Duke of Calabria, son of King Ferrante of Naples, who was then at war with Milan's Florentine allies; that is an inference. The Archbishop of Genoa is Paolo Fregoso, archbishop from 1453, Battista's uncle and later his rival.

**Postscript.** The plan to send money so that "messer Roberto" and another "come into Lombardy to stir it up, promising exemption from taxes" fits the preparations of Roberto Sanseverino and the exiled Sforza brothers, who moved against Lombardy in 1479. The identification of *Roberto* rests on a partly merged group and is not certain. "Il Datario" and *Casanova* are not identified.

**Writer.** The writer is an agent at Savona in the Sforza interest, who could reach the garrison of the Castelletto and was ready to "expose himself to any enterprise". He does not sign.

# 7. Open questions

- A second, independent transcription that separates the merged signs (`d`, `o`, `b`), and a re-reading of the 28 open places.
- The day of the month, struck through in the date.
- A comparison with the clear Sforza correspondence from Genoa and Savona of October 1478 (ASMi, Potenze estere, Genova), and with the *Annales Genuenses* for 1476–1478, which may name Iacomo da Campofregoso and the Datary.

# 8. Data

The data file holds the first-pass transcription (one line per cipher line, labels as in Table 1), the solver's key, the per-word decoding script with its list of merged signs, the raw decode and the reading above. The transcription was made by one reader from the DECODE image; no blind second transcription exists.

# Acknowledgements

The images are those of DECODE (de-crypt.org; B. Megyesi and the DECODE team), photographed from the holdings of the Archivio di Stato di Milano.

# References

- G. Brunelli, "Fregoso, Battista", *Dizionario Biografico degli Italiani*, vol. 50 (Rome, 1998).
- CypherSolver project, *CATALOGUE.md* (entry 2645, "Sforza chancery letters in cipher, ASMi Carteggio Sforzesco cart. 1598, sign family Z") and *targets/sforza1598*, https://github.com/dbourdeau/cyphersolver (accessed 22 December 2026).
- M. Héder and B. Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2", in C. Dahlke and B. Megyesi (eds), *Proceedings of the 5th International Conference on Historical Cryptology, HistoCrypt 2022* (Linköping, 2022), pp. 111–114. Record 5547, https://de-crypt.org.
- E. Pandiani (ed.), *Annales Genuenses ab anno 1476 ad annum 1478*, Rerum Italicarum Scriptores², XXIII/1 (Città di Castello, 1910) (not consulted).
