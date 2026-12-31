# Resolving two magnetic edges

**How many probes must scan together to distinguish two close edges from one broader edge?**

One more than the number of common polynomial noise modes is enough to change the separation law. With only a shared offset, one spin resolves a gap of order **T⁻¹ᐟ⁸** in time T. Two simultaneous spins achieve **T⁻¹ᐟ⁴** when independent dephasing is absent.

[Science](science/README.md) · [Model and result](science/model.md) · [Proof](science/result.md) · [Study guide](learning/README.md)

## [Three spins or four under shared noise](science/edge-cadence.md)

Under shared Brownian offset and slope noise, three spins need order T² cells for T^(−1/4) resolution. A fourth spin reaches this scale with the allowed linear cell budget. The [joint analysis](science/edge-cadence.md) connects this model with [Finite-Cadence-Quantum-Metrology](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology).

## How the result works

A broad single profile can match the leading width change from a split edge. A contrast of four spatial harmonics exposes the fourth-order residual. A protected spatial difference makes it possible to measure that residual coherently. With too few simultaneous probes, a drift of the noisy field can imitate the split even under adaptive scanning.

The guarantee assumes a known four-harmonic transfer window, Gaussian edge profiles with unknown width, unknown sensor height, classical positions, noiseless ancillas and arbitrarily fast recovery. Independent dephasing restores an eighth-root asymptote at fixed nonzero rate. See the [comparison with earlier work](references/README.md).

## Reproduce the examples

Run `python3 verification/verify.py` with NumPy installed. The check synthesizes field samples, recovers the log contrast by Fourier transform, tests spatial noise cancellation and checks interpolation near coincident probes. The [verification notes](verification/README.md) give the expected result and scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
