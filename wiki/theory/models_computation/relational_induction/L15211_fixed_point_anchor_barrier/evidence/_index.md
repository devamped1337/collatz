---
name: theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/evidence
desc: |
  Decide the hypotheses exactly, walk the legal words at the anchors
  and test every small start, with controls that must fail.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/evidence

[[theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/_index|..]]

[[theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/evidence/main.py
```

The full run takes about fifty seconds of processor time and little
memory; on a loaded machine allow several minutes. With `--quick` the
grids, word bounds and start ranges are smaller and the run takes
under ten seconds of processor time. The arithmetic is exact, with
Python integers and fractions. The program exits 0 only when every
check passes.

**What is checked.**

- **Hypotheses.** (F1) to (F4) are decided exactly. (F2) compares two
  affine maps on a half-line by the left end and the slopes; (F4)
  tests the finitely many integers $y\ge a$ below $f_r(a)$, where an
  increasing letter can fall below $a$. For $T_{(m,d)}$ with odd
  $3\le m\le21$ and odd $1\le d<3m$, the anchors $0\le a<40$ at which
  they hold are compared with clause (v); for $T_{[p]}$, $2\le p\le7$
  and $0\le a<80$, with clause (vii); for $S$ with clause (vi); and
  for $3x-1$ through the mirror. That each listed system is native is
  checked when it is built.
- **Clause (i) and (iv).** Every word legal at a shadow $f_*^j(a)$ is
  walked, for $j\le6$, at most twelve letters (seven for the systems
  with three or more branches) and at most nine divisions, at every
  anchor of clauses (v) to (vii) for $3x+1$, $5x+1$, $5x+3$, $3x+3$,
  $3x-1$, $S$ and $T_{[3]}$. Each price map must have slope at least
  one, the two inequalities at $\rho$ and $a$, and be the identity at
  slope one. For $3x+1$ at $a=7$, where only (F4) fails, the same walk
  must find no slope below one, which is a finite check of what the
  card quotes for that anchor. At five controls outside the hypotheses
  ($a=2$ for $3x+1$, $5x+1$ and $S$, $a=3$ for $T_{[3]}$, $a=0$ for
  $3x+3$) some legal word must fail. The contracting words named on the card are
  replayed at every $a<200$ of their classes: $a\equiv2\pmod3$ and
  $a\equiv4\pmod9$ for $3x+1$, and $2a\equiv d\pmod m$ for
  $T_{(m,d)}$ with $m\le9$ and $m<d<3m$.
- **Clause (ii).** The orbits of all integers $-40\le h\le1500$ are
  followed for at most 400 steps, or until they repeat or their
  division count passes the largest budget. For every start
  $a\le n\le1500$ (and $1\le n$ for $3x-1$) and every $j\le7$ on its
  cylinder, no $h<n$ may reach $T^j(n)$ within the budget; where
  $n=a$ the budget is capped at $s_*j+12$. Each line also reports how
  many cases have a smaller $h$ beyond the budget, which must be
  positive, so the search is not empty. The equivalence of the
  cylinder with a run of the marked branch is checked at every case.
  At four controls the search must find a violation.
- **Clause (iii).** For four pairs $(J,R)$ every start of the class
  below $40000$ is taken, and every inverse word through 22 letters
  with at most $R$ divisions from each of $T^0(n),\dots,T^J(n)$ must
  stay at least $n$.
- **Clause (viii).** For each of the four systems the hypotheses at
  $a=0$ fail exactly at the named one, the integer path is replayed,
  and a contracting legal word at the anchor is found.
- **Two examples.** The sharpness example $h=(2n-1)/3$ for $3x+1$ at
  all positive $n\equiv2\pmod3$ below $3000$, and the orbit and
  valuations of the start $111$ printed on the card.

A wrong clause would fail these checks: the controls show that the
search finds a smaller integer within the budget when a hypothesis is
dropped.

**What is not checked.** The finite ranges do not prove the clauses
for all words, starts or parameters; the
[[theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/_proof|proof]]
does. Orbits are followed only for the stated number of steps, which
matters for $5x+1$, where some orbits grow. The general theorem is
tested only on the listed systems.
