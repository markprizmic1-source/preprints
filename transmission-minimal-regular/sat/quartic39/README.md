# Quartic n = 39: partial SAT search (open)

Question: does a 4-regular graph of girth ≥ 5 and diameter 3 on 39 vertices exist? If not, then (r, n) = (4, 39) is a second counterexample to Conjecture 4.5.

- `encmaxg.py`: general r-regular max-root encoder, a generalization of the cubic `encmax.py`. The root maximizes the number of edges inside the last BFS layer (K = e22).
- `cubesg.py`: enumerates the orbits of layer-edge sets under the automorphism group of the BFS tree (order 31104). This gives 1455 cubes (`cubesq.txt`). The same code reproduces the 169 cubic cubes.
- `rung.py`: cube runner (CaDiCaL).
- `locate_cube.py`: positive controls. The known girth-5 diameter-3 graphs land in K = 1 (n = 40), K = 4 (n = 38) and K = 6 (Allwright, n = 41).
- `logs/`: results. Cubes with K = 7 are UNSAT. Cubes with K ≤ 6 take minutes to hours each and are not done.
