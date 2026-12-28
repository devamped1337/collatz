---
name: theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/evidence
desc: |
  Exact checks of the rational bounds for e and log2 3, the sign
  of the period coefficient at depths 22 and 21, and the constants
  54 and 3.192.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/evidence

[[theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/_index|..]]

[[theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/evidence/main.py
~~~

The run takes well under a second; `--quick` is accepted and changes
nothing. The program uses Python integers and fractions and the
repository checker, and needs no external data.

It checks:

* $2718/1000<\sum_{k\le7}1/k!<e<8/3+(1/24)(5/4)<11/4$,
  $3^{10000}>2^{15849}$ and $3^5<2^8$;
* $(11/4)\cdot22\cdot(8/5)=484/5$ and $3^{132}5^{31}>484^{31}$, the
  positive coefficient at $d=22$;
* $3^{126}<(2.718\cdot21\cdot1.5849)^{31}$, the negative coefficient
  at $d=21$;
* $53+1=54$, $25/6+1=31/6$ and $(133/10)/(25/6)=3.192$.

These are all the finite facts of the [proof](../_proof.md). The
monotonicity in $d$ and the asymptotics are proved there.
