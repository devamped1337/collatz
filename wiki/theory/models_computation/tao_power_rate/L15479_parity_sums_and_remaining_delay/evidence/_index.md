---
name: theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/evidence
desc: |
  At depth 33 the sign sum through 11231 is positive and
  the full harmonic series is negative. Bound the infinite
  tail using sign counts on progressions and alternation.
tags: []
sources: []
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/evidence

[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|..]]

[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less with
the project environment including NumPy.

## What is checked

At $n=33$ the full check proves
$$
 \sum_{x=1}^{11231}\frac{e(T^n x)}x>\frac1{50},
 \qquad B_n<-\frac1{100}.
$$
This rules out transferring a sign at one depth to every shorter
prefix. Both modes enclose $B_9$ below $-1/100$ and compare every
block count at depth nine with direct iteration. Quick mode omits
depth 33. No test reaches an infinite sequence of dates, a limit
in the claim, or a hypothetical miss.

## Block counts

Use $(a,b)=(3,6)$ or $(13,20)$ with $n=a+b$, $W=2^a$, $Q=2^b$.
For $1\le r\le W$ put $y=T^a r$ and let $j$ be the number of odd
departures through these steps. The sign at $x=Wk+r$ is
$p_b(y+3^j k)$, where $p_b(s)=e(T^b s)$ extends periodically
with period $2Q$. This follows by
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_proof|Section 1 of the proof]].
Build one period by $p_{i+1}(2u)=p_i(u)$ and
$p_{i+1}(2u+1)=p_i(3u+2)$, starting at the two residues $-1,1$
of the sign table. Check that the two halves are negatives.

At fixed $j$ tabulate the partial sums of $p_b(3^j k)$ over one
period. The full period has sum zero. Shift both ends of a block
$\ell\le k<h$ by $3^{-j}y$ modulo $2Q$, using the inverse
modulo $2Q$. Subtraction gives the exact signed count for $r$.
Summing over $r$ and using the total $W(h-\ell)$ gives both
sign counts. The check tests their parity and range.

## Arithmetic

The direct part through $128W$ rounds $2^{56}/x$ down and
allows one unit of error per input. For the rest up to
$k<256Q$, use consecutive blocks beginning at $\ell=128$
with $h=\min(256Q,\ell+\max(1,\lfloor\ell/1024\rfloor))$.
Each reciprocal in a block lies between $1/(Wh)$ and
$1/(W\ell+1)$. Round outwards at the same scale and multiply
by the sign counts, reversing the bounds for negative terms.
The remaining input tail above $256WQ$ costs at most $1/256$
by Section 1 of the proof.

Array calculations use signed integers. Signs fit in eight
bits. The partial sums have magnitude at most $2^{21}$ and
use 32 bits. All larger arrays use 64 bits. Direct iteration
starts through $2^{20}$ and the state plus one grows by at
most $3/2$ per step through 33 steps. The unreduced affine
products and the products in the table indices stay below
$2^{45}$. Block counts are at most $2^{41}$ and the sum of
the scaled direct terms in absolute value is at most
$(1+20\ln2)2^{56}<2^{61}$. Products of reciprocal bounds
with counts and the final sums use unbounded Python integers.
