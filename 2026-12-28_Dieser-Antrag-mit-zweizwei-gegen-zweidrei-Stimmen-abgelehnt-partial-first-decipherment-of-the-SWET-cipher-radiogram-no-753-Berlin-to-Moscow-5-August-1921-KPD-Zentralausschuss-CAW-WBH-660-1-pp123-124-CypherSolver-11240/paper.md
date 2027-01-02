---
title: "\"Dieser Antrag mit zweizwei gegen zweidrei Stimmen abgelehnt\": a partial first decipherment of the SWET cipher radiogram no. 753, Berlin to Moscow, 5 August 1921, a Comintern report on the second day of the KPD Zentralausschuss (CAW-WBH I.301.8.660/1, pp. 123–124; CypherSolver catalogue 11240)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v2, 1 January 2027 (v1: 28 December 2026)
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

A Polish intercept of a Soviet SWET radiogram, no. 753 of 5 August 1921, sent from Berlin to Chicherin in Moscow through the mission's station (relay 96, Berlin W 217, received 8 August), is kept in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.660, part 1, PDF pp. 123–124). It has been listed as not read (CypherSolver catalogue: open; D. Oranchak's SWET table, 23 Dec 2026: not read, tried in Russian only). The message opens with an odd group, which marks the Latin-letter SWET table rather than the Russian one, and both of its indicators give order 049 and a length of 972 digits. With the published Latin table and the published order 049, and with the losses and doublings in the reception located from the copyist's own group counters, the text is German. It is addressed to one "Sokolski" and is most probably by "Thomas", who is named in the companion message no. 742; this is the cover name of Jakob Reich of the Comintern's West European Secretariat. It reports the second day of the session of the Zentralausschuss of the German Communist Party (VKPD) in early August 1921: the Zentrale's resolution on the Moscow congress carried against four votes, the opposition's declaration accepting the congress decisions, the rejection of Maslow's motions, and the defeat of the motion to bring Friesland, Zetkin and Malzahn into the Zentrale. 61 of an estimated 96 cipher words read exactly as received (64%). The Hamburger Volkszeitung of 10 and 11 August 1921 printed an account of the same session, which confirms every event in the decryption and its order; it gives the vote on the Zetkin–Malzahn motion as 22 to 22, where the cipher has "zweizwei gegen zweidrei".

**Changes in version 2.** (1) Credit: Craig Vander Galien read the same message independently, and his reading was published in CypherSolver on 29 December 2026, a day after version 1 of this paper (Section 9). (2) The opening is now read "An [Sokolski], [Komintern]", with the name as he proposed it; version 1 had "[An ?] [Komintern]". (3) "Wahl Frieslands, Zetkins, Malzahn[s]" replaces "Wahl Friesland, [und] Zetkin, Malzahn": the decryption has the three names in the genitive, and the supplied "und" was wrong. (4) The word count is 61 of an estimated 96 (it was 61 of 95). (5) The time of the prior-art check and two statements about which words are literal (Sections 6 and 7) are corrected. The decryption itself is unchanged.

# 1. The document

- CAW-WBH, NDWP Division II, I.301.8.660, part 1, PDF pp. 123 (lower block, below the signature of the preceding message) and 124. Clear heading: "nr 96 Berlin w 217 8/8 Tschitscherin moscou funkspruch nr 753 vom 5 august swet". Closing in clear: "Brodowski = przyjął kpr. Kosieniewski".
- 199 five-figure groups including the opener 31917 and six running counters (00025–00150). Handwritten in pencil; one six-figure group (718824), two two-figure fields ("29", "75.") and two overwritten groups.
- Transcription: D. Oranchak, doranchak/misc-crypto-mysteries, `cyphersolver-6254-radiogram/swet_open/transcripts/11240.txt`, checked here against the page images. Five groups are read differently here (Section 3).

# 2. The system

SWET is a two-figure substitution followed by a columnar transposition (CypherSolver `targets/swet1921`, `targets/swet1921_latin`). The opener is set aside; the middle figure of each of the first ten body groups and the two groups before the last carry the indicators; the remaining figures are written into a grid of the indicated length by columns in the indicated order and read off in pairs.

- Indicators: early 049/972, late 972/049. Order 049, width 26: 3 17 1 6 23 20 19 15 18 2 12 9 21 22 4 11 5 16 7 24 25 10 13 8 14 0 (as published in CypherSolver `swet1921/pool.tsv` and `swet1921_latin/orders.tsv`; this list is the one in `order_049.json`).
- Table: the Latin-letter SWET table, `swet1921_latin/extended_key.tsv` (90 assigned cells), unchanged. An odd opener is the mark of this table in the dispatches read so far.

# 3. Framing and transcription

The counters show irregular blocks of 23, 25, 24, 25, 26 and 50 groups. Eight gap events (insertions of unknown figures or deletions of doubled ones) were placed by annealing with the order fixed; each falls where a counter block is short or long, and the deletions fall on near-doubled groups (96689 13689 13622; 46213 45313). Positions and sizes are in `framing_11240.json`.

Readings were then proposed by the language model or by the expected words, and each was checked on the page before being accepted. A blind second transcription of all 20 lines from the native page images (made without access to Oranchak's or to this paper's readings) was then compared group by group. Five readings are kept:

| Group (Oranchak) | Read here | Evidence on p. 123–124 | Effect |
|---|---|---|---|
| 07419 | 67419 | first figure has the rising stroke this writer gives a 6; the 0 of the next group 06062 is a plain oval; the blind reading also gives 67419 | "zsiidre" → "zweidre" |
| 66847 | 66817 | fourth figure is a plain stroke, unlike this writer's 4 (cf. 64440 on the same line); blind reading 66817 | "anerkennung" literal |
| 87656 | 81656 | second figure has no descender; this writer's 7 always descends (07656, 57017, 00075); blind reading "7 or 1" | "vorherigen" literal |
| 718824 | 71824 | six figures written; the 8 is written twice | "kongresses" literal |
| 27?99 | 27299 | third figure overwritten, 2 or 7 (Oranchak); blind reading 27299 | — |

Fourteen other proposals were rejected because the page does not support them, and two earlier proposals (44563 → 44503, 66576 → 66516) are withdrawn because the blind reading reads 44563 and 665?6 and neither changes a word. None of the alternatives the blind reader offered for its uncertain figures improves the decryption. The overwritten figure in 17?62 (9 or 3) is left open; neither reading changes the decryption.

# 4. Controls

Score: mean conditional log-probability of a letter after three others, from the period German counts in CypherSolver `swet1921_latin/de-trim.u32.gz`, with unknown pairs and stops as breaks.

- Decryption: −2.093 (482 windows).
- The same framing with 999 random width-26 orders: best −3.526; none reaches the decryption (`check.py`).
- The same gap search re-run from scratch with six random width-26 orders: best −3.12 to −3.24, against −2.14 for order 049.
- Read German SWET dispatches (649b, 731, 723, 605) score −1.99 to −2.35; shuffled ≈ −3.5.

# 5. Reading

Conventions: German as decoded; word division, capitals and punctuation editorial. A word in square brackets needed a correction, is damaged or is supplied; it counts against the reading. Umlauts are written as decoded (ue, ae, oe) where the word is literal.

German:

An [Sokolski], [Komintern]. [Zentralausschuss] [zweiten] Tag. [Sitzung] [wird] [eröffnet] mit einer [Resolution], die zur [Durchführung] der [Beschlüsse] [des] Kongresses [und] [zur] [Zusammenarbeit] aller Genossen [auffordert]. [Opposition] gibt eine [Resolution] mit [voller] Anerkennung der Beschluesse. Ein Teil der Opposition zieht die vorherigen Bedingungen [zurück]. Resolution der [Zentrale] gegen vier [Stimmen] angenommen. Antraege Maslows abgelehnt. Friesland gegen [Maslow]. Friesland beantragt Zetkin in Zentrale zu waehlen. Zentrale fuer Wahl Frieslands, Zetkins, [Malzahns] in Zentrale. Dieser Antrag mit zweizwei gegen [zweidrei] Stimmen abgelehnt. [Opposition] [verzichtet] auf drei [Sitze] im [Zentralausschuss]. [Friesland] [wendet] sich [scharf] [gegen] [Maslow], dem er [Verantwortungslosigkeit] [vorwirft]. Prod[olženie] sled[uet].

English:

To [Sokolski], [the Comintern]. [Zentralausschuss], [second] day. [The session] [is] [opened] with a [resolution] calling on all comrades [to carry out] the [decisions] of the congress [and] [to work together]. [The opposition] gives a [resolution] [fully] recognising the decisions. Part of the opposition withdraws its earlier conditions. The resolution of the [Zentrale] adopted against four [votes]. Maslow's motions rejected. Friesland against [Maslow]. Friesland moves to elect Zetkin to the Zentrale. The Zentrale for electing Friesland, Zetkin, [Malzahn] to the Zentrale. This motion rejected by 22 against [23] votes. [The opposition] [gives up] three [seats] in the [Zentralausschuss]. [Friesland] [turns] [sharply] [against] [Maslow], whom he [accuses] of [irresponsibility]. To be continued.

"Sokolski" stands as *sok?lski* in the decryption, with one pair unassigned. The same name, as a courier or go-between, occurs in Pyatnitsky's radiogram no. 310 of 7 July 1921 (10.5281/zenodo.25676223), and Reich wrote to Zinoviev on 2 June 1921 that the one shipment of money he had properly received came "durch Sokolski" (*Deutschland, Russland, Komintern* II, doc. 47a, p. 170). Whether all three are one man is not established.

The last words, "prod. sled." (Russian "prodolzhenie sleduet", to be continued), show that the report ran on in a further dispatch.

# 6. The printed account

The Hamburger Volkszeitung (Hamburg, KPD) printed a running report of the session, "Der Zentralausschuß der VKPD zum Moskauer Kongreß", read here in the Deutsches Zeitungsportal:

- 10 August 1921, p. 2 ("Zweiter Verhandlungstag"): the discussion on Koenen's report closed; the Zentrale's political resolution on the result of the Moscow congress "wird gegen 4 Stimmen angenommen"; the opposition's declaration recognising the Moscow decisions as binding, signed by Bartz, Plettner, Zetkin, Peters, Geyer, Neumann and others; a further declaration by Dahlem, Tittel, Heidemann, Franken, Köpke and others.
- 11 August 1921, p. 2 (continuation): Pieck moves to elect Friesland in place of Brandler and, under the Moscow agreement, Zetkin and Malzahn to the Zentrale; Müller and Urbahns oppose; Friesland speaks sharply against Urbahns; Maslow opposes; "Der Antrag Pieck wird mit 22 gegen 22 Stimmen abgelehnt."
- 12 August 1921, p. 6 (commentary): the Zentralausschuss rejected "die ihm von der Zentrale warm ans Herz gelegten Kandidaten Zetkin und Malzahn".

Every event in the decryption appears in the printed report, in the same order. Two details differ: the cipher counts the opposing vote as 23 (the decryption has *zweidre?*: the last letter is lost, and "zwei" rests on one corrected figure, Section 3), and it names Maslow, not Urbahns, as Friesland's opponent. Both may be Thomas's own summary. The printed report cannot supply the cipher's damaged letters, because the radiogram is Thomas's summary and not the newspaper's text.

# 7. Extent

61 of an estimated 96 cipher words read exactly (63.5%); 35 are holes. Most holes lie in the opening line, where the first twenty pairs are damaged, and in the last two sentences, where the reception is broken ("29", "75.", overwritten groups). Literal are "zweizwei" in the vote, the motions and their rejection, and the names Friesland (three times), Zetkin (twice) and Maslow (in "Antraege Maslows"). "Zweidrei" lacks its last letter (*zweidre?*); Sokolski, Malzahns, the last Friesland and two of the three Maslows needed a repair.

# 8. Credits

The Latin-letter SWET table and order 049 are from the CypherSolver repository (D. Bourdeau and contributors; `targets/swet1921_latin`, `targets/swet1921`). The transcription is D. Oranchak's. The name in the address, "Sokolski", is C. Vander Galien's proposal. The German model counts are those distributed with `swet1921_latin`. The printed report is the Hamburger Volkszeitung, digitised by the Staats- und Universitätsbibliothek Hamburg in the Deutsches Zeitungsportal.

# 9. Prior work and limits

As far as checked on 28 December 2026 (06:44–07:00 UTC; version 1 was published at 07:03 UTC), no reading of this message had been published: CypherSolver (repository at commit e129e0b, its issues and pull requests), D. Oranchak's tables (commit dbacf13), Zenodo, the AI Decipherment Register and the web. 

**An independent reading.** On 29 December 2026 CypherSolver published a reading by Craig Vander Galien (pull request #4940; `targets/swet1921_latin/texts/753`, dated there 28 December), together with the companion message no. 742. His notes find no earlier reading and do not mention this paper, and version 1 was made without knowledge of his. The two readings use the same published table and order and agree in substance. He counts 62 of 100 words as literal, later 64 of 100; the totals differ because the two lists divide the damaged passages differently. Where they differ in wording, his address "An Sokolski" and the genitives of the three names are better than version 1 and are adopted here.

Die Rote Fahne for August 1921, which is not online, was not seen; it may print the official report of the session. The reading is partial: a second reception of the radiogram, if one survives, would be needed to close the holes.

# 10. Data and code

`framing_11240.json` (the five figure readings and the eight gap events), `order_049.json`, `words_11240.tsv` (the 96 words, literal or hole), `check.py` and `check_output.txt`. `check.py` takes Oranchak's transcription, the Latin SWET table and the German counts unchanged from fresh clones of their repositories (`python3 check.py CYPHERSOLVER_DIR ORANCHAK_DIR`), rebuilds the decryption, recounts digits, pairs, words and the score, and runs the random-order control.
