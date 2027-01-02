---
title: "Five added, five taken away: how John Taylor's telegraph office chose its daily cipher key, 1879–1885"
author: 'Mark Vladimir Prizmic`\\`{=latex}`\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029'
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 2, 1 January 2027 (version 1: 28 December 2026)"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Summary

Between January 1879 and April 1885 the leaders of The Church of Jesus Christ of Latter-day Saints and their agents in Washington enciphered the sensitive words of their telegrams with a Vigenère cipher whose key word was a number. This note shows how the number was chosen. It was the day of the month on which the telegram was sent, plus five for days 1 to 15 and minus five for days 16 to 31, written out as a word. The rule fits all 28 dated telegrams of this type examined, from five senders. During 1885 two senders also used a first name as key: ERASTUS (Erastus Snow, 22 March) and FRANKLIN (Franklin S. Richards, 20 September).

The telegrams themselves are not new decipherments. The recipients' office deciphered nearly all of them at the time, and its decodes are filed with them; three were also read by others in December 2026. What is described here is the rule that links them.

**Changes in version 2.** The title and text of version 1 spoke of the "First Presidency's telegraph office". That is wrong for 1879 and most of 1880: after Brigham Young's death in 1877 John Taylor led the Church as president of the Quorum of the Twelve, and a First Presidency was organised again only in October 1880. Version 2 also cites an earlier cipher whose key depended on the date, described by Ardis Parshall, and brings the search of George Q. Cannon's journal up to date. The table, the rule and the test are unchanged.

## The cipher

The telegrams are in the John Taylor correspondence (Church History Library, Salt Lake City, CR 1 180). Ordinary words stand in clear; names and telling words are in cipher. The cipher is a plain Vigenère with A = 0, the system sold in the period as Larrabee's cipher. The key runs on through the message and pauses at the clear words. That the correspondents used number words as keys was already known: Ardis Parshall noted "fifteen" in 2008, and the CypherSolver project found SEVENTEEN, FIFTEEN and THIRTEEN for telegrams of 22 February 1882, 10 November 1883 and 8 January 1885. CypherSolver also noted the worksheet described below and that most of the series has its translation with it [1, 2, 3].

## The rule

| Sent | Sender | Day ± 5 | Key |
|---|---|---|---|
| 20 Jan 1879 | Taylor | 20 − 5 = 15 | FIFTEEN |
| 21 Jan 1879 | Cannon | 21 − 5 = 16 | SIXTEEN |
| 28 Jan 1879 | Cannon | 28 − 5 = 23 | TWENTYTHREE |
| 27 Jun 1879 | Cannon | 27 − 5 = 22 | TWENTYTWO |
| 2 Feb 1880 | Cannon | 2 + 5 = 7 | SEVEN |
| 16 Jan 1881 | Cannon | 16 − 5 = 11 | ELEVEN |
| 17 Jan 1881 | Cannon | 17 − 5 = 12 | TWELVE |
| 22 Feb 1882 | Hooper | 22 − 5 = 17 | SEVENTEEN |
| 26 Feb 1882 | Cannon | 26 − 5 = 21 | TWENTYONE |
| 14 Mar 1882 | Cannon | 14 + 5 = 19 | NINETEEN |
| 19 Apr 1882 | Cannon | 19 − 5 = 14 | FOURTEEN |
| 4 May 1882 | Cannon | 4 + 5 = 9 | NINE |
| 6 Jun 1882 | Cannon | 6 + 5 = 11 | ELEVEN |
| 7 Jun 1882 | Cannon | 7 + 5 = 12 | TWELVE |
| 12 Jun 1882 | Cannon | 12 + 5 = 17 | SEVENTEEN |
| 14 Jun 1882 | Cannon | 14 + 5 = 19 | NINETEEN |
| 13 Feb 1883 | Cannon | 13 + 5 = 18 | EIGHTEEN |
| 15 Feb 1883 | Cannon and Caine | 15 + 5 = 20 | TWENTY |
| 17 Feb 1883 | Cannon | 17 − 5 = 12 | TWELVE |
| 28 Feb 1883 | Cannon | 28 − 5 = 23 | TWENTYTHREE |
| 10 Nov 1883 | Cannon | 10 + 5 = 15 | FIFTEEN |
| 12 Nov 1883 | Cannon | 12 + 5 = 17 | SEVENTEEN |
| 6 Jan 1885 | Taylor | 6 + 5 = 11 | ELEVEN |
| 7 Jan 1885 | F. S. Richards | 7 + 5 = 12 | TWELFTH |
| 8 Jan 1885 | Cannon | 8 + 5 = 13 | THIRTEEN |
| 27 Jan 1885 | Caine | 27 − 5 = 22 | TWENTYTWO |
| 7 Apr 1885 | F. S. Richards | 7 + 5 = 12 | TWELFTH |
| 8 Apr 1885 | F. S. Richards | 8 + 5 = 13 | THIRTEENTH |

The turning point lies between the 15th and the 16th: 15 February 1883 has TWENTY (15 + 5) and 16 January 1881 has ELEVEN (16 − 5). The rule keeps the number between 6 and 26. In 1885 Richards wrote the same number as an ordinal.

## A forerunner

The idea of taking a key from the date was not new among the Saints and their friends. Parshall describes a cipher of Thomas L. Kane in which the key came from a passage of Genesis, and the passage changed with the date of the letter [1]. It is a different system, and nothing found so far shows that it suggested the rule described here.

## Evidence from the office itself

*The worksheet of 20 January 1879.* A sheet filed with Taylor's telegram to George Q. Cannon sets out the encipherment in three rows: the word *fifteen* repeated, the message below it, and the cipher letters below that. "Make move admission" becomes RIPX QSIJ IIFMWFNWS. The 20th less five is fifteen.

*The wrong date of June 1882.* On 5 June 1882 Cannon telegraphed: "Read date last night despatch June third instead of fourth." If the key depended on the date, a wrong date would have left the message unreadable, and this would explain the correction. The dispatch concerned was not found, so this remains an inference.

*The repeat of April 1882.* A telegram of 19 April was sent again on the 20th with its cipher letters unchanged, so it still has the key of the 19th, FOURTEEN.

## The names of 1885

Snow's telegram of 22 March 1885 carries a pencilled note: "Dont know what the above means." By the rule the key should have been SEVENTEEN. It was ERASTUS. The text was worked out in the end and stands on the back: Snow asks whether it is wise for him to come to conference. Six months later Richards used FRANKLIN. Whether names replaced the date rule or were used beside it cannot be told from two cases.

## Test

`check.py` compares each telegram's opening cipher words with the known text under all 62 cardinal and ordinal number words for 1 to 31. In 28 of 28 the word given by the rule is the best match or tied for best, and 379 of 388 letters agree. Remaining differences are single letters, from the telegraph clerks or from this reading. Where only a few letters are compared, neighbouring words with the same beginning (TWELVE and TWELFTH, for example) cannot always be told apart; the output lists these ties.

## Limits

The cipher letters were read on screen from the library's digital images; three difficult telegrams were read a second time, and no second reader has checked them. For 22 February 1882 the letters are V. Johansson's [3]. The rule was not tested before January 1879 or on most of the 1884 files. Earlier systems differ: a simple letter substitution in 1871–73 and other key words, such as "six" and "Wednesday", are reported for the 1870s [4].

## Search for earlier statements of the rule

No earlier statement of the date rule was found on 28 December 2026 in Zenodo, GitHub (CypherSolver at commit 26a1c58, its issues, and five other solvers' repositories), the AI Decipherment Register, Larrabee's booklet of 1884, or the articles cited below. The likeliest place, the published journal of George Q. Cannon (Church Historian's Press), was searched by hand on 1 January 2027: a search for "cipher" returns passages in 43 months between 1861 and 1900, which were read as excerpts, and the entries for January 1879, June 1882 and April 1887 were read in full. None explains how the key was chosen. The other months were not read in full. The scholarly literature on the Deseret Telegraph was not searched systematically either. The rule is therefore offered as new only as far as these searches go.

## Sources

1. A. E. Parshall, "Codes and Ciphers in Mormon History", part 3, 11 December 2008, Keepapitchinin, <https://keepapitchinin.org/>.
2. CypherSolver (D. Bourdeau and contributors), notes of 21 December 2026 on telegrams of the First Presidency, and targets `hooper1882`, `cannon1883`, `cannon1885`: <https://github.com/dbourdeau/cyphersolver>.
3. V. Johansson, full texts of those three telegrams, CypherSolver issues 4775–4777, 28 December 2026. W. L. L. Williams V worked on the same three independently (issue 4765).
4. "I Found it in the Archives: Archival Code Breakers", Juvenile Instructor, <https://juvenileinstructor.org/i-found-it-in-the-archives-archival-code-breakers/>.
5. Church History Library, Salt Lake City, CR 1 180, First Presidency (John Taylor) correspondence, 1877–1887: George Q. Cannon telegrams 1879, 1880, 1881, 1882 (box 23, folder 10) and 1883 (box 23, folder 18); Telegrams to George Q. Cannon, 1879 (box 21, folder 13); incoming telegrams, 1885 (box 23, folder 33 and the folder T–Y). Worksheet: <https://catalog.churchofjesuschrist.org/assets/c8c8f671-5cc8-4deb-aecd-e160fba95700/0/2>. Snow: <https://catalog.churchofjesuschrist.org/assets/7213e025-51c7-492f-b6a5-cf3f26299c66/0/0>. Courtesy of the Church History Library, The Church of Jesus Christ of Latter-day Saints. No images are reproduced.
