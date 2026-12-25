# Data for "The Saxon diplomatic cipher of 1841-43 broken" (Prizmic, v1, 25 Dec 2026)
- `groups.json`: the four cipher passages in groups. R5005 from D. Bourdeau's transcription as cut by B. Dudout (dbourdeau/cyphersolver, targets/zeschau1841, CC BY 4.0). R5006, R5007, R5008 from the cipher-lab transcriptions (NoAutopilot/cipher-lab, ciphers/zeschau-seebach-1841/transcription), cut by the same rule, with one digit corrected in R5006 (5587 to 5581). No image is included; none was consulted for this version.
- `key.tsv`: group, value, grade. A = fixed by two or more independent words; B = one word or one context; C = tentative. "-" = null; "," "." "/" = stops.
- `decode.txt`: every group with its value; unread groups stay as numbers.
- `check.py`: `python3 check.py` reprints the counts (`check_output.txt`) and rewrites `decode.txt`.
- The key was worked out by hand by the author with an AI assistant (Claude, Anthropic), which did the decoding passes, the counts and the drafting under his direction.
