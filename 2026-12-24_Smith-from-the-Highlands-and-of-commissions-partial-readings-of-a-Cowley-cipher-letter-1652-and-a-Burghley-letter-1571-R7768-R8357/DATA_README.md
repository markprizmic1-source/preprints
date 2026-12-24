# Data for the working paper on DECODE records 7768 and 8357

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029).

- `R7768_numbers.tsv`: the 23 code numbers of the two Cowley letters (BL Harley MS 7003 ff. 314-315; DECODE 7768 and 7769), one row each: run, position, number, context, reading, status (read, candidate, unread).
- `R8357_signs.tsv`: the two cipher items of Burghley's letter of 2 September 1571 (BL Harley MS 260 f. 143v; DECODE 8357), one row per sign: the sign as printed by Digges (1655, p. 133), the sign as copied in the letter-book, reading, status. Sign names: box_a, box_b, box = the square signs; cup = the open-topped sign; Pi = the hooked Π-like sign; r = the reversed-L sign; broken = the small broken sign in Digges.
- `p245_alignment.tsv`: the known-plaintext alignment of Digges p. 245 with Read (1925) i. 238.
- `check.py`: recounts every figure in `paper.md` (Python 3, no other packages): `python3 check.py`. `check_output.txt` is its output.
- The chance test of section 3 needs a word list: `python3 check.py corp.txt`. The list used (1.61 million words, not included) is the archive.org OCR text of Digges 1655, Read 1925 vol. i (`mrsecretarywalsi0001cony`), the Nicholas Papers vols. i-ii, Thurloe's State Papers vol. i and the Calendar of the Clarendon State Papers vol. ii, lower-cased, letters only, one word per token.

The transcription of the Cowley numbers is CypherSolver's (`targets/conley1652`, MIT licence), checked against the DECODE images. The signs of DECODE 8357 were taken down by one reader, an AI assistant, from the DECODE image and the archive.org scan of Digges; there is no independent second reading. No archive images are included. Licence of these files: CC BY 4.0.
