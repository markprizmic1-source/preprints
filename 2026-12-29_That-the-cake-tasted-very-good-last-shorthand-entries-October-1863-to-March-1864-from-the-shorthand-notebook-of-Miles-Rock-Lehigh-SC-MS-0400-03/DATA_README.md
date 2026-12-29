# Data: no. 250, the resolutions of 5 January 1864, no. 275 and the short notes (October 1863 to March 1864) from Miles Rock's shorthand notebook (Lehigh SC MS 0400.03)
- `rock.txt`: the reconciled reading, one row per shorthand line. `word?` = tentative, `?` alone = unread.
- `rock.tsv`: one row per word: letter, date, image, line, position, word, status (F/T/U), basis (`both` = both blind readings gave the word; `review` = settled afterwards).
- `reading_1_blind.txt`, `reading_2_blind.txt`: the two readings before any comparison. `pairs.tsv`: the two aligned word by word.
- `check.py` recounts the figures; expected result in `check_output.txt`. `build.py` (with `align.py`) makes `rock.tsv` from `rock.txt`.
- `edits*.txt`: changes made to one of the readings when the disputes were settled (old => new).
- `paper.md`: source of the paper.
Both readings were made with Claude (Anthropic), by separate agents that were given only the page images and the 1861 manual; they are the same kind of reader and can share errors. No person skilled in Pitman's shorthand has checked them. Mark Vladimir Prizmic is the author and is responsible for the text.
Images: https://exhibits.lib.lehigh.edu/items/show/8421 (No Copyright - United States); none are included. Licence of text and data: CC BY 4.0.
