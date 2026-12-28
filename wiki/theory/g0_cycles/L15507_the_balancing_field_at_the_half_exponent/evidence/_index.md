---
name: theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/evidence
desc: |
  Check the area and short-difference bounds on exact strips,
  with examples where reducing a difference or fixing one
  exponent would lose the required property.
tags: []
sources: []
created: 2026-12-26T09:40:33Z
updated: 2026-12-26T09:48:57Z
---

# theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/evidence

[[theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/_index|..]]

[[theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository tools.
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/evidence/main.py --quick
```
Allow a few seconds in either mode. The quick run takes the
first two rows of the table. All arithmetic is integral.

For every integer $0\le j\le2R$ and prime $5\le p<2R^2$, form
the list of hits by direct divisibility of $3^r-2^K$, taking
$R<r\le2R$ and $K=\lfloor\theta r\rfloor-j\ge r$. The binary
length of $3^r$ gives the floor exactly. Count the pairs $(j,p)$
in each class.

| $R$ | No hits | One hit | Two hits | At least three on one line | Noncollinear |
| --- | --- | --- | --- | --- | --- |
| 6 | 195 | 34 | 5 | 0 | 0 |
| 12 | 1322 | 120 | 20 | 10 | 3 |
| 24 | 8588 | 473 | 81 | 19 | 51 |
| 48 | 57718 | 1930 | 278 | 133 | 178 |

For each noncollinear list of $N$ points check
$(N-2)d_p\le2R$ with $d_p$ the least common multiple of the
two orders modulo $p$. Check also that $d_p$ divides twice
the area of every triangle using the extreme points in $r$
and any other hit.

For collinear lists with $N\ge2$ put $q=N-1$. Independently
enumerate all $1\le a\le R/q$ and $b$ equal to the floor or
ceiling of $\theta a$ satisfying
$$
 2^{qb-1}<3^{qa}<2^{qb+1}.
$$
Check that the consecutive difference with least first
coordinate is on this list and $p\mid3^a-2^b$, as required
by (8) of the [[theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/_proof|proof]]. At $R=6$, $j=1$, $p=7$
the two hits $(10,14),(12,18)$ give difference $(2,4)$.
The reduced direction $(1,2)$ fails the divisibility test.

For $p=11$ and $j=0$, count solutions of $3^r=2^K\bmod11$
for $0\le r,K<10$. There are ten among the hundred pairs.
Fixing $K=0$ gives two among ten, so the $1/d_p$ probability
need not hold under conditioning on the second exponent.

These checks test finite steps. They establish no tail bound,
limit law, or asymptotic centering.
