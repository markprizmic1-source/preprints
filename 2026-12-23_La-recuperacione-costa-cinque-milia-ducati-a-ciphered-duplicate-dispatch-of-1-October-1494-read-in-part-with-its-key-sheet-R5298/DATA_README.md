# Data for the R5298 working paper (v1, 23 December 2026)

- `reading.txt`: the reading, one line per line of the document. Plain words are cipher letters read; a word ending in `?` is read with doubt; each `.` is one letter not read (the number of dots is an estimate from the length of the gap); `[X]` is a word sign, a null or an unidentified sign; `{...}` are words written in clear in the document; `(...)` is damage.
- `key.tsv`: the alphabet of the key sheet DECODE R5300 as read from the sheet.
- `check.py`: recounts every number in the paper from `reading.txt` and checks the pattern of `key.tsv`. Run `python3 check.py`.
- `check_output.txt`: its output.

How the reading was made: by one reader, an AI assistant (Claude, Anthropic) working for the author, from the images on the DECODE site, viewed line by line at about 2.5 times and in the weak places at about 4 times. No image was saved or is reproduced. The reading was not checked by a second reader. The count is of plain letters, not of cipher signs: where a place is not read, the number of letters is judged from its length, so the totals are estimates.

Licence: CC BY 4.0.
