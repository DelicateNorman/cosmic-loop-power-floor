# Is there a uniform power floor for embedded cosmic string loops?

[Note for review](proof.pdf) · [Text, formulas and references](proof.md) · [Casper and Allen](https://arxiv.org/abs/gr-qc/9505018v1) · [Recent discussion](https://arxiv.org/abs/2411.16590v2)

The open question is about the total leading gravitational power of **non-self-intersecting** trajectories in flat spacetime. Our positive result requires lower bounds on the two profile diameters. The sequence with arbitrarily small power is for the larger pass-through class and has spatial double points. These two partial results do not decide the embedded problem.

### Verification

Use Python 3 (tested with 3.12.3), SymPy 1.14.0 and python-flint 0.9.0. Run in this directory:

```
python3 -B geometry.py
python3 -B tail.py
python3 -B intervals.py
```

Require successful exit in each case.

- Geometry checks zero drift, the half-period chords 5/3 and 7/3 before scaling, the helicity identity, the projection sign and the geometric series formula.
- Tail uses rational arithmetic, including for the final upper bound, and rejects five bad sets of parameters. It checks the analytic estimates for the specific family, not arbitrary input loops.
- Intervals checks an alternative vertical contour estimate on all 4096 boxes for both signs. At 160 bits expect an upper bound below 0.079 for the variation coefficient, a power bound below 3e−69 in the pass-through example and an enclosure of the ACO benchmark inside (39.00245, 39.00246). The tighter power bound here keeps the exponential instead of relaxing to a dyadic bound.

The field uniqueness argument, common harmonic proof, compactness, the search termination proof and the double-point argument need mathematical review. The very large finite search in §§9–10 is a proof of computability only.

### Sources and development

On 27 December 2026 we checked the source records and the relevant passages of the works in §19, plus available citation lists and arXiv and Crossref searches on cosmic string radiation, minimum power and non-self-intersecting loops. The abstract is the basis for the 1995 conjectures; the arXiv source archive also has just one article page plus separate figures. The search did not locate a resolution for the stated class. Citation searches are incomplete.

[48 selected records](development.jsonl) include [17 research checks](trace.jsonl), program drafts, corrections, progress and the manuscript sections. A coarse contour bound was insufficient, and a longitudinal projector in an initial symbolic test failed the transverse identity. The final programs incorporate the corrections. Use those programs for reproduction.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers including supervision and computing resources, 50% each. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, mathematical derivations, software, writing and verification. Text and data CC BY 4.0; code Apache-2.0.
