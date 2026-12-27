# A translation that the erased sites cannot detect

The [loss geometry](geometry.md) has a useful consequence for readout. The receiver can shift a quantum register in a direction that changes each erased sensor's control angle by exactly zero. Coherence between the two register values then survives the partial trace. We turn that coherence into a binary measurement with a large derivative.

We first describe the register as if it were protected. The construction at the end stores it in the same array and counts every storage site. The [full-circle estimator](global.md) uses many independent instances of this measurement.

## One block

Use the [parallel phase model](model.md) with $`d`$ a sufficiently large multiple of 24. Write $`M=\binom{d}{d/2}`$ and $`N=2M`$. In each layer, choose the same set $`S`$ of $`s`$ balanced sign vectors in opposite pairs $`x,-x`$. The choice precedes the exposure. Prepare the layers independently. After the locations are announced we use the layer $`b`$ whose erased sites satisfy $`x\cdot y=-d/2`$. The other layer still costs $`s`$ sensors. The flag gives the erasure pattern of the entire array, including sites outside the block.

Let

```math
\begin{gathered}
k=\frac{\pi}{4d},\qquad L=2\lceil 3\sqrt d/2\rceil,\\
z=(z_0,\mathbf z)\in(\mathbb Z/(8d))^{d+1}.
\end{gathered}
```

Prepare the seed register in a superposition with real, nonnegative product amplitudes $`A_z`$. The first coordinate has amplitude $`1/\sqrt d`$ on the integers from $`d`$ through $`2d-1`$. For each remaining coordinate independently use

```math
z_i=j-L/2,\qquad a_j=\sqrt{2/L}\sin(\pi j/L),
\qquad 1\le j\le L-1 .
```

All other amplitudes are zero. Signed representatives are understood modulo $`8d`$. The identity $`\sum_{j=1}^{L-1}\sin^2(\pi j/L)=L/2`$ normalizes each factor. Conditional on $`z`$, initialize sensor $`x`$ in $`|0\rangle`$ and apply

```math
\begin{aligned}
V_x(z)&=H
\begin{pmatrix}1&0\\0&e^{ik(z_0+x\cdot\mathbf z)}\end{pmatrix} H,\\
p_x(z)&=|\langle 1|V_x(z)|0\rangle|^2\\
&=\frac{1-\cos(k(z_0+x\cdot\mathbf z))}{2}.
\end{aligned}
```

Here $`H`$ is the Hadamard gate. This is coherent control. Measuring the seed during preparation would destroy the interference we use.

## A binary receiver

Every site is exposed once. Loss occurs immediately. After the flag, recover the seed and compensate a known reference angle on the surviving signal sites so that the residual phase is $`t`$. Apply the inverse controlled preparations on these sites. Measure the imaginary part of the expectation of

```math
T_y|z\rangle=|z+h\rangle,\qquad h=(d/2,y).
```

This uses a fresh control in $`|+\rangle`$, a controlled translation and a Pauli $`Y`$ measurement on that control. Denote its output by $`W\in\{-1,1\}`$ and its mean by $`f_S(t)`$. The translation is applied only after the mask is known.

To see why it works, the control phase at $`x`$ changes by $`k\delta_x`$ under the translation, where $`\delta_x=d/2+x\cdot y`$. On every erased site this vanishes exactly. Thus the partial trace contributes overlap one to the seed matrix element between $`z`$ and $`z+h`$. The signal on the erased sites cancels in that trace.

For a surviving site write

```math
|w_x(z,t)\rangle=V_x(z)^\dagger
\begin{pmatrix}1&0\\0&e^{-it}\end{pmatrix}V_x(z)|0\rangle.
```

Writing $`E_y`$ for the erased set within the chosen layer gives the exact readout

```math
\begin{aligned}
f_S(t)&=\mathrm{Im}\sum_z A_z A_{z+h}Q_z(t),\\
Q_z(t)&=\prod_{x\in S\setminus E_y}
\langle w_x(z+h,t)|w_x(z,t)\rangle .
\end{aligned}
```

At zero every overlap is one. Its derivative is $`i(p_x(z+h)-p_x(z))`$. The erased terms have zero difference and may be included when evaluating the slope. In particular,

```math
\begin{gathered}
f_S(0)=0,\qquad D_S=f'_S(0),\\
D_S=\sum_z A_z A_{z+h}\sum_{x\in S}\Delta_x(z),\\
\Delta_x(z)=p_x(z+h)-p_x(z).
\end{gathered}
```

## A uniform lower bound on the slope

The difference for one site factors as

```math
\sin\!\left(k(z_0+x\cdot\mathbf z+\delta_x/2)\right)
\sin(k\delta_x/2).
```

In the overlap of the two seed supports, use the midpoint coordinates $`z_i+y_i/2`$. For $`y_i=1`$ the weights are $`a_j a_{j+1}`$ on $`j-L/2+1/2`$, paired symmetrically around zero. The choice $`y_i=-1`$ gives the same weights after reindexing. The sine averages therefore vanish in each of these coordinates, and the cosine averages agree for either sign of $`x_i`$. Define the unnormalized factors

```math
\begin{aligned}
B&=\frac1d\sum_{r=d}^{3d/2-1}\sin\bigl(k(r+d/4)\bigr),\\
C&=\sum_{j=1}^{L-2}a_j a_{j+1}\cos\bigl(k(j-L/2+1/2)\bigr).
\end{aligned}
```

The first sum covers exactly those $`z_0`$ for which the translated coordinate still belongs to its support. Thus the contribution at $`x`$ is $`BC^d\sin(k\delta_x/2)`$. Pairing opposite vectors gives

```math
D_S=BC^d\sin(\pi/16)\sum_{x\in S}\cos(kx\cdot y/2).
```

Every cosine in the sum is at least $`\cos(\pi/8)`$. Also

```math
B\ge \tfrac12\sin(5\pi/16),\qquad
C\ge \cos(\pi/L)\cos(kL/2).
```

For the second inequality use $`\sum_j a_j a_{j+1}=\cos(\pi/L)`$, obtained by adding the two adjacent sine values and taking the inner product with the normalized sine vector. The $`d`$th power of the lower bound on $`C`$ tends to $`\exp(-\pi^2/18-9\pi^2/128)`$. The resulting lower bound on the limiting slope per sensor exceeds $`0.02`$. For all sufficiently large $`d`$ we can use

```math
D_S\ge c s,\qquad c=1/100.
```

This bound holds for every allowed mask and every union of opposite pairs, even when one partner of a pair is erased. At zero the binary Fisher information is $`D_S^2`$. Taking one block of size proportional to $`M`$ per layer gives quadratic local Fisher information at any chosen reference.

There is also a uniform curvature bound. The generator on the surviving block has spectral range at most $`s`$. Subtracting its spectral midpoint leaves operator norm at most $`s/2`$. The receiver measures an observable of norm at most one. Bounding the double commutator by twice the generator norm at each commutation gives $`|f_S''(t)|\le s^2`$ for all real $`t`$. Consequently

```math
|f_S(t)-D_St|\le s^2t^2/2 .
```

This bound controls the error of the linear correction used in the [global protocol](global.md).

## Store the seeds inside the array

The full protocol uses $`O(d^2)`$ blocks per layer, each requiring $`O(d\log d)`$ seed qubits. The following construction works for all those seeds together, including entanglement with their sensors.

Choose three balanced centers by repeating the six nonconstant sign triples equally often as the columns of a three-row array. Every two rows have Hamming distance $`2d/3`$. Around each row reserve the balanced labels within Hamming distance six. A ball has at least $`\binom{d/2}{3}^2`$ labels by flipping three positive and three negative signs. For large $`d`$ it accommodates $`O(d^3\log d)`$ three-site registers. The distance between balls is at least $`2d/3-12`$, strictly larger than $`d/2`$ for $`d\gt 72`$. The erased set in layer $`b`$ lies on a sphere of radius $`d/4`$ about $`-y`$, so it can touch at most one ball. Exclude these balls and their antipodes from sensing blocks in both layers. The number of excluded labels per layer is $`O(d^6)=o(M)`$.

After the controlled preparations, encode each seed qubit separately in the two-dimensional input subspace of the [three-qutrit erasure code of Cleve, Gottesman and Lo, Eq. (1)](https://arxiv.org/pdf/quant-ph/9901025#page=1)

```math
|q\rangle\longmapsto\frac1{\sqrt3}
\sum_{r\in\mathbb F_3}|r,r+q,r+2q\rangle,
\qquad q\in\{0,1\}.
```

Place one share in each ball of the same layer. Represent each qutrit by the three one-excitation states of three sensors. All such registers acquire only a common phase since every encoded basis vector has the same total excitation number. Transfer the seed coherently into these registers and return the temporary preparation workspace to a fixed state before exposure.

Use any two intact balls after the flag and discard the third completely. From the two values $`r+iq,r+jq`$ at distinct indices in $`\mathbb F_3`$, reversibly compute $`q`$ and the value $`r+\ell q`$ of the missing share. This is a bijective change of the two coordinates. Before tracing the discarded share, the second output and that share form the state $`\sum_v|v,v\rangle/\sqrt3`$, independent of $`q`$. Hence the first output recovers the seed coherently, even if part of the discarded ball was erased. The argument holds on an arbitrary reference system by linearity. The other layer is independent and can be discarded. No quantum memory outside the exposed array has to survive the interrogation.

## Implementation cost

Use arbitrary one- and two-qubit gates with unrestricted connectivity, and fresh workspace before preparation and after loss. Each coordinate fits in $`\lceil\log_2(8d)\rceil`$ qubits. One can prepare the coordinate amplitudes by binary prefix rotations using the summed squared weights beneath each prefix. There are $`O(d)`$ leaves per coordinate. The uniform first coordinate and the sine coordinates therefore cost polynomially many gates in $`d`$ per block, including reversible prefix controls. The fixed-size share encoding and recovery cost a constant number of gates per seed qubit.

For each sensor the diagonal in $`V_x`$ factors into controlled phase gates, one per bit of each coordinate, with angles given by the signed binary place values times $`k`$. This costs $`O(d\log d)`$ gates per sensor for preparation or its inverse. The translation uses controlled modular additions by known constants, with invalid register indices left fixed. The receiver also uses one phase compensation per survivor. All block overheads together are polynomial in $`d`$. The [global resource count](global.md) includes repetitions, classical feedback and accuracy.
