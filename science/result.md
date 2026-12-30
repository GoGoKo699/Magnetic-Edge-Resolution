# Why one more simultaneous probe changes the exponent

[Experiment](model.md) · [Numerical illustrations](../verification/README.md)

## The observable that survives unknown broadening

Let $`c_j`$ be twice the complex Fourier coefficient of the signal at frequency $`j`$. Its magnitude is $`Ae^{-hj-vj^2/2}\cos(jd)`$. Each is bounded below by a positive constant on the compact parameter ranges. The contrast

```math
C=\log|c_4|-3\log|c_3|+3\log|c_2|-\log|c_1|
```

eliminates the amplitude, height and width. The center disappears on taking absolute values. Since $`\log\cos u=-u^2/2-u^4/12+O(u^6)`$, this contrast is $`-5d^4+O(d^6)`$. The coefficient comes from $`4^4-3\cdot3^4+3\cdot2^4-1=60`$. Choose the fixed endpoint sufficiently small that the magnitude is at least $`4d^4`$. An error of order $`s^4`$ with small enough constant in each of four coefficients distinguishes the hypotheses by thresholding, since the logarithms are uniformly Lipschitz there. Estimates outside the bounded domain can be clipped away from zero before taking logs.

Conversely fix interior nuisance values. Compare half-spacing $`s`$ at variance $`v`$ with one edge at variance $`v+s^2`$ and the same remaining parameters. Their field difference $`f`$, including every fixed-order derivative, is uniformly $`O(s^4)`$. This follows by comparing $`\cos(js)`$ with $`e^{-j^2s^2/2}`$ at four frequencies. A pair at the same width would have differed already at second order and would give the wrong resolution limit.

## Three limits on distinguishability

First give both hypotheses identical noise increments at each interrogation. For one time step of length $`t`$, the unitary channels differ in trace norm on any joint state by at most $`mt\|f\|_\infty`$. A hybrid argument, including any feedback as controlled operations on a classical transcript and padding stopped branches with idle time, gives order $`Ts^4`$ distinguishability. Equivalently, integrate the instantaneous bound until each branch halts. Thus constant separation of the output distributions requires $`s\gtrsim T^{-1/4}`$.

Second, when $`\eta\gt0`$ a drift of the independent Brownian increments with velocities $`f(x_i)/\sqrt\eta`$ simulates the field difference exactly. Its relative entropy cost conditional on the past over time $`dt`$ is $`\sum_i f(x_i)^2\,dt/(2\eta)`$. This is a bound on output relative entropy by data processing. More explicitly, run the same reference-field simulator in both cases, with Gaussian increments as extra classical inputs. Given their past and the measurement transcript, all operations and conditional output kernels in the simulator agree. Only the Gaussian drift densities change. The classical chain rule therefore bounds transcript divergence by $`O(Ts^8/\eta)`$. Pinsker's inequality gives $`s\gtrsim(\eta/T)^{1/8}`$.

Third, for $`m\le r`$ one can instead change the drifts of the **shared** processes. Interpolate $`f`$ at the currently used distinct positions by a polynomial of degree at most $`m-1`$. Each Newton divided difference of order $`j`$ is controlled by $`\|f^{(j)}\|_\infty/j!`$. Products of the Newton factors have bounded coefficients because the interval and degree are fixed. Thus all monomial coefficients of the interpolant are $`O(s^4)`$ even when adaptive placements approach each other arbitrarily closely. Repeated positions require only one equation. Use these coefficients as the shared drifts, with higher unused coefficients zero. The same conditional chain rule costs $`O(Ts^8)`$ and implies $`s\gtrsim T^{-1/8}`$. A pointwise inverse of a nearly singular Vandermonde matrix without smoothness would not justify this uniform lower bound. The bounds pass to limits of finite protocols by continuity of binary decision probabilities.

## Ordinary scans

To recover the four coefficients, choose nine equally spaced positions on the period. The discrete Fourier transform exactly separates frequencies from minus four to four. With a single spin a sufficiently short fixed Ramsey interrogation avoids phase ambiguity for all allowed signals. Visibility is bounded below uniformly since the dephasing rate is bounded on the interval. Independent repeats of the two quadratures recover each field value to order $`T^{-1/2}`$ at the required fixed joint confidence by standard bounded-variable concentration. This attains the first branch.

## A spatial difference protected by recovery

Use $`r+1`$ probes at $`x_i=x+ih_0`$ for $`i=0,\ldots,r`$. Take a fixed positive step $`h_0`$ with $`rh_0\lt\pi`$ and $`4h_0\lt2\pi`$. Write $`a_i=(-1)^i\binom ri/2^r`$. Their weighted sum kills every polynomial of degree below $`r`$. It multiplies harmonic $`j`$ by $`(1-e^{\mathrm i j h_0})^r/2^r`$, a known nonzero constant. Nine fixed distinct starting positions in $`[0,\pi]`$ suffice to reconstruct all coefficients from the weighted field. Multiplying a trigonometric polynomial of degree four by the fourth power of the phase gives an ordinary polynomial of degree eight, so the evaluation system is invertible. Its condition number is fixed independently of $`T`$.

To realize those fractional weights, encode a logical sign $`b=\pm1`$ in a product of pure spins with $`\langle Z_i\rangle=b a_i`$ and an orthogonal noiseless flag storing the sign coherently. Let $`V`$ be this encoding isometry. The isometries

```math
E_i|b\rangle=\frac{(Z_i-b a_i)V|b\rangle}{\sqrt{1-a_i^2}}
```

have mutually orthogonal ranges and are orthogonal to the code. Product-state covariances give orthogonality for fixed sign and the flags give it across signs. Reset the syndrome by mapping each of these spaces and the original code back to the same logical basis with distinct discarded flags. This preserves coherences within every syndrome.

For a real profile $`w`$ put $`H_w=\sum_i w_i Z_i/2`$. Within the code its component is $`(w\cdot a)Z_L/2`$ and the remaining components are $`w_i\sqrt{1-a_i^2}E_i/2`$. The first-order channel over a short interval has Hamiltonian $`H_b`$ with the subscript here denoting the vector of field values, and a dissipator for each noise profile,

```math
\mathcal D_H(\rho)=H\rho H-\tfrac12(H^2\rho+\rho H^2).
```

After recovery the Hamiltonian projects to the weighted field. For each dissipator the scalar syndrome terms in the jump contribution cancel exactly against the corresponding part of $`V^\dagger H_w^2 V`$ in the anticommutator. Only $`(w\cdot a)^2\mathcal D_{Z_L/2}`$ remains. The shared modes disappear and independent noise has total coefficient $`\eta\sum_i a_i^2`$. The logical Ramsey visibility over duration $`t`$ is $`\exp(-\eta t\sum_i a_i^2/2)`$. For finite steps of duration $`\tau`$ the accumulated channel approximation error is $`O(T\tau)`$ by bounded generators and telescoping. Taking $`\tau`$ small enough compared with $`1/T`$ spends an arbitrarily small fixed part of the error budget. The number of recoveries is an additional physical resource.

## Keeping phase unwrapping within the budget

For one weighted field value use interrogation times doubling from a known short time to a final time $`L`$ of order $`\min(T,1/\eta)`$, omitting the second cap at zero noise. Choose the multiplicative constant small enough to divide the budget among the fixed number of positions and all repetitions. Visibility stays bounded below. At the stage $`j`$ doublings below the last, use $`O(j+1)`$ trials per quadrature. The constant can make the probability of angular error above $`\pi/8`$ at most a chosen small multiple of $`2^{-j}`$. On joint success, lift each angle to the branch nearest twice the previous estimate. The total duration is $`O(L)`$ because $`\sum_{j\ge0}(j+1)2^{-j}`$ converges. Initial unwrapping uses the known frequency range.

Use order $`T/L`$ additional trials at the final duration and lift with the coarse estimate. Bounded-variable concentration gives frequency error of order

```math
(TL)^{-1/2}\asymp\max\{T^{-1},\sqrt{\eta/T}\}.
```

Each failure probability is chosen small enough for the fixed union bound. Inverting the fixed spatial system and applying the contrast now gives exactly the second separation law. The fourth root enters through the unresolved width, while the sensor-count threshold comes from spatial interpolation and recovery.

[Back to the model](model.md) · [Study route](../learning/README.md)
