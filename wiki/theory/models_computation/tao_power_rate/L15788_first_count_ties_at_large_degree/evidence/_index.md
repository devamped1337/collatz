---
name: theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/evidence
desc: |
  Check both upper word residues, restart the finite
  excess on fresh suffixes and count walk crossings.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/evidence

[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_index|..]]

[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/evidence/main.py|main.py]]: ...

***

From the repository root use Python and the shared tools.
The full enumeration takes about a second.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/evidence/main.py --quick
~~~

The checks use integer arithmetic on identities in the
[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_proof|proof]].
They do not verify the contraction, relative errors on
rare events or arithmetic lower bounds.

## Residues and restart

Use $(d,r)=(1,0),(1,1/3),(2,-7/9),(3,19),(1,17)$.
For every prefix length through ten (quick mode six),
enumerate the lower inputs and compute the upper
words both on the scaled rational pair and with a
single integral lift at full precision. Compare the
counts and numerators, check (8) in each order, and
check integrality once both counts have reached the
denominator exponent. Separately verify a first tie
with intercept $-1/3$. For every odd prefix length
$t$ in the range, set $d=1$, $R=(2^{t+1}-1)/3$ and
lower input zero. The translation in (8) is nonzero
modulo nine exactly when $t$ is one or three modulo
six, since two has order six modulo nine.

For the full duration and each initial pair compute
the mean absolute gap less the initial degree. Check
the finite counterpart of (3) by stopping halfway,
including the signed cost and restarting each ordered
pair on every fresh suffix of the remaining length.

## Walk signs

For each duration $q$ through the same limit, weight
a sign word with $j$ negative steps by $3^j$. This
gives the tilt of (9) at $\delta=1/2$ after dividing
by $4^q$. Check the denominator and each endpoint
weight against the binomial count. For every barrier
$-d$, $1\le d\le q$, compare the enumerated number
of fair words reaching the barrier to twice the
binomial count ending strictly below it plus the count
ending there, as used in (12).

| Enumeration | Quick | Full |
| --- | ---: | ---: |
| Prefix pairs | 630 | 10,230 |
| Upper site from the second input, including ties | 542 | 8,485 |
| Upper site from the first input | 88 | 1,745 |
| Prefixes at restart | 40 | 160 |
| Full words across the five pairs | 320 | 5,120 |
| Barrier and duration pairs | 21 | 55 |
