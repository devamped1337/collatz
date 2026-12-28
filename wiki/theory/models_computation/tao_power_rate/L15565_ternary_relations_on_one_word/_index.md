---
name: theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word
desc: |
  On a biased parity word, a small polynomial in late sites
  vanishes modulo a large power of three only by an affine
  branch identity, outside exponentially few words. The
  conclusion holds on all lifts at once. A finite bound
  separates identities within groups of close dates.
tags: []
sources: []
id: L15565
statement: |
  For a word of n shortcut departures let x_i be the site
  on any integral lift and F_i(Z) its rational affine branch
  from the initial variable Z. Use dates in [0,n]. Given a
  fixed prefix of length a with at least r ones, sample later
  letters independently with one probability p in (0,1).
  Take integers D,L,r>=1, fixed increasing dates starting
  at or after a+L, and a fixed nonzero integral polynomial
  P in those sites of total degree at most D. Group dates
  across successive gaps <L. Write G for the maximum span
  of a group and ||P|| for the sum of absolute coefficients.
  If log_3 ||P|| + D(G+L) < r, the probability of vanishing
  modulo 3^r without an identity after the within-group
  branch substitutions (one independent variable per first
  site) is at most D sum_{j=0}^L p^j (1-p)^(L-j).
  For an entire independent word of that bias, fixed
  0<delta<1 and fixed integers m,D>=1, set r=floor(p delta n/4).
  For some c,c'>0 outside probability O(exp(-c'n)), at once
  on all lifts, all lists of 1 to m distinct dates in
  [delta n,n], and all degree at most D polynomials with
  rational coefficients of height at most 2^(cn) (maximum
  absolute numerator or positive denominator in lowest terms),
  vanishing modulo 3^r is equivalent both to exact vanishing
  and to the zero polynomial identity after substituting
  the corresponding F_i. Congruence means 3-adic valuation
  at least r. Constants may be uniform on compact bias
  intervals in (0,1). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_proof|_proof]]: Fix the old part of the word and expose one block at a time.
At fixed count a ternary residue selects at most one word.
Interpolation and a choice of gap size handle several sites.

[[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/evidence/_index|evidence/]]: Check ternary residues by count, interpolation on a finite
grid and examples of separated groups of dates.

***

**A sufficiently accurate ternary relation between late
sites usually comes from the affine formulas for the
steps between them.**

## Statement

Use the shortcut $T(x)=(3^e x+e)/2$ with $e=x\bmod2$.
A word of $n$ departure bits defines sites $x_i=T^i x$
on any integral lift of the word and affine maps $F_i(Z)$
by applying its first $i$ branches formally to $Z$.
Dates are integers in $[0,n]$. A polynomial in sites is a
branch identity if substitution of the corresponding
$F_i(Z)$ gives zero in $\mathbb Q[Z]$.

Fix a prefix of length $a$ with at least $r$ ones.
Take the remaining letters independently with probability
$p\in(0,1)$ of one. Take integers $r,L,D\ge1$, specified
increasing dates starting at or after $a+L$ and a specified
nonzero integral polynomial $P$ of total degree at most
$D$ in those sites. Let $\|P\|$ be the sum of absolute
coefficients. Join successive dates into the same group
if the gap is less than $L$. Write $G$ for the greatest
span of one group, with singleton span zero.

Use an independent indeterminate for each group's first
site. Substitute the actual affine branches from that site
for all later sites in the group. If
$$
                  \log_3\|P\|+D(G+L)<r ,
$$
the probability of vanishing modulo $3^r$ without a
polynomial identity in these indeterminates is at most
$$
                  D\sum_{j=0}^L p^j(1-p)^{L-j}.
$$
In particular if all gaps are at least $L$, no nonzero
polynomial can give such an identity.

Now sample all $n$ bits independently with this bias. Fix
$0<\delta<1$ and positive integers $m,D$. Put
$r=\lfloor p\delta n/4\rfloor$. For some $c,c'>0$, outside
probability $O(\exp(-c'n))$, the following three conditions
are equivalent simultaneously for every lift, all lists of
one to $m$ distinct dates in $[\delta n,n]$ and all rational
polynomials in the selected sites of total degree at most
$D$ and height at most $2^{cn}$.

1. The value has $3$-adic valuation at least $r$.
2. The value is zero.
3. The relation is a branch identity.

Height bounds every numerator in absolute value and every
positive denominator in lowest terms. The constants can
be taken uniformly for $p$ in any compact interval in
$(0,1)$.

## What it says

An affine prediction $x_j=A x_i+B$ in this range must
use exactly the map between the two dates, inverted for
$j<i$. For $m\ge2$ the least cyclic distances between
different late sites modulo $3^r$ all exceed $2^{cn}$,
after decreasing $c$ if needed. A smaller distance would
force their branch difference to be constant, impossible
since the slopes at different dates differ by a nontrivial
power of two times a power of three.

## What it does not give

The exceptional words can depend on the tested length.
A single specified start with an infinite orbit need not
avoid them. Consecutive sites really do give short linear
identities. For example an odd departure gives
$2x_{i+1}-3x_i-1=0$.

## What was on file and what is new

A search for polynomial tests, long repeats, late dates
and prime divisibility in the claim register finds
[[theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_index|L14549]] and [[theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_index|L15315]]. The former allows polynomials
on pairs of starts and the latter gives bounds along
one path using a height profile. Here the sampling is of
one word and the conclusion classifies the relations
that survive, including at adjacent dates. The finite
estimate also distinguishes identities using just the
branches internal to the groups.

## Standing

Proved at tier 0. No independent verification is filed.

The author and contributing researchers used GPT-6.3 Astra. The
statement and proof arose in their joint work. A separate reader
using the same model examined the conditional word estimate and
the passage to identities independently of the author and the
writers of that argument. The author derived the proof in full.
No step rests solely on a reading report.

**Dependency roles.** The [proof](_proof.md) gives the
parity, concentration and interpolation arguments directly.
The related claims serve only for comparison.

## How to verify

Read the [proof](_proof.md), in particular the conditioning
before each unused block. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the
finite checks.

## Roadmap

No mathematical obligation remains for this statement.
