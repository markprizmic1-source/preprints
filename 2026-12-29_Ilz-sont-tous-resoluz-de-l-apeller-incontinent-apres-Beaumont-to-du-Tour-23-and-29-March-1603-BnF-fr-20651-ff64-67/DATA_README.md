# Data: Beaumont to du Tour, London, 23 and 29 March 1603 (BnF, Français 20651, ff. 64r-67r)
- `E.txt` (23 March) and `F.txt` (29 March): the cipher passages line by line, one character per sign; `[...]` = code word, `!` = null, `?` = not made out.
- `signs.tsv`: the characters, their letter value and the shape on the page. `codes.tsv`: code words, value and whether it is in Tomokiyo's table (T) or inferred here (S).
- `check.py`: decodes both files with these tables only and compares them with `reading_E.txt` and `reading_F.txt`. Expected result in `check_output.txt`.
- `paper.md`: source of the paper.
Several signs share one letter value. Which of them stands in a given place was noted in one pass and not proof-read, so the choice among signs of equal value can be wrong here and there; it does not change the decoded text. The transcription was not made blind.
Transcription, scripts and draft were made with Claude (Anthropic) from the Gallica images. Mark Vladimir Prizmic is the author and is responsible for the text. The letter key is S. Tomokiyo's. No images are included. Licence of text and data: CC BY 4.0.
