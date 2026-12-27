# From a two-qubit fringe to a half-array outage

An intact pair can sense a phase twice as fast as one qubit. Losing either member destroys that fringe. Can a different entangled probe keep a steep signal even when half of a large array disappears?

The [30 milestones](milestones.md) connect the physical question to the proofs. The [science guide](../science/README.md) gives the direct route to the results.

## One educational source

Géza Tóth and Iagoba Apellaniz, [*Quantum metrology from a quantum information science perspective*](https://arxiv.org/pdf/1405.4878v4), arXiv:1405.4878v4, 21 October 2014. The [version history](https://arxiv.org/abs/1405.4878) identifies this edition. Four passages supply the background.

| Passage | Idea | Use here |
| --- | --- | --- |
| §2.2, p. 9 | Phase accumulation in a GHZ state | The intact group benchmark |
| §§4.1–4.3, pp. 17–24 | Classical and quantum Fisher information, optimal readout | A bound on every measurement and an explicit binary measurement |
| §5.1, p. 26 | Entanglement criteria using quantum Fisher information | Why the preparation class matters |
| §6, p. 35 | Sensitivity in noisy environments | Which assumptions about the noise control scaling |

The review uses collective spin $`J_z=\sum_i Z_i/2`$. With $`Z|0\rangle=|0\rangle`$, this project's excitation generator is

```math
G=\sum_i |1\rangle\langle 1|_i=NI/2-J_z .
```

The constant adds only a common phase. The sign reverses the direction of rotation and leaves the quantum Fisher information (QFI) unchanged. The review's $`F_Q[\rho,A]`$ becomes $`F(e)`$ for the state left by mask $`e`$ and the surviving generator. A protected register, if present, has zero generator. On pure states the QFI is four times the generator variance. The surviving state can be mixed, so applying that equality after a loss needs justification.

## A pair you can work through

Prepare $`(|00\rangle+|11\rangle)/\sqrt2`$. One exposure gives the second component relative phase $`e^{-2i\theta}`$. Measure $`X`$ on one qubit and $`-Y`$ on the other, and multiply the two signs. The probability of a positive product is $`(1+\sin 2\theta)/2`$. At zero this probability is one half and its derivative is one. The binary Fisher information is therefore four. The very same output law recurs at $`\theta+\pi`$.

If either site disappears, the survivor is $`I/2`$ at every phase. Knowing which site was lost still gives zero Fisher information. Two independent $`|+\rangle`$ probes would instead retain one unit with the same single loss. This small example explains the tension between a steep fringe and a fragile group. It also separates local sensitivity from locating an angle on the whole circle.

## What changes in the array

The [model](../science/model.md) allows just one parallel exposure. Loss follows before any controls, and positions are announced afterward. In the [two-layer construction](../science/geometry.md), exactly one of two sites bearing each label survives. An allowed outage can be chosen adversarially. An independent loss model with the same single-site rates would change the joint survival probabilities.

Three steps take the argument beyond the review.

* **Which groups survive together?** The [geometry proof](../science/geometry.md#estimating-the-rectangle-area) imports a theorem on forbidden intersections. The [stabilizer proof](../science/converse.md#arbitrary-local-rotations) shows why even changing each qubit's axis leaves only a bounded extra contribution from damaged groups.
* **Which coherence survives?** The [receiver](../science/receiver.md#a-binary-receiver) translates a quantum register so every erased site's state agrees between the two interfering branches. A [three-share encoding](../science/receiver.md#store-the-seeds-inside-the-array) stores that register on counted sensors.
* **How does a fringe give an angle?** The [full-circle estimator](../science/global.md) reserves some sensors for orientation, then uses disjoint blocks at increasing resolutions. The proof counts the damage from a wrong early decision. This is essential because QFI alone does not bound the chance of choosing the wrong fringe.

The separation is asymptotic for the specified masks. Its large repetition counts and unrestricted control connectivity matter when assessing an implementation.

[Project overview](../README.md) · [Learning map](milestones.md)
