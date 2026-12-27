# Related work and proof dependencies

The question is whether stabilizer probes can match arbitrary preparations **on the same known family of losses**. Three bodies of work inform different parts of the answer. The [bibliography](sources.bib) supplies records for the papers below.

## Sensitivity after erasure

* [Shettell and Markham](https://arxiv.org/pdf/1908.05047), Eq. (7) and Appendix D, connect graph-state sensitivity to identical neighborhoods and derive erasure formulas. [Zang et al.](https://arxiv.org/pdf/2507.02829) examine partitioning GHZ probes into smaller subensembles under noise. Here the benchmark optimizes over arbitrary partitions and their flagged mixtures. The [converse](../science/converse.md) also covers protected stabilizer qubits and arbitrary final single-site rotations of the input.
* [Ouyang and Rengaswamy](https://arxiv.org/pdf/2007.02859), Theorems 4 and 7, use shortened codes and weight distributions to study deletions. [Nair and Gu](https://arxiv.org/pdf/2306.15256), Theorem II.1, establish the role of orthogonal number labels in phase-covariant optical sensing. The [Gaussian argument](../science/witness.md) uses these conditional-weight and label ideas in a qubit model. It gives one input law and a different independent score for every mask.
* [Quantum Erasure Budget Metrology](https://github.com/GoGoKo699/Quantum-Erasure-Budget-Metrology/blob/6898521d143c52e3cd5bf159e87546a413f885ba/science/optimal-probe.md) gives the exact worst-case QFI over all sets of a prescribed size. Its hypergeometric sampling step uses uniform subsets. The [full-circle comparison there](https://github.com/GoGoKo699/Quantum-Erasure-Budget-Metrology/blob/6898521d143c52e3cd5bf159e87546a413f885ba/science/global-phase.md) likewise retains the complete set of positions at each count. Replacing those sets by a structured list removes the full permutation symmetry.
* [Wysocki, Chwedeńczuk and Płodzień](https://arxiv.org/pdf/2602.09086) study scrambling after signal encoding. In our timing model erasure occurs before the next control. This distinction matters because a unitary between sensing and loss could move the signal into protected storage.

## Combinatorics and storage

The external step in the [rectangle argument](../science/geometry.md#estimating-the-rectangle-area) is the Frankl–Rödl forbidden-intersection theorem in the two-family form of [Keevash and Long, Theorem 7](https://people.maths.ox.ac.uk/keevash/papers/franklrodl.pdf#page=3). A theorem bounding just one family would leave the set of surviving groups and the set of sparing masks unrelated.

[Cleve, Gottesman and Lo](https://arxiv.org/pdf/quant-ph/9901025), Eq. (1), supply the three-qutrit sharing code. The [storage step](../science/receiver.md#store-the-seeds-inside-the-array) places the three shares in separated regions and assigns a constant physical excitation to each. Both features are needed when the storage qubits also sense the field.

## From a fringe to a global estimate

[Tóth and Apellaniz](https://arxiv.org/pdf/1405.4878v4), ``2.2 and 4, explain the pure-state variance formula, GHZ sensitivity and measurement choice. [Direkci et al.](https://arxiv.org/pdf/2407.06006), in their discussion of varying block sizes, describe dyadic GHZ resources with extra repetitions at coarse scales. The [global estimator](../science/global.md) uses the same allocation principle with a different signal. Its proof needs uniform slope, curvature and a bound on future motion after an incorrect decision, since even equal-sized blocks need not give identical response curves.

These comparisons identify ingredients and differences in assumptions. The claim here is the common-mask separation proved in the [scientific account](../science/README.md). It is limited to the specified family.
