Data files for: Mark Vladimir Prizmic, "Four letters of the Marques de los Balbases to Baltasar de Fuenmayor
(Nijmegen, 1677 to 1678): a corrected key and complete readings", 12 December 2026.

The letters: Brussels, State Archives of Belgium, Secretairerie d'Etat et de Guerre, inv. no. 2559, DECODE
records R992, R996, R997 and R998.
- tokens/R99x.txt: new transcription of the cipher groups, made from the DECODE scans on 11 Dec 2026
- key_added_here.tsv: values added to or changed in the public Cyphersolver key, with the basis for each
- scripts/fm_decode.py: applies the key to a token file (python3 scripts/fm_decode.py tokens/R998.txt)
- scripts/margin_check.py: scores a key against the contemporary margin decipherments of the ten margined letters
- scripts/diff_public.py, ctx.py, unknowns.py: comparison and search helpers
- work/R99x_dec.txt: decoder output; work/margin_check.txt: margin-check output; work/second_pass.md: notes
  of the second and third looks at the scans
- reading/R99x.md: the readings, English summaries and open points
- README.md: working notes

Not included: the public Cyphersolver project's own files (its key file, transcriptions of the ten margined
letters and notes), which the scripts expect in a folder named prior-art-cyphersolver/ beside these files
(key.json, and tx/R985.txt to R998.txt). They are the project's work and should be taken from its repository,
target "balbases1677". No images are included.

The transcriptions were made by one reader, an AI assistant (Claude, Anthropic) working at the author's
direction, and have not been compared with the scans by a second reader. The counts in the summary lines of
README.md were written before the third look at the open places; the paper and the reading files give the
current state (three places unread, six readings probable only).

