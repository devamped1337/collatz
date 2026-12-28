---
name: theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/evidence
desc: |
  Exact tests of the sign facts, the affine and product
  identities, the odd predecessor class, record cells on small
  targets and the cycles of T_(-1) and T_5 named on the card.
tags: []
sources: []
created: 2026-12-25T23:18:13Z
updated: 2026-12-25T23:25:19Z
---

# theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/evidence

[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|..]]

[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/evidence/main.py --quick
~~~

The full mode takes a few seconds and the quick mode about one
in the repository environment. Both use exact integer and
rational arithmetic, a fixed random seed and no input files.

For $q=\pm1,\pm5,\pm7,11,-13,25,-35$ and $|x|\le3000$ ($600$ in
quick mode) the program checks $T_q(-x)=-T_{-q}(x)$ and that no
nonzero integer maps to $0$. For the negative offsets among
these, every positive start up to the same bound whose orbit
turns negative within $300$ steps is checked to do so from a
positive odd site below $|q|/3$, to a site of absolute value
below $|q|/2$, and to stay negative. It checks the affine
identity of the proof in integers,
$2^ix_i=3^{J_i}x+q\sum_{j<i,\ x_j\ {\rm odd}}3^{J_i-J_j-1}2^j$,
through 80 steps for 3,000 random starts below $2^{70}$ in size
(300 in quick mode), with $q=\pm(10^{30}+1)$ added. On positive
segments it checks the product formula in exact rationals, the
positivity of its factors, and the growth bound used in Section 4
while every site stays at least $50$. For $|y|\le500$ it checks
that $y$ has an odd predecessor exactly when $y\equiv2q\pmod3$,
and then only $(2y-q)/3$.

With the tilt $a=1/32$ the record test $D_t>D_i$ becomes
$2^{31(t-i)}>3^{32(J_t-J_i)}$. For $q=\pm1,\pm5,\pm7,11,-13$,
targets $z<80$ and dates $t\le13$ (three offsets, $z<30$ and
$t\le10$ in quick mode) the program builds every record cell
from the backward tree of positive starts, checks the exact form
of $x-Rz$, the width bound, and that the image of
each member lies in a cell one date earlier, over the class $2q$
modulo $3$ when the member is odd. Full mode covers 72,884
members and quick mode 4,294. For $d=3|3^jx-2^tz|$ the width
bound $|x-Rz|\le|q|C_aR$ is exactly
$2d^{32}\le(d+|q|2^t)^{32}$. The witness $q=5$, $z=7$, dates
through $12$ has 119 members, and a forward search over every
start $x\le2^tz$ at each date $t$ finds the same number.
Finally it checks the cycles of $T_{-1}$ through
$1$, $5$ and $17$, of $T_5$ through $1$, $19$ and $23$, and of
$T$ through $-1$, $-5$ and $-17$, with their lengths.

The program does not test the image bound, the residue
estimate, the strip estimate or any asymptotic count.
