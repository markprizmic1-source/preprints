# Working note: a Polish General Staff cipher telegram to Vienna, 20 November 1920, read in part (Kod St I; CypherSolver 6316)

Mark Vladimir Prizmic, 29 December 2026. **A partial reading: 8 of 16 words (50.0%), 30 of 39 code units (76.9%).** The sense of the telegram is not recovered. GitHub only; no DOI. CC BY 4.0.

**Document.** Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 1, PDF p. 115. Dispatch 53389, Sz. 53389/II, 20 November 1920. Addressed in clear "VIENNE pour Ołowski" (the CypherSolver catalogue has "Okowski").

**Code.** *Kod St I*, table by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Digit order 7625018934, found by a search of all orders: margin 54.7, 55.1 above the best of ten shuffled texts; 21 key units against 14 at best in 2,000 random orders. The order is safe; the holes are units that the key does not have.

**Text as far as read**

> Proszę [4909] o [9519][5150] i now-[2906]-mi-[7093]-a ([0962]-ch-t-gra-u [4857]-ga-r) od Nim-l-le-ra [4258]-go pra-[7145] do prze-robi-enia CE-HA-K.

*Please [..] for [..] and [..] ([..]chtgrau [..]gar) from Nimller [..] to be worked over. CHAK.*

- [ ] is a unit that is not read. A word with a hole is not counted as read; CHAK is counted, though its meaning is not known.
- The words in brackets may be a German colour name (*..chtgrau*) or a personal name. Neither is proved.
- *Nimller* is given as spelled.
- A telegram of 25 November to Vienna (6315) orders money for a Mr *Sowski*. He may be the same man as Ołowski, but the spelling differs.

**Status.** Not a first decipherment of the code. No other reading was found on 29 December 2026 (CypherSolver at commit `b493608da0` and its issues, GitHub code search, Zenodo, the AI Decipherment Register, web). The Vienna files and the Piłsudski Institute were not searched.

**Doubtful figure.** Group 7 is 87827 or 37827: its first figure is under a stain.

**Files.** `transcriptions.txt`, `orders.tsv`, `values.tsv`, `emendations.tsv` (one filler unit), `texts.md`, `check.py` and its output. Run: `KODST=path/to/cyphersolver/targets/kodst1920 python3 check.py`.
