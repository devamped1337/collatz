---
name: theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence
desc: |
  Construct two ten-trit potentials, verify both inequalities
  directly at every lift by integer bounds on the parent sums,
  and check descent of each odd start through one million.
tags: []
sources: []
created: 2026-12-25T05:54:07Z
updated: 2026-12-25T05:54:15Z
---

# theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence

[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_index|..]]

[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence/main.py
~~~

The default and `--quick` both run all checks in a few
seconds. The [program](main.py) uses NumPy to construct
the candidates, then Python integers and the repository
checker to test the finite claims in
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_proof|Section 1 of the proof]].

## Reproducing the vectors

Set $N=10^8$, $M=3^{10}$. All vector coordinates are
indexed modulo $M$. For $a/b$ equal to $1/4$, $3/4$,
or $3/2$ let $c=\lfloor N(a/b)^{8/7}\rfloor$, determined
by integer seventh powers. Use the operation
$$
 P_{a/b}(z)=\left\lfloor (c+1_{z<0})z/N\right\rfloor.
$$
For each $(d,t,r)$ equal to $(1,1600000,120)$ or
$(-1,-4300000,126)$, start $V$ constant at $3N$ and
apply the following update $r$ times.

Start $U$ constant at $-32N$ and simultaneously replace
$U(i)$ by $V(i)+P_{1/4}(U(4i+1))$ fourteen times. For
$0\le i<M$ form
$$
 L(3i)=-dN,\quad
 L(3i+1)=P_{3/4}(U(4i+1)),\quad
 L(3i+2)=dN+P_{3/2}(U(2i+1)).
$$
The indices $4i+1$ and $2i+1$ are the respective first
parents. Increasing the gap by two sends a parent $x$
to $4x+1$. The three lifts need a common lower bound,
so replace $V(j)$ simultaneously by
$$
 \min\{16N,\ \min_{0\le k<3}L(j+kM)-t-1300\}.
$$
The multiplication range check $|z|\le40N$ gives products
at most $80N^2<2^{63}$ in absolute value. After division
the updates also fit signed 64-bit integers.

## Independent tests of the output

Only the final vectors are used. For each sign the
program checks the length and norm, then evaluates
(4) for all 177,147 lifts. It uses the inverse formula
at every gap, separate seventh-power intervals at scale
$10^{20}$ for the coefficients through gap 36, and
the absolute geometric bound on the omitted terms.
This calculation uses unbounded integers throughout.
The verifier also requires a strictly smaller iterate
within 1000 odd returns from each odd start from 3
through one million. It checks the geometric factors, the
interval cost, and both date and odd count cutoffs in section 4
by integer comparisons.

The proof supplies the transfer to infinite sets, the
pairing argument, and the limits. No example of an
actual permanent miss or escape is known to test here.
