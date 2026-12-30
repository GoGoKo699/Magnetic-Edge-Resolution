# Reproduce the finite checks

From the repository root, use Python 3.10 or newer with NumPy 1.24 or newer. Leave assertions enabled.

```sh
python3 verification/verify.py
```

Expected output

```text
Width matching, contrasts, noise cancellation and interpolation verified.
```

The check synthesizes field samples, recovers the log contrast by Fourier transform, tests spatial noise cancellation and checks interpolation near coincident probes. These checks address the stated finite cases and numerical tolerances. The [proof](../science/result.md) establishes the full result.

[Source code](verify.py) · [Overview](../README.md)
