---
title: '"Nastrój w armji dobry": five Polish General Staff cipher telegrams of 15–31 July 1920 to Washington, Riga, Vienna and Budapest (Kod St I; CAW-WBH I.301.8.640, part 5)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: "1 January 2027 · working paper, version 3"
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Five short outgoing cipher telegrams of the Polish General Staff, from file I.301.8.640, part 5, of the Central Military Archive in Warsaw (CAW-WBH), are read here in the staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). They were sent in the second half of July 1920, while the Polish armies were in retreat before the Red Army's offensive. Each is named by its CypherSolver catalogue number.

- **6466** (15 July, to Washington, signed by General Haller). The military plenipotentiary is to deny "officially and in the newspapers" the rumours of allegedly heavy losses of the Polish cavalry. "The mood in the army is good", and in society there is "extraordinary readiness for sacrifice".
- **6471** (19 July, to Riga). Myszkowski, the military representative there, may provision Bałachowicz's units in Riga.
- **6490** (27 July, to Riga). A warning about certain persons named in an earlier telegram: they are paid agents, no guarantee can be given for them, and they may have money from speculation.
- **6492** (28 July, to Vienna). Volunteers are to be sent in transports to the General District Command in Kraków, at the expense of JUR, the state office for returning prisoners of war, refugees and workers. The General Inspectorate of the Volunteer Army in Warsaw is to be told of each departure.
- **6501** (31 July, to Budapest). The cipher office congratulates the attaché: *Dziennik Personalny* no. 28 has made him a major.

Of 205 code units, **199 are read (97.1%)**: 65.4% from the published key's grade A/B values alone, 86.8% with values from other contributors and from earlier papers, and the rest with new values (8.8% supported by two or more places or by print, 1.5% fixed at one place). By words: 99 of 106 (93.4%); each telegram stands at 92% to 96%. Square brackets mark holes and supplied parts; such words are not counted as read. The texts are short, and the margins thin: one rejected value would put 6471, 6492 or 6501 under 90%.

**Change in version 3.** The note on priority is corrected. Version 2 said that George Lasry's lists do not date some of his readings; the dates are now given. Texts, values and counts are unchanged.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 29 December 2026 at 11:52 UTC. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of these telegrams. By the dates in his lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`), his readings of all of them were published earlier: 6466, 6471, 6490, 6492, 6501 (28 December, 14:03 UTC). The first published readings of these are therefore his.

**Status.** These are not first decipherments: the code was broken by others. As far as checked (CypherSolver at commit `b493608da0`, its issues and pull requests; Zenodo; the AI Decipherment Register; GitHub code search; nine repositories of other solvers; web searches; 29 December 2026), no reading of these telegrams was found. This paper gives the texts, read with a known key. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III; *Bitwa warszawska 1920. Dokumenty operacyjne*; the Piłsudski Institute's fonds 701.

# The documents

| Cat. | Disp. no. | Sz. no. | Date (1920) | To | PDF page | Units read | Words read |
|------|---------|-----------|--------|----------------------|----|-------------:|-------------:|
| 6466 | 29314 | 29426/II | 15 Jul | military plenipotentiary, Washington; Haller | 12 | 45/46 (97.8%) | 22/23 (95.7%) |
| 6471 | 30439 | 30462/II | 19 Jul | military attaché, Riga; Kuliński | 27 | 24/25 (96.0%) | 12/13 (92.3%) |
| 6490 | 31732a | 31760/II | 27 Jul | military attaché, Riga; Kuliński | 64 | 58/59 (98.3%) | 30/32 (93.8%) |
| 6492 | 29250 | 31794/II | 28 Jul | military attaché, Vienna | 69 | 50/52 (96.2%) | 23/25 (92.0%) |
| 6501 | 33512 | 33512/II | 31 Jul | military attaché, Budapest | 87 | 22/23 (95.7%) | 12/13 (92.3%) |

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). For every text all 3,628,800 permutations were scored as in the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded. All five texts pass both, and no random order reached the real count of key units. 6501, with 23 units, passes the margin rule only narrowly (15.1).

| Telegram | Digit order | Units | Margin | Above null | Key units: real / best random |
|---|---|---:|---:|---:|---:|
| 6466 | 7083215496 | 46 | 77.6 | 112.1 | 30 / 17 |
| 6471 | 5089412367 | 25 | 43.5 | 49.5 | 17 / 9 |
| 6490 | 1635270489 | 59 | 103.4 | 154.3 | 38 / 21 |
| 6492 | 5094613872 | 52 | 101.5 | 134.7 | 36 / 17 |
| 6501 | 5498367102 | 23 | 15.1 | 26.8 | 15 / 11 |

**Counting.** A unit counts as read if its key value is grade A or B (P); if its value comes from other contributors or from the author's earlier papers on this code (X); or if it is new here and rests on two or more telegrams or on an outside source (N), or on one place where spelling or sense leaves no choice (S). Open units (U) do not count. A word counts only if all of it is read. All groups were read twice from the scans and compared with a machine reading.

**New values.** `values.tsv` has all of them with evidence. The main ones:

- 4430 *nastrój*, 2963 *dobry*, 9749 *ofiar-* and 6589 *-om*, each in two or more telegrams. 2963 also gives "w dobrym stanie" in catalogue 6324 and 6360.
- 3288 *nadzwyczaj*. The author's earlier papers read it as *bardzo*, but *nadzwyczaj-na ofiarność* needs the ending *-na*; "nadzwyczaj zacięty", "ważne", "szybko" and "fałszywie" fit the other places.
- 8152 *real-* (earlier *realn-*): *real-nie*, *real-ny pokój*.
- 5528 *agent* and 9065 *płat-*: *agentami płat-ne-mi*; also *za-płat-y kosztów* in catalogue 6733.
- 0431 *JUR*: *na koszt JUR-a*, and with *-je-* the surname *Jurjewicz* in catalogue 6439 and 6800.
- 5396 *Kraków*: *do D.O.G. Kraków*, and *w Kraków-ie* in 9352. The same telegram also spells the name *kra-kow*.
- 1059 and 3441, both *28*. *Dziennik Personalny* no. 28 is dated 28 July 1920 and carried promotions to major decreed on 15 July.[^1] Unit 1059 is also the number of guns in the author's 9314, where the communiqué of 23 September 1920 has 28.
- 9107 *pracow-* was proposed earlier by agp1p7 (CypherSolver pull request 3597).

**Weaker points.** Three values rest on one place each: *przeczy-* in *zaprzeczyć* (6466), *Mys-* in *Myszkowskiemu* (6471), where the name is that of the addressee, and *spekulacj-* (6490). In 6466 *rzekomo* ("allegedly") could also be *podobno* ("reportedly"), with nearly the same sense. In 6492 *inspektorat* fits the office's known title; the Inspectorate was set up in July 1920.[^2] In 6490 the verb *pracowa..* has no ending in the code, so it counts as unread. The unread word in *odejście transportu […]* must mean "report" or "telegraph". The signature of 6501 begins *Ce-*; the same two units follow *kapitan* in catalogue 6740.

[^1]: Issue date: Academica (digital library) list of *Dziennik Personalny*, year 1 (1920). Contents: R. Majzner, "Etyka w służbie wywiadowczej – przypadek mjr. Jana z Kościelca Pogorskiego", *Dzieje Najnowsze* 55, no. 2 (2023), doi:10.12775/DN.2023.2.05, note 4, citing *Dziennik Personalny* 1920, no. 28, item 703, p. 644.
[^2]: W. Jarno, "Zaciąg do Armii Ochotniczej w Okręgu Generalnym Wojska Polskiego nr IV Łódź latem 1920 roku", *Roczniki Humanistyczne* 68, no. 2 (2020), doi:10.18290/rh20682-9.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver, among them agp1p7. The data file has the transcriptions, digit orders, values with evidence, texts, and `check.py`, which re-derives every order, runs both controls and recounts every number here; `check_output.txt` is its output. The scans are on the archive's site (captures of July 2020 in the Internet Archive) and are not redistributed.

# Texts

## 6466, 15 Jul 1920, military plenipotentiary, Washington; Gen. Haller, 640/5:12

*Polish.* Zaprzeczyć oficjalnie i w gazetach pogłoskom o rzekomo ciężkich stratach naszej jazdy. Naogół […]a się. Nastrój w armji dobry. W społeczeństwie nadzwyczajna ofiarność.

*English.* Deny officially and in the newspapers the rumours of allegedly heavy losses of our cavalry. In general […]. The mood in the army is good. In society there is extraordinary readiness for sacrifice.

## 6471, 19 Jul 1920, military attaché, Riga; Gen. Kuliński, 640/5:27

*Polish.* Na nr 42. Zezwala się […] Myszkowskiemu na zaprowiantowanie oddziałów Bałachowicza w Rydze.

*English.* Re no. 42. [Rank?] Myszkowski is permitted to provision Bałachowicz's units in Riga.

## 6490, 27 Jul 1920, military attaché, Riga; Gen. Kuliński, 640/5:64

*Polish.* Uzupeł. tamt. nr 1502. Wymienieni pracowa[li?] realnie dla 36-go pułku. Są agentami płatnemi. Gwarancji co do nich niema. […] tylko drobną sumę. Pewną ilość pieniędzy mogą mieć ze spekulacji, którą się zajmowali.

*English.* Supplementing your no. 1502. Those named really worked for the 36th regiment. They are paid agents. There is no guarantee as to them. […] only a small sum. They may have a certain amount of money from the speculation they were engaged in.

*Note: the code has "pracow-a" and "zajmow-yli"; the first word has no ending and counts as unread, the second is printed in its usual form.*

## 6492, 28 Jul 1920, military attaché, Vienna, 640/5:69

*Polish.* Na tamtejszy 1[…]/T. Ochotników odsyłać transportami na koszt JUR-a do D.O.G. Kraków. Odejście transportu […] D.O.G. Kraków, Generalny Inspektorat Armji Ochotniczej w Warszawie i JUR.

*English.* Re your 1[…]/T. Send volunteers in transports at the expense of JUR to the General District Command, Kraków. [Report] the departure of a transport to the General District Command, Kraków, the General Inspectorate of the Volunteer Army in Warsaw, and JUR.

## 6501, 31 Jul 1920, military attaché, Budapest, 640/5:87

*Polish.* Dziennikiem personalnym nr 28 z 28 lipca został pan majorem. Gratulujemy. Szyfry Ce[…].

*English.* By Personnel Gazette no. 28 of 28 July you have become a major. Congratulations. Ciphers, Ce[…].
