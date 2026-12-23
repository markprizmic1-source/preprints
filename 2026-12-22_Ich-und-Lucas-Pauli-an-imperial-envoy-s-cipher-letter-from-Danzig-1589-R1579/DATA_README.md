# Data for: "Ich und Lucas Pauli nemen unsern Weg mit grosser Gefar": an imperial envoy's cipher letter from Danzig on the way to Moscow, 18 January [1589] (Vienna, Haus-, Hof- und Staatsarchiv; DECODE record 1579, images 7 and 9)

Mark Vladimir Prizmic, working paper v1, 22 December 2026. Licence: CC BY 4.0.

Files
- `R1579_transcription.txt`: the letter by line (L00-L30) and fragment. Each row gives the line, the image the fragment is on (9 = IMG_R1579_I7068_P9, 7 = IMG_R1579_I7066_P7) and the signs. Signs are separated by dots and words by spaces; `~` at the edge of a fragment means that the word runs on in the next fragment; a trailing `?` marks a doubtful sign and a bare `?` a sign not read; `{..}` holds words written in clear or a remark. The rows of one line are in reading order.
- `key.tsv`: sign label, short description of the shape, value, kind (letter, letter group, word sign, open), note.
- `decode.py`: decodes the transcription with the key, one value for each sign, no language model:

      python3 decode.py R1579_transcription.txt key.tsv

- `R1579_decode.txt`: the output of that command: each line by fragment, the joined text, and the counts (31 lines; 67 fragments, 41 from image 9 and 26 from image 7; 1,277 signs in 310 groups; 1,222 letter signs; 7 signs for letter groups; 35 word-sign occurrences; 8 occurrences of open signs; 5 signs not read; 15 doubtful signs).

The transcription was made from the two DECODE images by one reader, an AI assistant, and has not been checked by a second reader or against the original. The labels L and M (l, m) and Y and Yh (g, h) differ by one stroke and were in many places chosen by the word. No image of the document is included.
