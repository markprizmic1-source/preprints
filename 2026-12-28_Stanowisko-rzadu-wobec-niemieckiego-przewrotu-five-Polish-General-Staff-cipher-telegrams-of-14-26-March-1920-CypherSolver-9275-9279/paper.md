---
title: "„Stanowisko rządu wobec niemieckiego przewrotu”: five Polish General Staff cipher telegrams of 14–26 March 1920 to Paris, Riga and sixteen other posts, read with a known key (CAW-WBH I.301.8.652/2, pp. 126–161; CypherSolver audit nos. 9275–9279)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 3"
header-includes:
  - \usepackage{xurl}
---

# Summary

Five telegrams of the Polish Supreme Command (Naczelne Dowództwo WP, Oddział II) of March 1920 survive as typed cipher copies, with their Hughes tapes, in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.652, part 2). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). The digit order of every sheet was derived again from the code's vocabulary alone. The telegrams say:

* **9275** (Ew/8 11262/II, 18 March, to General Rozwadowski): his stay in Warsaw is not thought necessary now. The government has not yet taken a position on the coup in Germany (the Kapp Putsch) and is waiting.
* **9276** (Ew/9 11269/II, 18 March, to Riga and to sixteen other posts): a situation report on the front, Germany, the Entente, Romania, Finland, Latvia, Silesia and the strike at home.
* **9277** (Sz. 11368/II, 14 March, to Rozwadowski, for General Biergel in Paris): torpedo boats are to be towed to Danzig and not left in a German port.
* **9279** (Sz. 12522/II, 23 March, same route): the six torpedo boats awarded to Poland should not stay in Stettin or Kiel; have them towed at German expense if possible, otherwise at Poland's.
* **9278** (Ew/6 11993, 26 March, to Myszkowski in Riga): intercepted telegrams show Russian prisoners from England crossing Latvia to Russia. What part do the Latvians play?

Of 625 code units (9276 counted once), 442 (70.7%) read with grade A or B values of the published key and 600 (96.0%) read when grade C values and values supported by other telegrams or by the word are added. Each telegram is read to at least 91.5%.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Changes in version 2.** Code unit 0218 is a sign, "drop the last letter of the entry before it" (shown in 10.5281/zenodo.25752907), not *nia*: in 9278 the word before *się* is *zapewni-*. One row of the data file changes; the counts do not. The readings by George Lasry are credited.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 10:38 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9275 (28 December, 11:44 UTC); 9276 (28 December, 11:44 UTC, for one of his copies; the other copies are not dated). For 9277, 9278, 9279 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication for 9277.

**Status.** These are not first decipherments. The code was solved by others, and the editors of the key had 9275 in hand: the key's note to unit 1534 cites pages 126–127 for "pobyt … generała". This paper gives the full text of the five telegrams, read with a known key. Checked on 28 December 2026: CypherSolver to commit 86d997c604 with its issues and pull requests, Zenodo, the AI Decipherment Register, public repositories of contributors, and web searches. **Not checked:** the printed collections *Dokumenty i materiały do historii stosunków polsko-radzieckich* II–III (1961, 1964) and *Bitwa warszawska. Dokumenty operacyjne* (1995–96), where a plain-text copy could be printed.

# The documents

| No. | Register | March 1920 | To | Pages | Indicator | Units |
|--------|--------------|------|----------------------|--------|----------|-----:|
| 9275 | Ew/8 11262/II | 18 | Gen. Rozwadowski | 126–127 | 4056 | 69 |
| 9276 R | Ew/9 11269/II | 18 | Latvian high command, Riga | 128–129 | 3986 | 152 |
| 9276 C | Ew/9 11269/II | 18 | circular, 16 posts (list p. 133) | 130–132 | 1174 | 152 |
| 9277 | Sz. 11368/II | 14 | Gen. Rozwadowski | 134–135 | 2456 | 75 |
| 9278 | Ew/6 11993 | 26 | Myszkowski, Riga | 147–148 | 6198 | 201 |
| 9279 | Sz. 12522/II | 23 | Gen. Rozwadowski | 160–161 | 4094 | 128 |

Pages are PDF pages of part 2. Numbers are those of the CypherSolver audit of 13 December 2026. Units are message units, without the indicator, key words and key-change groups.

Typed copies and tapes were transcribed separately and compared. They agree except for two places in 9276 C and 9279 (listed with the transcriptions). 9276 R and 9276 C are two encipherments of one text in different digit orders, so each checks the other: all 152 units agree but one, where the circular has 3728 (*me*) for 3782 (*rumuńsk-*), a slip of the cipher clerk.

# Method

On each sheet the ten digits of *Kod St I* are replaced by a permutation (Vander Galien's model). All 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The target accepts a fit with a margin of at least 12 over the next order and at least 15 above the best of ten shuffles. Four of the six cipher texts change order once or twice inside the telegram, each time at a group of one repeated digit; each stretch was fitted alone.

| Text, stretch | Groups | Order | Margin | Above null | Key A/B hits | Random orders: max (≥ real) |
|----------|---:|--------|---:|---:|---:|---------:|
| 9275, 1 | 69 | 9547610382 | 96.0 | 142.4 | 48 | 20 (0/2000) |
| 9276 R, 1 | 72 | 0389254716 | 103.3 | 174.9 | 54 | 21 (0/2000) |
| 9276 R, 2 | 83 | 0316754928 | 138.8 | 218.4 | 59 | 24 (0/2000) |
| 9276 C, 1 | 71 | 2069735148 | 103.7 | 169.0 | 52 | 22 (0/2000) |
| 9276 C, 2 | 59 | 5928417063 | 98.1 | 124.5 | 44 | 20 (0/2000) |
| 9276 C, 3 | 28 | 6714852903 | 35.3 | 39.8 | 19 | 11 (0/2000) |
| 9277, 1 | 75 | 4167308295 | 132.4 | 193.0 | 52 | 20 (0/2000) |
| 9278, 1 | 134 | 6097834521 | 257.0 | 390.7 | 91 | 33 (0/2000) |
| 9278, 2 | 70 | 0235687419 | 99.4 | 152.0 | 52 | 21 (0/2000) |
| 9279, 1 | 47 | 7540381269 | 84.2 | 113.5 | 35 | 16 (0/2000) |
| 9279, 2 | 83 | 5471632890 | 156.5 | 201.2 | 61 | 25 (0/2000) |


**Key words.** Before each key change stands a short word that is not part of the message: *panis* and *virtus* (9276), *pens* (9278), *paro* (9279), and a word ending in *-nia* (9276 C). They name the next digit order. This is the subject of a separate note (Prizmic 2026c), and they are not counted here.

**Counting.** The unit counted is the code unit, not the word. A unit is read if its key value is grade A or B (*Key*) or grade C and fits here (*C*); if its value comes from the author's earlier papers (*E*) or from agp1p7 (*X*, one unit, CypherSolver PR 3597); if a new value also fits at least one independent telegram (*P*); or if the word here forces it (*S*). Conjectures and units without a value are unread. "Read" means a value that fits, not that every ending is certain.

| Text | Units | Key | C | E | X | P | S | Read | % | % without S |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9275 | 69 | 48 | 4 | 2 | 0 | 8 | 7 | 69 | 100.0 | 89.9 |
| 9276 | 152 | 109 | 16 | 1 | 1 | 17 | 6 | 150 | 98.7 | 94.7 |
| 9277 | 75 | 51 | 9 | 1 | 0 | 7 | 5 | 73 | 97.3 | 90.7 |
| 9278 | 201 | 140 | 18 | 3 | 0 | 15 | 8 | 184 | 91.5 | 87.6 |
| 9279 | 128 | 94 | 8 | 2 | 0 | 17 | 3 | 124 | 96.9 | 94.5 |
| All | 625 | 442 | 55 | 9 | 1 | 64 | 29 | 600 | 96.0 | 91.4 |


Nearly every new value is listed with a parallel in `values.tsv`. Examples: 9273 *Paryż*, 1940 *Rozwa-* (Rozwadowski), 5239 *dn* (Mie-dn-iki, zbę-dn-y), 3786 *wzmożon-*, 6816 *przyjęt-*. Two published values do not fit: 9799 is *po* (not *w*), and 0896 is *żąda* (not *oświadcz-*).

# Texts

In the Polish, […] is unread, [?] doubtful; spelling and case endings are normalised from the code units.

**9275.** *Pobyt generała Rozwadowskiego w Warszawie niezbędn[…] obecnie być nie może. Stanowisko rządu wobec niemieckiego przewrotu jeszcze nie określone, wyczekujące; po wyświetleniu odnośna instrukcja będzie wysłana i w razie potrzeby nastąpiłby wyjazd generała Rozwadowskiego.*

"General Rozwadowski's stay in Warsaw cannot be necessary at present. The government's position on the German coup is not yet settled; it is waiting. Once things are clear the relevant instructions will be sent, and if needed General Rozwadowski would travel."

The ending after *niezbędn-* is written with the unit for *z* and is not explained.

**9276.** *Na odcinku Połocka wzmocnienie sił nieprzyjaciela. Na froncie podolskim wzmożone ataki […] na Nową Uszycę odparto. W Niemczech dalej naogół nie[…]a. Stanowisko Ententy wyczekujące. Gabinet rumuński podał się do dymisji. Delegacja rumuńska w Warszawie oczekuje instrukcji nowego rządu, nieoficjalne obrady w toku. Konferencja z Finlandją doprowadziła do pożądanego rezultatu. Konferencja z Łotwą nie dała jeszcze ostatecznego wyniku wskutek braku pełnomocnictw delegacji łotewskiej; delegacja wyjechała do Rygi celem porozumienia się z rządem. Na Śląsku nastąpiło pewne uspokojenie. W kraju strejk powszechny zażegnano.*

"Near Polotsk the enemy is being reinforced. On the Podolian front heavier […] attacks on Nowa Uszyca were beaten off. In Germany still on the whole […]. The Entente is waiting. The Romanian cabinet has resigned. The Romanian delegation in Warsaw awaits instructions from the new government; unofficial talks are under way. The conference with Finland led to the desired result. The conference with Latvia has given no final result yet, because the Latvian delegation lacked full powers; it has left for Riga to come to an understanding with its government. In Silesia things have calmed somewhat. At home the general strike has been averted."

**9277.** *Proszę zakomunikować depeszę Departamentu Morskiego MSWojsk. nr 829/20, podpis: pułkownik Świrski, generałowi Biergel, Paryż: Torpedowce […] odholować do Gdańska, gdyż nie należy pozostawić je w niemieckim porcie po odholowaniu […] wszystkich tych statków.*

"Please pass on telegram no. 829/20 of the Naval Department, Ministry of Military Affairs, signed Colonel Świrski, to General Biergel, Paris: the torpedo boats […] tow to Danzig, since they should not be left in a German port after […] all these ships have been towed away."

**9279.** *Prosi się zakomunikować następującą depeszę MSWojsk., Departament spraw morskich nr 926/20 z dnia […] marca, podpisaną przez pułkownika Świrskiego, generałowi Biergel, Paryż: Pozostawienie przyznanych nam 6-go* [sic] *torpedowców w Szczecinie lub Kilonji jest niepożądane ze względu na stosunek [wrogi?] Niemców i przewidywany niezbędny remont. Trzeba się wystarać o odholowanie torpedowców do […]a na koszt Niemców; jeżeli oni są do tego zobowiązani, [jeśli?] nie, to na nasz.*

"Please pass on the following telegram of the Ministry of Military Affairs, Naval Department, no. 926/20 of […] March, signed by Colonel Świrski, to General Biergel, Paris: it is undesirable to leave the six torpedo boats awarded to us in Stettin or Kiel, because of the [hostile?] attitude of the Germans and the repairs expected to be needed. We must try to have the torpedo boats towed to […] at German expense, if they are bound to do so; [if] not, then at ours."

**9278.** *Z przejętych depesz wynika, iż przez terytorjum łotewskie przechodzą transporty jeńców rosyjskich z Anglji do Rosji. Polska misja wojskowa z […] dnia 13/3 [zapewnia?] Cziczerina w Moskwie, że […] marca o godzinie […] w nocy wyjeżdża z […]y 12[…]7 jeńców. Na powyższą depeszę dowódca 1[5?]. armji depeszuje 15 marca do […] i […]a misji polskiej Brauna, że 12[…]7 […] wojennych będzie przyjętych przez przedstawicieli czerwonej armji z zachowaniem warunków wskazanych w waszej depeszy. Donieść, jaką rolę w tej sprawie odgrywają Łotysze, czy między Niemcami, Łotyszami i bolszewikami […] umowa i jaką drogą do […] będą skierowani […] jeńcy […].*

"Intercepted telegrams show that transports of Russian prisoners from England to Russia are passing through Latvian territory. On 13 March the Polish military mission from […] [assures?] Chicherin in Moscow that on […] March at […] at night 12[…]7 prisoners leave […]. In reply the commander of the 1[5?]th Army telegraphs on 15 March to […] and to Braun, […] of the Polish mission, that the 12[…]7 […] of war will be received by representatives of the Red Army on the terms given in your telegram. Report what part the Latvians play in this, whether there is an agreement between the Germans, Latvians and Bolsheviks, and by what route the […] prisoners will be sent to […]."

# Context and limits

* **Dates that fit.** The Kapp Putsch began in Berlin on 13 March 1920. The Romanian government of Alexandru Vaida-Voevod fell on 12–13 March and General Averescu formed the next one, as 9276 reports five days later.
* **Torpedo boats.** The Allied Conference of Ambassadors awarded Poland six former German torpedo boats in December 1919 (Wikipedia, *ORP Kujawiak* and *ORP Mazur (1922)*); 9279 also says six. Colonel Jerzy Świrski was deputy head of the Naval Department in 1919 (Będźmirowski 2009).
* **Prisoners.** On 18 March 1920 the House of Commons was told of two ships taking Russian prisoners home from Denmark and the United Kingdom. This suits "from England" in 9278, but no source was found for the transport or for Braun.
* **9278 is the weakest text** (17 units unread). "Polish military mission" (unit 9995, grade A in the key) is unexpected in a message from Chicherin's correspondents and may be a mistake of the interceptors, the clerk or the key. Two values (8185 *toku*, 5051 *sal*) are grade A/B in the key but give no sense here; without them it is read to 90.5%. The place from which the prisoners leave ends in *-y*; Libawa or Mitawa is a guess.
* 9277 is dated 14 March on the sheet, although its register number is higher than those of 18 March.

# References

* Będźmirowski, J. (2009). Article on the Polish naval administration, *Zeszyty Naukowe Akademii Marynarki Wojennej* (yadda.icm.edu.pl, BWM4-0020-0028).
* Central Military Archive, Warsaw (CAW-WBH), I.301.8.652, part 2 (official WBH scan), PDF pp. 126–161.
* CypherSolver, target `kodst1920`: Kod St I key, `fit.py`, sheet keys (Craig Vander Galien and contributors; PR 1926 and later; proposals of agp1p7, PR 3597). <https://github.com/dbourdeau/cyphersolver>, commit 86d997c604.
* Hansard, House of Commons, 18 March 1920, "Exchange of Prisoners". <https://api.parliament.uk/historic-hansard/commons/1920/mar/18/exchange-of-prisoners>.
* Prizmic, M. V. (2026a). CypherSolver catalogue 6743 (Kod St I). Zenodo. <https://doi.org/10.5281/zenodo.25707728>.
* Prizmic, M. V. (2026b). Catalogue 6832, 6833, 6834, 6839. Zenodo. <https://doi.org/10.5281/zenodo.25708345>.
* Prizmic, M. V. (2026c). *Panis, virtus, villa*: key words before the key changes of Kod St I. Zenodo. <https://doi.org/10.5281/zenodo.25713137>

*Data:* transcriptions, the values with evidence, and `check.py`, which repeats every count above, are in the data file of this record.
