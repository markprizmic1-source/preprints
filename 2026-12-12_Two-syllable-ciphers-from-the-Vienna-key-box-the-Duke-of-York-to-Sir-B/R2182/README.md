# DECODE R2182: Latin note of 1684 in the R2181 cipher, read

**Record.** Vienna, Haus-, Hof- und Staatsarchiv, Staatskanzlei Interiora, Chiffrenschluessel, Kt. 20, Fasc. 27, f. 59. Dated 1684. Two images, 51 lines of cipher under a short heading. DECODE status on 11 Dec 2026: non-decrypted, no transcription, no key.

**Result.** Read in full on 11 Dec 2026 with the key found by hand for R2181 (the next-letter syllable cipher; see key.tsv). The text is Latin.

**What it says.** A note in the Emperor's name to the Marquis of Borgomanero, the Spanish ambassador, "signed at Linz". After the fall of Luxembourg the Emperor still means to join his troops returning from Hungary to the confederates, but one power (in code) is wavering, Spain has no help at hand, and the whole Empire presses for the truce France offers. He leaves it to the ambassador whether his King would not do better to accept the French truce too, the French keeping Luxembourg during the truce without any cession of right, the question to be settled in the future peace talks. Full Latin text and an English summary are in reading.txt.

**Checks.**
- decode.py on the two transcription files: 846 signs; every sign that is not a code word, a mark or struck out decodes under the R2181 rule plus three additions found here (r6 = ae, b8 = llu, e9 = tt). Result in decoded_syllables.txt.
- The same fixed table gives continuous Spanish in R2181 and continuous Latin here, which is a strong test of the key: nothing was fitted to this record except the three additions.
- The content fits 1684: Luxembourg fell to France in June 1684, the Imperial court was at Linz, and the truce was signed at Regensburg in August (general knowledge, not looked up here).

**Not checked, and doubts.**
- Second look, 11 Dec 19:28 to 19:32 UTC: every line of both images was compared with the scan again, sign by sign, from close-ups. One sign changed in 51 lines ("armistitio bellico" is "armistitio Gallico"). The sense is unchanged.
- About 20 signs are marked "?" (read by sense). In six places the scan seems to show a different sign from the one the sense wants (listed at the top of the two transcription files); each is one syllable inside an otherwise clear word, for example "acceptareter" for acceptaretur.
- Code-word meanings are guesses from context (Majestas, Marchio, Luxemburgum, Hispaniarum, Rex, Imperium, Gallia, armistitium, confoederati, resolutio, Hungaria, tractatus). Unread: for, yas, sum, tar, tom, obs and the date at the end (yis, m9, tt). So the day and month, and which power is "wavering", are not read.
- A few Latin endings are uncertain where a code word carries the ending.

**Earlier readings looked for.** DECODE itself: none. The copy of the public Cyphersolver project's ledgers taken on 11 Dec 2026: no entry for this record or shelfmark. One web search (Borgomanero, Linz, 1684, armistitium): nothing found. Not searched: printed collections of Imperial or Spanish diplomatic papers. The cipher reading looks new; whether the note is printed somewhere from a clear copy is not known.

**Files.** transcription_p1.txt, transcription_p2.txt, decode.py, decoded_syllables.txt, key.tsv, reading.txt.

