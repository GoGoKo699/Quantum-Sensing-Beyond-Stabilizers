# Quantum sensing beyond stabilizers

**Half the sensors disappear. Does a stabilizer probe still suffice to measure a common phase at the Heisenberg limit?**

For one explicit family of correlated losses, the answer is **no**. A different probe can locate an unknown angle on the entire circle with mean squared angular error of order $`1/N^2`$. Every stabilizer probe loses a power of $`N`$, even if each qubit can be rotated separately and the receiver gets protected stabilizer memory.

Each of the $`N`$ sensors feels the phase once. Erasure follows immediately. The receiver learns the missing positions and uses every trial. The result concerns a designed set of masks. Allowing every possible loss of half the array changes the answer.

| Probe class | Worst-mask local information | Full-circle periodic risk |
| --- | --- | --- |
| Explicit construction, no protected memory | $`\Theta(N^2)`$ | $`O(N^{-2})`$ |
| Stabilizers with arbitrary local rotations | At most $`O(N^{2-\eta})`$ | At least $`\Omega(N^{-2+\eta})`$ |

Here $`\eta`$ is a fixed positive constant. Higher information and lower risk are better. The two columns use different readouts. The [theorem and definitions](science/model.md) give the optimization order and scope.

## What the loss locations reveal

There are two layers, each indexed by balanced strings of plus and minus signs. One sensor per address survives. In the less damaged layer, all lost addresses have the same inner product with a hidden vector. The flag reveals that vector.

* **The receiver** uses the vector to shift a quantum register. Every lost site sees exactly the same control angle on both branches of the interference measurement. The surviving sites then give a steep phase signal. Three separated regions of the array store the register during exposure. Small blocks locate the angle and larger blocks refine it.
* **The obstruction** comes from which sensors can survive together. An intact GHZ group of size $`s`$ gives $`s^2`$ information. One missing member destroys its fringe. A bound on groups that survive many different masks controls every stabilizer probe, even when the probe is randomized.

The proof uses large arrays and unrestricted connectivity. The explicit repetition counts are conservative. The [cost calculation](science/global.md#finite-accuracy-and-costs) gives an asymptotic resource bound and leaves practical crossover sizes open.

## Read and reproduce

| Start with | Follow through |
| --- | --- |
| [Scientific guide](science/README.md) | [Geometry](science/geometry.md) · [Stabilizer limit](science/converse.md) · [Receiver](science/receiver.md) · [Global error](science/global.md) |
| [Two-qubit example](learning/README.md) | [30 milestones](learning/milestones.md) · [Related work](references/README.md) |
| [Verification guide](verification/README.md) | [Numerical checks](verification/verify.py) · [Reading guide for language models](llms.txt) |

Run with Python 3.10 or later and the standard library.

```bash
python3 verification/verify.py
```

Five checks cover the masks, interference signal, code recovery, resource counts and a rotated stabilizer example. They test finite instances of the argument.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
