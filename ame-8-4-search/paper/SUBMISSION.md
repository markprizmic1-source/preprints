# Submission materials: "Uniform-amplitude AME states of eight ququarts: orthogonal arrays, additive codes and exclusions"

## arXiv (submitted)
- **Submitted** Wed 2 Dec 2026, 17:18 EST, as `submit/8466732` (confirmation e-mail received). Status: submitted, awaiting moderation. Announcements are at 20:00 ET, Sunday–Thursday; earliest possible is Thu 3 Dec.
- Uploaded package: `arxiv_ame84_uniform.tar.gz` at commit 2d158ac (sha256 84b8c132…5b30). arXiv compiled it with pdflatex, TeX Live 2025: 10 pages, no overfull boxes, no undefined references.
- Primary category: math.CO. arXiv's classifier suggested quant-ph as primary; we kept math.CO. Moderators may still reclassify.
- Cross-list: cs.IT (= math.IT). quant-ph could not be added: the account's groups are econ, cs, stat and math, and the physics archive was not offered.
- MSC: 94B60 (Primary) 05B15, 81P40 (Secondary).
- License: arXiv non-exclusive distribution licence 1.0.
- Comments: "10 pages, 1 table. Code, classifications and certificates: https://github.com/markprizmic1-source/preprints/tree/main/ame-8-4-search".
- AI use is disclosed in the acknowledgements.

### Abstract (as submitted; arXiv renders the $…$ with MathJax)
The existence of an absolutely maximally entangled state of eight four-level systems, AME(8,4), is the smallest open case in the existence table of AME states, and stabilizer AME(8,4) states are known not to exist. We study states whose nonzero amplitudes all have the same modulus. Their support is an orthogonal array OA$(256\lambda,8,4,4)$, and the Delsarte bound forces $\lambda \geq 2$. For $\lambda = 2$ we prove four results. First, the support cannot be additive under any labelling of the local alphabets. Second, no group code of size 512, with any choice of $\mathbb{Z}_4$ or $\mathbb{Z}_2^2$ structure on each coordinate, is an OA$(512,8,4,4)$. Third, every OA$(512,8,4,4)$, linear or not, has affine $\mathbb{F}_2$-dimension at least 14. Fourth, the AME condition is equivalent to a rectangle decomposition of the support for every balanced cut, together with a linear system for the phases on the torus whose solvability we decide exactly. For $\lambda = 4$ we classify the additive supports: there are exactly 1579 inequivalent additive OA$(1024,8,4,4)$, and none of them carries $\pm 1$ amplitudes giving an AME(8,4) state. The third result and the $\lambda = 4$ result are computer-assisted; the third is backed by exact Farkas certificates checked by an independent verifier in integer arithmetic. All code, classifications and certificates are public.

## Journal: Quantum Information Processing (Springer)
- Springer accepts free-format first submissions, so the article class is fine.
- If accepted, convert to the Springer Nature template (`sn-jnl.cls`, style `sn-mathphys-num`).
- Suggested referees (check for conflicts first): S. Ball (UPC Barcelona), F. Huber (Jagiellonian), S. Kurz (Bayreuth), K. Życzkowski (Jagiellonian), D. Goyeneche.

### Cover letter (draft)
Dear Editor,

Please consider the enclosed manuscript, "Uniform-amplitude AME states of eight ququarts: orthogonal arrays, additive codes and exclusions", for publication in Quantum Information Processing.

Whether an AME(8,4) state exists is the smallest open case in the AME existence table. Stabilizer constructions are already excluded. We study the natural non-stabilizer family of uniform-amplitude states and translate the question into one about orthogonal arrays OA(512,8,4,4) and OA(1024,8,4,4). We prove three exclusions:
- no additive or group-code support of size 512 works, for any phases;
- every OA(512,8,4,4) has affine F2-dimension at least 14;
- none of the 1579 classified additive supports of size 1024 admits a real-amplitude AME state.

The computer-assisted steps come with exact certificates and an independent verifier. All code and data are public.

The results narrow the search space for AME(8,4) and give methods (rectangle decomposition, deep-hole Fourier certificates) that apply to other open AME cases.

Sincerely,
Mark Vladimir Prizmic
