---
title: "“Enciphered with the word *Metus*”: Latin key words that name the next digit order in the Polish staff code Kod St I (1920)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "28 December 2026 · working paper, version 1"
header-includes:
  - \usepackage{needspace}
  - \usepackage{xurl}
---

# Summary

*Kod St I* was the four-figure code of the Polish General Staff in 1920. Each telegram hides the code under a permutation of the ten digits, here called its *order*. The code table, the permutation model and the discovery that a long telegram changes order at a group of one repeated digit (5555, 3333 …) are the work of Craig Vander Galien and later contributors to CypherSolver. This note adds one point: **the word spelled in syllables just before that group is a key word, and it names the order used next.**

* 81 changes of order at a repeated-digit group were examined. In 79, the units just before the group spell a word, or part of one, that does not belong to the message: *panis, virtus, villa, bellum, concordia, melpomene, pitagoras*. In the other two the units there are still unread.
* The 81 changes lead to 66 different orders. 14 orders occur more than once, and each time the word is the same, as far as it can be read. No word leads to two orders.
* A test on new data agrees. The first table was made from 64 changes. 17 more came from telegrams transcribed and fitted separately afterwards. Three of these led to orders already in the table, and the words were the ones the table predicted: *bellum, concordia, [e]pitagoras*.
* Two telegrams of 1920 appear to describe the practice: one tells the reader that long telegrams are enciphered "changing the [word] several times", the other that what follows is "enciphered with the [word] *Metus*".

The use for a reader of these telegrams is direct. The table below gives the order of a stretch from the word before it, and the words fix syllable values of the code.

**Status.** As far as checked on 28 December 2026, this has not been described before: CypherSolver to commit 86d997c604 (its notes on `kodst1920` mention the repeated-digit group but not the word; issues and pull requests), Zenodo, the AI Decipherment Register, Grajek's article on the documents of 1919–1920, and web searches. Four companion papers of the author, published the same day, report single cases from their own telegrams (*bellum, concordia, [E]pitagoras, amor, venus*), and two of them (9390–9394 and 9248–9274) say that the word names the next order. This note gives the evidence, the test and the whole table. The specialist books of Grzegorz Nowik and the issuing orders for the code in the Central Military Archive were not seen and may describe it.

# What the telegrams show

The circular of 18 March 1920 (CypherSolver audit no. 9276) is a clear case. The Riga copy and the circular to sixteen posts carry the same text in different orders, so everything that is not in both is not text:

| | before the change | group | after the change |
|---|---|---|---|
| Riga | … *nowego rządu,* **pa-n-is** | 5555 | *nieoficjalne obrady w toku* … |
| Circular | … *nowego rządu,* **[..]-nia** | 3333 | *nieoficjalne obrady w toku* … |
| Circular, later | … *do Rygi celem* **v-ir-tu-s** | 5555 | *porozumienia się z rządem* … |

The words are not in the message, they differ between copies of one message, and in the last case the word cuts a sentence in two. After *panis* the order is 0316754928; after *virtus* it is 6714852903. In no. 9375, a war telegram of July 1920, *virtus* stands before the group 0000, and the order after it is again 6714852903.

On the office sheet of no. 9372 the clerk marked the place himself: a pencil stroke stands where *pi-ta-gor-as* begins, and a box is drawn round the group 2222.

# The practice in the words of 1920

* **9263**, Warsaw to General Karnicki in Yekaterinodar, 23 January 1920 (CAW-WBH I.301.8.652/2, p. 9). With values proposed from parallels in brackets: *Czytać dokładnie [objaśn]ienie na stronie […] szyfru 3. [Długi]e depesze szyfrow[…] zmieniając [kilkakrotn]ie [słow]o.* "Read carefully the explanation on page […] of cipher 3. Long telegrams [are to be] enciphered changing the [word] several times." The published key gives *zmieniając* ("changing"), *depesze* and *szyfrow-* directly. The same telegram changes order at 3333.
* **6652**, to Washington, 13 September 1920 (I.301.8.640/7, p. 24): *dalszy szyfrowany [4630]em Metus.* "The rest enciphered with the [4630] *Metus*." CypherSolver published this sentence with unit 4630 unread. The author's companion paper on 9263 already sets the two sentences side by side.

Unit 4630 is the same in both telegrams. It takes *-o* as object and *-em* after "enciphered with", so it is a neuter noun: *słowo* ("word") or, equally possible, *hasło* ("password"). *Metus*, Latin for "fear", is of the same kind as the words in the table.

# Method

Orders and texts of 325 telegrams were taken from the CypherSolver targets `kodst1920` and `kodst1920b`. To these were added telegrams of CAW-WBH I.301.8.640 and 652 transcribed by the author in December 2026. Each stretch was fitted by the target's `fit.py`, which scores all 3,628,800 orders against unit frequencies. **The fit uses no plaintext and leaves the key word's meaning out of account**, so word and order are found independently. For every change the units before it were turned into syllables with the published key.

\needspace{9\baselineskip}

| | First table | Later batches | All |
|----------------------------------------------|---:|---:|---:|
| Changes at a repeated-digit group | 64 | 17 | 81 |
| Word read in full | 39 | 12 | 51 |
| Word read in part | 24 | 4 | 28 |
| Not read | 1 | 1 | 2 |
| Different orders | 53 | | 66 |
| Orders that occur more than once | 10 | | 14 |


**Chance.** Among the 51 full readings there are 10 pairs of changes that lead to the same order. In all 10 the word is the same. When the 51 words were shuffled over the changes 100,000 times, no run gave more than 4 such pairs, and 92.5% gave none.

**Homophones.** The code has several units for one syllable, and the clerks used them freely. *Villa* is spelled 6304 8765 5064 (*v-il-la*) and 6304 0118 5613 5509 (*v-i-l-la*); *raritas* is spelled three ways, *melpomene*, *virtus*, *italica* and *sisapo* two ways each. The agreement is therefore between words, not between copied strings of figures.

**Circularity.** A few syllable values were first found from these words. They are not needed for the result. 32 of the 51 full words use only values of grade A or B in the published key, among them *virtus, villa, italica* and *concordia*, each twice before the same order. 14 more need only its grade C values. The other five use one value each that is not in the key: *paro* (9729 *pa*), *latium* and one *bellum* (9448 *um*), *pitagoras* and one *raritas* (2549 *as*).

# The table

Full words first, then words with open units. […] or [..] = unit without a value.

**Words read in full**

| Word | Next order | Telegrams |
|------------|-------|----------------------|
| amor | 9145670823 | 9377 |
| bellum | 5243179680 | 6431, 9248 Bern |
| bora | 3108295467 | 6438 |
| concordia | 7906348512 | 6586, 9393 |
| famosus | 6320894517 | 6418 |
| femina | 5647138029 | 6423 |
| feritas | 8720945613 | 6291 |
| fortitudo | 9214807536 | 9274 circular |
| fossa | 8324096751 | 6439 |
| gloria | 4829375061 | 9248 London |
| interregnum | 5187439260 | 9273 circular |
| inula | 7832019564 | 9274 Riga* |
| italica | 8630547192 | 7018, 7062 |
| jovis | 8054172936 | 9383 Danzig |
| latium | 9830716452 | 6293 |
| lea | 9102548763 | 6499 |
| licentia | 5403169287 | 6289 |
| locus | 1269754038 | 9273 Riga* |
| lotos | 1608742395 | 6324, 6575 |
| melpomene | 8039271654 | 9391, 9384 office |
| meta | 8259476103 | 6442, 7030 |
| noricum | 7610925384 | 6837 |
| nota | 1306792584 | 6793 |
| opulentia | 2491576803 | 6582 |
| panis | 0316754928 | 9276 R |
| paris | 0869345712 | 9282 |
| paro | 5471632890 | 9279, 6442 |
| pitagoras | 2019546378 | 9372, 9273 circular |
| pluvia | 0645928731 | 6290 |
| raritas | 3895172604 | 6746, 6845, 7059 |
| ravus | 0376815429 | 6734 |
| rosa | 1564780239 | 6728 |
| severitas | 3641807259 | 9390 |
| sisapo | 9142605783 | 6295, 7164 |
| stomachus | 3072589164 | 7167 |
| talus | 1407569328 | 7162 |
| tamesis | 6709254813 | 9272 |
| telum | 5194023768 | 6734 |
| ulcus | 1429375680 | 7059 |
| ursus | 0178495326 | 9384 Danzig |
| velocitas | 1650938724 | 9383 office |
| villa | 2839547160 | 6502, 7031 |
| virtus | 6714852903 | 9375, 9276 C |
| vitas | 7548023961 | 6442 |

**Words with open units**

| Word | Next order | Telegrams |
|------------|-------|----------------------|
| \[..\]\[..\] | 5637804192 | 9265 Riga |
| \[..\]\[..\] | 7693845201 | 6438 |
| ci\[..\]ga | 3170289546 | 6842 |
| \[com\]municatio\[n\] | 5130769824 | 6421 |
| cr\[ea\]tio | 0316745928 | 6414 |
| gu\[..\] | 4827605193 | 6741 |
| \[..\]icus | 8671329540 | 9263 |
| \[..\]itia | 9540712683 | 7007 |
| lib\[..\]o | 2160983754 | 6755 |
| linjum | 8735021649 | 6507 |
| \[....\]m | 5741932806 | 6667 |
| ma\[..\]ena | 2795430816 | 9273 Riga |
| mate\[..\] | 9320681754 | 6256 |
| \[..\]n\[..\]us | 9218340675 | 6582, 7167 |
| n\[e\]bula | 2416370859 | 9362 |
| \[..\]nia | 5928417063 | 9276 C, 6431 |
| \[..\]nmus | 0823467519 | 6475 |
| \[ori\]entalis | 6079341528 | 6845 |
| \[..\]pe | 8127509643 | 9394 Riga |
| pens | 0235687419 | 9278 |
| re\[..\] | 7610382954 | 6470 |
| \[..\]rta | 1263045987 | 7162 |
| \[..\]tedula | 2970841536 | 6797 |
| ven\[us\] | 9370185426 | 9377 add-on |

\* no repeated-digit group. Numbers are CypherSolver catalogue or audit numbers; *R* and *C* mark the Riga copy and the circular of 9276.


# Exceptions and limits

* **Changes without a repeated digit.** Five more places where the order changes have an ordinary new indicator instead of a repeated-digit group (6474, 6660, 6681, 6682, 7055). They carry no key word. They look like new transmissions or additions for one post, each with its own indicator.
* **Words without a group.** In two Riga copies the word is there but the repeated-digit group is not: *locus* (9273, then order 1269754038) and *inula* (9274, then 7832019564; the units are *in-ul-a*, read *insula* in the companion paper).
* **The common pool.** 50 of the 66 orders also occur as the first order of some telegram in the two targets. The key words thus seem to name orders of the ordinary key list, where the first order of a telegram is fixed by its indicator and the day. Whether each order in the list had a word is not known.
* **The list itself was not found.** How the word gave the order is open. A word such as *lea* has too few letters to number ten digits by itself, so a list is likelier than a rule, but no rule was searched for systematically.
* Words marked with open units are readings in part. *Pens*, *paro* and *linjum* are read as spelled and are not explained as words.

**Corrections that follow.** In no. 9377 the add-on for Helsinki follows *ve-n-[us]* and 6666, and is no exception. In no. 9282 the word *Paris* before the group 9999 is a key word, not the quoted last sentence of telegram 318; the author's paper on that telegram left it open. In no. 9372, 9375 and 9362 the words *Pitagoras, Virtus, Nebula* were called filler; they are key words. In no. 9263 the units *[..]-i-c-u-s* before 3333 belong to a key word and not to the sentence about the consulate at Sevastopol.

# References

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640 and I.301.8.652 (official WBH scans).
* CypherSolver, targets `kodst1920` and `kodst1920b`: code table, `fit.py`, sheet keys, texts (Craig Vander Galien and contributors; PR 1926 and later). <https://github.com/dbourdeau/cyphersolver>, commit 86d997c604. Key-change groups: `kodst1920/NOTES.md`.
* Grajek, M. Documents of Polish-Soviet War of 1919–1920 Codebreaking. *HistoCrypt*. <https://doi.org/10.3384/ecp183158>.
* Prizmic, M. V. (2026). Five telegrams of 14–26 March 1920 (audit nos. 9275–9279). Zenodo. <https://doi.org/10.5281/zenodo.25713130>
* Prizmic, M. V. (2026). Companion papers on Kod St I telegrams of 1920: audit nos. 9238–9282 (<https://doi.org/10.5281/zenodo.25712820>); 9362–9375 (<https://doi.org/10.5281/zenodo.25712871>); 9358–9379 (<https://doi.org/10.5281/zenodo.25712975>); 9390–9394 (<https://doi.org/10.5281/zenodo.25713049>); 9248–9274, 9263–9269 and 9383–9386 (<https://github.com/markprizmic1-source/preprints>).

*Data:* `changes.tsv` lists every change with its word units, and `check_words.py` repeats every count above.
