---
name: theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/evidence
desc: |
  Compare exact products with the count formula on two
  disjoint targets. Test every suffix split and check
  whether count ties occur at distinct sites.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/evidence

[[theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/_index|..]]

[[theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full check takes about two seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/evidence/main.py --quick
~~~

Use $N=11$ in full mode and $N=9$ in quick mode.
These are checks of exact identities in the
[[theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/_proof|proof]].
The samples do not establish the asymptotic bounds,
the Fourier estimate or the delayed comparison.

## First entries

Take targets $5,85$ in both orders. Trace each positive
integer through $2^N$ to one, failing if the first 1,024
sites do not suffice. Check disjointness, both deadlines
and the strict test using sixteenth powers. Compare that
test with the earliest suffix minimum in Section 4.
Evaluate each correction directly as a product of
$3v/(3v+1)$ on odd departures. For every pair remove
two and three from the rational quotient and compute
the unique index if one exists. Compare the resulting
dictionary with (1) after taking the greatest common
divisor of the starts. Check the sign of the suffix
clock at every possible split of the reduced second
path. Require examples of tripled starts and of more
than one witness for one first entry at a single index.
For target one check the common multiplier from the
suffix and the second deadline on the diagonal.

| Count for $(5,85)$ then $(85,5)$ | Quick | Full |
| --- | ---: | ---: |
| Strict first entries | 316, 11 | 1,242, 45 |
| Ordinary second entries | 14, 342 | 50, 1,418 |
| Matched pairs over all indices | 33, 12 | 149, 94 |
| Pairs with second start triple the first | 4, 3 | 13, 12 |
| Suffix splits | 141, 323 | 956, 2,657 |

## Ties

At all dates $1$ through $N$ compare the counts of
$x,3x$ with initial offsets zero and one. At each tie
compare the floors after dropping the two additive
terms and using common real argument $x+1/2$. They
must agree even when the actual sites differ.
The quick check finds 231 ties at equal sites and
477 at distinct sites. The full check finds 1,610
and 2,233 respectively.
