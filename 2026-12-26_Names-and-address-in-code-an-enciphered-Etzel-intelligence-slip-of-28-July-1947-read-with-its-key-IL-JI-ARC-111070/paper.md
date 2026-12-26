---
title: "Names and address in code: an enciphered Etzel intelligence slip of 28 July 1947, read with its key"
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

A typed slip of 28 July 1947 in the archive of the Etzel (Irgun) gives names and an address in letter cipher. It is read here in full, and the key is recovered. The cipher replaces each letter by another in one fixed Hebrew alphabet, and makes the fourth letter of each word, and every fourth after it, a dummy. The key came from a list in the same file that gives the same agent's details in clear. It also reads 34 enciphered words on five other pages of the file. The slip does not describe a suspect, as had been supposed. It appears to give the agent's own name and address, in answer to an order to write them in code. I know of no earlier publication of the key or of the reading.

# 1. The document

Jabotinsky Institute in Israel, Etzel collection, item 111070, file כ4-31/4/8, "Delek: report slips on suspects (mostly in cipher)", 1940–1948. The Delek was the Etzel's intelligence service. The Institute shows the file of 44 pages on [its site](https://www.jabotinsky.org/ארכיון/חיפוש-פשוט/פריט-ארכיון/?itemId=111070). Page numbers here are those of that PDF. The same file is no. 997009630253105171 in the National Library of Israel. The CypherSolver catalogue lists the slip as open (no. 11461).

The slip is on page 27, typed, and signed "Avigail", 3241:

> מ-ד הדלק.
>
> 1) דטי ריו; קומאב ריו; רח' אקע, בית דנעגא סשרנעט, ומגתע למאטס.
>
> 2) לא. עם הורי.

Only the names and the address are in cipher. "Street" (רח'), "house" (בית) and the second answer are in clear.

# 2. The reading

> 1) שרה כהן; פנחס כהן; רח' יפת, בית שבתי מוכתר, נחלת אחים.
>
> 2) לא. עם הורי.

"(1) Sarah Cohen; Pinchas Cohen; Yefet Street, house of Shabtai Mukhtar, Nahalat Ahim. (2) No. With my parents."

- Nahalat Ahim is a quarter of Jerusalem.
- מוכתר can be a surname or the title of a mukhtar. The slip does not say which.
- Pages 21 and 22 of the file are typed orders to agents 2254 and 2257: "Write your name and your full address in code. Answer on the slip." The present slip looks like an answer to an order of this kind. The second answer would then say that the writer does not live alone.

# 3. The system

One mixed alphabet, the same for every slip read:

| plain | א | ב | ג | ד | ה | ו | ז | ח | ט | י | כ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **cipher** | ל | נ | ח | פ | י | ש | כ | מ | ז | א | ר |

| plain | ל | מ | נ | ס | ע | פ | צ | ק | ר | ש | ת |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **cipher** | ג | ס | ו | ב | צ | ק | ה | ת | ט | ד | ע |

The fourth letter of a word, and the eighth, is a dummy to be struck out. So פנחס is written קומאב on page 27 and קומלב on pages 12 and 14: only the dummy differs. Final forms are not distinguished.

# 4. How the key was found

Page 26 is a pencilled list in clear, "names of those who can lodge the wounded", by agent number. Under 3241 it has שרה כהן, פנחס כהן, ר' יפת, בית שבתי. Three more of its numbers, 316, 3223 and 3342, are also on cipher slips on page 12. Setting the 14 cipher words beside their clear forms gives 16 letters of the key, with no conflict in 51 letters.

The six letters that these words lack are fixed by the other slips. Four examples, with the dummies in brackets:

| Page | Cipher | Reading | |
|---|---|---|---|
| 14 | דטח(ז)ל | שרגא | Shraga |
| 14 | שאו(ל)קגפ | וינפלד | Weinfeld |
| 19 | סטס(נ)גדז(ע)או | מרמלשטין | Marmelstein |
| 19 | עסמ(ר)שא | תמחוי | Tamhui |

# 5. Checks

The script `check.py` recounts these figures from `words.tsv`.

- **The key on other words.** The 16-letter key was applied to 29 words that are not cribs, on pages 14, 16, 19, 20 and 27. They have 134 letters. In 104 the key gives the letter of a name or place that suits the slip, in none does it contradict it, and 30 stand for the six missing letters. On the 12 typed words alone the figures are 40, 0 and 9 of 49.
- **The whole.** The 43 words have 185 letters. One alphabet of 22 letters, one to one, fits all of them.
- **The dummy.** With a dummy in every fourth place there are no mismatched letters. With every second, third, fifth or sixth, or none, there are 87 to 195.
- **Control.** The 16 values were shuffled 100,000 times. The best shuffle read 2 of the 29 words whole. The true key reads 8, before the missing letters are added.
- **Target slip.** 38 cipher letters, 5 of them dummies. All 33 real letters are read. Six of its nine words are also in the clear list under 3241. מוכתר, נחלת and אחים are not.

The readings of the test words are my own identifications, so the first check shows consistency and is not a blind test.

# 6. Limits

- In the handwritten slips a few unclear letters were settled after the key was known, among them one in אמכפתלגנ and one in יאדקוי (page 16). The typed slips do not depend on this.
- Several handwritten words are not read: three or four on page 19, one or two each on pages 16 and 20, and faint or altered names on pages 13, 18 and 25. One typed word on page 14, נשר(ז)אס, gives בוכים; it may stand for the Bukharan quarter.
- The recipients wrote the clear list, so the contents were known to them. What is new is the key and the reading of the slip.

# 7. Earlier work

- CypherSolver (catalogue 11461) had seen the slip, tried the shifts of the alphabet and atbash, and found no Hebrew.
- The Etzel's own manual, "Codes and secret writing", with a code book, is item 109801 in the same collection (כ4-18/20). I looked through all 93 images. It teaches mixed alphabets and gives a Hebrew example with the keyword ירושלם, but that alphabet is a different one. The code book is a list of cover words. I did not find the present key there.
- On 26 December 2026 I found no solution on Zenodo, in the CypherSolver repository, its issues and pull requests, in five other public decipherment repositories, or by web search in English and Hebrew. Hebrew memoirs and histories of the Etzel were not searched book by book.

# Data

`words.tsv` has the 43 words with page, cipher form and reading. No image is reproduced. Texts and data: CC BY 4.0.
