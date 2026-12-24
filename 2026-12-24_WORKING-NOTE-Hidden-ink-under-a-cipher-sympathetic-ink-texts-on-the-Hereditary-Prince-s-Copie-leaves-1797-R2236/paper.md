---
title: "Hidden ink under a cipher: the sympathetic-ink texts on the Hereditary Prince's *Copie* leaves of 1797 (KHA A32-630; DECODE R2236). A partial reading and a working note"
author: "Mark Vladimir Prizmic (Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029)"
date: "24 December 2026 (working note, version 1)"
lang: en
---

# Summary

DECODE record R2236 ("non-decrypted") holds copies of cipher letters from the Hereditary Prince Willem Frederik (later King Willem I) at Berlin to his parents in exile, early 1797. The same leaves are in the Koninklijk Huisarchief, The Hague, file A32-630, and are online at the Royal Collections. Between and below the rows of cipher numbers, five leaves carry French writing in sympathetic (lemon-juice) ink, now pale brown. This note reports:

1. **What can be read so far.** Fifteen independent blind readings of enhanced strips (three per leaf) give **125 word occurrences confirmed by at least two readers**, against **29.6** expected by chance. That is a net of about **95 words**, roughly **7%** of an estimated 1,300. A blank-paper control read the same way gave **0** words.
2. **One leaf identified.** The pale text of scan 89 follows, in subject and order, a passage of Count Haugwitz's memorandum of 30 January 1797 printed by Bailleu (1881): the Corps germanique, the integrity of the Empire, and the House of Orange to be restored "dans ses charges" in Holland. The wording is close but not identical, so the leaf carries a version or paraphrase of the printed text.
3. **The Dutch code of *Copie No. 1*.** It is a word list (numbers 22-391) with a separate table of endings or letters (numbers 1-21). No word values are yet secure.
4. **Where the rest probably is.** The Royal Collections' catalogue describes KHA **A35-199**, the Hereditary Prince's drafts of letters to be put into cipher, 1797-1798, with a key to the cipher code. It is not online. Ultraviolet or multispectral images of the A32-630 leaves would serve the pale ink.

All counts can be recomputed with `check.py` from the data files in this folder.

# 1. The record

DECODE R2236 is catalogued as Koninklijk Huisarchief, A31 Prins Willem V, inv. nr. 337 (four images of photocopies). The identification with A32-630 ("Anciens déchiffrements sur les premières années de notre séjour en Angleterre 1795-1797") and the finding that the faint 1797 texts in that file are sympathetic ink are due to the CypherSolver project (targets `wilhelmina1795` and `r2236`, github.com/dbourdeau/cyphersolver). The leaves used here are Royal Collections images 177591 (scan 89, "Copia Copiae"), 177766 (scan 264, "Copia copie No. 2 (a), 20 Mars 1797"), 177771 and 177772 (scans 269-270, "Copie No. 1"), and 177774 (scan 272, "Copie No. 2 (b)"). No archive images are reproduced in this note.

# 2. The pale writing is on the fronts

On all five fronts the enhanced images show lines of pale cursive between the dark rows. The right-hand page of scan 270 is a full page of it with no numbers.

- **It is not show-through from the backs.** The ratio of right-leaning to left-leaning stroke energy is 1.24-1.51 on the five fronts and 0.73-1.05 on the backs.
- **Scan 269 checked in detail.** With the dark ink of both sides masked out, its front gives 1.30, while the mirrored back gives 0.95.
- **The file says the same.** Headings in the same file (June 1796) say the numbers there are only a cover and the text is in lemon juice.

# 3. Method of reading

**Images.** The best available images are the Royal Collections' own originals (JPEG, about 4,500 x 2,800 px for a spread). Their colour is compressed in 8 x 8 blocks, so only brightness carries the ink.

**Filters.** Two filters were used:

- **Band-pass:** a blue-weighted grey level, a Gaussian 2 px minus 9 px band-pass, and a notch against the vertical laid lines (`filter_bandpass.py`).
- **Masked:** the same after masking and in-painting the dark visible ink (`filter_masked.py`).

A third, line-smoothed filter (`filter_linesmooth.py`) proved worse. Each leaf was cut into strips, one per gap between dark rows or overlapping windows on blank areas, in left and right halves (`make_strips.py`).

**Blind reading.** Each leaf was read independently by three readers who saw only the strips: no other reading, no printed text, no context beyond "French, 1797". Each reader recorded only words seen letter by letter, as C (certain) or P (probable), with unread letters as [?].

**Counting.** A word occurrence counts as confirmed when at least two readers give compatible spellings on the same strip line, plus or minus one (`blindread.py`). The chance level comes from the same procedure with the readers' line numbers shifted 5-9 lines against each other.

**Control.** One reader was given strips cut from a blank area of a back page and processed identically (`readings/s_x_reading_A.tsv`).

# 4. Results

| Leaf | Words read by each reader | Confirmed | Expected by chance | Confirmed, 4+ letters (chance) |
|---|---|---|---|---|
| Scan 89 | 34, 49, 42 | 23 | 3.1 | 13 (0.0) |
| Scan 269 | 54, 60, 39 | 38 | 5.7 | 22 (1.0) |
| Scan 270, right page | 43, 67, 51 | 29 | 11.7 | 8 (2.3) |
| Scan 272 | 80, 35, 55 | 28 | 7.9 | 11 (0.9) |
| Scan 264 | 16, 25, 21 | 7 | 1.2 | 0 (0.3) |
| **Total** | | **125** | **29.6** | **54 (4.5)** |

The blank-paper control gave **0** words. The fourth, line-smoothed reading added little (5-18 words per leaf) and is kept apart (`readings_linesmoothed/`).

**Confirmed words of four letters or more, by leaf** (strip line in brackets; full table in `confirmed_words.tsv`):

- **Scan 89:** corps (3), Coalition (3), l'Empire (4), leur (4), intégrité (4), avec (5), Gouvernement (5), l'attachent (6), maison (7), d'Orange (7), Hollande (8), convenir (9), propos[?] (10).
- **Scan 269:** place (5), pour (10), révolutionnaire (12), tr[?]chant (12), répondre (12), fortune (13), auroit (14), être (14), comme (14), peut (14), générale (15), nation (16), pour (17), gouvernement (17), Louis (18) with "XVI" read as certain by all three readers, même (20), France (20), plus (21), l'origine (22), pendant (22), tout (22), montrer (22).
- **Scan 270, right page:** comme (8), propos[?]r (12), conform[?] (13), communiqu[?] (13), Senat (14), faire (16), pour (17), Quant (18).
- **Scan 272:** pour (3, 4, 15), Citoyen (4), publi[?] (4), comp[?] (8), forme (12), promesse (12), entraîner (16), prob[?] (16), l'atta[?] (16).
- **Scan 264:** only short words are confirmed. The strongest pale line is the first, under the visible heading.

The total of about 1,300 words is an estimate (about 135 pale lines at about 10 words), not a count.

# 5. Scan 89 and Haugwitz's memorandum of 30 January 1797

Bailleu, *Preussen und Frankreich von 1795 bis 1807*, vol. I (Leipzig 1881), no. 87, pp. 112-115, prints a memorandum by Count Haugwitz (Berlin, 30 January 1797), meant for the Russian court, on Prussia's relations with France since the Peace of Basel and the convention of 5 August 1796. One passage reads:

> le Roi, en sa qualité de membre du Corps germanique, n'avait d'autres vœux que de voir la constitution et le territoire de l'Empire maintenus dans toute leur intégrité: que les liens étroits qui attachent S. M. à la maison d'Orange lui inspirent également le vif désir de voir cette maison rétablie dans ses charges et dignités en Hollande.

The blind readings of scan 89 give, in the same order: *corps*, *Coalition*, *l'Empire*, *leur intégrité*, *Gouvernement*, *qui l'attachent*, *la maison d'Orange*, *Hollande*. The pale lines continue "…qui ne pouvoit être rétablie dans ses charges &…", a wording that differs from the print. The leaf therefore carries a version or paraphrase of this passage, not a copy of the printed text.

Two copies in the same file bear on this:

- **Wilhelmina's précis of the despatch of 23 March 1797** (A32-630, scans 274-275; Royal Collections 177776-177777) says the rest of her son's despatch concerned a *Mémoire*. As far as she could read it, it repeated what had been said on "la situation de l'Europe, les avantages & les moyens de faire rentrer la Prusse dans la Coalition".
- **Her copy of the despatch of 28 March** (scan 276; 177778) says the *Mémoire* sent by the last post "a fait fortune chez Elgin". Elgin called it "les principes & le système du Cabinet de Berlin tout pur" and thought Haugwitz had passed it on.

No printed source was found for the other leaves. Bailleu vol. I, the Dropmore papers vol. III (HMC 1899), Hardenberg's *Denkwürdigkeiten* vols 1 and 5, and Colenbrander's *Gedenkstukken* II were searched for their fragments.

# 6. The code of *Copie No. 1*

*Copie No. 1* (scans 269-270) is a Dutch letter with clear Dutch words between runs of code numbers. Its figures, from CypherSolver's transcription (included here under its MIT licence):

- **317 numbers, 154 distinct**, 94 of them seen once, values up to 391.
- **Numbers 1-21 make up 115 of the 317 (36%).**
- **Of the 20 coded stretches that follow clear words, none begins with a number 1-21.**
- **The same tail recurs on the same stem.** 155 occurs three times, each time followed by 7; 371 occurs three times, twice followed by 12. Longer runs occur twice: "155 7 204 3 9 7", "390 217 8 5 2", "42 9 7 62 147 300", "220 43 19 8".

Two independent attempts agree on the design: a word list (22-391) plus a separate table of endings or letters (1-21), attached to the word before. The common short Dutch words are left in clear.

Several designs are rejected:

- Euler's letter-position system: values up to 21 after a stem would need implausibly long entries.
- A flat one-part code.
- A plain syllable code.
- The small numbers as a simple alphabet.

No word value passes a two-place test. The clear words give only about ten usable slots, and the repeats lie inside coded stretches.

# 7. What would complete the reading

1. **KHA A35-199** (Royal Collections catalogue page 39448): "Minuten van brieven om in cijfer te zetten van Prins Willem aan zijn moeder Prinses Wilhelmina van Pruisen", 1795, 1797-1798, 1800-1801. According to the catalogue the cover holds a key to the cipher code ("het alfabet en een groot aantal persoonsnamen en geografische aanduidingen"). The drafts run from 23 January to 30 December 1797 and from 6 January to 24 September 1798. For 17 October 1797 both an enciphered and a deciphered draft exist. No scans are online; a request has been made.
2. **Ultraviolet or multispectral images** of the five A32-630 leaves.
3. **For the hidden texts**, the Prussian files of early 1797 and Elgin's despatches from Berlin (The National Archives, FO 64), if the *Mémoire* was circulated.

# Sources and credits

- Koninklijke Verzamelingen, Den Haag: Koninklijk Huisarchief A32-630 (scans used under the Royal Collections' terms for non-commercial research); catalogue records A35-199, A35-727, A35-864-865, A42-58.
- DECODE database of historical ciphers, record R2236.
- CypherSolver (github.com/dbourdeau/cyphersolver), targets `wilhelmina1795`, `r2236`, `hereditary1796`: identification of R2236 with A32-630, the sympathetic-ink finding, the page index, and the *Copie No. 1* transcription (MIT licence).
- P. Bailleu (ed.), *Preussen und Frankreich von 1795 bis 1807. Diplomatische Correspondenzen*, vol. I (Leipzig 1881), no. 87.
- Historical Manuscripts Commission, *Report on the Manuscripts of J. B. Fortescue, Esq., preserved at Dropmore*, vol. III (London 1899).
- L. von Ranke (ed.), *Denkwürdigkeiten des Staatskanzlers Fürsten von Hardenberg*, vols 1 and 5 (Leipzig 1877).
- H. T. Colenbrander (ed.), *Gedenkstukken der algemeene geschiedenis van Nederland van 1795 tot 1840*, vol. II (The Hague 1906).
