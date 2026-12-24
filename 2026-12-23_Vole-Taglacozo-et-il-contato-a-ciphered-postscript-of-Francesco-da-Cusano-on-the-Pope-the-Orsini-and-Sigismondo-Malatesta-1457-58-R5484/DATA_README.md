# Data for "Vole Taglacozo et il contato, et non dinari": a ciphered postscript of Francesco da Cusano (DECODE R5484)

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), v1, 23 December 2026. The slip is Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 10 (DECODE record 5484). The key is the sheet "Zifra cum Francisco de Cusano ducali familiari", Cremona, Biblioteca Statale, ms. Albertoni 97, f. 39r (DECODE record 2853).

| file | what it is |
|---|---|
| `signs.txt` | the 15 cipher lines (L2 to L16). Each sign is written `label=value`, signs separated by ` | `. The label is a shorthand for the shape (explained in the file's head); the value is the plain letter or syllable, a word or name sign in capitals, `?` for a sign not read, a trailing `?` for a doubtful reading. `[..n]` = n signs lost; `{...}` = clear text of the original |
| `check.py` | `python3 check.py signs.txt` prints the decoded lines and recounts every number given in the paper |
| `check_output.txt` | its output |

No image of the document is included. The table was made by one reader, an AI assistant, from the DECODE images, and has not been checked by a second reader.
