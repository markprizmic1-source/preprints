# «Была настигнута банда Погорелова»: a partial first decipherment of the OCTIABR radiogram of 13 November 1921, an operations summary of the Forces of Ukraine and Crimea (NARA M316, roll 47; CypherSolver catalogue 12703 and 12704)

Mark Vladimir Prizmic (markvprizmic@alumni.ucla.edu)

28 December 2026. Version 1.

## Abstract

A typed American copy of an intercepted Soviet radiogram, headed OCTIABR and sent from Nikolaev to Moscow at 22:25 on 13 November 1921, is preserved in the State Department's decimal file 861.00 (NARA microfilm M316, roll 47, frames 0185–0189). The WWI Cipher Repository lists it as undeciphered, and the CypherSolver catalogue carries its two pages as nos. 12703 and 12704. Frames 0185–0187 are three exposures of the same first page and 0188–0189 two of the second, so the two catalogue entries are one message of 576 six-figure groups. It is enciphered in the sliding table that Tarrucks reconstructed for catalogue 12236 (CypherSolver issue #4516): 29 two-figure numbers stand for letters and a further set of numbers shifts the alphabet against the strip. Using his strip and alphabet unchanged, this paper identifies 23 further shift numbers and shows that each one sets the shift for the letters that follow it. With that key, 160 of an estimated 241 cipher words read exactly as received (66%). The text is the evening operations summary of the Staff of the Forces of Ukraine and Crimea on the fight against the bands of Ivanov and Pogorelov, signed by the head of its operations directorate, Makhrov (probably N. S. Makhrov, attached to the Kharkov Military District from April 1921 to January 1922). A Polish reception of the same radiogram, catalogue 9594, is identified but not yet collated.

## 1. The document

- NARA, RG 59, 861.00, microfilm M316, roll 47, frames 0185, 0186, 0187 (page 1, three exposures) and 0188, 0189 (page 2, two exposures). Digital copies: catalog.archives.gov, RG 64 series 530216169.
- Heading: "November 15th 1921. From Nicolaev to Moscow." Addressees in clear: the Moscow staff of the R.K.K.A.; Orel headquarters of the Orel district; headquarters of the North Caucasian Military District, Rostov; Smolensk, headquarters of the Western Front. System word: OCTIABR.
- Closing in clear: "PTU in cypher in code depart. of the Headquarters of the Ukrainian Armies at 22 h. 25 m. November 13th 1921. Tchestnov." An appendix of 33 groups, to be inserted after line 8 of page 1, ends the second page.
- 576 six-figure groups (1,728 two-figure numbers), with STOP, COMMA and PARENTHESIS typed in clear between groups.

## 2. The system

Each six-figure group is three two-figure numbers. The key has two parts (Table 1):

1. A strip of 29 numbers in a fixed order: 59 85 53 78 56 11 02 99 23 69 36 81 37 06 27 95 63 88 07 48 77 10 98 24 75 89 26 03 44, written under a 29-letter alphabet а б в г д е ж з и к л м н о п р с т у ф х ц ч ш щ ю я ы ь (no й or э; ъ is written ь).
2. Shift numbers. Each moves the strip a fixed number of places against the alphabet. Letter = alphabet[(position in strip + shift) mod 29].

The strip, the alphabet and the order of the first ten shift numbers (83 58 52 93 55 21 08 47 38 28) are due to Tarrucks, who recovered them from a Brest reception of 14 December 1921 (catalogue 12236, issue #4516). His edition (CypherSolver targets for 12236) takes each marker to close the run before it, and marks щ and ю as guesses. In this message the opposite holds: a marker opens the run after it. Under that rule 32 marker numbers have one fixed shift each (Table 1); several shifts have two numbers; 83 to 38 keep his order, and 28 here takes shift 26 rather than following 38. In this message the sender put one marker after every eight letters, so runs are almost always three groups long.

Places 24 and 25 of the alphabet, which Tarrucks marked as guesses, are confirmed here: щ (мощная) and ю (дюйм, written дюим).

Table 1. Shift numbers in 12703+12704 (count of uses in brackets). 83: 27 (14); 58: 28 (9); 52: 0 (7); 93: 1 (6); 55: 2 (9); 21: 3 (5); 08: 4 (6); 47: 5 (6); 38: 6 (6); 76: 7 (7); 05: 8 (5); 86: 9 (4); 22: 10 (3); 79: 11 (2); 61: 12 (2); 60: 14 (2); 96: 15 (4); 80: 16 (5); 66: 17 (2); 25: 18 (5); 01: 19 (6); 87: 20 (9); 74: 21 (8); 09: 22 (12); 49: 23 (14); 97: 24 (17); 00: 25 (19); 28: 26 (11); also 04: 14 (1), 29: 3 (1), 14: 28 (1), 92: 24 (2), each sharing its shift with a more frequent number (in a test of all 29 shifts on each run they open, 0 or 1 of 200 letter-shuffles reach the chosen shift's score). Shift 13 has no marker in this message; numbers 18, 43, 46, 62, 68 and 70 occur rarely and could not be assigned.

## 3. Method and controls

The groups were transcribed twice, independently, from all five exposures. The two transcriptions agree on 572 of 576 groups apart from figures one of them marked as uncertain; at each disagreement the reading that decrypts to Russian was kept (both readings are readings of the image). Two groups of page 2 were taken from the second transcription. Numbers outside the strip were treated as markers. Their shifts were found by fixing each run's shift to maximise a Russian four-letter model (built from Russian texts already read in the CypherSolver repository) and then requiring one shift per marker number.

Controls. With the key above, the whole message scores −2.14 per letter. The same procedure with 200 random orders of the strip gives a mean of −4.72 (best −4.40); the true key on 200 shuffled copies of the ciphertext gives a mean of −4.66 (best −4.52).

## 4. Reading

Conventions. Russian as decoded, word division and punctuation editorial. Square brackets: a word that needed a correction, is damaged, or is supplied; […] an unread word. Numbers are spelled out in the cipher, as here. A word counts as read only if the received letters give it as they stand.

Russian (provisional):

[preamble, 8 words in another table, unread] … [доставляет?] [повсеместно?] … один [шесть] часов четыре [пять] … Оперсводка штавойскукркрыма к один восемь часам. Карта один нуль верст дюйм. На [территории Харьковского] … округа борьба с бандой Иванова [в Криворогском районе] [и с бандой] Погорелова [в] Славянском районе. Первое. Киевский военный округ двтчк за отсутствием [технических средств] [сведений] к сроку не поступало … дробь … [прием] радиограммы заканчивается, мешает более мощная [станция]. Второе. Харьковский военный округ. [Криворогский] район: банда Иванова … один три часов десятого ноября занимала Покров[ское] … [верст] [юго-восточнее] …, откуда, преследуемая отрядом Верхнеднепровского уездкомата, ушла в восточном [направлении] на [Александровка]. Преследование продолжается. [Славянский] район: отрядом один кавполка Красной гусарской бригады четыре часа десятого ноября в [Новолюбовке] [двадцать] пять [верст] [восточнее ст.] Лиман была настигнута банда Погорелова шесть нуль сабель. [В] результате боя, [потеряв] [один] четыре бандитов зарубленными, два девять лошадей, седла, винтовки и шашки, [рассеялась]. [Поиски] продолжаются. Луганский район: по дополнительным сведениям в бою с [бандой] Федорова шестого ноября третьим эскадроном кавполка [Дондивизии] в районе [Княжевское] … три пять [верст] [севернее] [Луганской] [ст.] зарублено шесть бандитов. Кавполком продолжается [обследование] района ст. Луганская с целью изъятия [распылившихся] остатков банды. Славянский [район]: [подтверждаются] сведения о переходе на сторону бандитов [сдавшегося] ранее сов. власти атамана [Донченко?] … боя восьмого ноября в районе … [Сведений] об …[енко не] поступало. Вывод: … отмечаются действия банды … [Криворогском] районе … три девять восемь восемь. Начоперупр штавойскукркрыма Махров. За [военкома] …

English (provisional):

[preamble unread] … Operations summary of the Staff of the Forces of Ukraine and Crimea to 18:00. Map: 10 versts to the inch. On the territory of the [Kharkov] … district, the fight against the band of Ivanov [in the Krivoy Rog area] and [the band of] Pogorelov in the Slavyansk area. First: Kiev Military District: owing to the lack of [technical means], no [reports] arrived by the deadline … reception of the radiogram is breaking off; a more powerful [station] interferes. Second: Kharkov Military District. [Krivoy Rog] area: the Ivanov band at 13:00 on 10 November held Pokrov[skoe] … versts [south-east] …, from where, pursued by a detachment of the Verkhnedneprovsk uezd military commissariat, it left eastward toward [Aleksandrovka]. The pursuit continues. [Slavyansk] area: at 04:00 on 10 November the 1st cavalry regiment of the Red Hussar brigade caught up with the Pogorelov band, 60 sabres, at [Novolyubovka], [2]5 versts [east of] Lyman station. As a result of the fight the band, having lost 14 bandits cut down and 29 horses, saddles, rifles and sabres, [scattered]. The search continues. Lugansk area: according to further information, in a fight with the [band] of Fedorov on 6 November the 3rd squadron of the cavalry regiment of the [Don Division], near [Knyazhevskoe] … 35 versts [north of Luganskaya station], cut down six bandits. The cavalry regiment continues to comb the area of Luganskaya station to round up the scattered remnants of the band. Slavyansk [area]: reports are [confirmed] that ataman [Donchenko?], who had earlier [surrendered] to the Soviet power, has gone over to the bandits … fight of 8 November in the area of … [No reports] of … Conclusion: … activity of the band is noted … in the [Krivoy Rog] area … 3988. Head of the operations directorate of the Staff of the Forces of Ukraine and Crimea, Makhrov. For the [military commissar] …

## 5. Extent

160 of an estimated 241 cipher words read exactly (66.4%); 81 are holes, counting the unread preamble as eight. Four further holes become words if one blotted figure (8, 9 or 5, which neither transcription could settle) is read the other way: сведении, распылившихся, Славянский, район (68.0%). Most remaining holes are typing errors in the American copy (пяять, отдверждаются, кяжевско), the preamble, and the damaged end of page 2.

## 6. A second copy: catalogue 9594

The Polish monitoring station at Lwów also took this message down. CypherSolver catalogue 9594 (CAW-WBH I.301.8.657, part 1, PDF pp. 47–50: an "HPK multi-address intercept, 315 groups reported", received at 13:20 on 14 November, opening missing) quotes the groups 774810 774877 472678 590237 and 485981 982411 990200, which are lines 10 and 43 of page 1 of the American copy. The two catalogue entries are therefore one radiogram. The Polish copy was not available for this version; collating it should settle the blotted figures and some of the typing errors of the American copy.

## 7. Prior work

As of 28 December 2026 (05:29–06:10 UTC): CypherSolver (commits 1ff23cf57 and 7ddff143) lists 12703, 12704 and 9594 as open; no issue or pull request concerns them; its sweep of roll 47 stopped at frame 0182. Tarrucks's edition of the sliding table (catalogue 12236) does not mention the American copies. Zenodo, the AI Decipherment Register and web searches found no reading. No published text of this operations summary was found; Danilov and Shanin (eds.), *Нестор Махно. Крестьянское движение на Украине* (2006), and *Политический бандитизм на Украине* could not be checked in full.

## 8. Credits

Tarrucks (CypherSolver issue #4516) recovered the strip, the alphabet and the first ten shift numbers. The CypherSolver catalogue (D. Bourdeau and contributors) identified the frames; the WWI Cipher Repository (G. Lasry) lists the message as undeciphered. The Russian language model was built from readings published in the CypherSolver repository.

## 9. Data and code

transcription_12703_A.txt and transcription_12703_B.txt (two independent transcriptions), transcription_12703_C.txt (merged), key_12703.tsv (strip, alphabet, shift table), reading_12703_D.txt (word list, exact or hole), check.py (rebuilds the decryption from the transcription and the key, and recounts groups, numbers, markers and words; `--controls` reruns both controls with ru29.bin, which lm29.py rebuilds from a CypherSolver clone), check_output.txt.
