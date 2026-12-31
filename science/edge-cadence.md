# Trading a recovery clock for a fourth spin

**Sharp resolution.** In the four-harmonic edge experiment with shared Brownian offset and slope, let $`T`$ be the elapsed time cap and $`M\ge\lceil T\rceil`$ the cap on cells. With errors at most $`0.1`$ on each side, the smallest resolvable half-spacing has orders

```math
s_3=\Theta\!\left(\max\{T^{-1/4},M^{-1/8}\}\right),\qquad
s_4=\Theta(T^{-1/4}).
```

The subscripts count simultaneous sensing spins. With three spins the full fourth-root scale costs order $`T^2`$ cells. A fourth spin supplies an exact contrast immune to both noise modes.

## Experiment

Use the field

```math
b(x)=A\sum_{j=1}^4 e^{-hj-vj^2/2}\cos(jd)\cos(j(x-\theta)),\qquad x\in[0,2\pi].
```

The amplitude is bounded above and away from zero, the height and variance lie in fixed compact nonnegative intervals with interior, and the center is free. Test $`d=0`$ against $`s\le d\le d_0`$ for a sufficiently small fixed $`d_0\lt\pi/8`$. Nuisances may differ. In each cell of duration $`\tau`$ hold the classically chosen sites fixed. Spin $`i`$ rotates by $`\exp(-i Z_i\phi_i/2)`$ with $`\phi_i=\tau b(x_i)+\Delta W_0+x_i\Delta W_1`$ for independent standard Brownian motions shared across spins. There is no private noise or trajectory readout. Ideal adaptive operations, measurements, repositioning and noiseless memory are available at boundaries only. Both caps hold on every branch.

The [spatial resolution argument](https://github.com/GoGoKo699/Magnetic-Edge-Resolution/blob/5c5d7581f0d6580f358a0f5271e3dccf0f808812/science/result.md) gives two useful facts. First, the third forward difference of log harmonic magnitudes at 1 annihilates the nuisance polynomial and equals $`-5d^4+O(d^6)`$, since $`\log\cos z=-z^2/2-z^4/12+O(z^6)`$. Magnitudes are uniformly positive, so sufficiently small constant times $`s^4`$ accuracy suffices. Second, compare a split at $`s`$ and interior variance $`v`$ with a single edge at $`v+s^2`$. Comparing $`\cos(js)`$ to $`e^{-j^2s^2/2}`$ bounds the field difference $`f`$ and its first two derivatives by $`C s^4`$. Coupling identical noises costs at most $`C\tau s^4`$ trace distance in one cell. Inducting on remaining cells with remaining time $`T'`$ adds at most $`C(T'-\tau)s^4`$ in the continuation, even with feedback. Thus both spin counts require $`Ts^4=\Omega(1)`$.

## Why a changing three-site array still costs cells

Interpolate between the two matched fields by adding $`\omega f`$ to the null field for $`0\le\omega\le1`$. Write $`P=\sum Z_i`$, $`R=\sum x_i Z_i`$, $`L=(P/2,R/2)`$ and $`G=\sum f(x_i)Z_i/2`$. With three sites, $`G`$ is a polynomial in $`L`$ of degree at most three with coefficients bounded by $`C s^4`$ uniformly over **all** layouts.

Indeed, interpolate $`f`$ at the distinct sites by a quadratic or lower. Its Newton divided differences are bounded by the corresponding derivative bounds divided by factorials. Conversion to monomials costs a fixed constant on the physical interval. For three spins put $`S_j=\sum_i x_i^j`$ and $`B=\sum_{i\lt j}x_i x_j`$. Directly expanding commuting products gives

```math
Z_1 Z_2 Z_3=(P^3-7P)/6,\qquad
2\sum_i x_i^2 Z_i=S_2P+2 S_1R+2B Z_1Z_2Z_3-P R^2 .
```

At two or fewer sites the linear interpolant suffices.

### An exact dilation without spectral denominators

For $`0\lt\tau\le1`$, attach to a computational basis state with joint noise eigenvalues $`\ell`$ a normalized two-mode coherent state $`|z\rangle`$ with real amplitude $`z=\sqrt{\tau}\ell`$. Multiply the basis state by the deterministic field phase, including $`\exp(-i\tau\omega G)`$. The environment overlaps are $`\exp(-\tau\|\ell-\ell'\|^2/2)`$, exactly the Brownian attenuation. Call this isometry $`V_\omega`$.

The [commuting-noise cadence bound](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/937a0a12b1620a954d112e01f12bb1935d23e730/science/cadence_budget_converse.md) motivates cancelling the mean derivative. Here that cancellation must remain bounded when sites merge. For each monomial $`c L^\alpha`$ of total degree $`j\le3`$, split $`\alpha=\beta+\gamma`$ with degrees as equal as possible. For annihilation operators $`a`$ of the two environment modes, form the Hermitian expression

```math
\frac{c\,\tau^{1-j/2}}{2}
\left[(a^\dagger)^\beta a^\gamma+
      (a^\dagger)^\gamma a^\beta\right].
```

Compress the sum to the span of the at most eight coherent vectors and set it to zero on the orthogonal complement. This gives a bounded finite-rank Hermitian operator $`F`$ at each layout. All displayed polynomials act on the coherent vectors before compression. Their expectations use $`a_i|z\rangle=z_i|z\rangle`$, so $`V_\omega^\dagger F V_\omega=\tau G`$ with the system identity implicit. The operation of this $`F`$ on **each** coherent vector has norm at most $`C s^4`$. Indeed creation powers through order two have bounded norm on these bounded-amplitude vectors by the oscillator commutators. The annihilators contribute at least $`\lfloor j/2\rfloor`$ powers of $`\sqrt{\tau}`$, giving total exponent $`1-\lceil j/2\rceil/2\ge0`$. Orthogonal compression cannot enlarge this norm. No inverse separation of eigenvalues occurs.

Now replace the dilation by $`W_\omega=e^{i\omega F}V_\omega`$. Tracing out the environment leaves the exact channel. We have

```math
W_\omega^\dagger \partial_\omega W_\omega=0,
\qquad \|\partial_\omega W_\omega\|\le C s^4 .
```

For the second assertion, system basis labels remain orthogonal, so the bound on individual coherent vectors suffices. It applies unchanged with arbitrary reference systems. The projections can be chosen measurably, for instance by Gram–Schmidt skipping duplicate vectors. The gauge is only a proof device.

Subdivide any longer cell for analysis into pieces of duration at most one, using independent increments and leaving the controller idle. There are at most $`M+\lceil T\rceil\le 2M`$ pieces. Purify all boundary operations, keep an immutable copy of every classical decision record and pad stopped branches by identities. At each stage the dilation acts conditionally on orthogonal histories. In the derivative of the final state, insertions at different stages are orthogonal by contracting back to the later insertion and using the zero derivative overlap above. The final derivative norm is at most $`C\sqrt M\,s^4`$. This also holds for continuous records by integrating the squared conditional norms. Integrating along the unit parameter interval bounds the total variation of any decision by the same quantity. Errors at most $`0.1`$ require variation at least $`0.8`$, proving $`Ms^8=\Omega(1)`$.

## Protocols with hard budgets

Use equally spaced sites of step $`\pi/6`$ from each of nine fixed distinct origins in $`[0,\pi]`$. With four spins the two opposite computational sign strings for $`(1,-1,-1,1)`$ have zero common and slope moments. Their relative phase gives the weighted field with no damping. At harmonic $`j`$ the multiplier is $`(1-z)(1-z^2)`$ with $`z=e^{ij\pi/6}`$, nonzero through harmonic four.

With three spins use weights $`a=(1,-2,1)/4`$. The multiplier is $`(1-z)^2/4`$. To realize these fractional weights encode sign $`b=\pm1`$ in a product state of means $`\langle Z_i\rangle=b a_i`$ with orthogonal noiseless sign flags. For encoding $`V`$, the code and three syndrome maps
$`E_i|b\rangle=(Z_i-ba_i)V|b\rangle/\sqrt{1-a_i^2}`$
are isometries with orthogonal ranges by product covariances and the flags. At a boundary map each range coherently back to the logical basis, discarding its distinct syndrome. For $`H_w=\sum_i w_i Z_i/2`$, the code component is $`(w\cdot a)Z_L/2`$ and the other components have scalar amplitudes $`w_i\sqrt{1-a_i^2}/2`$. For either noise profile $`w`$, the code component vanishes, so recovered $`H_w\rho H_w`$ cancels the recovered anticommutator with $`H_w^2/2`$ to first order. The field Hamiltonian projects to the desired contrast. Bounded generators give a per-cell channel error at most $`C\tau^2`$ from the ideal logical rotation by Taylor expansion, including on entangled inputs.

For either scan, nine weighted fields determine the Fourier data by a fixed linear inversion. A degree-four trigonometric polynomial vanishing at the nine origins would give a polynomial of degree at most eight with nine roots after multiplication by the fourth harmonic.

Choose the longest Ramsey time $`D`$ up to a fixed small constant times $`\min(T,\sqrt M)`$ for three spins and times $`T`$ for four. Double times from a known short duration avoiding aliasing to the last admissible dyadic time. At $`j`$ doublings below the last, $`C(j+1)`$ independent repetitions per quadrature make the angular error at most $`\pi/8`$ except with probability at most $`0.001\cdot 2^{-j}`$ by bounded-variable concentration. Lift each angle to the branch closest to twice the preceding estimate. Its possible discrepancy is at most $`3\pi/8`$, so the lift succeeds on the joint event. The ideal scan costs $`O(D)`$ time and $`O(\log^2 D)`$ Ramsey trials, including all nine origins, with frequency error $`O(1/D)`$.

For three spins split every trial into cells of length at most $`\epsilon/D`$. The total channel error by telescoping is $`O(\epsilon)`$, and the count is $`O(D^2/\epsilon+\log^2 D)`$ including rounding. Fix $`\epsilon`$ small enough for the total failure allowance and then the constant in $`D`$ small enough for both caps. For four spins each trial takes one cell and $`O(\log^2 T)`$ cells fit. The contrast test now resolves $`s`$ of order $`D^{-1/4}`$, as asserted.

[Layden and Cappellaro](https://arxiv.org/abs/1708.06729) study spatial filtering by error correction. Here the resource distinction rests on the exact moving-array bound and the finite scan including phase unwrapping. The argument assumes no in-cell control, private dephasing or observed noise records.

## Reproducing the example

Run `python3 verification/check_edge_cadence.py` from the repository root. The [check](../verification/check_edge_cadence.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Magnetic-Edge-Resolution/tree/5c5d7581f0d6580f358a0f5271e3dccf0f808812/science) and the [second model](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/tree/937a0a12b1620a954d112e01f12bb1935d23e730/science). See the [guided application](../learning/milestones.md) and [overview](../README.md).
