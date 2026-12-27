---
title: "\"Прошу срочных инструкций\": Viktor Kopp's SWET cipher radiogram no. 660, Berlin to Moscow, 18 July 1921, on Hoover and a German famine-relief committee. A first reading (CAW-WBH I.301.8.660/2, p. 5; CypherSolver catalogue 6325)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 27 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 18 July 1921 the Soviet mission in Berlin sent Moscow a SWET cipher radiogram numbered 660. It is signed by Viktor Kopp. Polish radio intelligence took it down, and its only known copy is in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 2, PDF p. 5). This paper gives its first reading.

The message is headed "Копия Политбюро" (copy to the Politburo) and makes three points:

- **Hoover.** Through "Swing", Kopp has made contact with Hoover in America and with Hoover's committee in Berlin. The aim is to bring Hoover into famine relief for Russia.
- **A German committee.** Kopp proposes setting up at once a relief committee of German public figures (professors, journalists and so on). The initiative must come from the Soviet side. Otherwise the Whites would set up their own organization, joining famine aid to a political campaign against the Soviets. This is "the line of *Rul'*", the émigré daily in Berlin. Kopp asks for urgent instructions.
- **Visas.** A second paragraph reports visas for two Germans of the Reichszentralstelle: Ernst Hahn, sent by Hilger to wind up his affairs, and Temmler, an employee of the German bureau in Petrograd.

The key is the published SWET table with the 27-column order 031, as the message's own indicators name. The copy is damaged: five groups were lost in reception, a stretch was sent twice, two blocks of four groups were typed in swapped order, and a number of figures were misheard.

**Of 92 words, 34 are read letter for letter from the sheet (37.0%).** 28 more need a correction of a kind the sheet itself supports, mostly a one-step Morse slip (67.4% with these). 27 are restored from context and 3 are unread. Under the order, the text scores 0.758 on a Russian letter model. None of 999 shuffles of the groups, and none of 999 random column orders, comes near (best 0.075). Even with every figure correction removed, the frame scores 0.636.

# 1. The copy

The radiogram is the top dispatch on PDF p. 5 of the Warsaw file.

- **Heading:** relay 205, "funkspruch" no. 660, 18 July 1921, "swet".
- **Closing:** the signature "Копп" falls inside the cipher text (section 5).
- **Contents:** the opener 4608?, 201 more groups, and seven service counters, 00025 to 00175: 209 groups in all.

The transcription (`transcription.txt`) was made from the page image inside the archive's PDF. It keeps the sheet's lines and counters, with `?` for a figure I could not read. No image is reproduced here.

The counters stand every 25 groups, but the sheet does not fill them evenly:

- **Two short blocks.** The blocks 00050–00075 and 00075–00100 hold 23 groups each. Four groups were lost there.
- **A repeated stretch.** After 82605 the sheet runs on to 47319 (copy 1, 27 groups). Then it starts again at 47319 50230 44520 19598 (copy 2, 28 groups). The two copies agree in most groups and differ in the rest. So the block 00100–00125 holds 49 groups.

The indicators follow the published SWET routine (third figures of body groups 1–10; the two groups before the last):

- early: **031** and **882**;
- late: **882** and **031**.

So the order is 031 and the length is **882 digits**, the same at both ends. The message ends with the fill group 77000.

# 2. Earlier work

- **The cipher.** Craig Vander Galien recovered the SWET substitution table. CypherSolver (Dan Bourdeau and contributors) edits it with its dispatches and a bank of column orders (`targets/swet1921`). The table is used here unchanged.
- **The order.** The 27-column order 031 is in that bank. It was recovered for nos. 240, 285, 604 and 650 (`swet1921/wires.json`, `later031.txt`). I did not find it; I took it from there because the indicators of no. 660 name it.
- **This message.** CypherSolver lists catalogue 6325 as open: "No exact reading found in the editions and records checked". David Oranchak's survey of the open SWET entries, §12 of his report (21 December 2026), lists 6325 as "not read". His best trial used a 23-column order (his "new 013"), not the indicated 031, and its decoded text is not Russian.
- **Other searches,** 26–27 December 2026, the last at 02:35 UTC. No reading of this message was found in:
  - CypherSolver's files (commit aabae496d), issues and pull requests;
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab and JOPPA5/hcsolve;
  - Oranchak's repository (misc-crypto-mysteries, commit dbacf13), Zenodo and the web.
- **Print.** *Dokumenty vneshnei politiki SSSR*, vol. IV (1960), was searched in full text. It has no Kopp report of mid-July 1921 on a famine committee. Its only Kopp document of 18 July 1921 is no. 153, a letter to the German foreign minister on another matter. A. Nowak's study of Kopp's reports (2025) uses nothing later than the spring of 1921.
- **Second reception.** None was found in NARA RG 59, M316, roll 44, frames 1–518. Its only July cipher despatch (frames 186–204) holds nos. 652–702, but not 660.

# 3. The frame

The reading rests on a frame: the 181 body groups in the order they were sent, rebuilt from the sheet. `frame.tsv` gives the source of every group and every figure that differs from the sheet. `check.py` rebuilds the frame from the transcription and that table and checks it figure by figure.

**Sources.** 146 groups come from the sheet outside the repeated stretch. 22 come from copy 1, 8 from copy 2, and 5 are lost and masked.

- **The copies.** Where the two copies differ, each group was chosen by the score of the decoded text. 25 groups of the repeated stretch are not used.
- **Lost groups.** The counters show two groups missing in each of the blocks 00050–00075 and 00075–00100. Two masked groups are put after 07261. In the next block, copy 1 jumps from 82605 to 50230 and drops the two groups between. The first is masked; the second is taken to be 47319, the group that opens copy 2 (read 47419, one Morse slip). Two more masked groups are put after 36192, where copy 1 is shorter than copy 2. Within each block, the position that reads best was taken.
- **A block reorder.** In sheet line 13, the eight groups `28132 74727 88892 48010 | 87684 64108 09863 52491` were typed as two blocks of four in swapped order. Read as `87684 64108 09863 52491 28132 74727 88892 48010`, they give "уведом…", "бюро" and "инструкции" in three separate places. No figure is changed.

**Figure changes.** 25 figures in 19 groups differ from the sheet.

- **17 are Morse slips.** The Polish operators took the message by ear. A digit in Morse is five dots and dashes, and one element too many or too few turns it into its neighbour in the cycle 1-2-3-4-5-6-7-8-9-0. Such a change was kept only where it gives the word the context requires. Examples: 31198 → 31188 gives "срочных"; 49952 → 49951 gives "элементов"; 46192 → 36192 gives "голодающим".
- **1 is an overstrike.** In 20963 the first figure is overstruck on the sheet; it is read as 1.
- **7 are not Morse slips.** The words that depend on them are counted as restored (section 5). They are in six groups:
  - 20963 → 10943 and 36809 → 37310 (one non-Morse figure each, beside Morse slips);
  - 96067 → 78167 (two);
  - 82605 → 82205, 03086 → 03082 and 88151 → 88951 (one each; the last gives «Копп»).

**What the order and length give without these choices.** A free search over 27-column orders, run on an early version of this frame under a Russian four-letter model, returned order 031. Under 031, the indicated length 882 reads, and every other length from 872 to 892 does not. The solver and its model are not part of the data file; the indicated order is.

# 4. Controls

All numbers in this section are recounted by `check.py`. It scores the decoded text with a letter-trigram model built from CypherSolver's swet1921 Russian readings.

| Text | Score |
|---|---|
| The frame as given | **0.758** |
| The same frame, every figure change undone | 0.636 |
| The same, and the line-13 blocks in sheet order | 0.491 |
| 999 shuffles of the 176 received groups (same lost slots) | best 0.075, mean −0.115 |
| 999 random 27-column orders on the frame | best 0.071 |

None of the 1,998 controls reaches even the frame with every figure change undone. The structure of the reading does not depend on the corrections.

The controls test the frame and the order as a whole. They do not prove any single correction, and the corrections were chosen on this message.

# 5. The text

As decoded (`reading_literal.txt`; · marks a pair with a masked figure):

```
копия"·ли·бюро.·ступилчере·"·винга"вконтакт·"·уверомв"америк·"·гуверовски
мкомитето·здесьдляпривлече·я"гувера"коказаниюпомощиголодающим.в"германии"
считаюнеобходимымнемедленноесозданиекомитетапомощиизнемецкихобщественных
елементовпрофессоровжурналистовитд.инициативадолжнаисходитьотнасчтобынед
опуститьбелыхсоздатьсвоюорганизациювкотороипомощьголодающимсочеталасьсна
шимполитическимдискредитированием.таковалиния"руля".прошусрочныхинструкц
ии"копп".абзац.выданывизысотрудникам"реихсцентралстелле"немцам"ернстхан"
·кифрититеммлер".·мавыипосылается"ги··ером"ли·видировать··делазпт·дроисл
··ащиине·цкогобюро··петрогра·"ки
```

(Line breaks fall every 72 letters and are not in the text. The table writes э as е and й as и, and uses " for a quotation mark.)

Read (word division, capitals and punctuation are editorial; [ ] marks restored letters):

> Копия «По[лит]бюро». [В]ступил чере[з] «[С]винга» в контакт [с] «[Г]увером» в «Америк[е]» [и] гуверовским комитето[м] здесь для привле[че][ни]я «Гувера» к оказанию помощи голодающим. В Германии считаю необходимым немедленное создание комитета помощи из немецких общественных элементов (профессоров, журналистов и т. д.). Инициатива должна исходить от нас, чтобы не допустить белых создать свою организацию, в которой помощь голодающим сочеталась с нашим политическим дискредитированием. Такова линия «Руля». Прошу срочных инструкции. «Копп». Абзац. Выданы визы сотрудникам «Рейхсцентралстелле» немцам «Ернст Хан» [и] «[?]кифрити Те[м]млер». [Пе]р[в]ый посылается «Ги[ль]гером» ли[к]видировать [его] дела, [в]т[о]рой сл[уж]ащий [не][ме]цкого бюро [в] Петрогра[де] «Ки…».

> "Copy to the Politburo. Through Swing I have entered into contact with Hoover in America and with Hoover's committee here, to draw Hoover into giving aid to the starving. In Germany I consider it necessary to set up at once a relief committee of German public figures (professors, journalists, etc.). The initiative must come from us, so as not to let the Whites create their own organization, in which aid to the starving would be combined with discrediting us politically. Such is the line of *Rul'*. I ask for urgent instructions. Kopp. New paragraph. Visas have been issued to employees of the Reichszentralstelle, the Germans Ernst Hahn and [?]kifriti Temmler. The first is being sent by Hilger to wind up his affairs; the second is an employee of the German bureau in Petrograd, Ki…"

**Count** (`words.tsv`; *зпт*, the telegraph comma, counted as a word): **92 words**.

| Tier | Words | Share | Cumulative |
|---|---|---|---|
| **L** letter for letter from the sheet | 34 | 37.0% | 37.0% |
| **M** a correction the sheet supports | 28 | 30.4% | **67.4%** |
| **R** restored | 27 | 29.3% | 96.7% |
| **G** unread | 3 | 3.3% | |

- **M** covers the Morse slips and the overstrike, the line-13 reorder, the choice between the copies, and the restart group 47319. Its words include считаю, необходимым, немедленное, создание, элементов, профессоров, исходить, срочных, нашим, политическим, дискредитированием, гуверовским, «Гувера» and посылается.
- **R** covers letters on masked pairs, the seven non-Morse changes, and words whose letters are chosen from context. Examples: По[лит]бюро, [В]ступил, «[С]винга», «Америк[е]», белых, помощь, сочеталась, «Копп», немцам, «Ги[ль]гером», [Пе]р[в]ый, [в]т[о]рой, Петрогра[де]. The R words are the least secure part of the reading and should be cited as restorations.
- **G:** the first part of the second German name, *«[?]кифрити»*, and the end, *«Ки…»*, where the message stops before the fill.

# 6. Notes

- **The date.** Maxim Gorky's appeal for help against the famine was issued on 13 July 1921. The All-Russian Famine Relief Committee was set up in the next days, and Hoover answered Gorky on 23 July for the American Relief Administration. No. 660 shows Kopp in Berlin working, five days after the appeal, to bring Hoover in and to keep German relief under Soviet initiative.
- **Swing.** The same Swing appears in nos. 661 and 662 of the same day (CypherSolver's swet1921 readings). There Kopp proposes to admit him to Russia with an American group as a link to Soviet Russia. I have not identified him further.
- **Rul'.** *Rul'* was the Russian émigré daily published in Berlin from 1920.
- **Hilger.** Gustav Hilger worked in Moscow for the German Reichszentralstelle für Kriegs- und Zivilgefangene, the agency for prisoners of war. His name also appears in swet1921 nos. 192 and 358. Ernst Hahn and Temmler are not identified.
- **Spelling.** The forms «Ернст» and «Рейхсцентралстелле» are the cipher's, since the table writes э as е. «Те[м]млер» needs one Morse correction (19283 → 19284).

# 7. Limits

- One reader made the transcription and the reading, from a single damaged copy.
- The choices that build the frame were made on this message: which copy, where the lost groups go, the block reorder, and the figure changes. The controls test the result as a whole, not each choice.
- Seven figure changes are not Morse slips. The words that rest on them are counted as restored, not as read.
- The two names in the closing and the last word are partly unread.
- The Moscow originals (AVP RF) and *Sovetsko-germanskie otnosheniia* were not consulted.

# 8. Data

The data file holds:

- the transcription (`transcription.txt`);
- the key (`key.json`) and the frame with the source of every group (`frame.tsv`, `frame.json`);
- the decoded text (`reading_literal.txt`) and the word list with tiers (`words.tsv`);
- a script that recounts every number in sections 1, 3, 4 and 5 from a clone of CypherSolver (`check.py`, with its output).

The SWET table itself is not copied. It is CypherSolver's `targets/swet1921/key.tsv`, used unchanged.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 2, PDF p. 5. Scan: <https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=5>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entry 6325; `targets/swet1921` (SWET table recovered by Craig Vander Galien; order 031 in `wires.json` and `later031.txt`; readings of nos. 192, 358, 661 and 662); commit aabae496d, 26 December 2026. MIT licence.
- D. Oranchak, "cyphersolver 6254 radiogram" (report of 19 December 2026, updated 21 December 2026), §12, <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>.
- *Dokumenty vneshnei politiki SSSR*, vol. IV (Moscow, 1960), <https://dvp.sssr.su/IV.pdf>.
- A. Nowak, "The Road to Rapallo: Germany in the Soviet Russia's Policy in the Light of Viktor L. Kopp's Reports for Georgy V. Chicherin from 1920–1921", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60/3 (2025), 99–132.
- *Papers Relating to the Foreign Relations of the United States, 1921*, vol. II, chapter "American relief activities in Soviet Russia", <https://history.state.gov/historicaldocuments/frus1921v02/ch75>.
- National Archives (NARA), RG 59, Central Decimal File 861.00, microfilm M316, roll 44.
