---
name: theory/g0_cycles/L14600_one_sided_linear_form_floor/evidence
desc: |
  Exact checks of every constant of the proof, and tests of the three
  clauses at every K up to 3000 and at the upper convergents of
  log_2 3 below 2^400, with integer enclosures of ln 2 and ln 3.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:25:52Z
---

# theory/g0_cycles/L14600_one_sided_linear_form_floor/evidence

[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|..]]

[[theory/g0_cycles/L14600_one_sided_linear_form_floor/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14600_one_sided_linear_form_floor/evidence/main.py
~~~

It takes under half a minute. With `--quick` the test of small cases stops
at $K=600$. The program uses Python integers and the repository
checker and reads no data.

Logarithms enter only through integer enclosures of $2^{1100}\ln2$
and $2^{1100}\ln3$, built from the series $2\,\mathrm{atanh}(1/3)$
and $2\,\mathrm{atanh}(1/5)$ with each rounding and the tail bounded.
It checks:

* every fixed comparison of the [proof](../_proof.md), among them
  $256/243>421/400$, $\ln(256/243)>1/20$, $2^{34}>3(2^{32}+2)$,
  $79^{133}\ge2^{84}50^{133}$, $4^{13}>2^{24}$, the two exponent
  comparisons above the cap and the comparison behind the remark on
  L13505(b);
* clauses (a) to (c), and the sector bound of L2921 in the
  coordinates $n,K$ that the proof of clause (c) uses, at the three
  least $n$ with $n\ln2>K\ln3$ for every $K\le3000$;
* clauses (b) and (c) at all 119 upper convergents of $\log_23$ with
  denominator below $2^{400}$, whose continued fraction the program
  computes from the enclosures;
* that the successor partial quotients in that range are below
  $2^{32}$, the largest being 964, which agrees with the digit clause
  of L2920 there;
* a control: at the convergent $485/306$ the gap is below
  $\ln2/(2K)$, so the case of a convergent in clause (b) is needed.

At each $K$ the least admissible $n$ is the hardest case for every
clause, since $\Lambda$ grows with $n$. The sector bound above the
tested range and clause (b) up to the cap rest on L2921 and L2920, whose
finite certificate this program does not repeat.
