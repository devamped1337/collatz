---
name: theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count
desc: |
  A rotation with few parity changes has a small multiple
  with small displacement. Give power bounds at offsets
  whose product with the odd count has small nonzero
  residue, without assuming coprimality.
tags: []
sources: []
id: L15823
statement: |
  Take T(2v)=v,T(2v+1)=3v+2 on positive integers.
  Use binary logs, theta=log 3. On a nontrivial least lap
  of length A with K odd sites, put H=log(2 max x_i),
  X=A/H. Let d count disagreements of the parity word
  with its rotation by nonzero l modulo A. Assume
  |h-theta k|>>k^(-w) for all integral h and k>=1 with
  fixed w>1 and constant. There are coprime integers b,q
  with 1<=q<<X and |ql-bA|<<dX. For any integer a set
  R=1+|a-K| and V=dist(al,A Z). For V>0 we have
   A<< X^(w+1) d^w (Rd+V).
  With the finite-place rational Subspace Theorem, as A
  tends to infinity q=o(d), |ql-bA|=o(d^2) and for V>0
   d/min((A/R)^(1/(2w+2)),(A/V)^(1/(2w+1)))
  tends to infinity uniformly. This includes V=1 for
  the inverse of every unit a. At the inverse of the
  least a>=K coprime to A we get d>=A^(1/(2w+2)-o(1)).
  For 0<dist(Kl,A Z)
  <=C A^(1/(2w+2)) use d/A^(1/(2w+2)) for fixed C.
  For Kl=gcd(A,K) mod A the ratio to A^(1/((w+1)(2w+1)))
  tends to infinity. L15339 gives w=91/20 and
  1/(2w+2)=10/111. The L15504 prime estimate allows
  w=4.12 and 1/(2w+2)=25/256. Without the Subspace
  Theorem all ratios asserted to diverge are bounded
  below by a positive constant. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15822, L13628, L15339, L15504]
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/_proof|_proof]]: Translate an interval attaining the discrepancy and
compare a short progression to a complete grid.
Combine the resulting displacement with a congruence
and a lower bound for a logarithm form.

[[theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/evidence/_index|evidence/]]: Test the grid and its exact and inexact agreements,
congruences, nearby units and nonunit multipliers.

***

**A rotation with few parity changes has a small
integer multiple close to zero around the lap. This
forces many changes at the inverse of the odd count
and at offsets with small nonzero residues after
multiplication by that count.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers,
binary logs and $\theta=\log3$. On a nontrivial least
lap of length $A$ let $K$ count odd departures and
put $H=\log(2\max x_i)$, $X=A/H$. For a nonzero
offset $l$ modulo $A$ let $d$ count dates where the
parities at $i$ and $i+l$ differ. Write $\|t\|_A$
for distance to the nearest multiple of $A$.

Assume for fixed $w>1$ and constant
$$
           |h-\theta k|\gg k^{-w}
          \quad(h\in\mathbb Z,\ k\ge1).                         \tag{1}
$$
There are coprime integers $b,q$ with
$$
           1\le q\ll X,\qquad |ql-bA|\ll dX.                     \tag{2}
$$
For any integer $a$ put $R=1+|a-K|$, $V=\|al\|_A$.
If $V>0$, then
$$
                  A\ll X^{w+1}d^w(Rd+V).                        \tag{3}
$$
Assume also the finite-place rational Subspace Theorem.
As $A\to\infty$ the witnesses in (2) satisfy $q=o(d)$,
$|ql-bA|=o(d^2)$ and, for $V>0$,
$$
        \frac{d}{\min\{(A/R)^{1/(2w+2)},
                        (A/V)^{1/(2w+1)}\}}
                     \longrightarrow\infty .                   \tag{4}
$$
All estimates are uniform, including varying $a,l$.
Bounds (2) and (3) use no Subspace Theorem.

### Consequences

- For $a$ coprime to $A$ and $l$ its inverse modulo $A$,
  $V=1$. Then $d/(A/R)^{1/(2w+2)}\to\infty$.
  At $a=K$ this is the boundary count in [[theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/_index|L14640]]
  when $\gcd(A,K)=1$. Without coprimality one can take
  the least $a\ge K$ coprime to $A$ and obtain
  $d\ge A^{1/(2w+2)-o(1)}$.
- At $a=K$ the divergence of $d/A^{1/(2w+2)}$
  holds simultaneously for all offsets satisfying
  $0<\|Kl\|_A\le C A^{1/(2w+2)}$, for any fixed $C>0$.
  Whether or not $K$ is coprime to $A$, every solution of
  $Kl=\gcd(K,A)\bmod A$ satisfies
  $d/A^{1/((w+1)(2w+1))}\to\infty$.
- At $w=91/20$, supplied by [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]], the exponent
  $1/(2w+2)$ is $10/111$.
- At $w=4.12$, available under the prime estimate in
  [[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]], the exponent $1/(2w+2)$ is $25/256$.
  Without the Subspace Theorem, the ratios claimed
  to diverge are bounded below by a positive constant.

## What it says

The displacement of $q$ copies of the offset costs at
most a constant times the number of changed bits times
the length divided by log height. The argument uses
the range of centered parity counts and a grid of
translates of an interval attaining that range. It
does not require a coprime offset. The witnesses $b,q$
can depend on the offset.

## What it does not give

At $a=K$ the case $Kl=0\bmod A$ is outside (3) and
(4). In (2) an exact zero displacement is allowed.
At offset one the residue $\|K\|_A$ is of order $A$,
so (4) with $a=K$ gives no power bound there.
No threshold for (4) is effective here.

## Standing

Proved at tier 0. No independent verification is filed.

The statement and proof arose in joint work using GPT-6.3 Astra.
A separate reader using the same model examined the displacement
estimate, signed residues, zero case and exponent calculations
independently of the writers and the card author. The card
author derived the argument here and is responsible for its
final form.

**Dependency roles.** [[theory/g0_cycles/L15822_inverse_distances_over_all_rotations/_index|L15822]] gives $dH\ge A$ and under
the finite-place rational Subspace Theorem the divergence
of $dH/A$ uniformly. [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]](1a) bounds the whole
positive correction by one without an external verification
hypothesis. Use [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]], Section 8 of the proof,
for $w=91/20$ and [[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]] under its prime estimate
for the smaller $w$.

## How to verify

Read the [proof](_proof.md). Check the translate grid,
the case of a zero displacement and the extra factor
of the common divisor in the log form. From the
repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
