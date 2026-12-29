# Data, version 2: seven letters of 1863 from Miles Rock's shorthand notebook (Lehigh SC MS 0400.03, nos. 218, 219, 229, 231, 253, 254, 264)
- `rock.txt`: the reconciled reading, one row per shorthand line. `word?` = tentative, `?` alone = unread.
- `rock.tsv`: one row per word: letter, date, image, line, position, word, status (F/T/U), basis (`both` = the first and the blind second reading gave the same word; `review` = settled on the image afterwards).
- `reading_A_v1.txt`: first reading, as published in version 1. `reading_B_blind.txt`: second reading, before any comparison.
- `pairs.tsv`: the two readings aligned word by word (`agree` = 1 where the word is the same).
- `check.py`: `python3 check.py rock.tsv` recounts the figures; expected result in `check_output.txt`.
- `SIGNS.tsv`: main signs and what each rests on (first reading).
- `paper.md`: source of the paper.
Both readings were made with Claude (Anthropic), the second by a separate agent that was given only the page images and the 1861 manual; they are the same kind of reader and can share errors. No person skilled in Pitman's shorthand has checked them. Mark Vladimir Prizmic is the author and is responsible for the text.
Images: https://exhibits.lib.lehigh.edu/items/show/8421 (No Copyright - United States); none are included. Licence of text and data: CC BY 4.0.
