# Quartic n = 39: SAT search (resolved: a girth-5, diameter-3 quartic graph on 39 vertices exists)

Question (now answered YES): does a 4-regular graph of girth ≥ 5 and diameter 3 on 39 vertices exist? If not, then (r, n) = (4, 39) is a second counterexample to Conjecture 4.5.

- `encmaxg.py`: general r-regular max-root encoder, a generalization of the cubic `encmax.py`. The root maximizes the number of edges inside the last BFS layer (K = e22).
- `cubesg.py`: enumerates the orbits of layer-edge sets under the automorphism group of the BFS tree (order 31104). This gives 1455 cubes (`cubesq.txt`). The same code reproduces the 169 cubic cubes.
- `rung.py`: cube runner (CaDiCaL).
- `locate_cube.py`: positive controls. The known girth-5 diameter-3 graphs land in K = 1 (n = 40), K = 4 (n = 38) and K = 6 (Allwright, n = 41).
- `logs/q39K7_all.log`: 892 K = 7 cubes UNSAT (17 not run), then cube 1454 SAT (671 s). The decoded graph is `../../data/ideal_r4_n39.g6` (verified by `code/verify_graphs.py`).
