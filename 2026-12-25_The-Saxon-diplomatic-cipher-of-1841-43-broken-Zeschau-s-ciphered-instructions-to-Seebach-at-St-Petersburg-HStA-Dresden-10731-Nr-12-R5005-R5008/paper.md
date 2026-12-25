# The Saxon diplomatic cipher of 1841-43 broken: Zeschau's ciphered instructions to Seebach at St Petersburg (HStA Dresden 10731 Nr. 12; DECODE R5005-R5008)

Mark Vladimir Prizmic (independent researcher; markvprizmic@alumni.ucla.edu). Working paper, version 1, 25 December 2026.

## Summary
Four dispatches of the Saxon foreign minister Heinrich Anton von Zeschau to the minister resident at St Petersburg, Albin Leo von Seebach, carry passages in a numerical cipher: 18 January 1841 and 6 April 1842 (French), 13 June 1842 and 26 October 1843 (German). DECODE lists them as R5005 to R5008 and notes that a decipherment once written between the lines was rubbed out. This paper gives a key of 152 values recovered from the cipher text and a first-pass reading of all four passages. Of 1,998 groups, 1,884 (94.3%) now carry a value that is fixed by at least one word (1,686 by two or more independent words); per letter the share is 93.7%, 96.3%, 94.9% and 95.9%.

**What this is not.** It is a first pass by one reader. The transcriptions are other people's and were not checked against the images. Connected sense is recovered for both German passages and for most of the French, but the French has not been edited into a clean text, and names, numbers and the code words rest on context. A group "with a value" is not the same as a word read.

## Earlier work, and what is claimed
- Daniel Bourdeau (CypherSolver) transcribed R5005 and read a few syllables from the erased pencil ("la pre m i er e").
- Brice Dudout (CypherSolver PR #401, 11 Nov 2026) showed that the text is in groups of two, three and four digits whose length is set by the first digits, and proposed 711 la, 708 pre, 234 mi, 294 er, 746 que. All five hold.
- The cipher-lab project (NoAutopilot) transcribed R5006, R5007 and R5008 and found they share R5005's table.
- **prabal-rje (repository branicki-1757, folder zeschau-1841) states that about 28% of R5005 has been read, with the reading and key in a file sealed on 11 November 2026.** Nothing of it is public, so it could not be compared. That dated claim to a partial break of R5005 comes before this paper.
- My own note of 14 Nov 2026 (10.5281/zenodo.24234139) described the structure only.
Claimed here: the first published key, and the first published reading of the four passages. Not claimed: the first break of R5005.

## The cipher
One table for both languages. Two-digit groups are mostly single letters and stops; three-digit groups letters and syllables; 55xx and 77xx syllables; 00xx syllables, stops and whole words (Russie, Angleterre, Allemagne, rapport, gouvernement, Etat). 09 is a null. Several values have two or three numbers (e: 01, 02, 05; d: 14, 214; h: 763, 793; se: 964, 974; tre: 7786, 7766). u, v and w share one number (44).
The clerk writes by sound and drops letters: "c t a di re" (c'est-à-dire), "pe e tre" (peut-être), "circulati" (circulation), "ve" for German ver-. That is why letter-model solvers, mine included, failed on this text.

## How it was broken
The run 533 791 66 14 11 216 796 288 11 216 recurs in R5007 and was read as Ge-sa-n-d-t-s-ch-af-t-s; in two places a 09 stands inside it (a null). The next groups give "-ar-ch-i-f be-tre-f-fe-n-d" (Gesandtschaftsarchiv betreffend), then Berichts, zu, Wunsch. R5008 then reads almost whole, each word giving new values. The same values, unchanged, turn the French into words: particulièrement, avec la Russie, disparition, numéraire en circulation, c'est-à-dire, rapprochement, administration. A key built on German that reads French is the main check on it.

## The four passages (first pass; [ ] = not read or supplied)
**26 Oct 1843 (R5008):** "[...] und wünsche, daß er Ihnen gelingen möge, über die dortige Beurtheilung der neueren griechischen Begebenheiten glaubwürdige Notizen zu sammeln und einzuberichten." (The Greek revolution of September 1843.)

**13 June 1842 (R5007):** "Das Gesandtschaftsarchiv betreffend, so wollen Sie zuvörderst sämmtliche [...] und Berichtsconcepte, welche nicht zu den Particular-Posten gehören, ingleichen die Chiffre, die Registrande und was sonst noch besonders zu secretiren sein dürften, in eine feste Kiste verpacken, diese wohl verschließen, [...], versiegeln und bezeichnen, [...] bei [einer] befreundeten dortigen Gesandtschaft der mittleren deutschen Staaten zu gefälliger Aufbewahrung übergeben, [und] den von letzterer darüber auszustellenden Empfangschein aber [...] einsenden. [...] Gesandtschaftsposten-Buch [...] pp. werde ich dagegen [...]"

**6 April 1842 (R5006), in substance:** on a report "nu[méro] treize du six mars" (reading of the date tentative); what concerns the peoples of Central Asia and their relations with Russia, "de même que l'appréhension que doit entretenir l'Angleterre à l'égard de ses possessions aux Indes orientales", the East India Company and the duration of its relations with England "ont souvent fait le sujet de mes méditations".

**18 Jan 1841 (R5005), in substance:** the minister has read with interest the reports on the financial and industrial situation of Russia; "la disparition d'une grande partie du numéraire en circulation dans les Etats du Nord de l'Allemagne"; "peu douteux que ce numéraire" is drawn off by Russia (the verb is not read); he would like to know "les spécialités, c'est-à-dire de savoir à fond si la supposition que ce numéraire [...] en Russie se confirmerait" and by what ways it arrives, and will be grateful for sure data. A second part concerns a combination "qui aurait pour but de renouer son [alliance] avec l'Angleterre", which the cabinet of St [Petersburg] would wish to see succeed "ne serait-ce que pour prévenir un autre rapprochement"; Seebach is to redouble his attention "pour en pénétrer les principes et les tendances" and to follow the administration's policy.
The group-by-group text of all four is in `decode.txt`.

## Open
The image check; the French edited as a text; 59 group types without a value (75 groups); the code words; the frame groups at the head and foot of each passage; the legation's key book (HStA Dresden 10731 Nr. 59), not seen.

## Data
`key.tsv` (group, value, grade A/B/C), `groups.json`, `decode.txt`, `check.py` (prints every count above), `check_output.txt`, `DATA_README.md`.
