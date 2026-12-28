---
name: theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/evidence
desc: |
  Exact checks of the constants, of finitely many phases of the walk in
  (b) at five pairs (A, delta), of the carry bound on orbits of
  thirteen maps, and of (a) on finite closed sets of integer orbits.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/evidence

[[theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/_index|..]]

[[theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/evidence/main.py|main.py]]: ...

***

Run from the repository root.

```sh
nice -n 19 uv run --no-sync python wiki/theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/evidence/main.py
nice -n 19 uv run --no-sync python wiki/theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/evidence/main.py --quick
```

The full run takes about half a minute of processor time and the quick
run a few seconds; at low priority on a busy machine each takes
several times as long. Both use the standard library and the
repository's evidence helpers. The arithmetic is exact: integers,
fractions, and integer intervals rounded outward. A comparison that an
interval does not decide stops the run with an error. Lemma, step and
display names refer to the [proof](../_proof.md).

**What is checked.**

- The numbers in Section 4 of the proof: $(\frac{32}{31})^{20}\le2$,
  $\ln3<\frac{10}9$, $(\frac87)^{143/10}<8$, the exponent of the wait at
  $q=2^{120}$, and the growth factor below 4.
- Lemma 1, for arcs $(2(1-\epsilon),2)$ with $1/\epsilon$ from 8 to 256
  (to 32 in the quick run): the multiple $q\theta$ near an integer
  $p$ with $1\le p\le q$, the lower bound on $\beta$, and the longest
  wait of the hover over 60000 steps (5000 in the quick run) against
  $M(1/\beta+1)$.
- The walk of (b) for seven phases (five in the quick run) at
  $(A,\delta)=(1,\frac12)$, $(2,\frac13)$, $(\frac12,\frac23)$,
  $(8,\frac19)$ and $(0,1)$. The start is 64 and
  $\epsilon_k=\frac18(\frac34)^k$, so the run does not take the start
  $2^{120}$ or the $\epsilon_k$ of the proof; it tests the argument from
  (5) on. Checked at every state: $2q_k\le q_{k+1}\le4q_k$, the levels
  fall and stay at or above $\frac12$, every live window closes within
  its phase, the price $3\cdot2^Ax^A$, and the values. The carry bound
  $16Y^\delta$ is checked for every pair of phases by the largest carry
  between them and the peak of the phase before the last.
- Lemma 2 for $a=3,5,7,9,15,21$ up to 20000 (2000 in the quick run).
- The carry bound of (c), and the divisibility by $b/b_1$, on the
  distinct prefixes of the starts up to 500 (60 in the quick run) for
  $(a,b)=(3,1)$, $(3,5)$, $(3,7)$, $(5,1)$, $(5,11)$, $(7,1)$, $(9,1)$,
  $(15,7)$, and with a common factor $(3,3)$, $(3,9)$, $(3,45)$,
  $(9,3)$, $(15,45)$. The carry before each state is compared with
  $KY^\delta$, with $Y$ the largest value up to that state. A prefix
  stops at 600 states or above $10^{40}$.
- Clause (a), as an instance: the states on the orbits of the starts up
  to 600 (60 in the quick run) that enter a cycle form a system. The
  constant $C$ of the price is measured on it exactly, U holds by (c),
  and display (3) is checked at every state, together with the split at
  the last minimum. The maps are $3x+1$, $5x+1$, $3x+5$, $3x+3$ and
  $3x-1$. For $3x+1$ at $A=\frac35$ and $1$, $5x+1$ at $A=1$, and $3x-1$
  at $A=\frac12$ and $1$, a control checks that the bound with one power
  of the start fewer fails.
- On $3x-1$, the cycle $5,7,10$ and its coefficients
  $\frac32,\frac94,\frac98$.

**What is not checked.** The infinite walk of (b), and its start at
$2^{120}$, rest on the proof. L328 is not checked here. The price over
all positive integers is open for $3x+1$, so the last sentences of (c)
are not tested as statements about all integers. For $5x+1$ and the
other maps, orbits that do not close within the caps are left out of
the test of (a). The range tested for the carry bound of (c) does not
separate $\delta$ from a smaller exponent: with $\delta/2$ in its place
and the same $K$ the comparison still holds on all prefixes of the full
run, while it fails with $\delta/4$. The value of $\delta$ rests on
Lemma 2. The finitely many phases of the walk do not separate the
exponent in the carry bound of (b) from a smaller one either: the
carry reached is small against $16Y^\delta$, and at $A=1$, where the
walk is built for $\delta=\frac12$, five phases still pass the check
with $\frac14$ and $\frac18$ in place of $\delta$ and fail it with
$\frac1{20}$. The exponent rests on display (7) and the third case of
the proof of U$(16,\delta_0)$.
