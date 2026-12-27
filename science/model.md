# One exposure, two notions of precision

Two sensors carry each address. Exactly one will be lost. If we knew which one ahead of time, we could put a GHZ state on the survivors. Instead we learn the missing positions only after the phase has accumulated. Can a single preparation support every possible readout?

## Experiment

Each of $`N`$ two-level sensors gets the same phase once, in parallel,

```math
G=\sum_{i=1}^N |1\rangle\langle1|_i,\qquad
U_\theta=e^{-i\theta G},\qquad \theta\in\mathbb R/(2\pi\mathbb Z).
```

The input on the sensors and an optional protected reference is independent of the unknown phase and actual mask. The mask family is known. Immediately after exposure the apparatus traces out the sites $`A_e`$ indicated by mask $`e`$. No control intervenes. The receiver gets the missing positions and

```math
\rho_{\theta,e}=\mathrm{Tr}_{A_e}
\big[(U_\theta\otimes I)\rho(U_\theta^\dagger\otimes I)\big].
```

The flag conveys no erased qubit values. The reference, if present, never experiences the signal. The construction ultimately needs none. Preparation and later measurement may use temporary workspace. The final readout may be joint and adaptive. Every outcome counts.

The [mask definition](geometry.md#the-half-loss-family) uses $`N=2\binom{d}{d/2}`$ for $`d`$ tending to infinity through multiples of 24. Each allowed mask removes half the sensors. We consider a fixed worst mask or the uniform law on this list. A mask cannot depend on hidden preparation choices or measurement outcomes.

## Objectives

Local quantum Fisher information (QFI) is the supremum of classical Fisher information over measurements at a nominal angle. For a pure probe it is $`4\,\mathrm{Var}(G)`$. A single $`|+\rangle`$ sensor has QFI one. For a fixed mask, the reduced state follows the survivor generator around the circle, so QFI is independent of the angle. Optimize the input for the minimum conditional QFI over masks.

In the global problem the receiver returns one angle with no nominal phase supplied. Minimize over preparations and readouts the quantity

```math
\sup_{e,\theta}\ \mathbb E_{\theta,e}
\left[4\sin^2\left(\frac{\hat\theta-\theta}{2}\right)\right].
```

This periodic loss is the squared chord length on the unit circle. It lies between $`4/\pi^2`$ times squared shortest angular distance and squared shortest angular distance. A GHZ state on $`s`$ intact sensors has QFI $`s^2`$, yet angles separated by $`2\pi/s`$ give exactly the same state. The global guarantee needs a separate argument.

## Which probes are compared?

A pure stabilizer state on $`q`$ qubits is the unique joint eigenstate specified by $`q`$ independent commuting signed Pauli generators. Stabilizer preparations may use any number of protected qubits in that state, classical mixtures, and a retained record of the component. The enlarged class permits any final product of single-qubit unitaries before exposure. The receiver is unrestricted for both classes. This comparison of probe states leaves the number of non-Clifford gates open.

## Separation theorem

There is an absolute $`\eta\gt0`$ for which the following statements hold along this array sequence.

* One preparation using only exposed sensors attains worst-mask local QFI $`\Theta(N^2)`$ and worst-mask full-circle risk $`O(N^{-2})`$ with separate readout choices. No input can improve either order. The [binary measurement](receiver.md) supplies sensitivity and the [multiscale estimate](global.md) resolves ambiguity.
* For every locally rotated stabilizer preparation the worst-mask QFI is $`O(N^{2-\eta})`$. Its worst-phase, worst-mask risk is $`\Omega(N^{-2+\eta})`$. The same obstruction holds for uniform mask averages, even with a uniform phase prior for the risk. See the [stabilizer argument](converse.md).
* For Pauli-axis coupling, randomized GHZ partitions optimize the stabilizer QFI objective. Local rotations can add at most $`N/2`$ to that optimum here. A [packing bound](geometry.md) shows this additive term is lower order.

The loss fraction alone cannot predict these outcomes. With only two possible masks, each deleting one entire layer, putting one GHZ state in each layer already gives QFI $`N^2/4`$. If every subset of size $`N/2`$ can be deleted, [the fixed-count minimax bound](https://github.com/GoGoKo699/Quantum-Erasure-Budget-Metrology/blob/6898521d143c52e3cd5bf159e87546a413f885ba/science/optimal-probe.md) limits even unrestricted QFI to $`N^2/(1+\sqrt{N-1})^2`$. Our masks admit a different coherent readout for each flag while breaking every large fixed grouping often enough to change its scaling.
