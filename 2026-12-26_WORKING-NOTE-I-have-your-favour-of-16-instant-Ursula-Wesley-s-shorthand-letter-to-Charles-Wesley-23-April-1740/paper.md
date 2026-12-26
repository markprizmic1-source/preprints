---
title: "Working note: “I have your favour of 16 instant”. Ursula Wesley's shorthand letter to Charles Wesley, 23 April 1740, probably in an adapted form of Shelton's Tachygraphy"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working note v1, 26 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 23 April 1740 Ursula Wesley, widow of Samuel Wesley junior, answered Charles Wesley's letter of 16 April in shorthand. The leaves that survive at Emory University have been listed as undeciphered. This note proposes that the system is Thomas Shelton's *Tachygraphy* with some forms of her own, and reads the opening as "I have your favour of 16 instant". The rest is read only in scattered words: 44 of 231 signs (19%) are firm in at least two of three separate readings. The identification is probable, not proved. It is a reading in a published shorthand system, not the breaking of a cipher, and no claim of priority is made.

# 1. The document

Emory University, Pitts Theology Library, Charles Wesley Family Papers, MSS 159, box 1, folder 1 ([digital copy](https://digital.library.emory.edu/purl/8708w9gjgk-cor)).

- **Image 1:** Charles Wesley to "Dear Sister", in longhand, dated the 16th. He does not know what to do "for want of Jo: Bentham, now removed to Cambridge", and asks her to direct him.
- **Image 2:** the back of that letter, with three full lines and one short line of shorthand.
- **Image 3:** a torn leaf headed in longhand "Dear Bro" and "Apr: 23" (the year is cut), with four lines of shorthand and, on a narrow strip, the starts of about ten more.

A further portion is reported at the Methodist Archives, John Rylands Library, Manchester, DDWF 27/1. It has not been seen for this note.

# 2. Earlier work

- The Duke edition (*Charles Wesley In-Correspondence, 1736–40*, Center for Studies in the Wesleyan Tradition, [p. 120](https://divinity.duke.edu/sites/default/files/documents/CW%20In-letters%201736-40.pdf#page=122)) prints the date and greeting, and says that the shorthand is not Byrom, "Westin" or Coles and is not deciphered.
- Timothy Underhill, "John Byrom and the Contexts of Charles Wesley's Shorthand", *Wesley and Methodist Studies* 7 (2015), 27–53, at p. 30 and n. 11, describes DDWF 27/1 as shorthand on the reverse of an address panel, "Mrs Wesley/ Tiverton", presumably sent to Susanna or Ursula Wesley. He writes that it "resembles Weston's system", and offers no reading.
- The CypherSolver catalogue lists the Emory letter as open (no. 7075).

James Weston's alphabet (*Stenography Compleated*, 1738, p. V) shares many shapes with Shelton's, which may account for the resemblance. Tried on the opening of the Emory leaf it gives no sense: his L is "from" or *f*, his slanted 7 is *w* or "was", and his 1 is "I", so the signs read here as "I have … favour" become "from h-f … w-f-v". This was one short test, and the Manchester piece itself has not been compared.

# 3. The system

The comparison is with Shelton's *Tachygraphy* in the printing of 1647.

**For Shelton**

- "Instant" is written with his sign for *nst* and his *nt* set in the place of *a*.
- An *h* carries a raised sign for "have", "had" and "hath" and a dot for "he", in the places his vowel rule requires.
- "Me", "and", "you", "but" and "not" follow his alphabet, table or rules.

**Forms of her own**

- *r* is a small hooked V, as in her longhand "Mr".
- *v* is an L shape when raised or joined. On the line, the same shape is his *i*, "I".
- An upright *f* alone appears to stand for "of".

**Against, or unexplained**

- Shelton's printed "of" is a C shape, and his *r* and *v* are not hers.
- A sign like a 3 on the back, and a slash with a loop at its foot on the front, have no value that fits every place.
- About half of the signs are not read.

Some eighteen other systems of 1602 to 1752 were compared, six of them on connected signs and the rest by alphabet only. Shelton fitted best, but the sign pairs that favour him were chosen after he had been proposed. My estimate that the system is Shelton's or a direct adaptation of it is about 80%.

# 4. What is read

Words without a mark are given by at least two of the three readings. (?) marks a value that no reading calls firm. \[..\] is an unread sign or signs.

| Line | Reading |
|---|---|
| Front 1 | I have your(?) favour(?) of(?) 16 instant\* \[..\] me I \[..\] Jo \[..\] to \[..\] but have |
| Front 2 | \[..\] time and \[..\] he \[..\] me \[..\] he had \[..\] me \[..\] to Mr Fitz\[..\] |
| Front 3 | \[..\] you that been(?) \[..\] to \[..\] he hath been and that \[..\] that to |
| Back | separate words and short runs, among them "tell Mr J. H.", "from me", "and me and", and a longhand name Kels\[..\] |

\* "Instant" and the "of" before 16 come from one reading, and were then checked against Shelton's table. The date supports them: a letter of 16 April, answered on 23 April.

"Jo" in line 1 is longhand, and may be the Jo. Bentham of Charles's letter. The sense of the letter beyond its opening is not established.

# 5. Counts

Each leaf was read three times, each time without sight of the other readings. The results were matched by position on the page (within 45 pixels). `check.py` recounts the figures from `sign_readings.tsv`.

| | Front | Back | Both |
|---|---|---|---|
| Signs | 118 | 113 | 231 |
| Firm in two or more readings, same word | 24 | 20 | 44 (19%) |
| Same word in two or more, firm or not | 53 | 52 | 105 (45%) |

Ten of the 44 are longhand or figures. All readings began from Shelton's manual and with the subject of Charles's letter known. The third reading of each leaf was also given her *r* and *v* to test, so agreement on words with those letters is not fully independent.

# 6. What would settle it

The Manchester portion, a second specimen in the same hand with a known text, or the judgement of someone who reads both Shelton and Weston fluently. Corrections are welcome.

# Sources

- Thomas Shelton, *Tachygraphy* (1647), [Internet Archive](https://archive.org/details/bim_early-english-books-1641-1700_tachygraphy-_shelton-thomas_1647).
- James Weston, *Stenography Compleated* (1738), [Internet Archive](https://archive.org/details/bim_eighteenth-century_stenography-compleated-_weston-james-stenograp_1738).
- Kate Loveman, *Guide to reading Samuel Pepys's shorthand*, v. 1.0 (2024), University of Leicester.

The images are held by Emory University and marked in copyright. None is reproduced here.
