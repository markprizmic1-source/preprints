# Data: letter no. 217 (27 July and 10 August 1863) from Miles Rock's shorthand notebook (Lehigh SC MS 0400.03, images 5-7)
- `rock.txt`: the reconciled reading, one row per shorthand line. `word?` = tentative, `?` alone = unread, `|x` = longhand label of a figure (not counted).
- `rock.tsv`: one row per word: letter, date, image, line, position, word, status (F/T/U; L = figure label), basis (`both` = both blind readings gave the word; `review` = settled on the image afterwards).
- `reading_1_blind.txt`, `reading_2_blind.txt`: the two readings before any comparison. `pairs.tsv`: the two aligned word by word.
- `check.py` recounts the figures; expected result in `check_output.txt`. `build.py` (with `align.py`) makes `rock.tsv` from `rock.txt`.
- `paper.md`: source of the paper.
Both readings were made with Claude (Anthropic), by two separate agents that were given only the page images and the 1861 manual; they are the same kind of reader and can share errors. No person skilled in Pitman's shorthand has checked them. Mark Vladimir Prizmic is the author and is responsible for the text.
Images: https://exhibits.lib.lehigh.edu/items/show/8421 (No Copyright - United States); none are included. Licence of text and data: CC BY 4.0.
