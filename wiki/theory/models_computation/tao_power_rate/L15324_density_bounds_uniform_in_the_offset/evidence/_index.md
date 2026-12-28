---
name: theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/evidence
desc: |
  Exact tests of the transfer of a record cell of T_q to a
  record cell of T and to a cell of positive starts, of the
  finite test on each class modulo |q|, and of the growth bound
  for starts that stay above themselves.
tags: []
sources: []
created: 2026-12-26T00:16:00Z
updated: 2026-12-26T01:01:27Z
---

# theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/evidence

[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|..]]

[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/evidence/main.py --quick
~~~

Each mode takes about a second in the repository environment.
Both use exact integer arithmetic and no input files.

The program tests the finite identities that the proof adds to
those of L15323. With the tilt $a=1/32$ the record test
$D_t>D_i$ becomes $2^{31(t-i)}>3^{32(J_t-J_i)}$. For
$q=\pm5,\pm7,11,-13,25,-35$, targets $z<30$, dates $t\le11$ and
every count $j\le t$ (three offsets, $z<12$ and $t\le9$ in quick
mode) it builds, from the backward tree, the record cell of $z$
at $(t,j)$ over all integer starts. It checks that every member
lies in the class $2^t3^{-j}z$ modulo $|q|$. With $c,h$ such that
$qc=r+2^th$ for that class $r$, it checks that $Z=(z+3^jh)/q$ is
an integer and that the cell equals the set of $qX-2^th$ for $X$
in the record cell of $T$ at the target $Z$, again over all
integer starts. Full mode covers 6,827 nonempty cells with 15,470
members, quick mode 719 cells with 1,242 members. It then checks
that the shift $X\mapsto X+2^tu$ carries the cell of $T$ at $Z$
onto the cell at $Z+3^ju$, and that for $Z+3^ju\ge17$ every
member is positive. These are the two steps of Lemma 3.2 of the
proof.

For $q=5,-7,11,-13,25$, levels $L=6,7,8$, $k=2$ and three
intervals of $2^L$ consecutive integers, one of them negative
(two offsets and $L=6$ in quick mode), it checks the transfer
behind Lemma 2.1. The level of a class is
$\ell=\max(2,\lceil\log_2\lceil2^L/|q|\rceil\rceil)$, with $2$ in
place of the least level $L_0$ of the image bound, which is not
known. The program checks
$\lceil2^L/|q|\rceil\le2^\ell\le2^4\cdot2^L/|q|$. On each class
modulo $|q|$ the members number at most $\lceil2^L/|q|\rceil$,
their translates $X$ are consecutive integers, and $x$ passes
the test $R_i\le2^{\ell/4}$ for all $i\le k\ell$ under $T_q$
exactly when $X$ passes it under $T$.

For the same eight offsets and $q=\pm1$, and every start
$y\le1500$ ($300$ in quick mode), it checks
$R_i(y)\le(1+|q|/(3y))^i$ in integers for each $i\le40$ up to
the first date at which the orbit is below $y$. This is the
bound of Section 6 of the proof.

The program does not test the image bound, the residue estimate,
the strip estimate or any asymptotic count.
