---
name: theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/evidence
desc: |
  Certify h, C* and the levels 642, 862 and 16867 with rational
  enclosures of logarithms, and compare the counts of finite
  segments of distinct values with the bound.
tags: []
sources: []
created: 2026-12-24T09:53:53Z
updated: 2026-12-24T09:54:10Z
---

# theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/evidence

[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_index|..]]

[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/evidence/main.py
~~~

Allow half a minute. With `--quick` the ranges are shorter and the run
takes a few seconds. The program uses Python integers and fractions, the
repository checker and its enclosures of binary logarithms. It needs no
external data.

It certifies the numerical facts that the
[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_proof|proof]]
uses:

* $h$ lies in $(0.9499555,0.9499556)$, $C^*$ in $(9.0222,9.0223)$,
  $C^*2^h$ in $(17.4293,17.4294)$ and its binary logarithm in
  $(4.1234,4.1235)$;
* the comparison of $C^*2^{h(j+1)}$ with $2^j/j^3$ fails at every
  level from $1$ to $641$ and holds from $642$ through $3000$, and
  the comparison with $2^j/j^4$ fails through $861$ and holds from
  $862$ through $3000$ (through $1000$ with `--quick`);
* the comparison with $2^{0.9502j}$ fails at $16866$ and holds at
  $16867$, and the comparison with $2^j$ fails at $82$ and holds at
  $83$.

It also checks the numbers quoted on the card from other claims: the count
of L4706 meets $2^j/j^3$ at $2224$ and $2^j/j^4$ at $2873$, and at no
earlier level from $98$ on; the count of L6000 meets them at $1370$ and
$1857$, and at no earlier level from $2$ on; the census used by L651 meets $2^j/j^4$ at
$9690$ and not at $9689$; the constant $10$ of L14150 in place of $C^*$
moves the two levels $642$ and $862$ to $645$ and $866$; and
$0.9082<s_0<0.9083$ for the exponent of L14150.

No divergent orbit is known, so no instance of the claim can be tested.
The program counts the visits to every block on finite segments of
distinct values, from all starts below $2^{16}$ and from $200$ seeded
starts of up to $400$ bits. The counts stay below
$17\cdot2^{0.9499j}$, which is less than the bound. L980 does not speak
of finite segments, so this is a consistency check only. The step from
one level to all later levels, and clause (c), rest on the proof. The
last check shows that repeated values break the bound, on laps of the
cycle $1,2$.
