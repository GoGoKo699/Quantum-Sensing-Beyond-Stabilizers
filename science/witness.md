# A phase direction hidden from every loss pattern

A short argument explains why quadratic information is possible. It uses protected memory and gives a concrete constant. The [circuit construction](receiver.md) changes the amplitudes and removes this memory requirement.

## A classical prediction problem

Label the binary strings in one layer by signs $`Z_x=\pm1`$, using occupation $`(1+Z_x)/2`$. For any law $`p`$ on these strings prepare

```math
\sum_z\sqrt{p(z)}\,|z\rangle_{\mathrm{sensors}}|z\rangle_{\mathrm{reference}}.
```

After erasing $`E`$, the state splits into pure branches indexed by $`Z_E`$. The reference has disjoint supports for different branches. Measuring only the erased substring on the reference preserves within-branch coherence. The weights are independent of the phase. In each branch the survivor charge differs from half the sum of all signs by a constant. The pure-state variance formula therefore gives

```math
F(E)=\mathbb E\,\mathrm{Var}\left(\sum_x Z_x\ \middle|\ Z_E\right).
```

This also bounds from above the QFI of any input with the same computational-basis probabilities. Purify the input and supply the erased basis substring to the receiver as a classical label. This yields a pure conditional ensemble with precisely the stated information. Discarding the extra systems recovers the original output. The conditional-variance and coherent-label ideas have [precedents](../references/README.md).

## One law for all masks

For a standard Gaussian vector $`g`$ in $`\mathbb R^{d+1}`$, define

```math
v_x=\frac{(1,\sqrt{2/d}\,x)}{\sqrt3},
\qquad Z_x=\mathrm{sign}(v_x\cdot g).
```

The vectors have unit norm. Use this law for two independent coherent preparations, one per layer. Simply drawing a random string and sending it would give zero phase information.

After loss select the layer with erased set $`E_y`$. Put $`W=v_y\cdot g`$. Every erased label satisfies $`v_x\cdot v_y=0`$. Joint Gaussianity makes $`W`$ independent of the entire vector of erased scores and hence of their signs. Its variance is one. For $`S=\sum_x Z_x`$ the conditional mean given $`Z_E`$ is orthogonal to $`W`$. Cauchy–Schwarz applied to the residual gives

```math
F(E_y)\ge \big(\mathbb E[SW]\big)^2.
```

Regressing $`W`$ on $`v_x\cdot g`$ gives $`\mathbb E[Z_x W]=\sqrt{2/\pi}\,v_x\cdot v_y`$ by the mean absolute standard normal. The labels sum to zero by antipodal symmetry. Thus $`\sum_x v_x\cdot v_y=M/3`$ and

```math
F(E_y)\ge\frac{2M^2}{9\pi}=\frac{N^2}{18\pi}.
```

The witness direction depends on the flag. The input distribution is common to all flags. This argument gives local sensitivity with a protected copy. It leaves preparation cost and global accuracy for this particular state open. The explicit receiver replaces the continuous direction by a finite translation that preserves every erased control angle.
