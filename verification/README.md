# Reproduce the finite checks

From the repository root, run the following with Python 3.10 or later. The [test program](verify.py) uses the standard library and requires no downloads or random seeds.

```bash
python3 -B verification/verify.py
```

Expect five passing tests and the following rounded values. The slope is for four sites in the selected layer. The last column deliberately changes only the vector part of the translation.

| Label length | Gate slope | Predicted slope | Incorrect shift at zero |
| --- | ---: | ---: | ---: |
| 8 | 0.1989297509 | 0.1989297509 | −0.118325 |
| 24 | 0.1915832032 | 0.1915832032 | −0.110968 |

1. **Geometry.** Enumerate all balanced labels for every mask direction at length 8 and one direction at length 24. Check the erased count and the coordinate averages used to recover the mask. Permutation symmetry relates all directions at each length.
2. **Receiver.** Choose two opposite pairs, one containing the mask label and one containing a lost label. The program convolves the seed amplitudes over the coordinates where the labels agree and disagree. It computes overlaps from individual gates, includes the trace over the lost site and compares a centered numerical derivative to the [factored slope](../science/receiver.md#a-uniform-lower-bound-on-the-slope) at eight decimal places. The wrong shift tests whether the result is sensitive to a mismatch on the lost factor.
3. **Storage.** At length 96 the three regions are far enough apart. Check each choice of missing share by a reversible change of basis over the three-element field. The complementary entangled pair must be the same for both logical basis states.
4. **Resources.** Check the [clipping and failure budget](../science/global.md) with rational arithmetic. At length 480,000 an integer calculation verifies sufficient space for the conservative repetition schedule. It counts resources without materializing that array.
5. **Rotated probes.** Check the three-qubit [transverse-axis example](../science/converse.md#arbitrary-local-rotations) where a damaged group still carries information.

Length 8 is a small test outside the theorem's sequence. The gate example checks the block measurement with the seed available. It does not run the entire multiscale protocol or optimize over stabilizer states. The asymptotic conclusions rely on the [proofs](../science/README.md).
