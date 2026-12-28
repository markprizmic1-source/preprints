# Data for: "Enciphered with the word Metus": Latin key words that name the next digit order in Kod St I (1920)

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| changes.tsv | Every change of digit order examined: telegram, source, group at the change, next order, units of the word (in the code's own frame), their values, the word, status, and the units before it |
| check_words.py | Repeats every count in the paper, the shuffle test and the test of later telegrams against the first table |
| check_output.txt | Its output at CypherSolver commit 86d997c604 |
| paper.md | Source of the paper |

Run: `python3 check_words.py` (standard library only). With `KODST=cyphersolver/targets/kodst1920` set, it also counts which words rest on the published key alone and how many orders are first orders of other telegrams.

Credits. The Kod St I table, the digit-permutation model, the repeated-digit key-change group and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b); the texts of those targets are the source of most rows.

Method note. The transcriptions, fits, searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content.
