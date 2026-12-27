# Thirty milestones in loss-tolerant phase sensing

The first 11 milestones build the background from one rotating qubit to the complete comparison of probes. The other 19 trace the innovation from a single loss pattern to the opposing information bounds, then assemble a receiver for an unknown phase. The longer second phase keeps the impossibility proof and the construction visible as separate arguments.

Section numbers refer to the [Tóth–Apellaniz review](README.md#one-educational-source). Each question gives an understanding target, its dependencies and its role in the argument. Detailed proofs live in the [science guide](../science/README.md).

## Phase I · Background and preliminaries

### M01 · What does a qubit record?

A relative phase survives comparison with a reference component. A global phase drops out. This starting point explains the shift and sign between excitation number and collective spin in the [notation bridge](README.md#one-educational-source).

### M02 · How does a measurement turn phase into information?

Use M01 to connect binary outcome probabilities and their derivatives to classical Fisher information. This gives a common scale for comparing different receivers. See §4.1 and the [pair readout](README.md#a-pair-you-can-work-through).

### M03 · What can the best measurement extract?

From M02, distinguish a particular readout's information from QFI, which bounds all readouts locally. The pure-state variance formula then calibrates an ideal probe. See §§4.2–4.3 and the [model](../science/model.md).

### M04 · Why entangle a group?

Combine M01 and M03 to compare a group of independent spins with a GHZ superposition of the two extreme charges. The squared group size becomes the reward for keeping one group coherent. See §§2.2 and 5.1 and the [partition calculation](../science/geometry.md#a-rectangle-bound-for-every-partition).

### M05 · Can a large slope identify a unique angle?

In M04 a larger charge difference also shortens the fringe period. Distinguish a known operating point from estimation around the entire circle. The [two-qubit example](README.md#a-pair-you-can-work-through) explains the need for a second performance measure.

### M06 · Where does a lost site's information go?

Apply M03–M04 to a partial trace. Orthogonal states on the lost subsystem can remove the off-diagonal term even when a survivor's charge variance remains large. This is the failure mode behind the [damaged pair](README.md#a-pair-you-can-work-through). See also §6.

### M07 · What does an erasure flag reveal?

Starting from M06, separate knowing the missing positions from receiving the lost quantum systems. An announced mask can guide a measurement only after the exposure. This fixes the [receiver's resources](../science/model.md).

### M08 · Which correlations can a stabilizer state have?

Connect M04's perfect pair correlations to the Pauli expansion of a stabilizer projector. A Hermitian Pauli expectation is zero or a sign. This discrete constraint is the starting point for the [probe comparison](../science/converse.md#a-variance-bound-with-an-erased-observable).

### M09 · Why change a generator on the erased sites?

Combine M03 and M06. Unitary evolution on a discarded system preserves the retained state, yet it can lower the variance in a purification. This supplies a [proof device](../science/converse.md#a-variance-bound-with-an-erased-observable) without granting the receiver access to the environment.

### M10 · When does randomization help?

Use M02 and M07 to explain why a recorded, phase-independent random choice gives the average conditional information at a fixed mask. The [order of optimization](../science/converse.md#mixtures-and-the-order-of-optimization) keeps the same mask for the whole mixture.

### M11 · What would constitute a separation?

Join M05 and M07–M10 into the [scientific comparison](../science/model.md). Every restricted preparation must face a hard mask, while one unrestricted preparation must work across all allowed masks. The local and full-circle claims each need their own evidence.

## Phase II · Narrative and innovation

### M12 · How can half the sites disappear in a structured way?

Given M07 and M11, pair equal labels across layers. The [mask definition](../science/geometry.md#the-half-loss-family) fixes one survivor per label and lets the receiver infer the lost layer pattern from the flagged positions.

### M13 · Which sensor groups survive together?

Combine M04 and M12. A GHZ group and all masks sparing it form a rectangle of ones in the survival matrix. The [area bound](../science/geometry.md#a-rectangle-bound-for-every-partition) connects one group's reward to the information of an entire partition.

### M14 · Can one good rectangle protect a whole partition?

From M10 and M13, pack intersections with translated copies of a good group, then randomize the partition by a symmetry. [Transitivity](../science/geometry.md#a-rectangle-bound-for-every-partition) turns an average guarantee into a worst-mask guarantee within a factor of two of the area bound.

### M15 · Why must the surviving rectangles be small?

Translate M12–M13 into a forbidden intersection size for two different families of balanced sets. The [Frankl–Rödl step](../science/geometry.md#estimating-the-rectangle-area) controls one layer choice. Counting the small erased sphere controls the other. Together they force a polynomial loss in sensitivity.

### M16 · Can a stabilizer beat every GHZ partition?

Combine M08–M09 and M13. Group Pauli actions equal up to sign, then use one erased representative to cancel a damaged group's contribution in the purification. [The resulting partition](../science/converse.md#exact-comparison-along-pauli-axes) works for every mask at once.

### M17 · What survives a change of local axes?

Refine M16 by separating the common Pauli axis from transverse directions. The [rotated three-qubit example](../science/converse.md#arbitrary-local-rotations) retains information after one loss, explaining why the comparison needs an additive allowance.

### M18 · How far can arbitrary rotations and mixing go?

Combine M10, M14–M17. The additive survivor count is negligible relative to the best superlinear GHZ information. The [comparison theorem](../science/converse.md#result) places both restricted optima below quadratic growth, even with protected stabilizer ancillas.

### M19 · Can a biased estimator evade the information bound?

Connect M05 and M18 by integrating a periodic error function against the measurement score. [Integration by parts](../science/converse.md#from-information-to-full-circle-risk) turns a hard mask into a risk floor without local unbiasedness.

### M20 · What could escape the stabilizer obstruction?

Use M06, M11 and M18 to ask whether the erased labels can leave a collective charge fluctuation unknown. The [Gaussian witness](../science/witness.md) uses a direction independent of the erased scores. It motivates looking for a physical readout of surviving coherence.

### M21 · How can sensor angles share a quantum register?

Starting from M01 and M20, follow the [controlled preparation](../science/receiver.md#one-block). Coherent seed amplitudes supply many related angles. Measuring the seed in advance would destroy the interference the receiver needs.

### M22 · Why is a particular translation invisible to the environment?

Combine M06, M12 and M21. The shift by $`(d/2,y)`$ changes every erased site's angle by zero, giving unit overlap in the partial trace. This preserves a [specific off-diagonal contribution](../science/receiver.md#a-binary-receiver).

### M23 · How can a single bit reveal that coherence?

Use M02 and M22 to follow inverse preparations and a controlled translation. The [imaginary-part measurement](../science/receiver.md#a-binary-receiver) turns an excitation-probability difference into a derivative of a binary mean.

### M24 · Why does the slope stay large for every mask?

From M12 and M23, pair opposite sensor labels and exploit the reflection symmetry of translated seed weights. The [slope estimate](../science/receiver.md#a-uniform-lower-bound-on-the-slope) keeps a positive contribution per pair, and the curvature bound gives a usable angular interval.

### M25 · Must an external memory survive the outage?

Combine M07, M12 and M21. A sphere containing the erased sites can meet at most one of three separated storage regions. [Fixed-charge shares](../science/receiver.md#store-the-seeds-inside-the-array) recover the seed from the other two while counting the storage sites in the array.

### M26 · Where does the first phase estimate come from?

M05 and M12 explain the value of a few independent probes. The [coarse measurement](../science/global.md#get-a-coarse-estimate) reads both quadratures using one survivor at each selected label. This identifies an initial interval for M24.

### M27 · How can later measurements refine an earlier estimate?

Combine M24–M26. Apply a compensating rotation to fresh surviving blocks, divide the observed mean by the known average slope, and clip the correction. The [interval estimate](../science/global.md#halve-the-interval) shows why only readout needs feedback.

### M28 · What is the cost of a wrong early decision?

Use M27 to bound the distance an estimate can travel after its first failed step. More repetitions at coarse scales make this damage summable. The [risk calculation](../science/global.md#account-for-all-outcomes) includes every trial.

### M29 · What does the complete experiment consume?

Combine M25 and M28 with the [block allocation](../science/global.md#allocate-the-sensors) and [control budget](../science/global.md#finite-accuracy-and-costs). Geometric block sizes, finite angle precision and counted storage preserve the scaling but entail large constants and unrestricted connectivity.

### M30 · What does the separation establish?

Join M11, M18–M20 and M24–M29. For these masks, the [full experiment](../science/README.md) attains quadratic local information and inverse-square global risk with alternative readouts on one preparation. Locally rotated stabilizer mixtures lose a power of array size on both criteria. The result leaves open the sharp restricted exponent and makes no claim for arbitrary half-array losses.

[Educational bridge](README.md) · [Project overview](../README.md)
