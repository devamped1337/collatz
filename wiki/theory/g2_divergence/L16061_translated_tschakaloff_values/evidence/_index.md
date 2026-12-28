---
name: theory/g2_divergence/L16061_translated_tschakaloff_values/evidence
desc: |
  Integrate quadratic costs exactly, compare the least product
  with direct rational determinants, and invert two periods of
  parity blocks with signed offsets.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16061_translated_tschakaloff_values/evidence

[[theory/g2_divergence/L16061_translated_tschakaloff_values/_index|..]]

[[theory/g2_divergence/L16061_translated_tschakaloff_values/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16061_translated_tschakaloff_values/evidence/main.py
```

[The program](main.py) uses integers, rational arithmetic,
python-flint, and the repository tools. Both modes take a few
seconds or less.

Both modes integrate the quadratic pieces in
[the proof](../_proof.md) by the endpoint and midpoint rule,
check all six parameter rows at both endpoints, and evaluate
the square-root margin identity at $x=1,\ldots,13$. After
multiplication by $24x^7(8x+11)(x^2+1)$ its two sides are
polynomials of degree at most twelve. Indeed the integral
formulas with $a=0$, $b=1-1/x$ have denominators dividing
$x^7(x^2+1)$ up to constants and grow at most quadratically.
The program also checks the integer powering bound for
$\log_2 3$ and the phase range for $110$ and $101$.

The remaining tests use $L=1,\ldots,7$ in full and $1,4,7$
with `--quick`. For each $L$ use $q=3/2$, $z=2^L$, $n=L+2$,
$B=\lfloor n/2\rfloor$, and $c_r=(-2)^r$, then set all
coefficients outside $r=1\bmod L$ to zero in a second test.
The exposed index is $L$ in the first case and $L+1$ in the
second. Indeed the finite costs are $p_s+s$ and the latter
test restricts to one residue. The shift is $A=\theta-n$.

The determinant is evaluated from the recurrence over the
rationals. To use a residue for the seed, let $V$ be the predicted
order and $S$ the sum over columns of the maximum $p_s$ on each.
Use $\max(1,V+S+n+B+1)$ bits. For any seed integral at two,
each entry has order at least $-p_s-1$. The $C_s$ at nonnegative
indices are integral and $A\ge-2$ so the only possible backward
step uses $C_{-1}$ of order at least $-1$. A perturbation of
the seed by $2^b$ times an integer of $\mathbb Z_2$ thus changes
the determinant by a term of order at least $b-S-n-B$, by
multilinearity and the $h_s$ coefficients. The chosen precision
puts this above $V$.

For $U=1,c=1$ and $U=110,c=-5$, the program inverts two
periods of a prescribed word ending at the fixed point of $U$.
It checks equality with the first two terms of each phase in
the expansion of Section 8. The deterministic spacers cycle
through $0,101$, the empty word, and $0011$ within the first
period. These finite checks establish neither the general
determinant estimates nor independence or irrationality.
