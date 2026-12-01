Checks for Theorem 22 (layer r = n-3) and the quadratic inequality Q(H) >= M_2.
- weights_q2.py: Lemma 20 numerically, for 5 <= n < 600: W(a,b) > (b-a)^2 when a+b >= 4, and W(0,b) >= b^2(1-2/(n-2)) for b <= 3.
- exhaustive_q2.py: for n <= 10, every connected G with r = n-3 (input: geng graphs with k = n - s/2 edges, read as the complement H). Reports min eps/c and violations of eps/c >= M_2 or Q >= M_2. There were none.
- exhaustive_Q.py: the same for general q = n-1-r. Run for q = 3 (7 <= n <= 10) and q = 4 (9 <= n <= 10): min Q = min eps/c = M_2 in every case.
Usage: geng -q n k:k | python3 exhaustive_Q.py n q s   (with k = (qn - s)/2)
- lincheck.py, lincheckw.c: the scalar inequalities and per-pair weight-loss bounds for Theorem 29 (n >= 128q). 0 failures over 3.3e7 pairs.
- dsoann.c: simulated annealing on the true DSO excess. For q = 2, 3 (n up to 40) it reaches exactly M2 and never goes below. For open cases (q = 4..15, n <= 40) it never goes below M2 either.
- sigmin.c: exhaustive minimum sigma index from geng output.
- lin32check.py, lin32w.c: the n >= 32q version of Theorem 29. Scalar inequalities for q <= 80, and per-pair losses over 6.5e7 pairs. No failures.
