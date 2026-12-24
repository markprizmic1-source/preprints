---
title: "Kur-Trier joins the Emperor's alliance: the accession treaty of Ehrenbreitstein, 31 December 1672, and its second secret side agreement, read from two cipher copies in the Vienna key box (DECODE R2183, R2184)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher. ORCID 0009-0005-7729-3029. markvprizmic@alumni.ucla.edu"
date: "Working paper, version 1, 23 December 2026"
geometry: margin=2.4cm
fontsize: 11pt
colorlinks: true
---

## Abstract

Two enciphered papers in the Vienna Haus-, Hof- und Staatsarchiv (Staatskanzlei, Interiora, Chiffrenschlüssel, Kt. 20, Fasc. 27, ff. 60-63 and 64-67) are listed as undeciphered in the DECODE database as R2183 and R2184. Both are written in the syllable cipher that I rebuilt from a sibling record, R2180, earlier this month (Prizmic 2026). With that key, extended for German, they read almost whole. R2184 is the treaty by which the Elector of Trier, Karl Kaspar von der Leyen, acceded to the alliance of Emperor Leopold I and the Elector of Brandenburg, dated Ehrenbreitstein, 31 December 1672. R2183 is the "second side agreement" (*Anderter Nebenrecess*) of the same day, on Spanish troops for Trier and on subsidies. Of 6,344 cipher signs, 6,269 (98.8%) take a value from the key.

**What is not settled. This is a first pass by one reader: only one of the sixteen pages was read a second time, 100 signs are marked doubtful, and seven labels were corrected afterwards, five of them from the sense alone. The meanings of the 45 word signs come from context. I have not looked for the treaty in print or in the archives' series of original treaties. The accession itself is a known event, so the clear text very probably survives; I claim the identification of the two records and the reading of their cipher text, not the discovery of the treaty.**

## 1. The records

The fascicle is a box of cipher keys and stray enciphered papers. DECODE gives both records the date range 1686-1877, no key and no transcription. Each is four leaves, eight pages, apparently in one hand: about thirty lines a page of small groups made of a letter and a figure, two figures, or two or three letters, with spaces between the groups. There is no clear text at all. R2183 has 239 lines, R2184 has 253.

The leaves are bound out of order. Catchwords and sentences that run across the page breaks give the order of the text: ff. 60r, 60v, 63r, 63v, 61r, 61v, 62r, 62v for R2183, and ff. 64r, 64v, 67r, 67v, 65r, 65v, 66r, 66v for R2184. Each record ends with the three signatures and, lower on the page, a docket in the same cipher.

## 2. The key

The key is the one I published for R2180, a letter of 1672 from the Duke of York to Sir Bernard Gascoigne that lies a few leaves earlier in the same fascicle (Prizmic 2026). Its two regular parts serve unchanged:

- A letter sign followed by a figure 1 to 5 is a consonant followed by a, e, i, o, u. The letter sign stands for the next consonant of the alphabet (a = b, b = c, c = d, d = f, and so on).
- Two-figure numbers are single letters in three rows: 11-18 = a b c d e q r s, 21-28 = f g h i k t u, 31-38 = l m n o p x y z.

German needed twelve signs that the Italian letter did not use: the rows for k (a tall I), j (written h), w (written u) and z (written W, so that W5 is *zu*, the commonest word here); the letters 25 k, 36 x, 37 y, 38 z; and barred signs for *ss*, *tz* and *d*. A double-crossed stroke over a number marks a real number, as in R2180.

There are 45 word signs, written as two or three letters or as a number above 40: *und*, *Ihr*, *sein*, *Mayestät*, *Churfürst*, *Chur*, *Trier*, *Brandenburg*, *Cron*, *Spanien*, *General*, *Niederland*, the verb stems *werd*, *woll*, *soll*, *hab*, *lass*, and others. **All of them are read from context.** `key.tsv` lists each with the phrase it rests on. Two were already guessed in the R2180 paper (the sign for the Emperor and the sign for Spain) and are confirmed here by many more places. The least sure are the signs I read as *aus* and *wenig*.

## 3. Why the key was not recognised before

My own notes on these two records said for two days that the R2180 key did not fit. That was a transcription error. This hand dots its figure 1, writes 2 like z and 7 like y, and ends many figures in a loop that looks like an o. Read by shape, "15" becomes "is", "17" becomes "ij", and "17" with a loop becomes "170", so the commonest signs fall outside the key. The test that settled it was one line of f. 60r: the groups *ob 11 33 m4 68* give, with the R2180 key, "in anno 68".

## 4. What the texts say

The full reading is in `reading_R2183.txt` and `reading_R2184.txt`. In short:

**R2184, the accession treaty.** It opens "Zu wissen: Als die May. und Ihre Churfürstl. Durchl. zu Brandenburg ... sich darauf unterm dato Berlin den 15 Junii jetzlauffenden Jahrs enger untereinander zu verbinden". A Latin part follows. It gives only the opening of the first article, then says that the articles of the Berlin treaty are those sent to the envoy with the Emperor's dispatch of 13 July, which "ob brevitatem temporis modo non ... potuerunt in cifra poni" and can be supplied from that copy; then the last secret article ("curet [Elector] ut Serenissimus [Rex] Daniae, Domus ..., Hassica Cassellena aliique huic foederi proxime accedant") and the closing formula, "Actum Berlini" in June 1672. The German text resumes: the Emperor and Brandenburg invited the Elector of Trier to accede; he named "Wolff Friderich Freiherr von Leyen und Anthon Sohler" to treat with "Herren Freiherr de Goesse". Trier enters the alliance as if it had been a party from the start and promises "2 tausend Man zu Fues und ... vier hundert Pferdt". In the field they stand under the Emperor's generals but keep their own officers' jurisdiction, and their commander has a vote in the council of war. Trier is also willing to enter the treaty "unterm 22 7bris negsthin zu [Braunschweig] geschlossen". Ratification within six weeks. "So geschehen zu Ehrenbreitstein den 31 10bris 72. Johan Freiherr von Goesse, Wolff Friderich Freiherr von Leyen, Anthon Sohler." Docket: "Chur Trier Accessions Tractat zu dem Foedere zwischen Ihrer May. und Chur Brandenburg".

**R2183, the second side agreement.** Heading: "Anderter Nebenrecess zwischen Ihrer May. und Chur Trier vom 31 10ber 72". In 1668 the Elector made a treaty with the royal Governor-General of the Spanish Netherlands, by which Spain was to give and keep two thousand men for the safety of the city and see of Trier in return for free "Pass [und] Repass"; Spain never ratified it. The Emperor has now promised these two thousand men and their upkeep, and will press Spain to ratify, or to pay the recruiting and upkeep money. If the Emperor wants the Elector to recruit the men, he pays ten Reichsthaler a head. Spain is to be asked to help Trier if it is attacked because of the alliance, and to keep a strong garrison in the city of "Lutzemburg" for quick relief. The Emperor's plenipotentiary pleaded "defectum mandati" and would not bind the Emperor to monthly subsidies of six thousand Reichsthaler. The Elector trusts that the States General and Brandenburg will give subsidies and wants them promised and paid in the Emperor's name; if they are not paid, he is released from his obligations. One thousand Reichsthaler a month of the subsidies goes to the army bread of the two imperial units. The consent of the cathedral chapter of Trier is to be brought if the Emperor asks. Same place, date and signatures.

## 5. Why the reading can be trusted, and how far

- The regular part of the key was fixed before these records were opened. Nothing in it was fitted to them, and a table this regular cannot be bent.
- The text is continuous chancery German and Latin for sixteen pages, with the formulas of a treaty in their places.
- The two records name the same place, day and signatories, and each refers to the other's subject.
- Outside facts agree. The Neue Deutsche Biographie gives 31 December 1672 as the day Kur-Trier's accession was signed. A defensive alliance of the Emperor, Denmark, Brandenburg, Brunswick and Hesse-Kassel was concluded at Brunswick on 12/22 September 1672, which is the "22 7bris" of f. 66r and supports the reading of the place sign.

## 6. What was checked and what is open

`check.py` recounts these numbers: 16 pages, 492 lines (dockets and one catchword included), 6,344 signs of 196 kinds; 6,269 take a value; 75 do not; 100 are marked doubtful.

- Of the 75 signs without a value, 42 are the marks 19, 20, 30, 39 and 40, which stand at the ends of paragraphs and after the signatures (R2180 has "19 20 39" in the same place). They look like stops or fillers. I have not read them.
- Only f. 60r was transcribed twice. On the other pages the pairs 1 and i, f and long s, the *ch* sign and the *ss* sign can be confused at the scale I used. The readings mark 30 words as doubtful and 59 places as not read.
- Seven labels were changed after the first pass, two after a second look at the image and five from the sense alone (`corrections.tsv`).
- Not read: the name of the Spanish governor of 1668 on f. 60r (two signs); an abbreviation written "r e r" after "kayserl:", perhaps for regiments; a damaged run of five signs on f. 66r; a few single signs.
- The day of the Berlin treaty is written 15 June on f. 64r and, as I read it, 25 June on f. 67r. Both figures need a second look.
- The two Trier names are given as the cipher spells them. I have not identified the men.

## 7. Earlier work

Searched on 23 December 2026: the CypherSolver repository (catalogues, targets, research files, issues and pull requests), Zenodo and the open web, for the two record numbers. Nothing was found on these records. The key is from my own paper on R2180.

**Not new:** that Kur-Trier acceded to the Emperor's alliance at Ehrenbreitstein on 31 December 1672.
**New, as far as checked:** the identification of R2183 and R2184; the proof that the R2180 key was a working chancery cipher used for German and Latin as well as Italian; the twelve new signs and the word signs; the text of both cipher copies.
**Not claimed:** that the text of the treaty or of its side agreement is unpublished. I have not seen Mörner (1867), Bittner (1903), Dumont, or the originals in Vienna, Koblenz and Berlin. Why cipher copies of a signed treaty lie in the key box, and to whom they were sent, I do not know; the Latin note about the dispatch of 13 July points to an envoy who already had the Berlin articles in clear.

## 8. Data

The data file holds the transcription, the key, the decoder and its output, the two readings, the list of corrections and `check.py` with its output. No images are reproduced; the page images are in the DECODE database under R2183 and R2184.

## References

- Bittner, L. (1903). *Chronologisches Verzeichnis der österreichischen Staatsverträge*, I. Vienna. Not seen.
- Megyesi, B., et al. (2020). Decryption of historical manuscripts: the DECRYPT project. *Cryptologia* 44(6). The DECODE database: de-crypt.org.
- Mörner, T. von (1867). *Kurbrandenburgs Staatsverträge von 1601 bis 1700*. Berlin. Not seen.
- *Neue Deutsche Biographie*, article "Karl Kaspar von der Leyen" (online edition), for the date of the accession.
- Prizmic, M. V. (2026). Two syllable ciphers from the Vienna key box: the Duke of York to Sir Bernard Gascoigne (1672) and two notes on the Truce of Regensburg (1684). Zenodo. https://doi.org/10.5281/zenodo.25113297


## Appendix A. Reading of R2183 (the second side agreement)

Spelling as the cipher gives it, with ue, oe, ae for the umlauts the cipher does not mark; word division, capitals and punctuation are mine. [ ] = my expansion or letters the sense wants; \{ \} = sign not read; (?) = doubtful word; R[..]er = the abbreviation written "r e r".

[f. 60r] \{39\} Anderter Nebenrecess zwischen Ihrer May. und Chur Trier vom 31 10ber 72.

Nachdem Ihre Churfuerstl: Gnad: zu Trier in anno 68 mit domaligem koeniglichen General Gubernatorn der Spanien Niederlanden, Senor \{..\} \{73\}, sicher Tractat dahin aufgerichtet, dass die Cron Spanien an seine Churfuerstl: Gnad: zu Versicherung dero Stadt und Stift Trier, gegen den bewilligten freyen Pass [und] Repass und sonsten, 2 tausend Man hergeben und unterhalten soll, sothaner Tractat aber biss dahe[ro] von der Cron Spanien nicht ratificirt, unterdessen aber Ihre May. vermoeg eines unter heutigem dato zwischen Ihro und Chur Brandenburg eins, sodan seiner \{6\} Churfuerstl: Gnad: zu Trier andern Thails bethedigten Nebenrecess zugesagt und versprochen, dass sie zu Befuerderung dess gemainen Interesse an seine Churfuerstl: Gnad: diese 2 tausend Man und darfuer den noetigen Unterhalt hergeben wollen; als kommen und lassen seine Churfuerstl: Gnad: wol geschehen, dass, wan Ihre May. durch dero hoechst vermoegende Officia die Cron Spanien zu Genehmbhaltung und Ratification obgemelten Tractats, mithin zu Hergebung dieser 2 tausend Man [f. 60v] oder denen darzu ausgeworffener Werb- und Unterhaltsgelder zum Thail oder zumahl werden disponiren koennen, warzu Ihre Churfuerstl: Gnad: dass Ihrige auch bestens Fleiss thuen und mit Ihrer May. hieraus correspondiren werden, welches(?) Ihrer May. zu gutem kommen und anheimb gelassen, dieselbe auch Ihrergestalt dess Lasts, so sie dissfals ueber sich genohmben, nach Moeglichkeit ueberhoben(?) werden. Da aber einige \{..\} Manschaft in die Stadt Trier verlegt werden solte, wollen Ihre May. bey der Cron Spanien daran sein, dass zwischen deroselben und den kayserl: R[..]ern mit Zahlung dess monatlichen Soldts und Verplegung eine Gleichheit observirt, sodan mit denen dess Commando\{..\}lichten und uebrigen halber also gehalten werd, wie es in dem Nebenrecess [we]gen der kayserl: R[..]er verglichen worden.

Im Fal die Ratification dess Tractats mit Spanien und die [f. 63r] darin bedungene \{ff\} Hilf, wie oben erwehnet, erfolget und Ihrer May. abgestattet werden solte, behalten sich Ihre Churfuerstl: Gnad: bevor, dass die Ihrer May. in dem Nebenrecess zu Behuef und [der] (?) Zahlung obgemelter 2 [tausend] Man reservirte Halbscheidt der ausser Lands von der Trierischen Garnison einbringender Contributionen seine Churfuerstl: Gnad: in eum casum, wie von dem Ueberrest dieser Halbscheidt in dem Nebenrecess gemeldet und verglichen worden, gelassen werden soll. Solten auch Ihre May. verlangen und belieben, dass von vorobgemelte 2 tausend Man, zu deren Hergeb- und Ueberlassung sie sich verbunden, Ihre Churfuerstl: Gnad: ainige anwerben(?) koenten, welchen Fals sollen Ihrer Churfuerstl: Gnad: auf jeden Kopf 10 Reichsthaler zugethan werden, jedoch dass in Zeiten(?) hierzu die Resolution genohmen und kundge[f. 63v]macht werd, und zu der Werbung noetig und schleunigen Anstalt machen zu koennen; indessen auch, und biss diese zusamben gebracht, werden Ihre May. gleichwol die 2 [tausend] Man hergeben.

Wobey dan allerhoechstgedachte Ihre May. gleichfals uebernehmen, bey der Cron Spanien all nachtrueckliche Officia anzuwenden, auf den unverhofften Fal obgemelte Stadt und Stift Trier occasione dieser Bundnus oder aus ainiger gegen seine Churfuerstl: Gnad: gefasster Jalosie von ainiger widriger Parthey solte angegriffen werden, dass alsdan die Cron Spanien dem Ertzstift Trier, gleich Ihre May. und dero Confoederirte auch zu thun uebernohmen, kraeftiglich assistiren, zu dem Ende auch in der Stadt Lutzemburg eine starcke und ansehenliche Garnison halten, waraus auf'm Nothfal ein sleu[f. 61r]niger Succurs zu haben(?) und in die Stadt Trier hineingeworffen werden koente, weniger nicht Ihrem \{bb\}n General der [..]en Niederlanden Ihre nachtrueckliche \{..\}ssistenz zu allen Zeiten zu bewircken(?) anbefehlen moegten.

Ob auch allerhoechstgedachte Ihre May. in gemeltem Nebenrecess gegen Ihre Churfuerstl: Gnad: ueber obgedachte 2 tau[send Ma]n und deren Unterhalt zu Hergebung ainiger monatlicher Subsidien ad 6 tause[n]d Reichstaler sich verbunden, dero kayserl: Herr Bevol[l]maechtigter aber defectum mandati et \{..\}is vorgekehrt und darum ein solcher Obligation oder Zusag nahmens Ihrer May. nicht einwilligen zu koennen sich bedingen, so haben(?) dannoch zu deroselben seine Churfuerstl: Gnad: dass gutes Vertraun, und nicht \{all\}, sowol die General Staaden der verainigten Niederlanden als auch Ihre Churfuerstl: Durchl: zu Brandenburg ainige Subsidien an Ihre Churfuerstl: Gnad: zu geben sich alberait veranlasst; sie aber umb [f. 61v] verschidener erheblicher Ursachen willen verlangen, dass dieselbe unter Ihrer May. Nahmen und aus deren Handen und aus deroselben respective versprochen und abgefuehrt werden. Ihre May. werden zu \{..\}len ainig Bedencken nicht machen, nicht nur bey obberuertem Ihrerseit gethanen Versprechen der Subsidien und also bey obgedachten Nebenrecess allerdings befuerdert zu lassen, sondern dadurch Ihrer May. hoechstgueltige Interposition bey hochgedachten General Staaden vor seine Churfuerstl: Gnad: ein mehrers an Subsidien koente \{..\} gewircket und abgefordert werden, deroselben welches ebenmessig zu gutem gedeyen zu lassen.

Solte aber ueber Verh[off]en(?) von \{..\}gedachten Herren General Staaden oder Ihrer Churfuerstl: Durchl: zu Brandenburg mit Abfuehrung der monatlicher Subsidien nicht beygehalten werden, muessen seine Churfuerstl: Gnad: alsdan zuvorn geschehen lassen, dass Ihre May. dieses Ihr [f. 62r] eventualiter gethanen Versprechens quoad(?) subsidia erlassen seyen; hingegen wollen seine Churfuerstl: Gnad: welchen Fals auch an diejenige Obligationes, warzu seine durch obgemelten Nebenrecess pflichtbar gemacht, ebenmessig nicht gehalten sein. Da entgagen diese Subsidia versprochenermassen abgefuehrt werden solten, haben Ihre Churfuerstl: Gnad: nachzugeben(?), dass wegen dess Commissbrodts vor die 2 kayserl: R[..]er, welches, unangesehen der kayserl: Herr Bevolmaechtigter beharlich darauf bestanden, Ihre Churfuerstl: Gnad: ueber sich zu nehmen Bedenckens getragen, von gemelten Subsidien monatlich ein tause[n]d Reichstaler genohmen und zu Verschaffung sotanen Commisbrodts verwendet werden sollen(?).

Zu dessen Urkund haben unter(?) hoechstgedachter Ihrer May. und Churfuerstl: Gnad: hierzu Bevolmaechtigte diesen zweyten Nebenrecess kraft habenden Gewalte[s] aigenhandig unter[f. 62v]schrieben, versigelt und gegeneinander ausgewexelt, auch versprochen, Ihrer aller- und gnedigsten Herren Principalen Ratificationes innerhalb 6 Wochen a dato dieses, weniger auch nicht Chur-Trierischer seiten, wans vorderist von Ihrer May. verlangt und noetig befunden werden solte, von einem hochwuerdigen Dombcapitel zu Trier den Consens hierueber beyzubringen. So geschehen zu Ehrenbreitstein den 31 Decembris 72.
= Johan(?) von Goessen = Wolff Friderich \{..\} von Leyen(?) = Anthon Sohlern. \{20\} \{19\} \{39\} \{20\}

[Docket, f. 62v:] Anderter Nebenrecess zwischen [struck: Chur Trier und] Ihr May. und Chur Trier.

## Appendix B. Reading of R2184 (the accession treaty)

[f. 64r] Zu wissen: Als die May. und Ihre Churfuerstl: Durchl: zu Brandenburg reiflich(?) bey sich erwogen und betrachtet, in wass Gefahr bey gegenwertigen geschwinden Leuften dass Heilig Roemisch Reich, geliebtes Vatterland Teutscher Nation, gerathen, dahero zu deren bestmoeglichster Abwendung, und umb ver\{..\}rn, daraus zu besorgen stehenden Unheil vorzukommen, sich bemuessiget und noetig befunden, die vor diesem zwischen ihnen aufgerichtete Foedera zu ernewern, nach gegenwertigen Zeiten einzurichten und sich darauf unterm dato Berlin den 15 Junii jetzlauffenden Jahrs enger untereinander zu verbinden, und [zwar] (?) einzig und allein zu dem Zweck und Ande, wie der Articulus tertius sotanen domalen aufgerichteten Foederis mit mehrerm besagt und darinnen erwehnet, welches, wie auch die Articuli secreti, im uebrigen volgenden Inhalts seindt. \{19\} \{39\} \{20\}

[f. 64v] Primo. Maneat(?) constans \{..\} et inviolabilis inter utramque partem amicitiae nexus, alter alterius commoda \{..\} et caetera \{..\}.

Vi articuli Tractats inter May. et Chur Brandenburg conclusi, prout et secreti hic inserti sunt, ydem qui missi fuerunt excel[..] \{..\} Domino Legato cum expeditione suae May. de dato 13 Julii anno proxime elapso, qui ob brevitatem temporis modo non [..] potuerunt in cifra poni et facile erunt ex dicto transmisso exemplari huc referre.

Ultimus articulus secretus est talis, qui hic insertus est. Octavo: curet Churfuerst, ut Serenis[si]mus Koenig Daniae, Domus \{..\}, Hassica Cassellena aliique huic foederi proxime accedant.

Conclusa fuerunt haec omnia inter praememoratos suae May. et Serenitatis suae Electoralis plenipotentiarios vigore facultatis ac mandatorum a suis principalibus ipsis concessorum et reciproce commutatorum, sub ratificatione suae May. et Serenitatis Ele[f. 67r]ctoralis, quas utriusque partis plenipotentiarii intra spatium quinque hebdomadarum a data hujus computandarum extradendas(?) et commutandas promittunt. In quorum fidem praesens hoc instrumentum a praenominatis dominis plenipotentiariis subsignatum et sigillis munitum est. Actum Berlini 25(?) Junii \{40\} 72. \{20\} \{39\} \{20\} \{19\} \{40\}

Und dan hierueber allerhoechstgedachte Ihre May. nach Anlass vorinserirten Foederis Art. 9 Ihre Churfuerstl: Gnad: zu Trier, als die vorhin mit deroselben in der darin vermelter Provisional \{..\} stehen, wie auch Ihre Churfuerstl: Durchl: zu Brandenburg zu dessen Accession mit invitiren lassen, warzu dieselbe allen reiflichen Umbstenden nach sich umb so williger veranlasst, als weniger nicht sie Ihro jederzeit die gemaine Reichs(?) Wolfarth und dessen so theur erhaltene Friedens Con[f. 67v]servation mit angelegen sein lassen, und je harter alberaits sie und Ihr Ertzstift gantz ohn verschuldeter Dingen von gegenwertigen Kriegspressuren gegen beruerten Reichs(?) Frieden(?) getruckt worden, dahero auch zu dessen Soulagir[..] und Conservirung vor andern der Hilf und Assistentz wol vonnoethen: also haben hoechstgedachte Churfuerstl: Gnad: auf die von allerhoechstgedachter Ihrer May. und Churfuerstl: Durchl: zu Brandenburg hierueber anhero beschehene Abordnung des (Titul) Herren Freiherr de Goesse mit demselben, kraft darzu habenden und in originali uebergebenen Gewalts, durch dero gleichmessige bevolmaechtigte Deputirte (Titul) Herren Wolff Friderich Freiherr von Leyen und Anthon Sohler, kraft gleichfals beygebracht und extradirter Volmachten, hieraus tractiren und conferiren lassen; selbige sich au[f. 65r]ch mit [Ihr]e May. ander(?) folgendergestalt verainiget und verglichen. \{20\} \{39\}

Erstlich, dass seine Churfuerstl: Gnad: zu Trier vor sich und Ihre Successoren am Ertzstift hiemit in obberuertes Foedus mit einzutretten und dasselb in seinem Begrif dergestalt in\{..\}halt dieses annehmen, als wan(?) sie von Anfang bey dessen Abhandlung wuercklich intervenirt und concurrirt hetten. \{20\} \{39\} \{19\}

Secundo, gleich dan sie all dassjenige praestiren wollen, wass Ihro vigore praedictorum articulorum foederis, in welches sie jetzt gemeltermassen mit eintretten, zu thuen oder zu lassen obliget. \{20\}

Hingegen auch drittens aller- und hoechstgemelte Ihre May. und Churfuerstl: Durchl: zu Brandenburg in sotanes Foedus seine Churfuerstl: Gnad: gleichmessig aufnehmen und versprechen, sowol vor sich und dero Successoren, als diejenige Beneficia geniessen zu lassen, welcher zu allerseite[f. 65v]n gegeneinander stipulirt und zugesagt worden. \{20\}

Dass Punctum aber belangend, womit seine Churfuerstl: Gnad: zu dieser Confoederation zu concurriren haben, sich dieselbe dahin erklert, dass sie 2 tausend Man zu Fues und 4 [struck: he..] vier hundert Pferdt halten und hergeben wollen. \{20\} \{19\}

Im Fal sonsten diese von Chur Trier zu obgemeltem Foedere eingewilligte Manschaft fuerter ins Feldt gehen und mit andern conjungirt stehen wurde, ist verglichen, dass selbige unter Ihrer May. hoher Generalitet Commando sein, und mit selbiger Ihrer Manschaft es gleich den kayserlichen gehalten werden soll, jedoch dass denjenigen Officiern, dessen Commando Ihre Churfuerstl: Gnad: diese R[..]er untergeben werden, die Jurisdiction ueber dieselbe nach Kriegs Brauch gelassen, selbiger auch, wan wass wichtiges vorfiele, darueber man General Kriegs Rat(?) halten wurde, jedes[f. 66r]mal mit darzu gezogen und ihme darbey sein Votum zu geben verstattet, sonsten es auch hiebey anderst nicht, dan mit andern Chur- und Fuersten, so diesem Foederi accediren moegten, gehalten werd. \{20\} \{19\}

\{all\} im uebrigen auch bey le[tz]erer(?) Erwehnung wegen dess unterm 22 7bris negsthin zu Braunschweig geschlossenen Foederis darfuer gehalten worden, dass es guet und dem gemainen Wesen vortraeglich sein wurde, wan Ihre Churfuerstl: Gnad: in selbige mit eintretten theten, sie auch sich willig darzu erkleret, welch Accession als \{..\}degestalt nicht nach \{.. five signs not read ..\}ter Bundnus, als mit sambtlichen zu thuen und Belieben deren darin stehender hoher Confoederirten bewircket werden sollen(?); als haben aller- und hoechstgedacht Ihre May. und Churfuerstl: Durchl: zu Brandenburg uebernohmen, bey Ihren uebrigen in besagtem Foedere begriffenen Bundsgnossen Ihre Officia dahin zu interponiren, dass von denen ueber sotane Chur-Trierische Accession der Consen[f. 66v]sus ehist beygebracht und darauf selbige mit seiner Churfuerstl: Gnad: abgehandlet werden moege.

Dessen zu Urkund und steter Festhaltung(?) haben allerseits kayserl: und Churfuerstl: hirzu specialiter bevolmaechtigte Herren Deputati diese Chur-Trierischen Accessions Recess aigenhandig unterschrieben und gesiglet, auch versprochen, innerhalb 6 Wochen Ihrer aller- und gnedigsten Herren Principalen und Committenten Ratification und Genehbhaltung beyzubringen. So geschehen zu Ehrenbreitstein den 31(?) 10bris \{20\} \{19\} 72. \{39\} \{30\} \{19\}
= Johan Freiherr von Goesse = Wolff Friderich Freiherr von Leyen = Anthon Sohler. \{20\} \{39\}

[Docket, f. 66v:] Chur Trier Accessions Tractat zu dem Foedere zwischen Ihrer May. und Chur Brandenburg. \{20\} \{39\}
