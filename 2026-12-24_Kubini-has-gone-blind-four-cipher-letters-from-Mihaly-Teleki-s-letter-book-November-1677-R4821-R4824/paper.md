---
title: "\"Kubini has gone blind\": four cipher letters from Mihály Teleki's letter book, November 1677 (nos. 221, 236, 242 and 258; DECODE R4821, R4822, R4823 and R4824)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 24 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

Four Hungarian letters of November 1677 in the letter book of Mihály Teleki have passages in number cipher: no. 221 (addressee not seen), no. 236 to Farkas Bethlen, and nos. 242 and 258 to Pál Vesselényi. I have found none of them in print. This paper gives their two keys and reads them: 1,238 numbers, of which 1,174 are letters and 64 are codes for names or words.

Three of the letters share one key ("key V"). It gives the Porte's answer to the Hungarian exiles (wait until spring; quarters round Temesvár, Jenő, Gyula, Várad and Eger), the replacement of the exiles' blind agent Kubini at the Porte by Bessenyei, Teleki's refusal to give guns and his offer of powder and shot, and his five reasons against a settlement with ⟨99⟩. The letter to Bethlen has another key ("key F"), solved here from its 130 numbers alone.

**The letters that stand in words that are read:** no. 221, 405 of 424 (95.5%); no. 242, 18 of 18; no. 258, 555 of 616 (90.1%); no. 236, 103 of 116 (88.8%), or 108 (93.1%) with one word that is only probable. Printed letters of the same weeks confirm key V from outside: one of them tells the story of Kubini and Bessenyei in nearly the same words.

**Nos. 221 and 258 carry a partial decipherment in pencil on the leaf by an unknown modern hand. Key V is therefore not a first break; no. 236, which has no pencil, is.** One reader; no second reader has checked the numbers or the text.

# 1. The documents

**Cluj, archive of the Transylvanian Reformed Church District, Pokoly-Nagy collection G2 506**, called in the edition the letter book of Kővárhosszúfalu: contemporary copies of Teleki's outgoing letters. DECODE has photographs of the pages with cipher. No image is reproduced here or in the data files.

| no. | DECODE | addressee | date | key | cipher lines | numbers | letters | codes |
|----|--------|----------------|--------------|----|------|--------|-------|------|
| 221 | R4821 | not on the photographs | about 5 Nov. 1677 | V | 28 | 440 | 424 | 16 |
| 236 | R4822 | Farkas Bethlen | 12 Nov. 1677 | F | 8 | 130 | 116 | 14 |
| 242 | R4823 | Pál Vesselényi | 15 Nov. 1677 | V | 2 | 20 | 18 | 2 |
| 258 | R4824 | Pál Vesselényi | 17 Nov. 1677 | V | 55 | 648 | 616 | 32 |

The date of no. 221 is that of the clear text above it. Two more cipher letters of the month, nos. 273 and 274, are read in a companion paper (Prizmic 2026b).

Numbers are lost in the gutter or under stains at 6 places in no. 236 and 6 in no. 258; they are not in the counts. In this hand 4 often looks like 9, and the copyist mixes up 11 and 13, 25 and 28.

# 2. Earlier work

Searched on 24 December 2026, before the reading and again at 21:46 UTC before this paper was written.

- **The edition.** S. Gergely's *Teleki Mihály levelezése* VII (1916) prints many of the letter book's letters of these weeks, but no letter of Teleki to Vesselényi or Farkas Bethlen in November 1677, and none of these four. Key phrases were also searched in the text of vol. VIII. The clear parts of the four letters were not compared with the edition line by line.
- **Studies.** B. Láng (2015) and G. Hegedüs (2020) treat the letters of 1678. The literature was not searched exhaustively.
- **Other teams.** The CypherSolver repository (commit f363a9c61, 24 December 2026) lists these records as additions to its study of the 1678 letters, with no reading; no issue or pull request names them. J. Frąckiewicz's repository and Zenodo have nothing on them.
- **The leaves.** A modern pencil hand wrote plain letters over the numbers on about 11 of the 28 cipher lines of no. 221 and about 8 of the 55 of no. 258. Whoever it was had key V. No pencil was seen on nos. 236 and 242.

Neither key is one of the five of Teleki's letters of January to March 1678 (Prizmic 2026a).

# 3. The keys

| | a | b | c | cs | d | e | f | g | gy | h | i | j | k | l | ly | m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **V** | 20 | 1 | 2 | 3 | 4 | 10 | 5 | 6 | 7 | 8 | 30 | 32 | 9 | 11 | 12 | 100 |
| **F** | 500 | 10 | | | 13 | 100 | | 15 | 16 | 18 | 200 | 6 | 19 | 20 | | 22 |

| | n | ny | o | ö | p | r | s | sz | t | ty | u | ü | v | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **V** | 13 | 14 | 40 | 56 | 15 | 17 | 18 | 19 | 21 | 22 | 50 | 27 | 28 | 25 |
| **F** | 23 | 24 | 300 | | | 27 | 28 | 29 | 30 | | | 8 | 5 | 33 |

**Key V.** The pencil letters on nos. 221 and 258 give a good part of it, and the words of no. 221 the rest. It read no. 242 and the unglossed lines of no. 258 without change.

**Key F.** Solved by simulated annealing against a four-letter model of Hungarian on no. 236 alone, with no pencil and no outside help. At a low penalty for repeated letters it collapsed into runs of *e*; with a higher penalty, and with every sharing-out of the vowels among 100, 200, 300 and 500 tried in turn, one solution stood well ahead of the rest. The solver was not told the order of the numbers, yet **in the result the consonants from b 10 to z 33 rise in alphabetical order**. That, and the words, are the evidence for the key.

**Control.** Average log score of the reading under the model, against the best of 2,000 keys with the vowel values dealt out again among the vowel numbers and the consonant values among the consonant numbers (`control.py`): no. 221, -2.81 against -4.18; no. 236, -2.67 against -3.77; no. 258, -2.49 against -4.46. No. 242 is too short to test alone.

**Codes in key V, from context:** 302 the Porte; 109 the Hungarian exiles; 99 the other party to the peace with the Porte, the "Muscovite" of the printed letter quoted in section 4; 309 the prince; 107 French, 212 king; 81 László Székely, 59 probably the prince again; 106 perhaps money. The rest are open: 33, 35, 36, 54, 69, 70, 77, 89, 91, 101, 102, 103, 203, 204, 209, 211, 303, 304, 404. 91 is probably Boham (Prizmic 2026b). In key F the numbers 2, 12, 34, 38, 42, 46, 47, 50 and 101 and the signs aa, aaa, oo and ooo have no value.

# 4. Outside confirmation from printed letters

These sentences were read, or half read, before the printed letters were looked up.

1. **Kubini.** No. 221 has "ku . ini vakulván helyében Besenyei uram rendeltetet": *Ku[b]ini having gone blind, Mr Besenyei was appointed in his place*. Teleki to Absolon, 12 November 1677 (Gergely no. 400, p. 578): "Portán szegény Kubinyi uram megvakulván, az magyarok … sollicitálták, küldjenek mást helyében, denominálván Besenyei uramat." To Reverend on 15 November (no. 405, p. 588) he calls him "Dominus Cubini miser, coecus". My first pass had left the name as "kuini", unread; the printed letter explained it.
2. **The Porte's answer.** No. 221: "tavaszig várakozik ⟨109⟩, temesvári, jenei, gyulai, váradi, egri tartományokat rendelvén kvártélyul". Teleki to Absolon, 4 November (no. 391, p. 561): "Tavaszig várakozzanak … quartélyul Jenő, Gyula, Temesvár vidékjei rendeltettek."
3. **The Grand Vizier's message.** No. 221: "⟨81⟩-tul azt izente ⟨59⟩-nek … vagy … békélik ⟨302⟩ ⟨99⟩-val vagy nem, de tavasszal ⟨309⟩-t elbocsátja". The same printed letter: the vizier sent the prince word "Székely László uramtúl, hogy békéllik meg, vagy nem az muszkával, egyátaljában ő nagyságát az magyarok segítségére elbocsátja". This gives 81, 99, 302 and 309.
4. **The ratification.** No. 258 speaks of the great scruples caused by sending in the "rathabitio" without anyone's knowledge. On the same day, 17 November, Teleki wrote to Reverend that the prince did not know "in qua forma ratihabitionem expediverint Domini Hungari" (no. 409, p. 593).
5. **Names.** "Fajgyel" in no. 258 is the "Fajgel" of no. 400. "Turszai" is probably the "Turzai" whom Kapi, on 9 November, sees about to leave (no. 396) and whose departure Teleki mentions on 15 November (no. 404).

# 5. Texts

Word division, punctuation and accents are mine; the copyist's slips are corrected silently here and kept in the data files. [x] is a lost or omitted letter, ⟨n⟩ a code, {x} letters given by the key but not understood. Text in clear is in italics and abridged; it is an aid, not an edition.

## 5.1 No. 221, about 5 November 1677 (key V)

> ⟨302⟩ {valoea} tavaszig várakozik ⟨109⟩, temesvári, jenei, gyulai, váradi, egri tartományokat rendelvén kvártélyul, *mely parancsolván az passák …* zúgolódni kezd, jószágát vegyék, eladják másnak. *De akkor … ne difficultálja* conjunctiót, és még télen engedje, segíthesse ⟨109⟩-got. ⟨81⟩-tul azt izente ⟨59⟩-nek: *mindenbizonnyal vagy* ⟨103⟩ ⟨303⟩ békélik ⟨302⟩ ⟨99⟩-val vagy nem, de tavasszal ⟨309⟩-t elbocsátja; szerdárt is rendeltek már. ⟨107⟩-i ⟨302⟩-n levő residensel is volt tractájok. *Hiszem … accomodálja … úgy Kegyelmed az dolgokat*, hiteleket ⟨302⟩-n el ne veszessék. *Már az minapi gyűlésben …* becsületeket {renerv anyak} harcot kerüljék. Ku[b]ini vakulván, helyében Besenyei uram rendeltetet; ⟨36⟩ kimenetelében *jubál,* ⟨35⟩ is dissuadeálják. *Mint lehet cselekedni, elválik*, de reá semmi ni[n]csen szabva; *nem is leszen …* ⟨91⟩ {bai} uramék is most nem híják.

*The Porte […] the Hungarians are to wait until spring; it has assigned the provinces of Temesvár, Jenő, Gyula, Várad and Eger for quarters […] they begin to murmur that their goods are taken and sold to others […] let it make no difficulty over the junction, and allow it still in winter, so that he may help the Hungarians. Through Székely he sent word to ⟨59⟩: for certain, whether the Porte makes peace with the Muscovite or not, in spring it will let the prince go; they have already appointed a serdar. They have also had dealings with the French resident at the Porte […] lest they lose their credit at the Porte […] Kubini having gone blind, Mr Besenyei was appointed in his place; ⟨35⟩ too advise against ⟨36⟩'s going out […] but nothing is yet settled on it […] Nor do ⟨91⟩ and his people call for it now.*

The clause "helyében … kimenetelében" is given in the leaf's order; which words belong to Besenyei's mission and which to ⟨36⟩ is not certain.

## 5.2 No. 236, to Farkas Bethlen, 12 November 1677 (key F)

> ⟨101⟩ elle[n] is *vannak*; nagy vétek ez[t] titkolni *ne …* a ⟨aa⟩ ⟨aaa⟩ ⟨oo⟩ sok eljárn[a] szebb hálóval. *Örömest …* ⟨38⟩{det} kik elijeszt[ették], *kikrül való …* ⟨47⟩ (⟨ooo⟩remme[l]) {a} ⟨2⟩ {a}nál halni *kell … úgy értem … felől* ⟨46⟩ ⟨50⟩ ⟨oo⟩ ⟨34⟩ ⟨12⟩ [h]ívek {tge} tíz emb[e]reket. Másik levelemet ⟨42⟩ írtam. *Ha … Kegyelmed* küldje oda, ne[…]

*There are some against ⟨101⟩ too; it is a great sin to hide this […] many would go about it with a finer net […] who have frightened off […] ⟨46⟩ […] faithful […] ten men. My other letter I wrote ⟨42⟩. […] send it there […]*

- "ez[t]", "elle[n]": a figure beginning with 2 can be seen in the gutter after 100 in both lines.
- "emb[e]reket": the last number visible in line 6 looks like 10 (b) and not 100 (e); the next is lost.
- **"(ooo)remmel"** would be *örömmel*, "gladly", if *ooo* stands for ö. Nothing else in the letter tests *ooo*, so its five letters are counted apart.
- "ívek" is counted as read on the word *hívek*, though the number before it was read 12, not 18 (h).

## 5.3 No. 242, to Pál Vesselényi, 15 November 1677 (key V)

> *Én félek,* ⟨107⟩ ⟨212⟩-kal öszve ne adja magát.

*I fear. […] Let him not join himself to the French king.*

## 5.4 No. 258, to Pál Vesselényi, 17 November 1677 (key V)

> *… az végbeliektől 16 Octobris* ⟨102⟩ ⟨304⟩ ⟨101⟩ írtam elsőbb[e]n, azután bihe[r]jektül. *Úgy lennem Kegyelmed … mindent elkövetnek*; nem lövőszerszámot nem adnék. *… azt kell cselekednem, az mit parancsolt. Már bizonyos lévén az fejedelem ő nagysága is* ⟨81⟩ uram által lött ⟨69⟩ izenetbül, írásábul, ⟨309⟩-nak is tavasszal kelletik indulni; erősen parancsolta, ne […]dják. *Eléggé mondottam … amazok idejöttek* {ottalalyuk} […]{nctotmeg}. *Mint vélni bizontalan lévén csak nem javallom.* ⟨203⟩ ⟨102⟩ ⟨304⟩ ⟨309⟩ engedje ⟨404⟩ ⟨209⟩.
>
> *Egyébiránt* mit adhatok: port, golyóbist adok. *Em-lehet(?), lelkem uram,* Károlyt, Kállót, Böszörmént nem kellene {ta} {itani}. *Az* ⟨204⟩ ⟨102⟩ ⟨302⟩ ⟨70⟩-i híreket írtam *volt*; Turszai küldetett [az] conjunctiórul *disponáltattak* ⟨69⟩ {esval}[…] kit tavaszig is küldhessen ki. {ürünk} *ezekért* {s}[…]{haletnek} háromszáz aranyat vitt.
>
> *Miként* közelíthetnek kike felé, *kiért nevessen […] Míg Kegyelmed … ha ide jönnek, leszen gondom reájok …* ⟨36⟩ ⟨54⟩ táján volt *Diószegrül*, vissza akart térni, de Fajgyel nem hadta ⟨77⟩-ben *…*
>
> *Higgye Kegyelmed,* rathabitiónak *hír nélkül való* ⟨101⟩ ⟨203⟩ beküldésével *nagy scrupulusok ütődtek … így itilnék* {tek} egészen el akarnak szakadni ⟨309⟩-tul, ⟨89⟩-tel. ⟨209⟩ úgy veszem eszemben, kész volna tractálni; *de én igen jó lélekkel írom … vele* alkuvást soha nem jóvallom. *Primo, miért* ⟨99⟩ belénk garázdálkodnik. *Secundo,* templominkat nem adja. *Tertio,* hitit {it} nem {anya}. *Quarto, ez előtt is causálkodott,* békesség színe alatt ült {ny}, akar az ⟨211⟩-nak {es} ⟨33⟩{n} ⟨209⟩. *Quinto,* az ⟨107⟩ ⟨106⟩ is elsegélene ⟨109⟩-nak, *ezen jó volna megvetni valamit. Hogy* ahhoz {bizánt} több hadat nem h[o]znának alá. *17 Novembris 1677.*

*[…] guns I would not give. […] It being now certain, from the ⟨69⟩ message and letter that came through Mr Székely, that the prince must set out in spring, he gave strict orders that they should not […]*

*For the rest, what I can give: I give powder, I give shot. […] Károly, Kálló and Böszörmény should not be […] I had written the news of ⟨204⟩ ⟨102⟩, the Porte and ⟨70⟩; Turszai was sent about the junction […] whom he may send out by spring […] he took three hundred gold pieces.*

*[…] he was near ⟨36⟩ ⟨54⟩, from Diószeg; he wanted to turn back, but Fajgyel did not let him […]*

*Believe me, the sending in of the ratification without notice by ⟨101⟩ ⟨203⟩ has struck up great scruples […] they want to break wholly from the prince and ⟨89⟩. ⟨209⟩, as I perceive, would be ready to treat; but I write this in very good conscience, […] I never advise bargaining with him. First, why does ⟨99⟩ make havoc among us. Second, he does not give back our churches. Third, his faith he does not […]. Fourth, he has made pretexts before too, and sat under the colour of peace […]. Fifth, the French ⟨106⟩ would also help the Hungarians […]. That they should not bring more troops down to it.*

**A difficulty.** In no. 221 the code 99 is the party with whom the Porte may make peace, the Muscovite of the printed letter. In no. 258 ⟨99⟩ "makes havoc among us" and "does not give back our churches", which fits the emperor's side far better. Either the copyist wrote the wrong number in one place, or 99 has a wider sense, such as "enemy". The code is left open for no. 258.

# 6. What the letters add

They belong to the weeks when the prince of Transylvania, the French agents and the Hungarian exiles waited for each other. The printed letters of the same days are guarded. In cipher Teleki names what he will and will not give (no guns; powder and shot), passes on the date set by the Porte, and lists five reasons not to treat. A week later he puts the arms offer into figures (nos. 273 and 274).

# 7. What is not claimed

- Not a first break of key V: the pencil hand had it. The claim is the full text of nos. 221, 242 and 258, and the first solution of key F.
- Not a complete reading: 88 of 1,174 letters are not settled, and 5 are only probable.
- Not a critical edition of the clear text, which was read quickly.
- The percentages are one reader's own count of what he accepts as read. A native reader of seventeenth-century Hungarian should check them.

# 8. Data

`no221_R4821.txt`, `no236_R4822.txt`, `no242_R4823.txt` and `no258_R4824.txt` hold the numbers line by line, with a mark on every number whose word is not settled; `key_V.tsv` and `key_F.tsv` the keys. `check.py` prints the decoded lines and recounts every figure above; `control.py` with `model.npz` repeats the shuffle control.

# References

- DECODE database, records R4821 to R4824. <https://de-crypt.org/decrypt-web/RecordsView/4821> and following.
- Gergely, S. (ed.), *Teleki Mihály levelezése*, VII, 1675–1677, Budapest 1916; VIII, 1678–1679, Budapest 1926.
- Hegedüs, Gy., "Teleki Mihály titka. Egy 17. századi kódolt üzenet feltörése", *Nyelvvilág* 23 (2020), 60–66.
- Láng, B., *Titkosírás a kora újkori Magyarországon*, Budapest 2015.
- Prizmic, M. V. (2026a), *Five Keys of Mihály Teleki: The Enciphered Letters of January–March 1678*, Zenodo. https://doi.org/10.5281/zenodo.24234165
- Prizmic, M. V. (2026b), *"Sine omni strepitu": two cipher letters of Mihály Teleki on arms for the Hungarian exiles, November 1677*, working paper, 24 December 2026 (https://doi.org/10.5281/zenodo.25615165).
