# Data: four letters between Beaumont and du Tour, 1602-1603 (BnF, Français 20651, ff. 21-24, 34-35, 53, 55-56)
- `paper.md`: source of the paper with the four texts.
- `codes.tsv`: code words and values used (T = in Tomokiyo's table, S = inferred from the sense).
- `B4_letter1.txt`, `B4_letters2_3.txt`, `B4_letter4.txt`: blind sign transcription made for version 2 by three separate Claude runs that saw only the images and `B4_signs.md` (names of sign shapes, no letter values). Page codes: P01-P07 = ff. 21r, 21v, 22r, 22v, 23r, 23v, 24r; P08-P10 = ff. 34r, 34v, 35r; P11-P12 = f. 53r, 53v; P13-P15 = ff. 55r, 55v, 56r. F. 56v is not included.
- `decode4.py`: turns these files into letters with the key alone; result in `decoded4.txt`. Unsolved signs appear as `?`, code words without a value in `< >`. `77` stands in these files both for the number 77 (paix) and for a crossed 7 (Sa Majesté, the King); the paper keeps them apart.
The text of version 1 was read once by applying the key to the enlarged images. For the same cipher with a transcription and a check script see the companion paper on the letters of March 1603.
Reading, tables and draft were made with Claude (Anthropic) from the Gallica images. Mark Vladimir Prizmic is the author and is responsible for the text. The letter key is S. Tomokiyo's. No images are included. Licence: CC BY 4.0.
