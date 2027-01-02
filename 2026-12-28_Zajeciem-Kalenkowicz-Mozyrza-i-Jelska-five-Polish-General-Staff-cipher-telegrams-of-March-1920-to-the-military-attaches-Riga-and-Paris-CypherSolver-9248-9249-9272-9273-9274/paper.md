---
title: "„Zajęciem Kalenkowicz, Mozyrza i Jelska”: five Polish General Staff cipher telegrams of March 1920 to the military attachés, Riga and Paris, read with a known key (CAW-WBH I.301.8.652/2, pp. 81–114; CypherSolver audit nos. 9248, 9249, 9272, 9273, 9274)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 4"
---

# Summary

Five outgoing cipher telegrams of the Polish Supreme Command, 1–22 March 1920, survive as typed office copies with their telegraph tapes in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.652, part 2, PDF pp. 81–114). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Four are situation reports to the military attachés; the fifth is an instruction to General Rozwadowski in Paris.

* **9248** (9157/II, 1 March): raids in Polesie; the mutiny of the Kaunas garrison and the change of the Lithuanian commander-in-chief; Georgia against Denikin. Bern and London each get an extra passage.
* **9249** (9986/II, 4 March): Romania has received a Soviet peace proposal; talks with Romania, Finland, Latvia and Ukraine on a common position will open in Warsaw.
* **9273** (10189/II, 8 March): fighting in Polesie and Volhynia; the Finnish and Latvian delegations; the Baranowski mission in Shanghai; a unit of the Siberian Division under Colonel Rumsza has got through to Manchuria and is making for Harbin.
* **9274** (10719/II, 12 March): the capture of Kalenkowicze, Mozyrz and Jelsk; Chicherin's peace note; disorder in Silesia.
* **9272** (10112/II, 22 March, to Rozwadowski): ask Marshal Foch that Polish or Allied troops, and not the German *Sicherheitswehr*, guard the Vistula bridges at Tczew and Kwidzyn.

Of 978 code units, 732 (74.8%) read with values of grade A or B in the published key, and 956 (97.8%) when further values are added; every telegram is read to at least 95.8%. Without the 45 units whose value rests on a single place, the total is 93.1%, and 9272 falls to 89.4%.

**Changes in version 2.** One statement of version 1 was wrong. Colonel Rumsza's unit is not "being evacuated to […]"; it "is heading for Cha[rbin]" (*kieruje się na Cha·*): unit 1575 is *kierunek*, cut to *kieru-*, as in 9382 (*kierując się do granicy*), and unit 8921 is *cha*, as in *Fo-cha*. The Finnish delegation is *fińska* (*fi-n-ską*); unit 9279 is *-ską*, as in *ukraiń-ską* and *pol-ską*, and not *-landzk-*. In 9272 the Allied units are to *guard* the bridges with the verb now regular (*strzegły*, 8770 *-ły*; key: *-ną*). Values settled in telegrams read since version 1 fill open places: the Latvian delegation arrived on 6 March; the talks with the Germans and Danzig were to open on 23 February; the railway is Płoskirów – Starokonstantynów; and *oddziały* (bands), *wypowiedział wojnę* (declared war), *wykaz* (a list), *własna* (our own) and *Latyczów* are no longer conjectures. Open units fall from 53 to 22. The digit orders and transcriptions are unchanged.

**Change in version 4.** The note on priority is corrected. Version 3 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 3.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 11:35 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9248 (28 December, 14:03 UTC, for one of his copies; the other copies are not dated); 9274 (29 December, 02:04 UTC, for one of his copies; the other copies are not dated). For 9249 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication. For 9272, 9273 they give no date.

**Status.** These are not first decipherments: the key is not ours. CypherSolver has shown rough machine look-ups of these pages, made from OCR, since 13 December 2026 (`research/audit_2026-12-13_kodst/fits.tsv`), and that audit already had the digit order of the first block of most copies. The key's note to unit 8039 cites p. 96. As far as checked, no full text of any of the five was found; two printed collections in which one might stand have not been seen (see "Search for earlier work"). The numbers are those of the CypherSolver audit.

# The documents

| No. | Register | Date (1920) | To | PDF pp. | Indicators | Units |
|------|-----------|--------|------------------------|---------|------------|-----:|
| 9248 | 9157/II | 1 Mar | 12 posts; Riga; additions for Bern and London | 81–87 | 1174; Riga 3975 | 355 |
| 9249 | 9986/II | 4 Mar | 12 posts; Riga | 89–92 | 1174; Riga 3946 | 106 |
| 9272 | 10112/II | 22 Mar | Gen. Rozwadowski, Paris | 96–97 | 4089 | 142 |
| 9273 | 10189/II | 8 Mar | 12 posts; Riga | 104–108 | 1197; Riga 3975 | 205 |
| 9274 | 10719/II | 12 Mar | 11 posts; Riga | 111–114 | 1164; Riga 3974 | 170 |

The units of 9248 are 129 in the common part, 87 for Bern and 139 for London. For 9274 the longer Riga copy is counted; the other copy has 147 units. Pages 88, 93, 106 and 115 are copies for Constantinople under four of the same register numbers, in five-figure groups and another cipher. They were not worked. If they carry the same text, the readings below are cribs for that cipher.

**Transcription.** Every typed copy was compared with its telegraph tape. Leaving aside damaged tape groups, the two differ in two groups of 9157, one of 10112 and four of the Riga copy of 10189. The Riga copies are a second check, because they carry the same code text in another digit order: with the order removed, 129 of 129 units agree in 9157 and 105 of 106 in 9986. In 10189 and 10719 the clerk encoded some words differently, and 191 of 205 and 138 of 147 units can be aligned as equal. One digit of the Riga copy of 9986 is lost in a punch hole and was taken from the other copy.

# Method

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For each block all 3,628,800 permutations were scored against the unit frequencies of the CypherSolver target with its `fit.py`, without using any plaintext. The target's acceptance rule is a margin of at least 12 over the next different permutation and at least 15 above the best of ten shuffled controls. As a further control 2,000 random orders were decoded for each block.

| Block | Units | Digit order | Margin | Above null | Key A/B hits | Random: max (≥ real) |
|-----------------|----:|------------|-----:|-----:|------:|-----------:|
| 9248, common | 129 | 9370185426 | 187.4 | 282.3 | 92 | 33 (0/2000) |
| 9248, common, R | 129 | 9254813670 | 187.4 | 282.3 | 92 | 42 (0/2000) |
| 9248, Bern | 83 | 5243179680 | 152.3 | 218.3 | 62 | 25 (0/2000) |
| 9248, London | 135 | 4829375061 | 236.9 | 349.3 | 108 | 34 (0/2000) |
| 9249 | 106 | 1359674280 | 199.2 | 306.8 | 81 | 29 (0/2000) |
| 9249, R | 106 | 1564780239 | 199.2 | 302.0 | 80 | 29 (0/2000) |
| 9272 (1) | 91 | 5943106872 | 142.4 | 242.9 | 67 | 26 (0/2000) |
| 9272 (2) | 51 | 6709254813 | 41.7 | 82.4 | 38 | 17 (0/2000) |
| 9273 (1) | 77 | 6714852903 | 114.0 | 186.2 | 61 | 26 (0/2000) |
| 9273 (2) | 63 | 5187439260 | 55.8 | 87.2 | 42 | 22 (0/2000) |
| 9273 (3) | 65 | 2019546378 | 101.6 | 149.2 | 50 | 25 (0/2000) |
| 9273, R (1) | 76 | 0316754928 | 127.9 | 181.3 | 59 | 22 (0/2000) |
| 9273, R (2) | 63 | 2795430816 | 63.9 | 95.7 | 44 | 19 (0/2000) |
| 9273, R (3) | 66 | 1269754038 | 103.9 | 153.0 | 50 | 20 (0/2000) |
| 9274 (1) | 87 | 5638412097 | 156.6 | 240.3 | 69 | 24 (0/2000) |
| 9274 (2) | 60 | 9214807536 | 48.7 | 89.2 | 38 | 18 (0/2000) |
| 9274, R (1) | 86 | 0928451367 | 147.6 | 227.5 | 65 | 25 (0/2000) |
| 9274, R (2) | 84 | 7832019564 | 127.6 | 178.1 | 60 | 29 (0/2000) |

(Order: the code digit for cipher 0, 1, … 9. R = Riga copy.) All blocks pass.

**The order changes inside the telegram.** The longer telegrams change the digit order part-way. A group of one repeated digit (2222, 3333, 4444 or 5555) marks the place; the Riga copies of 10189 and 10719 once each leave it out. Just before the change a Latin or Greek word that is not part of the message is spelled in syllables: *bellum* and *gloria* (9157), *Tamesis* (10112), *interregnum* and *Epitagoras* (10189), *fortitudo* (10719), and in the Riga copies *locus* and *insula*. When Bern or London gets an extra passage, the four units of the word are still in the order of the common part. The word names the next order. *Bellum* stands before 5243179680 in 9248 as in 6431 and 9391, and *(E)pitagoras* before 2019546378 in 9273 as in 9372; the parallels in 9391 and 9372 were read separately (Prizmic 2026, doi:10.5281/zenodo.25713049 and doi:10.5281/zenodo.25712871). The change is why a fit to a whole sheet can fail: in the December audit two pages of 10189 had margins of only 3 and 1. Such a sheet should be fitted in windows.

**Counting.** A unit counts as read if its key value is grade A or B (a value listed in `values.tsv` goes first; this concerns one unit, 8770); if a value was proposed earlier by agp1p7 (CypherSolver PR 3597) or found in the author's work on other telegrams of the series (column "Earlier"); if it has a value found here that also makes sense in at least one independent telegram (P); or if its value is found here in one place only and is forced by the word (S). Key values of grade C that were not confirmed in one of these ways count as unread. Of the 978 units, 28 spell such key words; they are included.

| Text | Units | Key A/B | % | + Earlier | + P | + S | Read | % | % without S |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9248 | 355 | 269 | 75.8 | 33 | 30 | 14 | 346 | 97.5 | 93.5 |
| 9249 | 106 | 81 | 76.4 | 11 | 9 | 3 | 104 | 98.1 | 95.3 |
| 9272 | 142 | 104 | 73.2 | 7 | 16 | 9 | 136 | 95.8 | 89.4 |
| 9273 | 205 | 153 | 74.6 | 23 | 21 | 7 | 204 | 99.5 | 96.1 |
| 9274 | 170 | 125 | 73.5 | 10 | 19 | 12 | 166 | 97.6 | 90.6 |
| All | 978 | 732 | 74.8 | 84 | 95 | 45 | 956 | 97.8 | 93.1 |

A unit that is read is not always certain: the column "Key A/B" is the part that rests on the published key alone.

# Texts

Words in square brackets are conjectures for unread units, and are not counted; […] marks an unread place without a conjecture. Inflected endings that the code leaves out or clips are supplied without a mark. The key words are left out.

## 9248: no. 9157/II, 1 March 1920

*Na odcinku poleskim szeregiem wypadów rozbiliśmy brygadę bolszewicką. Nieprzyjaciel koncentruje nowe siły. Na reszcie frontu bez zmian. W Kownie wybuchł bunt załogi, o bolszewickiem zabarwieniu. Rozruchy chwilowo stłumione. Oczekiwane są dalsze [wystąpienia] oddziałów. Głównodowodzący generał Latukas ustąpił. Dowództwo objął ponownie generał Żukowski. Gruzini, [podburz]ani przez oddziały eserów, zaatakowali denikinowców w kierunku Soczi. Denikin wypowiedział wojnę Gruzji.*

"In the Polesie sector we broke up a Bolshevik brigade in a series of raids. The enemy is concentrating new forces. No change on the rest of the front. In Kaunas a mutiny of the garrison has broken out, Bolshevik in colour. The riots are put down for the moment; further [outbreaks] among the troops are expected. The commander-in-chief, General Latukas, has resigned. General Żukowski has taken command again. The Georgians, [stirred up] by bands of Socialist Revolutionaries, have attacked Denikin's men towards Sochi. Denikin has declared war on Georgia."

*Latukas* and *Żukowski* are the Lithuanian generals Pranas Liatukas and Silvestras Žukauskas. The soldiers' rising in the Kaunas garrison took place on 21–23 February 1920 (Kilinskas 2026); Liatukas gave up the command on the 23rd and Žukauskas returned to it. These facts were looked up after the names had been read.

**Added for Bern.** *(Powtórzenie): Na froncie podolskim, celem lepszej obrony linji kolejowej Płoskirów–Starokonstantynów, własne zajęły linję Stara Sieniawa–Latyczów–Deraźnia–Be[…]. 23-go lutego rozpoczynają się w Warszawie rokowania z Niemcami i w. m. Gdańskiem co do wszelkiego tranzytu przez terytorjum polskie.*

"(Repeat:) On the Podolian front, to defend the Płoskirów–Starokonstantynów railway better, our troops have taken the line Stara Sieniawa–Latyczów–Deraźnia–Be[…]. On 23 February talks open in Warsaw with the Germans and the Free City of Danzig on all transit through Polish territory."

**Added for London.** *(Powtórzenie): Na [całym] froncie bolszewickim naogół spokój. Bolszewicy na froncie kaukaskim mają [rozpocząć] generalną ofensywę na Stawropol. Grupa Szyllinga [zepchnię]ta do granicy rumuńskiej wzdłuż Dniestru. Bolszewicy naciskają ją pod Tyraspolem. Rumuni zabraniają przejścia denikinowcom na własne terytorjum. Doszło do zbrojnego starcia pod Majakami Rumunów z denikinowcami. Przesłać wykaz sił wojskowych polskich [byłych] i obecnie przebywających w Rosji. Mogą być wiadomości oficjalne.*

"(Repeat:) On the [whole] Bolshevik front it is generally quiet. On the Caucasus front the Bolsheviks are to [begin] a general offensive on Stavropol. Schilling's group has been [pushed back] to the Romanian border along the Dniester; the Bolsheviks are pressing it at Tiraspol. The Romanians forbid Denikin's men to cross into their territory. At Mayaki it came to an armed clash between Romanians and Denikin's men. Send a list of the Polish military forces [formerly] and now in Russia. Official information will do."

## 9249: no. 9986/II, 4 March 1920

*Na odcinku poleskim nieprzyjaciel kontynuuje umacnianie obrony. Na całym froncie własne lokalne wypady. Rumunja otrzymała propozycję pokojową od rządu sowieckiego. Stanowisko Rumunji będzie niewątpliwie [ugodowe]. W Warszawie w najbliższym czasie rozpoczną się obrady z Rumunją, Finlandją, Łotwą i Ukrainą, [dla ustalenia] wspólnego stanowiska wobec Sowdepji. Bolszewicy ponownie zajęli Rostów i Nachiczewan.*

"In the Polesie sector the enemy goes on strengthening his defences. Local raids of our own along the whole front. Romania has received a peace proposal from the Soviet government. Romania's attitude will no doubt be [conciliatory]. Talks with Romania, Finland, Latvia and Ukraine will open in Warsaw very soon, [to settle] a common position towards Soviet Russia. The Bolsheviks have taken Rostov and Nakhichevan again."

## 9273: no. 10189/II, 8 March 1920

*Na odcinku poleskim nieprzyjaciel zaatakował nas znacznemi siłami. Po odparciu ataku [przeszliśmy] do kontrakcji. Walki w toku. Na froncie wołyńskim nieprzyjaciel zachowuje się aktywnie i ostrzeliwuje artylerją Zwiahel. Celem zajęcia wspólnego stanowiska wobec Sowdepji i pilnego zawarcia konwencji rozpoczęły się obrady z delegacją fińską. Delegacja łotewska przybyła dzisiaj, 6-go marca. Na froncie przeciw denikinowcom bolszewicy zajęli Stawropol. Na tyłach Denikina oddziały eserów zajęły Tuapse. Polska misja na Syberję generała Baranowskiego przybyła 9. lutego do Szanghaju. Dalej jedzie do Charbinu. Oddział z dywizji syberyjskiej pod dowództwem pułkownika Rumszy przedostał się do Mandżurji i kieruje się na Cha[rbin].*

"In the Polesie sector the enemy attacked us in considerable strength. After beating off the attack we [went over] to a counter-attack. The fighting goes on. On the Volhynian front the enemy is active and is shelling Zwiahel. Talks have begun with the Finnish delegation, to take a common position towards Soviet Russia and to conclude a convention quickly. The Latvian delegation arrived today, 6 March. On the front against Denikin's men the Bolsheviks have taken Stavropol. In Denikin's rear bands of Socialist Revolutionaries have taken Tuapse. General Baranowski's Polish mission to Siberia reached Shanghai on 9 February. It travels on to Harbin. A unit of the Siberian Division under Colonel Rumsza got through to Manchuria and is heading for Harbin."

*Zwiahel* is Nowograd Wołyński. The figure 9 in "9 February" could also be 8 (unit 8819). The last word is spelled *cha·*, with the code's abbreviation sign; *Harbin* follows from *cha-r-b-i-n-u* two sentences earlier. The dispatch is registered on 8 March and says "today, 6 March": it was presumably drafted two days before.

## 9274: no. 10719/II, 12 March 1920

*Własna kontrakcja na odcinku poleskim zakończyła się zajęciem Kalenkowicz, Mozyrza i Jelska. 2 dywizje bolszewickie zupełnie rozbite. Wzięto olbrzymią zdobycz. Rząd otrzymał [nową] notę pokojową bolszewików. Cziczerin wystosował ją w imieniu republiki i rosyjskiej i ukraińskiej. […] nie zawiera ona nic nowego. Na Śląsku […] urządzili [pogrom] Polaków. Czesi, przebrani po cywilnemu, są żołnierzami. Komisja koalicyjna bezsilna.* (Riga copy only:) *Do Warszawy, celem obrad w sprawie pokoju z Sowdepją, wyjechała delegacja rumuńska.* (Both:) *Na froncie przeciw denikinowcom bolszewicy zajęli stację Tichoreckaja.*

"Our counter-attack in the Polesie sector ended with the capture of Kalenkowicze, Mozyrz and Jelsk. Two Bolshevik divisions completely broken up. Huge booty was taken. The government has received a [new] peace note from the Bolsheviks. Chicherin sent it in the name of both the Russian and the Ukrainian republic. […] it contains nothing new. In Silesia […] staged a [pogrom] of Poles. The Czechs, in civilian dress, are soldiers. The Allied commission is powerless. (Riga copy only:) A Romanian delegation has left for Warsaw for talks on peace with Soviet Russia. (Both:) On the front against Denikin's men the Bolsheviks have taken Tikhoretskaya station."

The attack on Mozyrz and Kalenkowicze on 5–6 March 1920, with its large booty, is known from the literature (Przybylski 1997), and Chicherin's note to Poland is dated 6 March. The Silesia of the last lines, with Czechs and an Allied commission, must be Teschen Silesia.

## 9272: no. 10112/II, 22 March 1920

*Sir Tower i władze koalicyjne plebiscytowe [żądają], aby wschodnie [przyczółki] mostów w Tczewie i […] były obsadzone przez władze miejscowe. Należy przedstawić marszałkowi Fochowi znaczenie utrzymania mostów w Tczewie i Kwidzyniu przez wojska polskie z punktu widzenia [strategicznego] i tranzytowego, i prosić o interwencję. W razie niemożliwości uzyskania zgody strzeżenia tych objektów przez [wojska] polskie, prosić, aby ich strzegły [oddziały] aljanckie, a nie Sicherheitswehr.*

"Sir [Reginald] Tower and the Allied plebiscite authorities [demand] that the eastern [bridgeheads] of the bridges at Tczew and […] be held by the local authorities. Put before Marshal Foch what it means, from the [strategic] and the transit point of view, that Polish troops keep the bridges at Tczew and Kwidzyn, and ask him to intervene. If it is impossible to obtain consent for Polish [troops] to guard these objects, ask that Allied [units] guard them, and not the Sicherheitswehr."

Tower was the Allied administrator of Danzig. Tczew and Kwidzyn are the German Dirschau and Marienwerder; Kwidzyn lay in the plebiscite area.

# New values

The file `values.tsv` lists 184 entries used beyond grades A and B of the key: 24 proposed earlier by agp1p7, 36 from the author's work on other telegrams (26 of them added in version 2 and marked so), and 124 found here (84 P, 40 S), each with its evidence. Several of the 124 were reached again, independently, in the author's parallel work on other telegrams of the series. Those most useful elsewhere: *nieprzyjaciel* 9164, *koncentruj-* 9387, *rozbi-* 3635, *rozbit-* 6291, *załog-* 0051, *rozruch-* 8114, *chwilow-* 3870, *ustąpi-* 8954, *ponownie* 2054, *własne* 5937, *spokój* 9289, *Rumuni* 4807, *umacn-* 8577, *otrzymał* 5087, *propozycj-* 2999, *obrad-* 7099, *Ukrain-* 1688, *wspólne* 8813, *wschodn-* 5827, *przedstawić* 3663, *utrzymani-* 3479, *punkt* 3659, *widz-* 7893, *interwen-* 3490, *uzysk-* 0583, *odpar-* 8635, *wołyński* 6273, *kierunek* 1575, *kontr-* 4229, *zakończy-* 3593, *dywizj-* 5544, *not-* 0580, *Śląsk* 9274, *Polak-* 8945, *stacj-* 0325, *wyjechał* 8626. Some parallels come from OCR rows of the CypherSolver audit, which are noisy; these are marked *o* before the number.

# Weak points

* After *Rumsz(y)* stands one more unit, *k*, which we cannot explain. After "2" in 9274 the key gives *-go*, where an ending of *dwie* is wanted.
* *Nieprzyjaciel* stands twice in one copy of 9273 and *republik-* twice in the Riga copy of 9274; we take both as clerk's slips.
* *Es(erów)*, the Socialist Revolutionaries, rests on one S value (8464) in two telegrams; the unit before it, 9870, is *oddziały* (also 40718, "duże oddziały bolszewickie").
* The second bridge place in the first sentence of 9272 is unread; that it is Kwidzyn again is likely, but the unit is a different one.

# Search for earlier work

Checked on 28 December 2026: CypherSolver at commit 91c49c6 (all files, by register number and by runs of cipher groups), its issues and pull requests; public repositories of other solvers; Zenodo; the AI Decipherment Register; and web searches on the contents. The CypherSolver (commit 7b7478d5), GitHub code, solver-repository, Register, Zenodo and web searches were repeated on 29 December 2026 for version 2, with the same result. No other reading was found. **Not checked:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II (1961) and III (1964); the General Staff's printed press communiqués of March 1920; the files of the Piłsudski Institute of America, which hold clear copies of some other telegrams of this series. A clear copy or an earlier print may therefore exist.

# Data and credits

The transcriptions, values and `check.py`, which recounts every figure above, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and the later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926); 24 of the added values and many of the telegrams used as parallels are the work of agp1p7. The archive's scans are not reproduced.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.652, part 2 (scan of the Wojskowe Biuro Historyczne, archived by the Internet Archive, 6 July 2020).
* Kilinskas, K., "The Kaunas Garrison Soldiers' Uprising on 21–23 February 1920: Historiographical Versions and the Reconstruction of Events", *Lietuvos istorijos studijos* 57 (2026), pp. 28–46, doi:10.15388/LIS.2026.57.2 (abstract used).
* Przybylski, J., "Flotylla Pińska i jej udział w wojnie polsko-rosyjskiej 1919–1920", *Słupskie Studia Historyczne* 5 (1997), pp. 109–117.
* Prizmic, M. V., version 1 of this paper, 28 December 2026, doi:10.5281/zenodo.25714422.
* Prizmic, M. V., "Ukraińska grupa powstańcza kapitana Jaraszczuka": four Polish General Staff cipher telegrams of March 1920, 2026, doi:10.5281/zenodo.25708345.
* Prizmic, M. V., "Komendant Piłsudski będzie 26.I": the Polish General Staff's cipher telegram of 22 January 1920, 2026, doi:10.5281/zenodo.25707728.
* Prizmic, M. V., "Interwenjować … u marszałka Focha": five Polish General Staff cipher telegrams of January and March 1920, 2026, doi:10.5281/zenodo.25712820.
* Prizmic, M. V., "Przystąpiliśmy do ewakuacji Kijowa": five Polish General Staff cipher telegrams of 14–24 June 1920, 2026, doi:10.5281/zenodo.25713049.
* Prizmic, M. V., "Staram się falę odwrotową …": five Polish Supreme Command cipher telegrams of 17–23 July 1920, 2026, doi:10.5281/zenodo.25712871.
