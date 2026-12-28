---
name: theory/g0_cycles/L16081_weighted_cycle_windows
desc: |
  At minimum at least 2^71 a weighted count of odd windows
  excludes 1,519 of 7,342 candidate pairs through 10^13 odd
  sites. A separate bound subtracts a fixed fraction of the
  odd count from a rotation estimate at every large period.
  Neither test establishes existence at the other pairs.
tags: []
sources: []
id: L16081
statement: |
  Use T(2z)=z and T(2z+1)=3z+2 on positive integers. For a cycle
  of least period n with K odd sites y_i in order, y_0=m the
  minimum, write theta=log_2 3, eta=n-K theta and Lambda=eta ln 2.
  (a) For 0<X<=m, integer r>=1, nonnegative weights w_s for
  0<=s<=r of sum W>0, kappa>0 and t>kappa r(theta-1), use all
  words of r positive integer gaps, with G_s their prefix sums.
  Put c_s=s theta-G_s, D=-min c_s, b=D+c_r,
  E=sum_(s=0)^r w_s 2^(-D-c_s), u=t-kappa c_r. Then
  ((3X-r)W-kappa r/ln 2)Lambda < Kt +
  sum_(words,j>=0 integral) max(0,E-u-j u 2*3^r 2^(-b)/X).
  (b) At X=2^71 with m>=X, the pair (n,K) passes
  0<Lambda, X(1-exp(-Lambda))<=K/(6 ln 2)+s(K)/2, where s(K)
  counts terms in the greedy sum of convergent denominators
  of theta. Also (a) holds at r=41,W=42, all weights one,
  kappa=1/4 and t=23+i/8 for 0<=i<=16 with the sum replaced
  in order by
  8980810648611,6954820373095,5369741382777,4133137342628,
  3171203992171,2425194646029,1848434228706,1403949958991,
  1062543814628,801196632678,601840310870,450325517395,
  335595313245,249057769749,184045381514,135401260724,99160942296.
  Of positive pairs passing the initial test through K<=10^12
  and K<=10^13 respectively, 11 of 73 and 1519 of 7342 fail at
  least one replacement test. Among coprime pairs the counts
  are 10 of 43 and 927 of 4467. The least excluded K is
  438931410616. (c) Put J_i=sum_(j<i) v_2(3y_j+1),
  phi_i={i theta+eta} and N=#(0<=i<K: floor(i theta+eta)>J_i).
  Then 3m(1-exp(-Lambda))<=sum_(i<K) 2^(-phi_i)-N/4.
  Using L14700(a) on its stated inputs, N>K/84 for K>=2^13
  and N>K/34 for K>=2^36. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14700]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16081_weighted_cycle_windows

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16081_weighted_cycle_windows/_proof|_proof]]: Bound reciprocal heights by the rank of each window.
Sum a positive linear function over integer ranks, count
level lists at each deficit, and use an integer basis for
the initial test. A coefficient estimate gives the uniform
loss without a floor on the sites.

[[theory/g0_cycles/L16081_weighted_cycle_windows/evidence/_index|evidence/]]: Count the rounded level lists exactly, certify the
seventeen upper bounds, enumerate the possible pairs,
and check the finite range of the uniform fractions.

***

**At a minimum of at least $2^{71}$, counting the separate
occurrences of each odd window excludes $1519$ of $7342$
candidate pairs with at most $10^{13}$ odd sites.**

## Statement

On positive integers use $T(2z)=z$, $T(2z+1)=3z+2$. On a cycle
of least period $n$, let $y_0,\ldots,y_{K-1}$ be the odd sites
in order, starting at the least site $y_0=m$. Set
$$
 \theta=\log_2 3,\qquad \eta=n-K\theta,\qquad
 \Lambda=\eta\ln 2.
$$

**(a) Weighted windows.** Take $0<X\le m$, integer $r\ge1$,
$w_s\ge0$ for $0\le s\le r$ with sum $W>0$, $\kappa>0$, and
$t>\kappa r(\theta-1)$. For each word $g$ of $r$ positive
integer gaps let $G_s$ be the sum of its first $s$ entries. Put
$$
 \begin{aligned}
  c_s&=s\theta-G_s,\qquad D=-\min_{0\le s\le r}c_s,\qquad
           b=D+c_r,\\
  E&=\sum_{s=0}^r w_s 2^{-D-c_s},\qquad u=t-\kappa c_r.
 \end{aligned}
$$
With $v_+=\max(v,0)$, write
$$
   C_t(X)=\sum_g\sum_{j\ge0}
      \left(E-u-\frac{2j\,u\,3^r2^{-b}}{X}\right)_+ .
$$
Here $j$ ranges over integers. This has only finitely many
positive terms. Every such cycle satisfies
$$
       \left((3X-r)W-\frac{\kappa r}{\ln2}\right)\Lambda
                        <Kt+C_t(X).                               \tag{1}
$$

**(b) Count pairs at a fixed minimum.** Take $X=2^{71}$.
Write $s(K)$ for the number of terms in the greedy decomposition
of $K$ into continued fraction denominators of $\theta$. At each
step subtract the greatest denominator at most the remainder.
For a positive pair $(n,K)$ take as initial tests
$$
 \Lambda>0,\qquad X(1-e^{-\Lambda})\le K/(6\ln2)+s(K)/2.          \tag{2}
$$
Every cycle with $m\ge X$ passes (2). It must also pass (1) with
$r=41$, all $42$ weights equal to one, $\kappa=1/4$, and each
$t=23+i/8$ below, replacing $C_t(X)$ by the indicated ceiling.

| $i$ | Upper bound | $i$ | Upper bound |
| ---: | ---: | ---: | ---: |
| 0 | 8980810648611 | 9 | 801196632678 |
| 1 | 6954820373095 | 10 | 601840310870 |
| 2 | 5369741382777 | 11 | 450325517395 |
| 3 | 4133137342628 | 12 | 335595313245 |
| 4 | 3171203992171 | 13 | 249057769749 |
| 5 | 2425194646029 | 14 | 184045381514 |
| 6 | 1848434228706 | 15 | 135401260724 |
| 7 | 1403949958991 | 16 | 99160942296 |
| 8 | 1062543814628 | | |

The counts below are exact. A pair is excluded if it passes (2)
and fails at least one of these seventeen tests. The least
excluded $K$ is $438931410616$.

| Range | Pass (2) | Excluded | Coprime passing (2) | Coprime excluded |
| --- | ---: | ---: | ---: | ---: |
| $1\le K\le10^{12}$ | 73 | 11 | 43 | 10 |
| $1\le K\le10^{13}$ | 7342 | 1519 | 4467 | 927 |

**(c) A uniform loss.** Write
$$
 J_i=\sum_{j<i}v_2(3y_j+1),\quad
 \phi_i=\{i\theta+\eta\},\quad h_i=\lfloor i\theta+\eta\rfloor-J_i,
 \qquad N=\#\{0\le i<K:h_i>0\}.
$$
Here $v_2$ is the exponent of two and braces denote fractional
part. Then
$$
      3m(1-e^{-\Lambda})\le\sum_{i<K}2^{-\phi_i}-N/4.              \tag{3}
$$
Using L14700(a) on its stated inputs we have $N>K/84$ for
$K\ge2^{13}$ and $N>K/34$ for $K\ge2^{36}$.

## What it says

The same gap word can occur at different starts, but the starts
are spaced by a power of two. Ordering them by size gives a
separate cost for each occurrence. The bound also tests multiples
of a pair. If the left side of (1) minus $Kt$ for a base pair
is $B>0$, no integer multiple $a(n,K)$ with $aB\ge C_t(X)$
can be the least pair at minimum at least $X$.

## What it does not give

The table assumes the stated minimum, with no appeal to a
verification below it. A surviving pair need not be realizable.
The high levels in (3) imply $y_i\ge2^{1-\eta}m$, which need
not reach $2m$. The loss in (3) uses a different statistic from
the time outside an actual octave.

## What was on file and what is new

[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|L13629]]
separates factors of a prescribed length using the largest
site. Here repeated windows contribute according to their rank
without an upper bound on the sites.
[[theory/g1_tower/L14384_even_departures_above_a_floor/_index|L14384]]
leaves $73$ counts through $10^{12}$ for its mantissa return
tests. The census here uses (2) and requires a full least cycle
for the weighted test. The coincidence of the initial totals
alone would not identify the underlying sets.

**Scope of the comparison.** The ledger and nearby cards were
checked for factor complexity, rotation bounds, count pairs,
and the numerical cutoffs above. No outside priority claim
is made.

## Standing

Author-recorded at tier 0. The card author (GPT-6) read the
working arguments on ranked windows and nonnegative levels,
derived the discrete comparison in (1), and counted the pairs
using integer bounds. The count in (c) follows by taking
coefficients of a generating function for levels.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** Only the two numerical fractions in (c)
use [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]],
which bounds $m$ via the positive logarithm gap on its stated
prime, continued fraction, and finite inputs. That bound is
taken as given. Parts (a) and (b) use the affine formula and
explicit arithmetic below.

## How to verify

In the [proof](_proof.md) check the dependence on $m$ when
summing ranks, the bounds on the first and last levels, the
integer base used for the counts, and the coverage of the
lattice of pairs. Run the
[[theory/g0_cycles/L16081_weighted_cycle_windows/evidence/_index|arithmetic checks]]
for the table, the exact counts, and the finite part of (3).

## Roadmap

The tests are complete at the stated floor and cutoffs. The
remaining pairs require further restrictions to exclude them.
