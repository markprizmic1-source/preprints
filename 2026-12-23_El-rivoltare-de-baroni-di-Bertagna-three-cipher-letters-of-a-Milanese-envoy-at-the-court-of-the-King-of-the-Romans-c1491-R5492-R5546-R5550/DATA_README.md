# Data for the working paper on DECODE R5492, R5546 and R5550 (ASMi, Carteggio Visconteo-Sforzesco, cart. 1598, nos. 18, 72, 76)

Version 1, 23 December 2026. Author: Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence: CC BY 4.0.

No image of the letters is included. The images are at https://de-crypt.org (records 5492, 5546, 5550; login needed).

## Files

| file | what it holds |
|---|---|
| `paper.pdf`, `paper.md` | the working paper and its source |
| `transcription.tsv` | every sign: record, line, position in the line, label. Lines of R5550 page 2 are P2L1 to P2L6 |
| `key.json` | the key: `base` (label to value; an empty value is a null, `?` is no value) and `over` (values that differ in one record) |
| `key.tsv` | the same as a table, with the count of each sign in each record |
| `reading.txt` | the reading line for line. Spaces are word division; `{...}` signs that have values but give no accepted word; `[x]` one sign too many or wrong inside a word that is read; CAPITALS word signs (CHE, NON, PER, ET, VE = the person addressed); LL one sign for ll; `?` a sign without a value |
| `corrections.tsv` | the 46 sign labels changed after the first transcription: record, line, first-pass signs, corrected signs, and the ground (`image` = a second look at the image; `sense` = the word alone) |
| `decode.py` | prints what the key gives for each line |
| `check.py` | tests that `reading.txt`, without spaces and brackets, is exactly what the key gives for `transcription.tsv`, and recounts the numbers of the paper |

Run `python3 check.py` in this folder. Expected last lines: 1,790 signs, 176 nulls, 1,614 value-bearing, 1,452 in read words (90.0%), 8 slips (strict 89.5%), 162 unread; 62 sign forms, 58 lines; 46 corrected labels, 14 from the image, 32 from the sense only.

## Sign labels

The signs are drawn shapes; the labels are ASCII stand-ins.

- A slash after a letter is the crossed tail that hangs from it (`d/`, `m/`, `x/`); two slashes the tail with two cross strokes (`m//`, `R//`).
- `x` curled x; `X` the same with a dash and dot above; `Q` q with a bar under it; `q+` q with a crossed descender; `D` d with a bar above; `H` h with a double-barred ascender, `h1` h with one bar, `h` plain h; `y` a psi, `Y` a psi with a dot; `8+` an 8 crossed or underlined; `P` p with a bar under it, `PP` two such joined, `Pp` p with a crossed stem, `p` plain p; `I` a heavy P-like I; `T` a T; `N` a capital N; `R` a capital R; `π` a pi; `-c` c with a dash before it; `o+o` two o joined by a cross; `ii` two short strokes; `t^a`, `t^c`, `b^c`, `b^o`, `b^u`, `h^u` a letter with a small raised letter; `3`, `4`, `6`, `7`, `8`, `9`, `+` shapes like those characters; `s` a long s; `?` a sign at a hole.

## How it was made

One reader, an AI assistant working under the author's direction, transcribed the three letters from the DECODE images shown on screen (no image was stored), found the key by a simulated annealing search on a five-letter model of Italian and then by hand from words, and read the text. Lines 1 to 15 of R5550 and lines 1 to 4 of R5546 were read twice; the rest once, with second looks at single places. No second reader has checked the transcription.
