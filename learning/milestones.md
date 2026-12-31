# Thirty milestones

[Background and notation](README.md) · [Science](../science/README.md)

Read in order. Each target identifies the step that makes the next question possible. The cited sections give the details.

## Physical and mathematical foundations

| ID | Central question | Understanding target and connection | Builds on | Read |
|---|---|---|---|---|
| M01 | What does the spin record? | Translate an accumulated phase into two Ramsey quadratures. | Start | [Source](README.md#start-with-one-source) |
| M02 | How is time charged? | Separate simultaneous probes from elapsed time and free control operations. | M01 | [Model](../science/model.md) |
| M03 | What determines a spatial harmonic? | Track the distinct factors due to source amplitude, standoff, width and center. | M02 | [Model](../science/model.md) |
| M04 | What does splitting an edge change? | Add two shifted profiles and derive the cosine multiplier. | M03 | [Model](../science/model.md) |
| M05 | What may a competing explanation change? | Allow separate nuisance values under the one-edge and two-edge hypotheses. | M04 | [Model](../science/model.md) |
| M06 | How are magnetic fluctuations shared? | Separate spatial polynomial modes of one fluctuating field from private dephasing. | M05 | [Model](../science/model.md) |
| M07 | How does phase noise reduce visibility? | Average a Gaussian phase factor to relate the variance to the Ramsey contrast. | M06 | [Source](README.md#start-with-one-source) |
| M08 | What can adaptive control choose? | Distinguish classical repositioning from coherent access to a spatial register. | M07 | [Model](../science/model.md) |
| M09 | Why is a local slope insufficient? | Track the ambiguity between a wider edge and a split edge at quadratic order. | M08 | [Bridge](README.md#connect-it-to-the-experiment) |
| M10 | What is a uniform detection guarantee? | Require both directional errors to remain small at every permitted nuisance value. | M09 | [Model](../science/model.md) |

## The argument and its consequences

| ID | Central question | Understanding target and connection | Builds on | Read |
|---|---|---|---|---|
| M11 | Which data remove the unknown center? | Take magnitudes of the nonzero Fourier coefficients. | M03, M04 | [The observable that survives unknown broadening](../science/result.md#the-observable-that-survives-unknown-broadening) |
| M12 | How are the other nuisances eliminated? | Take a third difference of logarithms and annihilate the quadratic polynomial in frequency. | M11 | [The observable that survives unknown broadening](../science/result.md#the-observable-that-survives-unknown-broadening) |
| M13 | Which power measures the gap? | Expand the residual cosine logarithm and compute the coefficient of the fourth power. | M12 | [The observable that survives unknown broadening](../science/result.md#the-observable-that-survives-unknown-broadening) |
| M14 | How close can the two hypotheses get? | Change the single-edge variance and bound all fixed derivatives of the residual field. | M13 | [The observable that survives unknown broadening](../science/result.md#the-observable-that-survives-unknown-broadening) |
| M15 | What limits coherent interrogation? | Use a common noise path and accumulate the small Hamiltonian difference in time. | M14 | [Three limits on distinguishability](../science/result.md#three-limits-on-distinguishability) |
| M16 | How can noise imitate a new field? | Shift Gaussian drift velocities and compute the divergence paid by the simulator. | M15 | [Three limits on distinguishability](../science/result.md#three-limits-on-distinguishability) |
| M17 | Why does feedback preserve the bound? | Condition the simulator on previous outcomes and apply the chain rule for relative entropy. | M16 | [Three limits on distinguishability](../science/result.md#three-limits-on-distinguishability) |
| M18 | When do shared modes suffice? | Interpolate the field difference at the distinct active probes by a low-degree polynomial. | M17 | [Three limits on distinguishability](../science/result.md#three-limits-on-distinguishability) |
| M19 | Can nearly coincident probes evade it? | Bound Newton coefficients by derivatives uniformly over collapsing grids. | M18 | [Three limits on distinguishability](../science/result.md#three-limits-on-distinguishability) |
| M20 | What can one moving spin achieve? | Use nine short Ramsey scans to estimate the band-limited signal at the ordinary noise scale. | M19 | [Ordinary scans](../science/result.md#ordinary-scans) |
| M21 | How do extra spins reject background? | Choose a finite difference of order r and annihilate every common polynomial mode. | M20 | [A spatial difference protected by recovery](../science/result.md#a-spatial-difference-protected-by-recovery) |
| M22 | Why does the signal survive? | Compute the Fourier multiplier of that difference and invert a fixed spatial sampling system. | M21 | [A spatial difference protected by recovery](../science/result.md#a-spatial-difference-protected-by-recovery) |
| M23 | How are fractional weights encoded? | Choose product-state Z means of opposite signs and isolate the signs with a coherent flag. | M22 | [A spatial difference protected by recovery](../science/result.md#a-spatial-difference-protected-by-recovery) |
| M24 | What must recovery distinguish? | Use product covariances to separate the orthogonal error spaces from the code. | M23 | [A spatial difference protected by recovery](../science/result.md#a-spatial-difference-protected-by-recovery) |
| M25 | Why do common errors disappear? | Cancel the scalar jump contribution with its anticommutator counterpart after recovery. | M24 | [A spatial difference protected by recovery](../science/result.md#a-spatial-difference-protected-by-recovery) |
| M26 | What residual noise remains? | Sum squared private weights and control the error of a finite recovery cadence. | M25 | [A spatial difference protected by recovery](../science/result.md#a-spatial-difference-protected-by-recovery) |
| M27 | How is a long phase unwrapped? | Double interrogation times and increase confidence at the inexpensive early stages. | M26 | [Keeping phase unwrapping within the budget](../science/result.md#keeping-phase-unwrapping-within-the-budget) |
| M28 | What sets the last interrogation time? | Balance the available time with the private-noise coherence time. | M27 | [Keeping phase unwrapping within the budget](../science/result.md#keeping-phase-unwrapping-within-the-budget) |
| M29 | How can the geometry be checked? | Calculate the Fourier contrast and test polynomial cancellation on finite grids. | M28 | [Test](../verification/README.md) |
| M30 | What controls the final exponent? | Combine the fourth-order residual with both achievable field scales and the three converse bounds. | M13, M19, M28 | [Model](../science/model.md) |

## Applying the final milestone to [three spins or four under shared noise](../science/edge-cadence.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (Cambridge, 2018) for the operational meaning of trace distance and fidelity. Apply the protected four-site contrast to harmonics one through four and check that none vanishes. Compare your calculation with the [finite check](../verification/check_edge_cadence.py).
