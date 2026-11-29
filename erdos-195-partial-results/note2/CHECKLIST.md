# note2.tex: claims → source → status (2026-11-28)

| # | Claim in note2.tex | Source | Status |
|---|---|---|---|
| A | Thm A, part 1: minimal seam form ([8,35], 44 precedences) unsolvable | s22/writeup/cert/seam_min_cert.py; seam_min.cnf/.drat; sha256(16) 30f181941f6b858f; rupcheck2 VERIFIED (107 lemmas); same formula without the units is SAT; verify/seam_min.py: 4 solvers UNSAT | certified (two encoders: seam_min_cert.py and red-team/seam_indep.py give identical clause sets, 6,830 clauses, equal to seam_min.cnf via its map; writeup/cmp_seam.py) |
| A | Thm A, part 2 (block form, any c, any M ≠ 0) | hand proof in the note, from part 1 | proved |
| 2.2 | Lemma 2.2 (SEAMV relaxation) | hand proof | proved |
| 2.4 | Seam-moment lemma, with third region (c0+7M, c0+35M] | hand proof from Thm A | proved (corrected; see below) |
| 3.2 | Prop 3.2: which seams a layout with alternating blocks must solve | s22/huge-seam/NOTES.md §1; re-derived with explicit conditions (a)–(c) | proved |
| 3.3 | Lemma 3.3: block tops of the t≡1 and Theorem H layouts | note 1, Lemma 3.2 computation | proved |
| 3.4 | Cor 3.4: unsolvable SEAMV ⇒ layout (a, t≡1) or unbounded t dead on ((P−1)/n, P/(n−1)) | from 3.2 + 3.3 | proved |
| 3.6 | Question 3.6 (was Conjecture): is n0(a) finite / of order a? Table 1, with non-monotone n0(2) data noted | s22/huge-seam/NOTES.md §3 (n0.jsonl, scanall.log) | evidence (solver; SAT solutions brute-force checked) |
| B | Thm B: Geneson layout (t≡1) dead on (1+√2, 16.55) | Lopez §4 for (1+√2, 28/9) and (3.75, 16.55); our SEAMV(20,63/64/68,·) certificates for (3.1, 3.5789); SW(2,251,70–73) and SW(2,201,54/55), via Lemma 4.1 from note-1 certified instances, for (3.4247, 3.7606] | certified pieces + hand proofs |
| 4.1 | Translation lemma SW(u,w,A) ≅ SW(u−1,w−1,A+1) | hand proof (s20/gap-G NOTES) | proved |
| 4.2 | Remark: exact-rational embedding checks | s20/gap-G/embcheck.py (0 mismatches) | checked |
| C | Thm C (NC: I_u finite, I_u ≺ −u ≺ J_u) | s20/nc-N/NOTES.md §1 | proved |
| 5.2 | Lemma C (compactness / König) | s20/prove-Z/NOTES.md §1 | proved |
| 5.3 | Lemma R (restriction is good) | s20/prove-Z/NOTES.md §1 | proved (the lag/growth add-ons were dropped) |
| D | Thm D: two-stage 2-adic order has no monotone 4AP | agents/ragged-theory/NOTES.md §4; proof re-derived in full | proved |
| Tab 3 | SEAMV certificates (hashes, lemma counts, clause counts) | agents/prove-4/NOTES.md §5 and cert/; agents/prove-4 §5b; s20/gap-G/NOTES.md §1 | certified |
| E1–E5 | Thin-window evidence | s21/big-thin, s21/lns-thin, s21/profile-shift, s22/A2-family, s21/nc-boundary, s22/huge-seam §5, s22/huge-ratio, s22/k-growth | evidence (solutions checked; UNSATs solver-only; profile UNSATs are about restricted problems only) |

## Dropped or changed, and why
- **Seam-moment lemma:** ragged-theory stated it with a third region (c0+7M, c0+21M], based on a 29-demand MUS with z ≤ 21. The z′ = 3p+2q terms of those demands still go up to 35, and the certified statement uses all of [8,35]. The note uses (c0+7M, c0+35M], so the bound is |E| ≥ M out of 43M integers, not out of 29M.
- **Seam lemma form:** the earlier certificate SEAMV(8,8,8,36) puts 0 first. The block form ("[−7,0] before [1,7] before [8,35]", with any order inside the blocks) is now derived from a newly certified minimal formula. That certificate took seconds of CPU.
- **Lemma R:** dropped the claims that restriction makes lag ratio and growth "worse-or-equal". They need care with the shift c and aren't needed.
- **Compactness:** dropped the "Π¹₁ / G_δ" commentary; kept the exact lemma.
- **"Exact prefix invariant" for two-stage tails (CLOSED/PAIR/SINGLE):** omitted. It was checked by brute force only (120 instances), not proved here.
- **Seam claims at thin ratios, n0(a) at a ≥ 4, and the n0 ≈ 6a law:** conjecture or evidence only.
- **The claim that Theorem H dies at every base:** stated only conditionally (Cor 3.4(ii) + Conjecture 3.6). No unconditional claim beyond note 1's (249/74, 50/3) is made.
- **Theorem G right end:** written as the open interval (1+√2, 16.55), matching how Lopez's dead band is stated in note 1. gap-G wrote "(1+√2, 16.55]".

## To check before posting
1. Lopez's corollary covers Geneson's t≡1 layout on (1+√2, 28/9) and (3.75, 16.55); this rests on the literature notes and should be checked against his .tex.
2. Reference [KK] needs full author names and title.
3. Lemma 2.6(ii) in note 1 requires A ≥ N/δ: satisfied as s → ∞, as stated.
4. The note depends on note 1 (arXiv submit/8437365, not yet posted); fill in its arXiv number.

## Changes after the red-team review (note2-fix, 2026-11-28)
- Thm A: second encoder compared; clause sets identical; label stays certified; Table 3 caption updated.
- §8 opening: removed "alternating layouts with ratios below 16.55 are dead"; now states exactly what is proved (Thm B; Theorem H range from Pri1; Prop 3.2 only under condition (b), i.e. unbalanced; Lopez's certified lag 9/2; our 19/4 uncertified).
- Thm B range (5): Lopez's dead band needs ratio a^4 ≥ 200, so it is used as (200^{1/4}, 16.55) ≈ (3.7606, 16.55), not (3.75, 16.55). Range (3) is closed at 200^{1/4} and covers the endpoint; the cover still holds. Pri1 Lemma 2.6(ii) is stated for u0 = 2 with W0/2 ≤ R ≤ W0−1 (checked in Pri1's text), and Cor 2.5 for general u0, so range (3) is supported as written.
- Conjecture 3.6 → Question 3.6, with the non-monotone n0(2) data (10 U, 11 S, 12 U) and n0(4) > 22 stated.
- Intro: "[28/9, 3.75]" → "[28/9, 200^{1/4}]".
