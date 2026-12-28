---
name: theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock
desc: |
  Compare two affine paths on stretches with identical
  steps and different starts. Between stretches the
  paths may take different routes if the changes in
  the chosen clock agree up to sublinear error.
tags: []
sources:
  - "Pietro Corvaja and Umberto Zannier, On the length of the continued fraction for values of quotients of power sums, Journal de théorie des nombres de Bordeaux 17 (2005), no. 3, 737-748, p. 741, finite-place rational Subspace Theorem."
id: L15818
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  binary logs and theta=log 3. Along n tending to infinity
  take two paths x,y of O(n) rational states with steps
  2^d z'=3^p z+C, d,p nonnegative integers, |C|/3^p=O(1),
  sum(d+p)=O(n). At cuts write h,r for the cumulative
  sums of d,p, f=theta r-h, t=(1-c)h+c theta r, with any
  common c in [0,1], possibly varying with n. Mark k=O(1)
  nonempty disjoint stretches in order on each path.
  Corresponding marks have identical steps and unequal
  starting states. In each intervening gap the t increments
  on x and y differ by o(n). Suppose a positive integer Q
  clears all state differences at corresponding mark ends
  and starts. On a piece put S=f(end)-min f, V=f(start)-min f
  over its closed cuts. Let D+ be the sum of log max(1,|z|)
  at both path starts plus S on all gaps of both paths and
  on marks once. D- uses path ends and V. Totals h(I),r(I)
  on marks once satisfy
   (1-c)h(I)+c theta r(I)<=(1-c)D+ + cD- + k log Q+o(n).
  One can omit the final gaps and last mark in D+, the
  initial gaps and first mark in D-. On positive integer
  shortcut paths of bounded departure multiplicity write
  P for the sum of max(0,theta p-d) on steps or compatible
  groups. Then h(I)+P(I) is at most P(x)+P(y) plus the
  logs of the two starts and o(n). At c=0 this last bound
  needs no multiplicity condition.
  [map: affine steps and positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T05:05:52Z
---

# theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_proof|_proof]]: Transport the endpoint differences in each direction.
Interpolate the resulting bounds at two, three and
infinity using the same clock across consecutive gaps.

[[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/evidence/_index|evidence/]]: Test the two gain formulas, residuals, clock identities
and independence in the two directions.

[[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/fixed_forms|fixed_forms]]: Pass to fixed forms by extracting a space of
persistent relations. Use opposite pivot orders
to keep the required local factors independent.

***

**For a bounded number of matches, endpoint sizes, path
gains, $k\log Q$ and a sublinear error bound the total
time spent matching on the chosen clock. The clock
increments can differ by a sublinear amount between
consecutive matches.**

## Statement

Use binary logarithms and $\theta=\log 3$. Let $n$ tend
to infinity. Each of two finite rational paths $x,y$ has
$O(n)$ steps of the form
$$
             2^d z'=3^p z+C,\qquad d,p\ge0
$$
with integral exponents, $|C|/3^p=O(1)$ and
$\sum(d+p)=O(n)$. The exponents and the two paths
may vary. Write $h,r$ for the cumulative sums of $d,p$
at each cut, $f=\theta r-h$ and
$$
          t=(1-c)h+c\theta r,\qquad 0\le c\le1.
$$
The parameter $c$ can vary with $n$, but is common to
both paths and all comparisons at that $n$.

Choose $k$ nonempty disjoint stretches in order on
each path, with $k$ bounded. Each corresponding pair
uses the same steps $(d,p,C)$ in order, with different
starting states. Call these the marks. For every two
successive marks the increments of $t$ from the end
of one to the start of the next agree between paths
up to $o(n)$. There is no requirement on the initial
or final gaps. Take a positive integer $Q$ such that
the differences of the corresponding states at both
ends of every mark are integral after multiplication
by $Q$.

For a piece $B=[a,b)$ write
$$
 S(B)=f(b)-\min_{a\le j\le b}f(j),\qquad
 V(B)=f(a)-\min_{a\le j\le b}f(j).
$$
Include both endpoint cuts in the minimum.
For each path $z$ take
$H_z^+=\log\max(1,|z_{\rm initial}|)$ and
$H_z^-=\log\max(1,|z_{\rm final}|)$.
Let $D_+$ be $H_x^++H_y^+$ plus the sum of $S$ over
the gaps of both paths and the marks of just one.
Let $D_-$ be $H_x^-+H_y^-$ plus the analogous sum of
$V$. In $D_+$ one may omit both final gaps and the last
mark. In $D_-$ one may omit both initial gaps and the
first mark.

Write $h(I),r(I)$ for the totals over the marks counted
once. Assume the finite-place rational Subspace Theorem.
Then
$$
 (1-c)h(I)+c\theta r(I)
       \le (1-c)D_+ +cD_- + k\log Q+o(n).                  \tag{1}
$$
The error is uniform for fixed bounds in the assumptions
and a given sublinear budget for the clock errors.
There is no effective onset or bound for growing $k$.

## Application to shortcut paths

On positive integers use $T(z)=(3^e z+e)/2$,
$e=z\bmod2$, one letter per shortcut. Use $d=1,p=e,C=e$
or group consecutive steps at common cuts, keeping the
same grouping on the marks and the bound on $|C|/3^p$.
For example an entire odd return has $p=C=1$. Write
$P_z$ for the sum of $(\theta p-d)^+$ over all groups
on path $z$ and $P_I$ for this sum on the marks once.
Here $u^+=\max(u,0)$.

If each site occurs as a step or group start at most
a bounded number of times on each path, then
$$
 h(I)+P_I\le H_x^++H_y^++P_x+P_y+o(n).                      \tag{2}
$$
For $c=0$ no multiplicity bound is needed. Without
grouping, $P_z=(\theta-1)r_z$ where $r_z$ counts all
odd departures on path $z$. Examples of the clock $t$,
up to constant multiples, are elapsed shortcut time,
odd count and time in the ordinary map, using $c=0$,
$1$ and $1/(1+\theta)$ respectively.

## What it says

The gaps can have different lengths and different
odd counts. Inside them the ordering of the two
words is unconstrained. Only the chosen total time
across each intervening gap matters for alignment.
In particular a sublinear number of insertions and
deletions is allowed between a bounded number of
matching stretches. A sublinear total edit count
alone need not give a bounded number of stretches.

## What it does not give

There is no uniform error here for an unbounded
number of marks, and the result alone puts no
restriction on paths with no long common pieces.

## Standing

Proved at tier 0. No independent verification is filed.

The statement and proof arose in joint work using GPT-6.3 Astra.
A separate reader using the same model examined the change of
relative scale, the clock error, opposite pivots and denominator
bounds independently of the writers and the card author. The
card author derived the argument here and is responsible for its
final form.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is used in fixed dimension at two, three and infinity.
The library records the statement on printed page 741
as claims checked. Only the forms over the rationals
are used.

## How to verify

Read the [proof](_proof.md), in particular the real
error after a change of relative scale and the
[passage to fixed forms](fixed_forms.md).
Check the ordering within a mark separately in
the two traversals. From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
