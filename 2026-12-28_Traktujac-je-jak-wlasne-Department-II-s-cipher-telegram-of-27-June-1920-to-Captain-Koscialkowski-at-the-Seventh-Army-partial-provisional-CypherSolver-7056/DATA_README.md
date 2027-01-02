# Data for: CypherSolver 7056 (Ew/6 Nr 26497/II, Warsaw to Captain Kościałkowski, Seventh Army, Wilno, 27 June 1920; CAW-WBH I.301.8.640, part 4, PDF p. 54)

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, working paper v1, 28 December 2026. CC BY 4.0. Partial, provisional reading (the digit order misses the fixed pass rule; see the paper).

- `transcription_7056.txt`: indicator and groups as read from the scan.
- `words_7056.tsv`: every word with its status (exact / supported / conjecture / unread) and the evidence.
- `telegram.py`: the groups, proposed values and word statuses used by check.py.
- `check.py`: recomputes the digit-order search, the shuffled controls (including the best-fit scores of 100 shuffled texts), the test with the telegram's own units removed, the decoding and the word count. Run `python3 -I check.py /path/to/cyphersolver` (needs `targets/kodst1920/fit.py` and `key.tsv`; numpy).
- `check_output.txt`: its output at CypherSolver commit 7ddff14 (key and fit program unchanged at 8d5e059).
- `paper.md`: source of the PDF.

No archive images are included; the scan is public via the CypherSolver catalogue page.

Key, frame counts and fit program: Craig Vander Galien (CypherSolver PR #1926).

The search of the decoded corpus, the drafting and the checks were done with the help of Claude (Anthropic), an AI assistant, working under the author's direction; the author is responsible for the content.
