---
title: "\"Momentan keine Aussichten auf Brandlers Freilassung\": the Berlin SWET cipher radiogram no. 291 of 23 April 1921, the last part of a message signed Thomas, read from two receptions with a known column order (CAW-WBH I.301.8.660/4, p. 34; NARA M316-042-0247)"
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

On 23 April 1921 the Soviet mission in Berlin sent a cipher radiogram numbered 291, addressed "Tschitscherin Moskau". Two receptions survive:

- a Polish one (Central Military Archive, Warsaw, CAW-WBH I.301.8.660, part 4, PDF p. 34), which has lost nine groups near the start;
- an American one (US High Commission, Constantinople; NARA RG 59, microfilm M316, frame 042-0247), which has them.

It is a SWET radiogram in German. SWET uses a fixed two-digit substitution table, then a columnar transposition whose order is named by indicator digits hidden in the text. Both parts are known from others' work: the table is CypherSolver's `swet1921_latin`, and Order 059 is in CypherSolver's bank of SWET orders. The indicators of no. 291 name Order 059 at both ends, with 816 digits. Read in the Russian SWET table, as was tried before, the message gives nothing. It is German.

Collated by fixed rules, **77 of 85 words are exact (90.6%)**. Two of them rest on table values proposed here (62 = *fi*, 93 = *x*); without these the share is 75 of 85 (88.2%). Eight words need a repair of one cipher pair. None of 999 random column orders, and none of 999 shuffled versions of the message, comes near the real score.

The text opens "Prod. [nr.] dw[a] dewiat nol": it continues no. 290, which CypherSolver has read. It finishes a protest against the KPD Zentrale's "party-wrecking" measures at a time when "the white justice of the special courts" takes the party's best people and the official Wolff telegraph bureau calls "their arrested chairman" foreign riff-raff. It then reports "for the moment no prospect of Brandler's release", asks when "Felix" can leave, urges the addressee's presence "here", announces that material is on its way, and is signed **Thomas**.

To my knowledge this message has not been read or printed before. The limits of that check are given in section 2.

# 1. The copies

**P, Polish** (CAW-WBH I.301.8.660, part 4, PDF p. 34). A Toruń reception form, "z poz do msp, odebrano 26.4", sheet marked (3). Heading "berlin 360 197 25 2,30 pm – tschitscherin moskau – funkspruch nr 291 vom 23 april 1921". Handwritten. After the cipher it has, in clear, "stop prosim srotschno otwietit naschi nomera 258 259 260 stop kopp ar" ("please answer our numbers 258, 259, 260 urgently"). The group readings follow D. Oranchak's transcription, checked against the scan. P has no counter 00025, and its counter 00050 stands after only 40 body groups: nine groups are missing in the first block.

**A, American** (NARA RG 59, Central Decimal File 861.00, M316, frame 042-0247). Typed, dated "April 26th 1921 10 20 P.M., From Berlin to Moscow", headed "Tschitscherin Moskau. Funkspruch Nummer 291 vom 23 April 1921", with the same clear request and "Kopp". It has the nine groups P lacks, after 34490: 22242 85521 76334 76943 26641 61927 83295 05982 57998. Its first counter is typed 00050 where 00025 belongs.

**Framing.** The opener (79153) is set aside, and it counts in the first block of 25. The counters are removed. Both copies write 54107 twice; the counter spacing shows that one is a repeat. Where P has one group, 50195, A types two, 50095 55195; again the spacing allows one. That leaves **168 body groups**, the last being 10000. By the published SWET routine, the third digits of body groups 1–10 and the two groups before the last give the indicators. They read **059 / 816** at the start and **816 / 059** at the end. So the plaintext has 816 digits, the last four of the 820 are fill, and the order is 059 (width 23).

No image is reproduced here.

# 2. Earlier work

- **The table.** CypherSolver's `targets/swet1921_latin` holds the frozen German/French SWET table (`key.tsv`). It shares indicators and transposition with the Russian SWET table recovered by Craig Vander Galien (`targets/swet1921`), and it reads 15 German and French dispatches.
  - The same folder's `extended_key.tsv` gives values for three pairs that `key.tsv` leaves open: 27 = *ph*, 30 = *im*, 75 = *su*. No. 291 uses all three, in "telegraphische", "telegraphisch", "beschimpft" and "Freilassung", and so confirms them independently.
- **The order.** Order 059 (width 23) is in CypherSolver's `targets/swet1921/pool.tsv` (source label M42-0869_02). CypherSolver reads Berlin nos. 181 and 382 with it, and D. Oranchak reads no. 219 (catalogue 9087). I took it from there unchanged.
- **This message.** The CypherSolver catalogue lists it as no. 9076, "open". Oranchak's survey of the open SWET entries lists 9076 as "not read", with a trial of a fresh 34-column order in the Russian table.
  - On 27 December 2026, 03:48–03:55 UTC, I found no reading of it in CypherSolver (commit 9f1629461) or its issues and pull requests (searches for 9076, 291, 290, Thomas, Brandler, Levi). Nor did I find one in Oranchak's repository (commit dbacf13), the AI Decipherment Register, Zenodo or the other repositories working on this material.
  - CypherSolver's `swet1921_latin/texts/291` is a different message: the Moscow→Berlin no. 291 of 29 July 1921, in French.
  - The preceding parts are read: CypherSolver's `swet1921_latin/texts/289` and `texts/290` (Berlin, 23 April 1921). No. 290 discusses Levi's pamphlet *Unser Weg. Wider den Putschismus* and the Zentrale's disciplinary measures against comrades who approved it. It ends "Prod sled". CypherSolver notes a partial press parallel for 290 in *Vorwärts* of 22 April 1921.
- **Print.** Web searches for phrases of the decoded text found no printed version. The 1921 party press (*Die Rote Fahne*, *Freiheit*, Levi's circle) and the Comintern files in RGASPI, Moscow, were **not searched** for a clear copy of the protest.

# 3. Decoding and collation

**Decoding** needs no search. With the table and Order 059 fixed, the 816 digits are written into 23 columns in the order the indicator names, read row by row in pairs, and looked up. That is CypherSolver's procedure.

**Collation.** The two body lists are aligned. The nine A-only groups are taken from A. The rules, all applied by `check.py`, are:

1. The doubled 54107 counts once, and A's 50095 55195 counts as P's one group 50195 (counter spacing).
2. Where one copy has an illegible digit, take the other. That decides 6 points.
3. Where both copies are legible and differ (6 points), take the combination of readings with the best German score.
   - The result takes P at body group 90 (99628) and A at 4, 40, 52, 95 and 150.
   - At group 40, P's 06132 would make "verurteilen" literal, where A's 06632 gives "gerurteilen". The rule keeps A, and the word is counted as a repair.

**Table values proposed here.** Two pairs have no value in CypherSolver's table, and each occurs once in no. 291 where the sense requires a value:

- **62 = *fi***, in "of[fi]ziöse" (the official Wolff bureau). In CypherSolver's reading of no. 723, the same pair stands in "in Sachen [?]nanzierung", which *fi* completes as "Finanzierung". Its only other occurrence in the read German/French texts is an unread name in no. 202 ("…arinko??ki").
- **93 = *x***, in "Feli[x]". In CypherSolver's reading of no. 202, the same pair stands in "…wie Feli[?] bericht…", which *x* completes the same way.

**Score.** The collated text scores **1.118** on the German four-letter measure of `check.py` with CypherSolver's table alone, and **1.149** with the five added values.

# 4. The text

As decoded (`reading_literal.txt`), with the stops of the cipher shown as full stops:

| `prod.dwmidewiatnol.undihresprengunganstrebtinwelcherdieweissejust`
| `izderausnahmegerichtemitgrausamenfangarmenderparteiihrebestenraub`
| `tunddasoffizioesewolfftelegraphenbueroihrenverhaftetenvorsitzende`
| `nalsauslaendischesgesindelbeschimpft.wirgerurteilendasparteizerru`
| `tendevorgehenderzentraledasdiekraftderrevolutionaerenvorhutzerset`
| `ztunderhebengegendsselbedenschaerfstenprotest.momentankeineaussic`
| `htenauffrandlersfreilassung.bittetelegraphischemitteilungwanfelix`
| `koenenabreisen.halteihreanwesenheithierdringendnotwendig.gleichzi`
| `tiggehtaneuchmaterialab.empfangtelegraphischbestaetigen.thomas`

Read. Word division, capitals and punctuation are editorial; [x] marks a letter restored by a one-pair repair or a letter missing from the text as sent:

> Prod. dw[a] dewiat nol. … und ihre Sprengung anstrebt, in welcher die weiße Justiz der Ausnahmegerichte mit grausamen Fangarmen der Partei ihre Besten raubt und das offiziöse Wolff-Telegraphenbüro ihren verhafteten Vorsitzenden als ausländisches Gesindel beschimpft. Wir [v]erurteilen das parteizerr[ü]ttende Vorgehen der Zentrale, das die Kraft der revolutionären Vorhut zersetzt, und erheben gegen d[a]sselbe den schärfsten Protest. Momentan keine Aussichten auf [B]randlers Freilassung. Bitte telegraphische Mitteilung, wan[n] Felix kö[n]nen abreisen. Halte Ihre Anwesenheit hier dringend notwendig. Gleichz[e]itig geht an euch Material ab. Empfang telegraphisch bestätigen. Thomas.

> "Continuation [of no.] 290. … and seeks its break-up, at a time when the white justice of the special courts robs the party of its best people with cruel tentacles and the official Wolff telegraph bureau abuses their arrested chairman as foreign riff-raff. We condemn the party-wrecking conduct of the Zentrale, which undermines the strength of the revolutionary vanguard, and raise the sharpest protest against it. For the moment no prospect of Brandler's release. Please inform [us] by telegraph when Felix can leave. I consider your presence here urgently necessary. At the same time material is going off to you. Confirm receipt by telegraph. Thomas."

**Count** (`words.tsv`): 85 words.

- **77 are literal (90.6%).** Two of them, "offiziöse" and "Felix", rest on the proposed values 62 and 93. Without them the share is 75 (88.2%).
- **8 need a repair of one cipher pair**: dw[a], [v]erurteilen, parteizerr[ü]ttende, d[a]sselbe, [B]randlers, wan[n], kö[n]nen, gleichz[e]itig.
  - "dwmi" and "Frandlers" come from groups that both copies read the same way.
  - Five words each lack one letter. They look like slips in the text as sent, not in the reception.

**Notes.**

- "Prod. dwa dewiat nol" is Russian in Latin letters, *prodolzhenie* [no.] 2-9-0, "continuation of 290". No. 290 opens in the same way, "Prod nmr dwa wosem dewjat" (289). The German text runs on from 290's last sentence, "…in welcher der Block von […] gemeinsam die Partei berennt", so the subject of "ihre Sprengung anstrebt" is that bloc.
- **"Ihr verhafteter Vorsitzender".** This is most likely Heinrich Brandler, chairman of the KPD since February 1921 and arrested after the March Action. He is named in the next sentence. Brandler was born in Bohemia, which would explain "ausländisches Gesindel". The identification is mine.
- **"Thomas".** In 1921 this was the cover name of the Comintern's West European Secretariat in Berlin, headed by Jakob Reich. The identification is mine; the cipher gives only the name. "Felix" is not identified. The protest ("Wir verurteilen …") is in the first person plural, like 290's account of "die Genossen". The request and the report on Brandler are Thomas's own.
- The message went out under Kopp's Berlin channel; Kopp's name stands only after the clear request.

# 5. Controls

All are recounted by `check.py`, with fixed random seeds.

- **Random orders.** On the collated text, none of 999 random 23-column orders reaches 1.149. The best is −0.476.
- **Shuffled bodies.** With Order 059 fixed, none of 999 shuffled versions of the collated body reaches it. The best is −0.568.
- **Freedom of the collation.** Six points were chosen by score. So the test is repeated on 99 shuffled bodies in which those six points may take whichever reading scores better. The best is −0.635.

# 6. Limits

- One reader transcribed copy A. Copy P follows Oranchak's transcription, checked against the scan by the same reader. There is no blind second transcription of A.
- The two table values 62 and 93 are proposals, each resting on one occurrence here and one in another message. The count is given both with and without them.
- The table and the column order are other people's work. What is new here is the reading of this message, from the American reception and the German table.
- Party archives and the 1921 press were not searched for a clear copy.

# 7. Data

The data file holds:

- the two transcriptions and the collated text;
- the key (order, length, fill, sources, proposed values);
- the decoded text and the word list;
- `check.py`, which recounts every number above from a clone of CypherSolver, and its output.

# References

- CypherSolver, D. Bourdeau and contributors: `targets/swet1921_latin` (key.tsv, extended_key.tsv, texts 202, 289, 290, 723), `targets/swet1921` (pool.tsv, decimal.txt; table by C. Vander Galien). <https://github.com/dbourdeau/cyphersolver>, commit 9f1629461.
- D. Oranchak, *misc-crypto-mysteries*, `cyphersolver-6254-radiogram/swet_open` (transcripts/9076.txt; results/summary.tsv), commit dbacf13. <https://github.com/doranchak/misc-crypto-mysteries>
- Central Military Archive, Warsaw (CAW-WBH), I.301.8.660, part 4, PDF p. 34.
- U.S. National Archives, RG 59, Records of the Department of State relating to internal affairs of Russia and the Soviet Union, 1910–29 (M316), frame 042-0247.
