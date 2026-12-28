---
name: theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/evidence
desc: |
  Compare quartic multiplication matrices with the two quadratic
  embeddings and verify a trace approximation by integer squares.
tags: []
sources: []
created: 2026-12-26T08:10:40Z
updated: 2026-12-26T08:20:03Z
---

# theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/evidence

[[theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/_index|..]]

[[theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/evidence/main.py
```
or add `--quick`. Both runs use the standard library and the shared
checker and take a few seconds or less.

Use the two reciprocal quartics
$x^4-x^3-x^2-x+1$ and $x^4-2x^3+x^2-2x+1$. Writing
$v=\beta+\beta^{-1}$ gives $v^2=a v+b$ for $(a,b)=(1,3)$
and $(2,1)$ respectively. For each nonzero element $z$ in a
coefficient box in the power basis, compute the norm as a
four by four determinant. Independently express
$z(\beta)z(\beta^{-1})$ as $x+yv$ by the recurrence for
$\beta^j+\beta^{-j}$. Check the nonzero norm against
$x^2+axy-by^2$.

The smaller root of the quadratic gives the squared complex
modulus of $z$ in that same expression. For modulus at most
$1/4$, multiply by successive powers of $\beta$ and check norm
invariance and the trace against the multiplication matrix.
The sum of the two real coordinates must stay within $1/2$
of the trace. All comparisons use integer squares with the
signs retained.

The full run uses coefficients in $[-4,4]$, giving 6560 nonzero
vectors and ten small complex pairs per base, with powers zero
through 32. The quick run uses $[-3,3]$, giving 2400 vectors,
two and ten small pairs respectively, and powers zero through
eight. Both checks passed in both modes.

These are finite tests of the identities in the
[proof](../_proof.md). They do not test asymptotic box counts,
Fourier exponents or limits over positive starts.
