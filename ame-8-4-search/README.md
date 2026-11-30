# AME(8,4): a numerical search (negative result, with a 34-of-35 near miss)

Note: [`ame84_note.pdf`](ame84_note.pdf) (3 pp.). Open Quantum Problems #35. AME(8,4) is the first open case of the AME table.

- **Method.** A partial-stabilizer and logical-state search. It is validated on AME(6,4): it finds and fully verifies states there, while random numerics fail in 80 of 80 runs. Also full-space L-BFGS, basin hopping, symmetric ansätze, and stabilizer annealing.
- **Best state: 34 of 35 balanced cuts maximally entangled**, total defect exactly 3. It is in `data/ame84_best_34of35.npz`; check it with `code/verify_best.py`.
- **Defect conservation.** Penalizing the bad cut moves the defect to another cut. It never vanishes.
- **Stabilizer annealing.** Qubit-pair graph states reach at best defect 6 (530 restarts); Z4 graph states reach at best 13.
- **Lemma.** Hybrid graph states (mixed Z4 / Z2² local groups) can never be AME(8,4).
- **Symmetric subspaces.** PSL(2,7)-symmetric states reach at best 13.76; AGL(1,8)-symmetric states sit at about 18.6.

None of this decides existence.
