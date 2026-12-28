---
name: theory/g0_cycles/L14700_two_sided_log_bound/evidence
desc: |
  Exact checks of the split at 19/12, the arithmetic of the
  large range, the least common multiples up to 2^18 behind
  the exponent 79/19, the comparison with L328 at K = 29, and
  the bound at both neighbours of K log2 3 for small K.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g0_cycles/L14700_two_sided_log_bound/evidence

[[theory/g0_cycles/L14700_two_sided_log_bound/_index|..]]

[[theory/g0_cycles/L14700_two_sided_log_bound/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14700_two_sided_log_bound/evidence/main.py
~~~

The full run takes under three minutes. With `--quick` the least
common multiples stop at $2^{14}$ and the instances at $K=10^4$ and
denominators up to $2^{300}$, and the run takes a few seconds. The
program uses Python integers and fractions and the repository checker,
and needs no external data. Logarithms are enclosed between two
rationals by the series of $2\operatorname{atanh}(1/3)$ for $\ln2$ and
$2\operatorname{atanh}(1/5)$ for $\ln(3/2)$.

It checks:

* the facts of the split: $3^{12000}>2^{19013}$,
  $13\ln2/12000>1/1500$, $\ln(4/3)>1/4$ and $\ln2/8230>2^{-53}$;
* the arithmetic of section 3 of the [proof](../_proof.md), which is
  that of Proposition 5.1 of L13505;
* that $d_h=\operatorname{lcm}(1,\dots,h)$ has at most $93h/64$ binary
  digits for every even $h$ from 4000 to $2^{18}$, the tail constant
  above $2^{18}$, the value $A=73122192/9025$, the two comparisons
  $2^{12250}A^{608}\le251^{2528}$ and $(253A)^{608}2^{12250}\le251^{3136}$,
  $m>2000$, and both constants above $2^{-53}$;
* the comparison with L328 at $K=29$ and its failure at $K=28$;
* $|\Lambda|>2^{-53}K^{-79/19}$ for every $K\le2\cdot10^5$ at both
  integers $n$ next to $K\alpha$, and at every convergent of $\alpha$
  with denominator up to $2^{2000}$, on both sides.

The first four items are the finite facts the proof uses beyond the
certificates of L13505. The last item tests the statement at small
sizes; it does not reach $K>2^{8192}$, where the proof does the work.
