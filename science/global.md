# Locating a phase on the whole circle

A large slope at one angle can coexist with many aliases around the circle. We first obtain a coarse estimate with single qubits. Then we spend progressively more sensors on narrower residual intervals. The entire probe is prepared before the one parallel exposure. Only the readout uses feedback.

Write $`\rho(\phi,\theta)`$ for shortest angular distance and use the loss $`4\sin^2((\phi-\theta)/2)\le\rho(\phi,\theta)^2`$. We prove a worst-case risk of $`O(N^{-2})`$ simultaneously for all phases and all [allowed erasure patterns](geometry.md). The [converse](converse.md) gives a lower bound for the same loss without any unbiasedness condition.

## Allocate the sensors

Use the [binary receiver](receiver.md) with $`c=1/100`$. Choose fixed constants and an integer repeat count

```math
a=c/4,\qquad \tau=ca/8,\qquad H(u)=\lceil 8/u^2\rceil .
```

For a last stage $`J`$, use the following disjoint labels. Each chosen label costs two sensors, one in each layer.

* Set aside $`2K`$ labels with $`K=H(a/16)(J+1)`$ for the coarse estimate.
* At each $`j=1,\ldots,J`$, use $`m_j=H(\tau)(J-j+1)`$ independent blocks of size $`s_j=2^j`$ per layer. Each block consists of opposite label pairs. Across blocks the sets of labels differ and the two layers use independent seeds.

Choose the largest $`J`$ with

```math
P_J=2K+\sum_{j=1}^J m_js_j\le M/2.
```

For sufficiently large $`d`$ the assignment is possible. Excluding the storage balls and their antipodes removes $`o(M)`$ labels in each layer and leaves an opposite-pair decomposition. Use whole pairs for the $`2K`$ coarse labels as well. The block sum lies between $`H(\tau)2^J`$ and $`4H(\tau)2^J`$ by summing the reversed geometric series. Hence $`P_J=\Theta(2^J)`$, and maximality gives $`2^J=\Theta(M)=\Theta(N)`$. There are $`O(J^2)=O(d^2)`$ seeds per layer, as allowed by the [storage construction](receiver.md#store-the-seeds-inside-the-array). Initialize unused sites to zero. The constants here imply very large arrays. Even at the finest stage, the sufficient repetition count is 819,200,000,000. This is an upper bound on resources for the proof, not a minimum requirement.

## Get a coarse estimate

At each coarse label both sensors start in $`|+\rangle`$. Exactly one survives. On the first $`K`$ surviving qubits measure $`X`$, and on the remaining $`K`$ measure $`-Y`$. Their means are $`\cos\theta`$ and $`\sin\theta`$ under the [phase convention](model.md). Take the angle of the vector of empirical means, using zero for a zero vector.

If both coordinates have error at most $`a/16`$, the vector is within $`\epsilon=\sqrt2\,a/16`$ of the true unit vector. Normalizing increases the distance to at most $`2\epsilon`$. A unit-circle chord of length $`u`$ subtends a shortest angle at most $`\pi u/2`$. Thus even allowing angle computation error $`a/8`$ the initial estimate $`\phi_0`$ is within $`\pi\epsilon+a/8\lt a/2`$ of the phase. For every fixed mask the samples are independent. Hoeffding's inequality on $`[-1,1]`$ and a union bound give failure probability at most

```math
4\exp\bigl(-K(a/16)^2/2\bigr)\le 8^{-(J+1)}.
```

## Halve the interval

Condition on the mask, angle and past outcomes. Suppose that the incoming estimate $`\phi_{j-1}`$ has shortest signed residual $`t=\theta-\phi_{j-1}`$ modulo $`2\pi`$ with $`|t|\le a/s_j`$. Read fresh blocks in layer $`b`$, compensating $`\phi_{j-1}`$ on their surviving sensors. Write $`\bar W`$ for the average of the $`m_j`$ binary outcomes, $`\mu`$ for its conditional mean and $`\bar D_j`$ for the average of the corresponding slopes from the [block formula](receiver.md#a-uniform-lower-bound-on-the-slope). These slopes are known from the label sets and the flag. They need not be identical. The product input across blocks and the fixed erasure set make the fresh outcomes conditionally independent.

The curvature and slope bounds give

```math
\bar D_j\ge c s_j,\qquad |\mu-\bar D_j t|\le s_j^2t^2/2 .
```

The update adds $`\bar W/\bar D_j`$ to the previous estimate after clipping the increment to $`[-a/s_j,a/s_j]`$. Allow an absolute error of $`a/(8s_j)`$ in the increment before clipping. On $`|\bar W-\mu|\le\tau`$,

```math
\left|\frac{\bar W}{\bar D_j}-t\right|
\le \frac{\tau}{c s_j}+\frac{a^2}{2c s_j}
=\frac{a}{4s_j}.
```

Projection onto an interval containing $`t`$ cannot increase distance from $`t`$. The new error, including numerical error, is at most $`3a/(8s_j)\le a/(2s_j)`$. This suffices to enter the next stage. By Hoeffding's inequality the conditional probability of failing the concentration test is at most

```math
2\exp(-m_j\tau^2/2)\le 8^{-(J-j+1)} .
```

## Account for all outcomes

If every estimate succeeds, the final error is at most $`a/(2s_J)`$. If the first failed concentration test occurs at stage $`j`$, the incoming error is at most $`a/s_j`$. Even if all later updates point the wrong way, clipping bounds the total further motion by $`\sum_{k=j}^J a/s_k\le 2a/s_j`$. For failure of the coarse step use the absolute loss bound four. Consequently, uniformly in the mask and the phase,

```math
\begin{aligned}
\mathbb E&\left[4\sin^2\frac{\phi_J-\theta}{2}\right]\\
&\le 4\cdot8^{-(J+1)}+\frac{a^2}{4s_J^2}\\
&\quad +9a^2\sum_{j=1}^J 4^{-j}8^{-(J-j+1)}\\
&=O(4^{-J})=O(N^{-2}).
\end{aligned}
```

In the last sum, factoring out $`4^{-J}`$ leaves at most $`\sum_{r\ge0}2^{-r}/8=1/4`$. The reported angle is $`\phi_J`$ modulo $`2\pi`$. There is no success flag or discarded trial. The largest stage also contains a block of size $`\Theta(N)`$, so the same preparation supports quadratic local Fisher information under the alternative local measurement.

## Finite accuracy and costs

Here is one implementation of the allowed numerical errors. Compute $`\bar D_j/s_j`$ to absolute error $`c^2a/32`$. The approximation is at least $`c/2`$, so the change in $`\bar W/\bar D_j`$ is at most $`a/(16s_j)`$ since $`|\bar W|\le1`$. Round the increment to within another $`a/(16s_j)`$ and clip. For example, rounding to multiples of $`a/(16s_j)`$ permits exact rational clipping and addition with $`O(J+1)`$ bits. Keep angles unwrapped during feedback. The initial angle can be computed to within $`a/8`$ by evaluating the polar angle of two integer sums, with the stated convention at zero.

The label sets can be generated by enumerating balanced strings and pairing antipodes. Summing the flagged labels gives $`y`$ as in the [mask calculation](geometry.md). The finite slope formula uses sums over coordinates and labels and the common factors $`B,C^d`$. They can be evaluated with guard bits using elementary trigonometric series on bounded arguments. For instance, evaluating each elementary factor to inverse-polynomial accuracy in $`N`$ with a sufficiently large fixed exponent suffices. The normalized sums have at most $`O(N)`$ terms, their factors are bounded, and powering $`C`$ on $`[0,1]`$ amplifies absolute errors by at most $`d`$. All control data, including the compensation angles, can be generated with $`O(N\,\mathrm{polylog}\,N)`$ classical bit operations.

In the fully connected model of the [receiver](receiver.md#implementation-cost), the ideal one- and two-qubit gate count is $`O(Nd\log d+\mathrm{poly}(d))`$. This covers the two layers, recovery, all readout blocks and the coarse probes. Seed storage through the exposure uses $`O(d^3\log d)`$ physical sites in each layer, already included in $`N`$. Polynomial workspace in $`d`$ suffices for temporary arithmetic and seed preparation. Fresh measurement controls may be reused sequentially.

For the **global risk**, suppose at most $`G`$ known gates are used on each branch. Approximating each in operator norm to $`1/(GN^2)`$ changes the output total variation distance by at most $`N^{-2}`$. Replace one gate at a time, use the induced trace-distance bound on any input including a reference, and use contraction under the remaining operations. The same argument works with classical history registers and shorter branches padded by identities. Since the loss lies in $`[0,4]`$, this adds at most $`4/N^2`$ to the risk. In a model with adjustable rotations this requires $`O(\log N)`$ bits per angle. The coordinate preparations can omit zero-weight prefixes, and nonzero conditional amplitudes are at least inverse-polynomial in $`d`$ before normalization, so angle evaluation also fits the stated classical budget. The unknown physical phase is the supplied signal. This accuracy argument concerns the known controls only and makes no promise for fixed control noise, local routing or a particular native gate set.
