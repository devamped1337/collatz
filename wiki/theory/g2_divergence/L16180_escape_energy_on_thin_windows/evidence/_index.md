---
name: theory/g2_divergence/L16180_escape_energy_on_thin_windows/evidence
desc: |
  Check finite exit energies, lag differences on edited tails,
  kernel coefficients and the moment of separated copies.
tags: []
sources: []
created: 2026-12-27T10:46:21Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16180_escape_energy_on_thin_windows/evidence

[[theory/g2_divergence/L16180_escape_energy_on_thin_windows/_index|..]]

[[theory/g2_divergence/L16180_escape_energy_on_thin_windows/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16180_escape_energy_on_thin_windows/evidence/main.py
~~~

Allow a few seconds. Use `--quick` for the reduced ranges below.
The program uses Python integers and exact fractions, the
repository checker, `scripts/collatz_controls.py` and
`odd_paths.py` in the evidence utility directory of L16179.

**Finite exits.** From each of 7, 27, 31, 41, 73, 97, 129,
171, 231 and 313, stop before the first odd site above twice
the start. Record the cumulative loss at each odd departure
and put zero at intervening even dates. For the resulting
polynomial $F$, multiply by $((1-z)/2)^4$. Minus the sum of
adjacent coefficient products gives the integral against
$-\cos(\phi)|(1-z)/2|^8$ for $z=e^{i\phi}$. This function is
at most the indicator of the half circle $\cos(\phi)<0$.
The smallest of the ten integrals has floor 52653 after
multiplication by $10^6$. For lags 1, 2 and 3 the program
checks the zero-frequency identity for the correlations of
the zero-extended differences and their squared norm bound.

**Kernels and separated copies.** The Fejer coefficients
of degrees 1 through 98 are compared to counts of pairs
in the squared geometric sum. The fourth moment on the
first 32 positive powers of eight is checked by counting
equal differences. Quick mode takes degrees through 10
and eight powers. These positions illustrate the separated
copies calculation without assuming a native orbit realizes
that word.

**Edited paths.** Both modes take 192 shortcut bits on
each of six rays using increments $-1,3,6,12,24,72$ and
on the switching path starting at 217. They retain the
positive-rule loss on each edited departure, check
periodicity at lag three and bound the squared norm after
multiplication by $1-z^3$ by six.

The finite examples do not verify the approximation rate
for a general set, the predictor argument, the growth of
energy on an escape or the existence of such an escape.
