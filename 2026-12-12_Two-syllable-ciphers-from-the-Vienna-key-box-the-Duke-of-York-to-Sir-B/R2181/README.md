# DECODE R2181: Spanish syllable cipher of 1684, read

**Record.** Vienna, Haus-, Hof- und Staatsarchiv, Staatskanzlei Interiora, Chiffrenschluessel, Kt. 20, Fasc. 27, f. 57-58. Dated 1684. Three images, 132 lines, all in cipher. DECODE status on 11 Dec 2026: non-decrypted, no transcription, no key.

**Result.** Read in full on 11 Dec 2026, by hand (frequency counts and pattern words, no search program). The text is Spanish.

**What it says.** A note written for a "Vuestra Excelencia" who is not named. It quotes at length a letter of the King of Spain (Carlos II) to the Emperor (Leopold I): the King gives up his objections and leaves the settling of a truce with France entirely to the Emperor, asks to keep Courtrai if both Courtrai and Dixmude cannot be had (it covers Ghent) and concedes even that if there is no other way, and asks for a guarantee league of the Empire's princes and free cities and the powers of Europe. He has answered the Count of Mansfeld and the Marquis of Borgomanero only in limited terms, "because it is not right to trust the whole to anyone but Your Majesty, whom I regard as another self." The note then reports the Emperor's reply in his own hand: thanks, regret that the letter came so late, and a promise to keep working for the truce. The business is the Truce of Ratisbon (Regensburg) of August 1684. Full text and an English summary are in reading.txt.

**The cipher.** Each sign is a letter and a figure. The letter stands for the plain letter before it in the alphabet (b = a, c = b, and so on). Figure 2 means the letter alone; figures 4 to 8 add a, e, i, o, u after the consonant; two dots over the sign put the vowel first. Figure 9 signs are punctuation. About 35 three-letter code words stand for titles, powers and dates (fen lom = V. Magestad, lum = Rey, gam = Francia, bas = Aliados, bos = tregua). Table in key.tsv.

**How it was found.** Figure counts pointed to 4 to 8 as the five vowels and 2 as "no vowel". Repeated groups then fixed the letters: tantos / tantas, universal, por la / por lo / por el, and the ending -cion. The next-letter rule fell out of those and was confirmed by everything else.

**Checks.**
- decode.py, rerun on the four transcription files: 2,398 signs, every sign that is not a code word, a punctuation mark or a struck-out sign decodes under the one fixed rule. Result in decoded_syllables.txt.
- The output is continuous, grammatical Spanish over all 132 lines, and the names fit the date: Borgomanero was the Spanish ambassador at Vienna and Mansfeld the Imperial ambassador at Madrid in 1684; Courtrai and Dixmude were the places at issue in the truce (the last three from general knowledge, not looked up here).
- Image 1, lines 1 to 28, were first transcribed before the key was known and then compared with the scan again with the key known.
- Second look, 11 Dec 19:20 to 19:26 UTC: every line of images 2 and 3 was compared with the scan again, sign by sign, from close-ups. Four signs changed in 92 lines (vendri to vendre; the scan has 've-ni-on' where the sense is 'union'; one semicolon is a stop; 'de ste' is 'del este' on the scan). None changes the sense. Lines 29 to 40 of image 1 were compared again too (19:27 UTC): no change. So every line of the record has now been compared with the scan twice.

**Not checked, and doubts.**
- Code-word meanings are guesses from context. Unread: tem, zam, con, gum, hem, der, ham, din, ten, has, xi, yus, nep, and the date marks k9 and r4. So the dates of the letters and the place names in the dating lines are not read.
- Who "Vuestra Excelencia" is, and who wrote the note, is not established. The sentence on image 3 "como lo referira mas ampl[..] distintamente V. Excel.a" can be read as "by" or "to" His Excellency.
- Ten signs are marked "?" in the transcriptions (read by sense). A sign written like f4 / f7 is read cha / cho (fecha, dicha, hecho, mucho); one written b9 is read ch (Christiandad). Odd spellings that are on the scan itself, so the cipher clerk's and not mine: "propriso" for proprios (image 1, line 30), "restituygan" (line 36), "no es puedan" (line 38), "puntulamente", "venion" for union, "coneato" (image 2, left lines 17 to 18; meaning not clear, perhaps colorado or conato).

**Earlier readings looked for.** DECODE itself: none. The copy of the public Cyphersolver project's ledgers taken on 11 Dec 2026: no entry for this record or this shelfmark. Two web searches for a printed text of the King's letter (Spanish key phrases; English description): nothing found. Not searched: Spanish and Austrian printed source collections, and archive catalogues (Simancas, Estado). So the cipher reading looks new; whether the King's letter is in print somewhere is not known.

**Files.** transcription_p1.txt, transcription_p2_left.txt, transcription_p2_right.txt, transcription_p3.txt (signs as read from the scans); decode.py; decoded_syllables.txt; key.tsv; reading.txt.

The same cipher is used in R2182 (f. 59 of the same bundle), a Latin note on the same business; it confirmed the key and fixed two code words (bos = truce, bas = allies).

**Second look.** After the first pass, three places on image 2 (left page lines 2 to 4 and 17 to 19, right page lines 33 to 38) and the code words bos / bas on images 1 and 2 were compared with the scan again; the readings held, except that the word for the allies is bas, not bos (corrected).

