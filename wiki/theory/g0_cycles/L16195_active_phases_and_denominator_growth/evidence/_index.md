---
name: theory/g0_cycles/L16195_active_phases_and_denominator_growth/evidence
desc: |
  Check active orders, cancellation and reduced denominators on marked words.
tags: []
sources: []
created: 2026-12-27T11:48:46Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16195_active_phases_and_denominator_growth/evidence

[[theory/g0_cycles/L16195_active_phases_and_denominator_growth/_index|..]]

[[theory/g0_cycles/L16195_active_phases_and_denominator_growth/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16195_active_phases_and_denominator_growth/evidence/main.py
~~~

Allow about a minute. The program uses Python integers and exact
fractions, the repository checker and `util/cycle_words.py` in the
evidence for L16194.

**Marked words.** Take every binary mask of length $1\le S\le12$ with
its low bit set. Mark the odd departures at the set bits. Of the 4095
words, 653 meet the ceiling condition. Counting by word and order gives
166 inactive components. The six positive integral returns repeat gap
two. With `--quick` the sweep stops at length 7, checking 127 words
and the same description of the integral returns.

The sweep compares cancellation at the base modulus with the product
of local contributions truncated at the available prime powers. It
also checks the radial inequalities with the coefficient norm, using
directed integer square roots at scale $2^{24}$ and rational lower
bounds for logarithms. For short excess and $P<U<2P$, the nonidentity
test minimizes $|aP-hU|$ over coprime pairs with
$1\le h\le\min(P-1,5)$ and $h\le a\le2h$. It expands the determinant
in the cyclotomic quotient ring, then takes the determinant of
multiplication to obtain the norm. The test requires nonvanishing only
when one of the sufficient conditions holds.

**Larger words.** Both modes check seven balanced constructions,
including common factors of five with the base or the mixed quotient.
For the periods $3,4,5$ and $P=94$, the support has size 10 and the
bit lengths of $D,Q_w$ are 8939 and 1490. Five overlapping masks at
$(P,U)=(17,27)$ and $d=4,8,9,12,15$ have full support. A primitive
example at $(P,U,d)=(2005,3178,4)$ has excess 2 and cutoff 59. It
satisfies $Q_w^2>2^{P(1+2\varphi(d))}$ by direct integer comparison.

These are finite examples. They do not establish the uniform
asymptotic bounds or identify a nontrivial positive integer cycle.
