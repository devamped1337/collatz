---
name: theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence
desc: |
  Test both triangular windows with outward rounding and
  check the two moduli by integer inequalities.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence

[[theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/_index|..]]

[[theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. Allow a few seconds for full mode.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence/main.py --quick
~~~

Both modes check the four matching words, their forced
changes, and the entropy and bias constants by powers.
At length eight and weight five, enumerate the primitive
marks by run count, restricting to $D/2\le N\le(p+2)2^S$.
Compute the fourth moment by pair sums. Compare all
three estimates of (3), using $z=1/2$. Test inversion
and (1),(2) at every target and every integer block
size through $D/8$.

The cosine enclosures use Machin's identity for $\pi$,
bounding each arctangent by its alternating sums with
12 and 13 terms. Use the lower endpoint for $\pi$ on
centered arguments, add the interval width by the
derivative bound one, and allow $x^{24}/24!$ in the
degree 23 Taylor polynomial. Round outward at scale
$10^7$. Use lower bounds on absolute values before
cubing.

Full mode adds length ten and weight six at targets
zero, the midpoint rounded down and the first occupied
residue, with all the same block sizes. It checks the
certificate in section 6 of the
[[theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/_proof|proof]]
by integer arithmetic. It constructs both moduli,
checks the rectangle and extension sizes, the error
and divisibility comparisons, and the fourth moment
and cost exponents. It does not enumerate the large
families or test asymptotic rates.
