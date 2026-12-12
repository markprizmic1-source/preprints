# DECODE R2180: read (11 Dec 2026)

**Record:** Vienna, Haus-, Hof- und Staatsarchiv, Staatskanzlei Interiora, Chiffrenschlüssel, Kt. 20, Fasc. 27, f. 55-56.
DECODE lists it as "Non-decrypted", 1670-1679, with no transcription and no key. Three images: two of cipher text,
the third a blank back with the docket "Dupp.to" (duplicate).

## Result

The whole text reads. It is an Italian letter in a syllable cipher, dated "Vitehal, 18 9bre 72" (Whitehall,
18 November 1672, presumably Old Style) and signed "James": James, Duke of York, to "Signore Cavagliere Bernardo",
that is Sir Bernard Gascoigne (Bernardo Guasconi), the English envoy sent to Vienna in 1672 to negotiate the Duke's
marriage with Archduchess Claudia Felicitas of Innsbruck. The writer speaks of "il Re mio Signore e fratello".

Content: he answers Gascoigne's letter of the 25th from Innsbruck; Arlington's letter gives the King's mind on the
articles; he hopes the Emperor will drop one article (the one that includes mutual help, "soccorsi da darsi
vicendevolmente"), says someone "of" a power here (two name signs, probably the Spanish ambassador) assures him
that power will agree to dropping it, and that he is pressing the Earl of Peterborough ("Peterborro") to be ready.
Full text and English sense: `reading.txt`.

## The cipher (see `key.tsv`)

- Letter sign + figure 1-5 = consonant + vowel. Figures 1 2 3 4 5 = a e i o u. Each letter sign stands for the next
  consonant in the alphabet (a = b, b = c, c = d, d = f, f = g, g = h, k = l, l = m, m = n, n = p, p = qu, q = r,
  r = s, s = t, t = v).
- Two-figure numbers are single letters in alphabetical rows: 11 a, 12 b, 13 c, 15 e, 17 r, 18 s; 21 f, 22 g, 24 i,
  26 t, 27 u; 31 l, 32 m, 33 n, 34 o, 35 p.
- Signs: tilde = s; barred h = ch; lone n = es; a sign like "ob" = in; a sign like "ub" = the Emperor (from
  context); two name signs "ep" and "er" (guess: ambassador, Spain).
- A double-crossed stroke over a number marks a real number (18, 9, 72, 25).

## How it was found

By hand, from my own transcription of page 1 (361 signs): the figure after a letter sign is 1-5 only, with 5 rare,
which fits a e i o u in order; the recurring groups then gave "che", "questo", "presente", and the consonant signs
turned out to be the alphabet shifted by one. No search program was used.

## Checks

- `decode.py` on both transcriptions: 842 signs, every letter and syllable sign gets a value from the regular table
  above, none left over. A table this regular cannot be bent to fit, so the fit is strong evidence in itself.
- The plain text is continuous Italian with period spelling (volsuto, medemo, lassar fuora).
- Names inside the text fit one known episode: Arlington, Peterborough, Vienna, Innsbruck, "the King my brother",
  signature James.
- Independent source: the Calendar of State Papers, Venice, for December 1672 (British History Online) reports from
  Vienna on 24 Dec that despatches from London to "Guasconi" lowered hopes for the York-Claudia marriage because
  England would not ratify a clause of mutual assistance between the Emperor and the British king, and from London
  on 2 Dec that Peterborough's departure was held up, and from Paris on 15 Dec that Spain had ratified. That matches
  this letter point by point. (Read through a text extract of the page, not the page image.)
- Page 1 transcription was checked a second time against the scan after the key was known (12 signs corrected).
  Page 2 was first transcribed with the key already known.
- Second look at page 2, 11 Dec 19:32 to 19:34 UTC: all 43 lines compared with the scan again, sign by sign, from
  close-ups. Two signs changed (congiuntura is spelt congiontura; interessi has the sign for "es"). In two places
  the scan seems to show a different sign from the one the sense wants (rimara, le cose). The sense is unchanged.

## Open points

- Opening marks "Iam" and "Qm", the sign "⊥" (twice), the three numbers after the signature: not read.
- "ep" and "er": values guessed from context only. "ub" = Emperor: from context, likely.
- "vu si rispedisse" and "che io ch'haverei" look like slips of the encipherer or of my reading.
- Why a duplicate of the Duke's letter lies in the Vienna key box (intercepted, or handed over) is not known to me.

## Earlier readings looked for

- DECODE: status Non-decrypted, no transcription, no key, no documents (seen 11 Dec 2026).
- Public Cyphersolver files (copy of 11 Dec 2026): no entry for R2180.
- Four web searches (English and German) for the letter, the Gascoigne mission and the Vienna key box: no edition
  or decipherment of this letter found.
- British Library Add MS 34077 (Gascoigne's correspondence 1657-1674, about this marriage): the catalogue summary
  names no item of November 1672. Catalogue only; the manuscript itself may hold the original or a decipher.
- Miscellanea Aulica (London 1702, ed. T. Brown), read 11 Dec 2026 on HathiTrust (New York Public Library scan
  with machine-read text): contents page, a text search for "Peterborough" (13 hits, pp. 72-103) and pp. 84-89
  read in full; pp. 65-107 not paged through one by one.
  - The Duke's letter itself was NOT found printed there. Section II (pp. 65-107) holds Arlington's letters to
    Gascoigne only; the only letters by the Duke listed are his exile letters to Bennet (section III, p. 108 on).
  - The business IS in print there. Arlington to Gascoigne, pp. 85-88, dated "Whitehall, Novemb. 11. 72": the King
    objects to three conditions of state in the marriage project (ratifying anew the Peace of Aix la Chapelle,
    including the Emperor in any peace with the States General, promising him assistance if attacked); Arlington
    told the Spanish ambassador; the courier goes back so that Gascoigne may obtain "a Relaxation of them" and
    have the articles run "free from all Conditions of State", while Peterborough prepares his embassy.
  - Next letter, p. 88 (also printed "Novemb. 11. 72"; seen on the scan; one of the two dates is probably a
    misprint, my inference): the courier would have left on Friday "if the Duke's Letters had been ready" and
    leaves "this Night"; Arlington sends "a Copy of his Dispatch" by the post. Letter of 6 Dec, p. 89: the answer
    "was repeated to you in a Duplicate by the following Post".
  - This fits the record: the Duke's letter is dated 18 Nov 1672, speaks of Arlington's letter, the articles, the
    Spanish ambassador ({ep} di {er}, now better supported) and Peterborough, and the sheet is docketed "Dupp.to".
    The article of mutual help that the Duke names is the third of Arlington's three conditions.
- NOT checked: Arlington's printed Letters (1701), Klopp's Der Fall des Hauses Stuart, the Historical Manuscripts
  Commission reports, Austrian literature on the 1672-73 negotiation. The letter's text may be printed in one of
  them from another copy.
- Bottom line: the substance of the request has been in print since 1702 through Arlington's letters. No earlier
  printing or reading of the Duke's own Italian letter was found; not proven new.

## Files

- `transcription_p1.txt`, `transcription_p2.txt`: my transcription (sign by sign).
- `key.tsv`: the key with a rating for each value.
- `decode.py`: applies the key. `decoded_syllables.txt`: its output.
- `reading.txt`: the letter in words, with an English sense.

