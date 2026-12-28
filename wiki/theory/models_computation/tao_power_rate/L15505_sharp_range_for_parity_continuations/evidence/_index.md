---
name: theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/evidence
desc: |
  Certify the eight entropy tangents with rational bounds.
  Check conditional trit laws by exact geometric sums and
  compare forward and inverse counts at the interval boundaries.
tags: []
sources: []
created: 2026-12-26T09:56:16Z
updated: 2026-12-26T09:56:16Z
---

# theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/evidence

[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_index|..]]

[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository environment.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/evidence/main.py --quick
```

Both modes take a few seconds or less. All comparisons use
integers or rational numbers.

## Proof arithmetic

Both modes certify every endpoint in the
[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/atypical|tangent table]].
The odd series through degree 25 with a geometric bound for the
tail encloses every log. The code evaluates the tangent lines
at both ends for every corner of the box for $\theta$, $1/\theta$,
the entropy, and its derivative. The reduction from these values
to the whole intervals uses convexity as proved on that page.

## Finite comparisons

At biases $.68$, $.70788$, and $.74$ the program builds the full
geometric-gap law modulo $3^n$ by prepending a gap. For bias
$a/d$ and $1\le g\le M=2\cdot3^{n-1}$ the mass of all gaps
congruent to $g$ modulo $M$ is
$$
          \frac{a(d-a)^{g-1}d^{M-g}}{d^M-(d-a)^M}.
$$
This period suffices for the multiplier $2^{-g}\bmod 3^n$.
For each lower trit string of positive mass, the program
computes the squared Fourier modulus of the conditional next
trit from its three masses. It checks the bound in the proof
through depth five, including equality at the second trit.
The quick run stops at depth three.

For every $1\le L\le11$ the program checks the
[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/windows|aligned cutoffs (20)]]
at $D=0,1,4,2^{80}+7$ and $3^K=1,3,9$, using every start.
For $k\le .36L$ it enumerates the legal inverse words at
each candidate image and compares the full counts indexed
by $k$, image, and starting residue with direct iteration.
For $X=2^L,3\cdot2^{L-1},2^L+1/3,2^{L+1}-1/3$ it checks
the outer image bound on the octave and, for positive low
counts, the inner interval length and the inclusion of every
inverse word there. The quick run stops at $L=6$.

The finite comparisons test formulas in the proof. They give
no asymptotic error estimates and check neither the Subspace
Theorem nor the signed history estimate.
