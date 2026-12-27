# How geometry changes the value of entanglement

Start with the [experiment and theorem](model.md). Holding the loss fraction at one half, compare three cases. Whole-layer loss allows ordinary GHZ probes to retain quadratic information. Arbitrary half loss precludes it for every probe. The intermediate family here permits it only outside the locally rotated stabilizer class.

## Why the stabilizer bound holds

1. [Which groups survive together?](geometry.md) Make a binary table with sensors as rows and masks as columns. A rectangle of ones describes a group and the masks that spare it. A packing argument relates its maximum area to randomized GHZ partitions. A theorem on forbidden intersections limits that area.
2. [What stabilizer probes can retain](converse.md) Pair correlations reduce the general stabilizer problem to a partition problem. A change of local axes can preserve transverse information, but the extra contribution grows at most linearly. Periodic integration by parts rules out a hidden advantage from biased estimators.

## How the unrestricted probe escapes

1. [A hidden phase direction](witness.md) gives the shortest local proof with a protected copy. This optional derivation explains why a different direction for each mask can help.
2. [The binary receiver](receiver.md) realizes the idea with a finite register. It computes a single sign with a uniformly large response and embeds all storage in the exposed array. This argument is independent of the Gaussian proof.
3. [Locating the phase](global.md) uses disjoint blocks and progressively finer readouts. The error analysis includes wrong early decisions and finite control accuracy.

## What the comparison means

A stabilizer partition commits to its groups before the flag. The coherent receiver can choose the direction of its interference test afterward. That choice changes no erased control angle. The comparison survives unrestricted final measurements on both sides. It does not determine a minimum non-Clifford gate count or a sharp exponent for the best partition.

See [related work](../references/README.md) for the imported results and [verification](../verification/README.md) for small calculations. The [learning route](../learning/README.md) starts from a two-qubit experiment.
