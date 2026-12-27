# Which groups survive together?

A group of sensors can carry a large GHZ phase only if every member of that group survives. To measure this constraint, put sensors on the rows of a matrix and possible erasures on its columns. An entry is one when the sensor survives. The area of the largest rectangle of ones controls the best sensitivity obtainable by partitioning the array into GHZ states.

## The half-loss family

Use the [parallel sensing model](model.md). For a positive multiple $`d`$ of 24, write

```math
\mathcal X=\left\{x\in\{-1,1\}^d : \sum_i x_i=0\right\},
\qquad M=|\mathcal X|=\binom{d}{d/2},\qquad N=2M.
```

Each of two layers contains one sensor for every $`x\in\mathcal X`$. A mask $`e=(b,y)`$ has $`b\in\{0,1\}`$ and $`y\in\mathcal X`$. It erases the following sites in the two layers.

| Layer | Erased labels |
| --- | --- |
| $`b`$ | $`E_y=\{x\in\mathcal X:x\cdot y=-d/2\}`$ |
| $`1-b`$ | $`\mathcal X\setminus E_y`$ |

Exactly one sensor per label survives. Exchanging the two layer indices complements the mask. Under the uniform law each sensor has loss probability one half. The common action of coordinate permutations on labels and the simultaneous layer swap preserve incidence. This group acts transitively on sensors and transitively on masks.

Identify each sign vector with the set of its positive coordinates. Then $`x\cdot y=4|x\cap y|-d`$. The forbidden intersection has size $`d/8`$, or equivalently the Hamming distance is $`3d/4`$. Thus

```math
D=|E_y|=\binom{d/2}{d/8}^{2},
\qquad
\frac{1}{D}\sum_{x\in E_y} x=-\frac{y}{2}.
```

Indeed, a positive coordinate of $`y`$ is positive in a uniformly chosen $`x\in E_y`$ with probability $`1/4`$, and a negative coordinate with probability $`3/4`$. The entropy estimate below gives $`D=o(M)`$. For large $`d`$ the flags alone therefore identify $`b`$ by the smaller loss count and $`y`$ by the average above. No advance warning is supplied.

## A rectangle bound for every partition

For any family of $`m`$ masks on $`N`$ sensors, let $`T(S)`$ be the masks that spare every site of $`S`$. Define

```math
R_{\max}=\max_{S\ne\varnothing}|S|\,|T(S)|.
```

A partition $`\mathcal P`$ places the state $`(|0\rangle^{\otimes s}+|1\rangle^{\otimes s})/\sqrt 2`$ on each group of size $`s`$. Its quantum Fisher information (QFI) for mask $`e`$ is

```math
F_{\mathcal P}(e)=\sum_{S\in\mathcal P}|S|^2\,\mathbf 1\{e\in T(S)\}.
```

An intact group has charge variance $`s^2/4`$. Losing even one member removes its off-diagonal term. QFI adds for the independent groups. Consequently the uniform mask average is at most $`N R_{\max}/m`$. The same upper bound holds for any distribution of partitions chosen before loss, with the chosen partition supplied to the receiver. A phase-independent classical flag gives the average of the conditional QFIs.

Suppose a finite symmetry group preserves incidence and is transitive on both sides. Write $`F_{\mathrm{GHZ}}^*`$ for the largest **minimum over masks** with such randomized partitions. Then

```math
\frac{N R_{\max}}{2m}\le F_{\mathrm{GHZ}}^*\le \frac{N R_{\max}}{m}.
```

For the lower bound, take a maximizing set $`A`$ and put $`a=|A|`$, $`t=|T(A)|`$. While $`r`$ sites remain unused, a uniformly translated copy of $`A`$ meets them in $`ar/N`$ sites on average. Choose a translate meeting at least that many, use its intersection as the next group $`S`$, and remove $`S`$. Every such group has at least $`t`$ avoiding masks. With $`s_j`$ the successive sizes and $`r_j=\sum_{k\ge j}s_k`$ the counts immediately before removal,

```math
\sum_j s_j^2\ge \frac{a}{N}\sum_j r_j s_j
=\frac{a}{2N}\left(N^2+\sum_j s_j^2\right)
\ge \frac{aN}{2}.
```

Finally randomize the entire partition by a uniform symmetry and retain the classical choice. Transitivity on masks makes every conditional performance equal to the original uniform mask average, at least $`taN/(2m)`$. This proves an existence bound. Finding the maximizing rectangle may be expensive.

## Estimating the rectangle area

Here $`m=N`$. Fix a set $`S`$ and let $`A`$ be its labels in a layer containing at least half its sites. Split $`T(S)`$ by whether that layer has the smaller or the larger erasure count.

* In the smaller-loss case, let $`Y`$ be the allowed labels of the avoiding masks. Every $`x\in A`$ and $`y\in Y`$ satisfy $`|x\cap y|\ne d/8`$. The two-family forbidden-intersection theorem of Frankl and Rödl, as stated in [Keevash and Long, Theorem 7](https://people.maths.ox.ac.uk/keevash/papers/franklrodl.pdf#page=3), gives $`|A||Y|\le M^2(1-\delta)^d`$ for an absolute $`0\lt\delta\lt1`$. Its parameters are $`\alpha=1/2`$, $`\epsilon=1/8`$, and intersection size $`d/8`$, the permitted lower endpoint. The two families can be different.
* In the larger-loss case, an avoiding mask requires $`A\subseteq E_y`$. If any such mask exists then $`|A|\le D`$. There are at most $`M`$ choices of $`y`$.

Using $`|S|\le2|A|`$ gives

```math
R_{\max}\le 2M^2(1-\delta)^d+2MD=O(N^{2-\eta})
```

for some fixed $`\eta\gt0`$. In detail, $`D\le 2^{d h_2(1/4)}`$ and $`M\ge 2^d/(d+1)`$, where $`h_2`$ is binary entropy in bits. Hence $`D/M\le (d+1)2^{-d(1-h_2(1/4))}`$. Since $`N\le 2^{d+1}`$, one may take

```math
\eta=\min\left\{-\log_2(1-\delta),\frac{1-h_2(1/4)}{2}\right\}.
```

The partition benchmark itself grows faster than linearly. Fix a center in $`\mathcal X`$ and take its balanced Hamming ball of radius strictly below $`3d/8`$, including all balanced strings at smaller distance. Choose that ball as the site labels in one layer and as the mask labels with smaller loss in the same layer. All cross-distances are strictly below $`3d/4`$. Its outermost sphere has $`\binom{d/2}{j}^2`$ points, with $`j`$ the largest integer strictly below $`3d/16`$. Stirling's formula and the packing bound now give

```math
F_{\mathrm{GHZ}}^*\ge N^{2h_2(3/8)-o(1)}.
```

The sharp exponent is open in this analysis. The [stabilizer converse](converse.md) needs only the upper bound for the separation and the superlinear lower bound for its relative comparison.
