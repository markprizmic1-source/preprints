# Data for "Que le Protecteur ne fust point successif": Barrière to Condé, London, 20 November 1654

Licence: CC BY 4.0. Author: Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029).

| file | what it is |
|---|---|
| `transcription.txt` | the 25 cipher lines of Birch, *Thurloe State Papers* ii pp. 721-722 (1742), with their marks; clear text in `<...>` |
| `status.tsv` | one status per cipher group (R read, P probable, U unread), in transcription order, and the reading of each line |
| `key.tsv` | the Condé-Barrière nomenclator of BL Add MS 4200 f. 108 (DECODE R8405, R8406), as read from the DECODE photographs |
| `glossed_lines.txt` | the lines that carry a printed decipherment of the time |
| `corrections.tsv` | the six places where the reading uses a mark other than the printed one |
| `decode.py`, `decode_output.txt` | mechanical decode with the key, no corrections |
| `check.py`, `check_output.txt` | recounts every number in the paper |

The transcription was made by one reader, an AI assistant, from the page images of the 1742 print (Internet Archive, `collectionofstat02thur`). No image is included. The identification of the key with this correspondence is S. Tomokiyo's (cryptiana).

Run: `python3 decode.py > decode_output.txt` and `python3 check.py`.
