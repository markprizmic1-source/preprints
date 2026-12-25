# Data for: two intercepted sheets in the Venetian cipher A = Z10 (TNA SP 106/10, ff. 186-187 and 199; DECODE R704, R723)

Licence: CC BY 4.0 (these files). No manuscript image is included.

- `paper.md`: source of the note.
- `r704_transcription.txt`: R704, one line per numbered line of the sheet, each group with the English codebreaker's syllable above it (`group=gloss`; `~` struck out, `?` doubtful).
- `r723_transcription.txt`: R723, groups only (third pass; version 1 of this deposit had the first pass).
- `key_z10.tsv`: the decipher side of the Venetian key sheet A = Z10 (ASVe, Consiglio dei Dieci, Cifre, chiavi e scontri di cifra, busta 1, f. 3), read by me from Figure 1 of P. Bonavoglia, "Ottavian Medici and the decline of Venetian cryptography", HistoCrypt 2023. The sheet is of about 1599; the figure and its publication are Bonavoglia's. The five syllables of each row are filled in by the sheet's own rule; `?` marks an entry I could not read with confidence.
- `r704_decode.txt`, `r723_decode.txt`: the two sheets read with that table, group by group.
- `r704_sense.tsv`: for each line of R704, how many groups I can place in a connected Italian phrase (a judgment).
- `check.py`: recounts every number in the note (`python3 check.py`); `check_output.txt` is its output.

The transcription was made by one reader, an AI assistant, from the DECODE images, and has not been checked by a second reader.
