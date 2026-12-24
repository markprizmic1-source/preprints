# Data for "Per aprire el paso": an informer's note on Pisa, Venice and a bastion under Bibola, written half in a cipher of digits (DECODE R5554)

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), v1, 23 December 2026. The note is Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 80 (DECODE record 5554). No key was used; the values were found from the note.

| file | what it is |
|---|---|
| `transcription.tsv` | the 21 lines in order. Columns: line; para; kind (cipher = one cipher word, clear = a clear passage); tokens (the signs of a cipher word as cut, X = not read); reading; doubt (1 = doubtful or partly unread); note |
| `key.tsv` | the 19 signs: sign, plain letter, kind (single character or pair of digits) |
| `decode.py` | prints the note line by line from the two files |
| `check.py` | recounts every number given in the paper |
| `decode_output.txt`, `check_output.txt` | their output |

No image of the document is included. The transcription was made by one reader, an AI assistant, from the DECODE image, and has not been checked by a second reader.
