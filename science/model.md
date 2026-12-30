# A spatial resolution test with a probe budget

An apparent magnetic ridge can be a single broad edge or two narrower edges. We model the measured field on one period of a patterned sample with a **known four-harmonic transfer window**. A wrapped Gaussian profile of variance $`v`$ suppresses harmonic $`j`$ by $`e^{-vj^2/2}`$. Propagation through height $`h`$ contributes $`e^{-hj}`$. Two equal edges at offsets $`\pm d`$ multiply this coefficient by $`\cos(jd)`$. The resulting field, in fixed units, is

```math
b(x)=A\sum_{j=1}^4 e^{-hj-vj^2/2}\cos(jd)\cos(j(x-\theta)).
```

Here $`x\in[0,2\pi]`$. The amplitude $`A`$ is positive and bounded away from zero and infinity. Height and variance range in fixed compact nonnegative intervals with nonempty interiors, and the center $`\theta`$ is unknown on the circle. Under the null $`d=0`$. Under the alternative the half-spacing is at least $`s`$ and at most a sufficiently small fixed $`d_0\lt\pi/8`$. Nuisances are free on both sides. This is a filtered, deterministic signal model. It describes neither incoherent photon counting nor a claim that a particular experiment has isolated four harmonics.

## Noise and access

At each instant at most $`m`$ spins interrogate classically chosen positions $`x_i`$. A spin accumulates a random phase increment with rotation $`e^{-\mathrm i Z_i\,d\phi_i/2}`$, where

```math
d\phi_i=b(x_i)\,dt+
 \sum_{a=0}^{r-1} x_i^a\,dW_a+\sqrt{\eta}\,dB_i .
```

All Brownian motions are independent. The $`W_a`$ are shared across spins, the $`B_i`$ are private, and $`0\le\eta\le1`$ is known. The polynomial noise functions are defined on the physical interval, with no periodic wrap at its ends. The integers $`m,r\ge1`$ are fixed. Allow unlimited isolated ancillas, arbitrary adaptive controls and measurements, fast resets and free classical repositioning. Elapsed interrogation time is at most $`T`$ on every branch. Policies use finite circuits with piecewise constant positions and their limits. Coherent addressing of positions and observation of noise paths are excluded. Fast control and noiseless ancillas are ideal resources.

## Sharp order at fixed error

The smallest $`s`$ allowing both worst-case error probabilities at most $`1/10`$ is, up to constants,

```math
s_*(T)\asymp
\begin{cases}
T^{-1/8}, &m\le r,\\[2pt]
\max\{T^{-1/4},(\eta/T)^{1/8}\}, &m\ge r+1 .
\end{cases}
```

This holds for large $`T`$, uniformly even for $`\eta`$ depending on $`T`$. Constants depend on the fixed instrument and nuisance ranges. For common offset noise alone with $`\eta=0`$, going from one probe to two changes the time needed to resolve a gap by a factor of order the inverse fourth power of the gap. At fixed positive local noise both exponents eventually agree.

[Why the threshold is sharp](result.md) · [Related work](../references/README.md)
