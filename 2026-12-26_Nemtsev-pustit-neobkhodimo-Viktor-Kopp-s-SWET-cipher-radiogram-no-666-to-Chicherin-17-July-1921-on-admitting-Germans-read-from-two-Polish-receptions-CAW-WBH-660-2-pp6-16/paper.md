---
title: "“Nemtsev pustit' neobkhodimo”: Viktor Kopp's SWET cipher radiogram no. 666 to Chicherin, 17 July 1921, on admitting Germans, read from two Polish receptions with a known column order"
author:
  - "Mark Vladimir Prizmic, Independent Researcher"
  - "ORCID 0009-0005-7729-3029 · markvprizmic@alumni.ucla.edu"
date: "Working paper, version 1, 26 December 2026"
---

## Abstract

Two Polish intercepts in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.660, part 2, PDF pp. 16 and 6) preserve the SWET cipher radiogram no. 666 sent from Berlin to Georgy Chicherin on 17 July 1921 (Polish relay no. 210; CypherSolver catalogue 6340). SWET is a fixed table of two-figure values for Russian letters and syllables, followed by a columnar transposition of the figures. The copy on p. 16, listed in the catalogue, breaks off after 85 groups. A second, uncatalogued reception on p. 6 carries the message to its end. With the two copies collated, both decimal indicators give 538 cells, and the second names column order 071, which others had already recovered. Applied unchanged, order 071 gives running Russian. Kopp answers Moscow's no. 339/4299 of 14 July: the Germans must be admitted, as he argued in reports of 6, 9 and 12 July, the last (no. 116) addressed to Litvinov. He asks to decide by agreement with Lomonosov exactly whom to admit, and blames the wrong routing of the matter through the People's Commissariat for Railways on inter-departmental friction in Berlin. Of 72 words, 60 (83.3%) stand exactly in the received figures. With two damaged groups restored, as argued below, 66 (91.7%) do. As far as I have been able to check, the text has not been published before.

## 1. The documents

**Copy A** (PDF p. 16, middle block) is a typed Polish copy headed "nr 210 berlin w 128 19 tschitscherin moskau funkspruch no 666 v 17 juli 1921 swet". Its opener is typed with four figures (*2064*). Counters stand after every 25 groups (00025, 00050, and 00075, typed like 00085). After 85 body groups it stops with "9218. przee-" and, on the next line, "szkoda …… kopp". The interruption is marked on the sheet itself.

**Copy B** (PDF p. 6, middle block) is a second typed reception headed "nr 210 Berlin w 128 18 juli tschitscherin moskau funkspruch nr? swet". It lacks the opener and the first body group, and has one group where A has two (A *0393.* *74557*, B *04557*). Otherwise it runs past A's break to counter 00100 and 13 further groups, ending *19171 62400*, before the signature "Kopp". The relay number, the station number 128 and the groups agree with copy A throughout, so the two are one message. The CypherSolver catalogue lists only p. 16.

## 2. Collation

The adopted body has 112 groups: A's groups 1–74, then B from the 75th group (*39763*) to the end. Where both copies have a group (83 groups), they agree in 60 and differ in 23. In those 23, each figure is taken from one copy or the other, whichever gives the reading. For example, group 3 is A *4364-* with B's final *4*, and group 83 is A *15103* against B *15138*. One group exists only in A (group 1), and 26 only in B. `collation.tsv` lists every group.

Two groups are restored, not read:

- **Group 89.** Only B has it, as *70965*. The reading needs *47096*: the same figures moved one place, with the leading 4 lost and a stray 5 at the end. In the grid these five figures stand one above another in one column, in rows 1–5 of the text. The single restoration supplies at once the *ш* of *ваш*, the *в* of *девять*, the *ре* of *четыре*, the *ть* of the second *девять* and the *ю* of *июля*, all in the reference formula at the head of the message.
- **Group 18.** A types it with four figures, *0393.*, and B lacks it. Its third and fourth figures fall in *у_* and *самы_* near the end. The best-scoring of the 1,000 groups of the form ?,?,7,0,? is *03703*, which keeps A's 0, 3 and final 3. It gives *уже* and *самые*. This restoration is weaker than group 89: it rests on two letters and on reading A's 9 as 7.

## 3. Indicators and key

SWET hides two indicators in the figures: the third figure of each of the first ten body groups, and the two groups before the last. Each gives an order code and a length, read through the decimal table (CypherSolver `targets/swet1921`).

- Early indicator *15611 00108*: code 031, length 538.
- Late indicator *09048 19171*: code 071, length 538.

The collated body gives 540 figures after the indicator figures are removed: 538 cells and 2 of fill. Both length fields agree with this. Copy A alone gives only 405 figures. The two codes disagree. Order 031 (width 27) does not give Russian. Order 071 (width 20) does.

Order 071 was recovered by D. Oranchak (21 December 2026) and is held in the CypherSolver project for another radiogram (`targets/krestinsky1921no499`). The SWET table is the one published by CypherSolver (`targets/swet1921/key.tsv`, by C. Vander Galien). I applied both unchanged and did not recover either.

Sending order of the 20 columns (numbered from 1): 19, 2, 14, 3, 15, 16, 17, 9, 12, 6, 10, 20, 7, 8, 11, 13, 4, 18, 5, 1.

Control: on the collated figures, order 071 scores 166.5 under a letter-pair model of Russian built from the CypherSolver SWET readings. 2,000 shuffled orders of the same width score 21.9 ± 22.9 (at most 96.4), so z = 6.3. No shuffled order reaches the true score. `check.py` recounts this and every other figure in the paper.

## 4. The text

Words are counted as in the CypherSolver SWET readings. A word counts as read only if the cells give it unchanged. The telegram's spellings *об"ясняется* and *енергичные* count as read. The two full stops are not counted.

**Counts.** 72 words.

- **Received figures only:** 60 read (83.3%). Twelve words fail: *ваш*, *девять*, *четыре*, *июля* (group 89), *уже* and *самые* (group 18), and six that fail in both copies.
- **With the two restorations:** 66 read (91.7%). The six words that still fail are *девять* (second), *один*, *от*, *шестого*, *имя* and *мне*. Both copies give the same figures for them, so they are errors of the sender or the encipherer that neither copy can settle.

**Decryption** (with the two restorations; Russian as the table gives it, unspaced, in lines of 60 letters):

| вашнртритридевятьдробьчетыредвадевятьдежеятьотоднчетыреиюлян
| емцевпуститьнеобходимочтомноюмотивировановособомдокладенныше
| стоиотдевятогоиюляивдокладенаинялитвинованрстошестнадцатьото
| диндваиюля.вопросотомкогоименнопрошупредоставитьрешитьмнопос
| оглашениюсломоносовым.неправильноенаправлениеделачерезнарком
| путьоб"ясняетсямеждуведомственнымитрениямиздесьпротивчегомно
| юужепринятысамыеенергичныемеры.

**Reading** ([ ] marks a corrected or supplied letter, ⟨ ⟩ a letter that rests on a restored group):

> Ва⟨ш⟩ нр три три ⟨девять⟩ дробь ⟨четыре⟩ два девять де[вя]ть от од[и]н четыре ⟨июля⟩. Немцев пустить необходимо, что мною мотивировано в особом докладе [от] шесто[го] и от девятого июля и в докладе на и[м]я Литвинова нр сто шестнадцать от один два июля. Вопрос о том, кого именно, прошу предоставить решить мн[е] по соглашению с Ломоносовым. Неправильное направление дела через Наркомпуть об"ясняется междуведомственными трениями здесь, против чего мною ⟨уже⟩ приняты ⟨самые⟩ энергичные меры.

**English:**

> Your no. 339/4299 of 14 July. It is necessary to admit the Germans, as I argued in a special report of the 6th and of 9 July, and in report no. 116 to Litvinov of 12 July. I ask that the question of exactly whom be left to me to decide by agreement with Lomonosov. The wrong routing of the matter through the People's Commissariat for Railways is explained by inter-departmental friction here, against which I have already taken the most energetic measures.

## 5. Notes

1. *Ваш нр 339/4299 от 14 июля.* The figures are written out in words, with *дробь* for the stroke, as in SWET no. 650 of 14 July ("Ваш нр нр три три три дробь четыре два шесть восемь и три три семь дробь четыре два девять семь"). Moscow's 4297 is cited there, so a Moscow 4299 of 14 July fits the sequence. The second *девять* is received as *де-же-я-ть* in both copies.
2. *[от] шесто[го].* The cells give *н ны ш е ст о*. The sense "of the 6th" is clear, but the received letters are not.
3. *Ломоносов* is presumably Iu. V. Lomonosov, head of the Soviet railway mission in Germany in 1921. This is an identification, not part of the cipher.
4. Who the Germans were, and whom Kopp wished to choose, is not said in this telegram. It refers to the earlier reports of 6, 9 and 12 July.
5. Copy B dates its heading 18 July. Copy A has 17 July, which is the date in the catalogue.

## 6. Prior art

On 26 December 2026 (21:55–23:35 UTC) I checked the following. No reading of dispatch 666, of relay 210 or of catalogue 6340 was found in any of them.

- The CypherSolver repository (fresh clone, commit bd9239e28, 23:20 UTC): the catalogue entry 6340 ("open"; "No exact reading found"), `RESULTS.md`, every target's notes and profile, and its issues and pull requests.
- Five other public cipher repositories: prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab and JOPPA5/hcsolve.
- Zenodo and web searches.
- V. L. Chernoperov's two articles on Kopp: on scientific ties and labour migration (*Vestnik Kemerovskogo gosudarstvennogo universiteta*, 2015, no. 3/2), and on the NKID and the Comintern. Their Kopp material does not reach July 1921.

Not checked: *Dokumenty vneshnei politiki SSSR*, vol. IV, and *Sovetsko-germanskie otnosheniia … 1919–1922*, vol. II, for July 1921. A clear text of this telegram, or of the reports it cites, may be printed there.

## Acknowledgements and credits

The SWET table and the indicator rule are those of the CypherSolver project (github.com/dbourdeau/cyphersolver, `targets/swet1921`; table by C. Vander Galien). Column order 071 was recovered by D. Oranchak and is held in CypherSolver `targets/krestinsky1921no499`. The scans are the Central Military Archive's (CAW-WBH). They are not reproduced here.

## References

- Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), Naczelne Dowództwo WP, Oddział II, I.301.8.660, part 2, PDF pp. 6 and 16.
- CypherSolver, github.com/dbourdeau/cyphersolver: catalogue 6340; targets swet1921 (texts/650) and krestinsky1921no499.
- V. L. Chernoperov, "Diplomat V. L. Kopp v stanovlenii sovetsko-germanskikh nauchnykh sviazei i politike trudovoi migratsii iz Veimarskoi respubliki v RSFSR (1919–1921 gg.)", *Vestnik Kemerovskogo gosudarstvennogo universiteta* 2015, no. 3 (63), vol. 2.

## Data

The data files accompany this paper: `copyA_p16.txt` and `copyB_p6.txt` (the two receptions), `collation.tsv`, `body_collated.txt`, `key.json`, `words.tsv` (word division), `bigrams.tsv` (control model), `swet_table.tsv` and `decimal.txt` (CypherSolver, MIT licence), and `check.py` with its output `check_output.txt`.
