# Data: seven letters of 1863 from Miles Rock's shorthand notebook (Lehigh SC MS 0400.03)
- `rock.txt`: reading, one row per shorthand line. `word?` = tentative, `?` alone = unread.
- `rock.tsv`: one row per word (letter, date, image, line, position, word, status F/T/U); made from `rock.txt` by `build.py`.
- `check.py`: `python3 check.py rock.tsv` recounts the figures; expected result in `check_output.txt`.
- `SIGNS.tsv`: signs and what each rests on.
- `paper.md`: source of the paper.
One reading; no second reader. The reading was made with Claude (Anthropic), working from Lehigh's online images; Mark Vladimir Prizmic is the author and is responsible for it.
Images: https://exhibits.lib.lehigh.edu/items/show/8421 (No Copyright - United States); none are included. Licence of text and data: CC BY 4.0.
