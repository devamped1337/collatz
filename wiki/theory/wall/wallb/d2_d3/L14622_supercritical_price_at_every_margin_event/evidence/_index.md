---
name: theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/evidence
desc: |
  Walks every head below 2^15 prime to three, odd and even,
  at the levels one to three, and checks the identities, the
  price and the corridor at each first margin event.
tags: []
sources: []
created: 2026-12-24T11:04:08Z
updated: 2026-12-24T11:14:56Z
---

# theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/evidence

[[theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/_index|..]]

[[theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/evidence/main.py
~~~

The full run takes under a minute; `--quick` stops at heads below
$2^{11}$. All arithmetic is with Python integers and fractions.

For every head $h<2^{15}$ prime to $3$ and $\ell\in\{1,2,3\}$ the
program walks the base and the companion for at most $3b+12$ epochs. At
every epoch it checks that both margins are nonzero, that every backstep
is integral, both carry identities and the bit-length ledgers. At the
first margin event it checks $j\ge1$, the defect identity, the companion margin identity, the
event-center identity, $\zeta_j+m_j>0$, the price
$3^{j+1}<2^{j+D_j+2}$ and $2j\ge b+d_j-2$. It reports 760 first events,
378 at odd heads and 382 at even heads, 16 of them on the positive arm.
None is in the window at $\ell=1$, so the corridor ceiling is checked
on an empty set. As a control it counts the agreed epochs before the
first event where the price fails: 751647 of 3588964. The finite range
proves no universal statement.
