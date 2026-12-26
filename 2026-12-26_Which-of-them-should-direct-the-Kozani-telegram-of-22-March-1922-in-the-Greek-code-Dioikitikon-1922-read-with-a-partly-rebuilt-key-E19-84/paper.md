---
title: "“Which of them should direct?” The Kozani telegram of 22 March 1922 in the Greek code “Διοικητικόν 1922”, read with a partly rebuilt key and checked against its clear text of the time"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 26 December 2026
mainfont: FreeSerif
monofont: DejaVu Sans Mono
fontsize: 11pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 22 March 1922 the acting governor-general at Kozani sent a telegram to the Ministry of Communications in Athens, partly in the government code "Διοικητικόν 1922". It asks which of two officials of equal grade should run the posts and telegraphs of Western Macedonia. This is not the first decipherment. A clear text of the time survives in the same museum, catalogued apart from the telegram and without a link to it. The telegram was read here before that sheet was opened, and 34 of its 37 code groups (91.9%) agree with it. I know of no earlier modern reading. The paper also fixes 23 labels of the 1922 key: 21 pages and two tables of verb forms. The 1922 key uses the same dictionary rows as the key of 1925, which Andrew Beling rebuilt; only the labels differ.

# 1. The documents

All are in the Historical Archive of the Philatelic and Postal Museum, Athens.

- **Ε19-84** ([object 45306](https://repository.ft-museum.gr/index.php/Detail/objects/45306)): the telegram, no. 496 from Kozani, on two forms, signed by Zacharitsas (Ζαχαρίτσας), acting governor-general. The museum calls it "encrypted telegram". It is no. 11879 in the CypherSolver catalogue, where it is listed as unread.
- **Ε19-86** ([object 45308](https://repository.ft-museum.gr/index.php/Detail/objects/45308)): the same message in clear, handwritten. The sheet has no date. The museum describes it as a note asking for a permanent director. It keeps the telegram's "stop", but writes out words the telegram shortens. It is most likely the decipherment made at the Ministry on receipt.
- **Ε17-166** ([object 43994](https://repository.ft-museum.gr/index.php/Detail/objects/43994)): another telegram in the same code, from the Minister, P. Tsaldaris, to Adrianople, 20 January 1922. Its clear draft is Ε17-164. Vincent Johansson (OrjanLax345) matched the two in December 2026.

Greece still used the Julian calendar, so 22 March is 4 April 1922 in the new style.

# 2. The text

Words sent in code are in bold.

> **Ὑποβιβασθέντος τέως διευθυντοῦ** Ταχ. Τηλ. Δ. Μακεδονίας **Κωνσταντίνου Σφήκα** καὶ τυχόντος **ἀδείας, διεύθυνσις** ἀνετέθη **προσωρινῶς τηλεγραφητὴν Β΄ τάξεως Καμβασινόν**. Stop. **Σφήκας ἐπανελθὼν** ἐξ **ἀδείας** ἀνέλαβε καὶ **πάλιν διεύθυνσιν**. Stop. Πρὸς **ἀποφυγὴν προστριβῶν** παρακαλοῦμεν, ἐφ' ὅσον **ἀμφότεροι** νῦν **ὁμοίου βαθμοῦ**, γνωρίσητε ἡμῖν **τίς** δέον **διευθύνῃ προσωρινῶς** μέχρις **ἀφίξεως ὁριστικοῦ διευθυντοῦ**, περὶ οὗ ὑμέτερον ἀριθ. 26962.

"The former director of Posts and Telegraphs of Western Macedonia, Konstantinos Sfikas, was demoted and given leave, and the direction was entrusted provisionally to the telegraphist second class Kamvasinos. Sfikas has returned from leave and has taken up the direction again. To avoid friction, since both are now of equal grade, please tell us which of them should direct provisionally until the arrival of the permanent director, the subject of your no. 26962."

The number 26962 is in clear: it is the Ministry's own reference. The museum's record of Ε19-85, dated 19 March 1922, names a Konstantinos Sfikas as a telegraphist second class, which fits the demotion.

# 3. The code

The code is a printed dictionary of the Ministry of the Interior. A group is a two-digit page label and a two-digit row. The rows stand in the same scrambled order on every page. A fifth digit gives the case, and a separate group the form of a verb. Andrew Beling worked this out for the key "Διοικητικόν 1925" from telegrams glossed by the clerks who received them, and showed that the key of 1930 differs only in its page labels (CypherSolver, target `dioikitikon1925`).

The key of 1922 behaves in the same way. The draft of Ε17-166 gives seven code words or syllables that also occur in the key of 1925. All seven have the same row in both keys. When the 20 groups of that telegram were shuffled 100,000 times, the best order gave five.

Names are spelt in syllables: Σφή-κα, Κα-μ-βα-σι-νόν. A group of three digits, 051, stands for the name Κωνσταντῖνος.

| Label | Page | Words | Label | Page | Words |
|---|---|---|---|---|---|
| 90 | 1 | ἄδεια | 34 | 51 | νον |
| 50 | 5 | ἀμέσως, ἀμφότεροι | 33 | 52 | ου, ον |
| 20 | 8 | ἀντικαθιστῶ | 31 | 54 | ὅμοιος |
| 88 | 11 | ἀποφυγή | 49 | 55 | ὁριστικός |
| 84 | 15 | ἄφιξις, β, βα, βαθμός | 48 | 56 | πάλιν |
| 68 | 20 | διαθέσιμος | 16 | 67 | προστριβή, προσωρινῶς |
| 67 | 21 | διευθυντής, διευθύνω | 13 | 70 | ς, σι, σφη |
| 77 | 30 | ἐπανέρχομαι | 23 | 80 | τάξις |
| 58 | 38 | ι | 21 | 82 | τέως, τηλεγραφητής, τίς |
| 57 | 39 | κα | 96 | 86 | ὑποβιβάζω |
| 38 | 47 | μ | 08, 09 | – | verb forms: active; middle and passive |

Pages 1 to 35 are those of the printing of 1937, the only part of the book that can be seen online. Later page numbers are counted from Beling's order of the labels, so they give the sequence and not a printed page. The label of page 20 is probable.

The case digits seen in this telegram are 1 nominative, 3 genitive and 5 accusative singular, and 8 genitive plural. They are not those of 1925. The 9 in 84569, βαθμοῦ, is unexplained.

# 4. How far the reading can be trusted

**Before the clear text.** I marked 25 groups as firm and 11 as probable, and left one open. The list was closed before Ε19-86 was opened. This order rests on my own files; no outside time stamp was taken.

**Against the clear text.** 34 of the 37 groups agree. The miss is one group, 1370, which occurs twice: I read it as σω, and it is σφη. The open group was 051. A group counts as agreeing when the dictionary word, or the verb form, is right. For two of the 34, 3146 and 84569, I had the word but not its case, which the group does not show clearly.

**The rows.** For 16 words of the telegram the place in the row order can be worked out from the keys of 1925 and 1930 or from the printed book. Fifteen stand exactly there and one stands one place away. In 100,000 shuffles the best was nine within one place. The words were chosen with the rows in view, so this alone would prove little. But the clear text confirms all 16, and it owes nothing to the rows.

# 5. What is new and what is not

- **Not new:** the content, which the clerks of 1922 had and the museum's description of Ε19-86 summarises; the structure of the code and the row order, which are Beling's; the draft of Ε17-166, which Johansson matched.
- **New, as far as I know:** the link between Ε19-84 and Ε19-86, the full text and translation, and the 23 labels of the 1922 key.

I searched the CypherSolver catalogue, its issues and its targets, five other public cipher repositories, Zenodo and the web, in Greek and English, on 26 December 2026. I found no reading of this telegram. Greek printed works on the postal service were not searched. The groups were copied from the museum's images at 700 pixels, by one reader.

# Data

`groups.tsv` (each group, the reading before and the clear text), `key_1922.tsv`, `rows_11879.tsv`, `crib_11880.tsv` and `row_order.tsv` (from CypherSolver, MIT licence). `check.py` recounts the figures.

# Sources and credits

- Philatelic and Postal Museum, Athens, Historical Archive, Ε17-164, Ε17-166, Ε19-84, Ε19-85, Ε19-86 (CC BY-NC-ND 4.0). No image is reproduced.
- A. Beling, key "Διοικητικόν 1925", in D. Bourdeau (ed.), [CypherSolver](https://github.com/dbourdeau/cyphersolver), `targets/dioikitikon1925`, pull request 3224.
- V. Johansson (OrjanLax345), clear draft of Ε17-166, CypherSolver [issue 3479](https://github.com/dbourdeau/cyphersolver/issues/3479).
- Ministry of the Interior, *Ελληνικόν Κρυπτογραφικόν Λεξικόν*, Athens 1937: Venizelos archive, item 95422 (Benaki Museum 718.09.231), pp. 1–35.
