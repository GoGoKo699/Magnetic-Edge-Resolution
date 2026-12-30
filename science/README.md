# Scientific route

How many probes must scan together to distinguish two close edges from one broader edge? Start with the [assumptions and exact guarantee](model.md).

A broad single profile can match the leading width change from a split edge. A contrast of four spatial harmonics exposes the fourth-order residual. A protected spatial difference makes it possible to measure that residual coherently. With too few simultaneous probes, a drift of the noisy field can imitate the split even under adaptive scanning.

## Proof sequence

1. [The observable that survives unknown broadening](result.md#the-observable-that-survives-unknown-broadening)
2. [Three limits on distinguishability](result.md#three-limits-on-distinguishability)
3. [Ordinary scans](result.md#ordinary-scans)
4. [A spatial difference protected by recovery](result.md#a-spatial-difference-protected-by-recovery)
5. [Keeping phase unwrapping within the budget](result.md#keeping-phase-unwrapping-within-the-budget)

The guarantee assumes a known four-harmonic transfer window, Gaussian edge profiles with unknown width, unknown sensor height, classical positions, noiseless ancillas and arbitrarily fast recovery. Independent dephasing restores an eighth-root asymptote at fixed nonzero rate.

[Sources](../references/README.md) · [Numerical checks](../verification/README.md) · [Project overview](../README.md)
