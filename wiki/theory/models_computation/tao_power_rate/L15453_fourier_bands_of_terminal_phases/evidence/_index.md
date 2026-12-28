---
name: theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/evidence
desc: |
  Check the sign and count shifts on a finite circle. Compare
  contact moments with Taylor coefficients of the joint density.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/evidence

[[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/_index|..]]

[[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The checks use exact integers and fractions with the standard
library and the repository's `tools` package.

For a prime $p$ take positions $x=0,\ldots,p-1$ and shifts
by $3Q_x$ modulo $p$, where $Q_x$ is twice the odd count
minus nine in nine steps from $p+x$. Use unequal real row
weights and a test with Fourier coefficients $1+(5r\bmod7)$.
The program expands all four products as integer sums of
powers of a primitive $p$th root. It separately unfolds over
$y=x+3h\bmod p$ with test index
$h+Q_y-Q_x+iQ_x-jQ_y$, as in the
[[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/joint|joint calculation]] (5). Nonconstant powers must
have equal coefficients, which sum to minus their common
coefficient when evaluated at the root.

To compare (6)–(8) to the integrated density, divide by $C_2$
and expand in $\zeta$. At contact, the Gaussian continuation
contributes $\exp(-(i-j)^2(2-t)\zeta)$ and the cosine moments
use $\int_0^\infty 2v^{2m+1}e^{-v^2}dv=m!$. In the proposed
density instead use the recurrence for the coefficients of
Dawson's integral from $\mathcal D'=1-2z\mathcal D$.
Both integrals use the moments $1/(2m+1)$ of $dt/(2\sqrt t)$.
The constant and linear terms of the squared difference
must be zero and two, yielding the cubic coefficient after
integration in $w$.

The full run uses $p=23$ and powers through $15$. Quick mode
uses $p=11$ and powers through $5$. The finite circle and
series checks do not establish a limit on the real phase band.
