---
name: theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales
desc: |
  Three bases of small integral linear forms can have a fixed
  combined gain at only O(K^3 ln K) scales on a geometric grid,
  given dimension at most K, sufficiently large scales, and
  exclusion of short relations separately at each scale.
  The bases, weights, dimension, and point may all vary.
tags: []
sources: []
id: L15365
statement: |
  Let K>=2 be integral and eta>0. Call T>0 admissible if some
  x in Z^d, 1<=d<=K, has log_2 ||u||_infty >= eta T/K for every
  nonzero u in Z^d with u.x=0, and the following data exist.
  At each v in {2,3,infinity} take a basis of linear forms on Q^d
  with coefficients in {-1,0,1} and real weights w(v,L) in [-30,30].
  Require log_2 |L(x)|_v <= -T w(v,L) for each form and
  sum_(v,L) w(v,L) >= 1/8, using |p|_p=1/p, ordinary modulus at
  infinity, and log_2 0=-infinity. All data may vary with T.
  There are absolute C_1,C_2>0 such that for every eta>0 there
  are C_eta>0 and K_eta>=2 with both conclusions for K>=K_eta.
  Any increasing finite list of admissible T with rational
  pairwise ratios, ln T >= C_eta K^4 ln K, and successive ratios
  at least exp(C_1 K ln K) has fewer than 2^38 K^2 entries.
  For every integer n>=1 with ln n >= C_eta K^4 ln K at most
  C_2 K^3 ln K integers j>=0 have T_j=n 20^(-j) both admissible
  and at least sqrt(n).
  [map: linear forms at 2, 3, and infinity]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T09:34:15Z
updated: 2026-12-26T10:36:39Z
---

# theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_proof|_proof]]: One local length limits dependence across all block cuts.
Weight estimates on polynomial quotients and a geometric
average over derivative orders give three matching expansions.
A nested sequence of components forces a contradiction on
enough separated scales.

[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/evidence/_index|evidence/]]: Test elimination multiplicities, dependent cuts, quotient weights
and matching derivatives with exact integer matrices.

***

**If the three bases give a net gain on many scales, at least one
of the points has a short integral relation.**

## Statement

Fix $\eta>0$ and an integer $K\ge2$. At a real scale $T>0$ take
$x\in\mathbb Z^d$ with $1\le d\le K$. At each place
$v\in\{2,3,\infty\}$ take a basis of the dual of $\mathbb Q^d$
with entries in $\{-1,0,1\}$. Attach a separate real weight
$w(v,L)\in[-30,30]$ to each member of each basis. Use ordinary
modulus at infinity, $|p|_p=p^{-1}$, and $\log_2 0=-\infty$.

Call $T$ admissible if the data can be chosen with
$$
 \log_2|L(x)|_v\le -T w(v,L),\qquad
 \sum_{v,L} w(v,L)\ge 1/8
$$
and with
$$
 \log_2\|u\|_\infty\ge\eta T/K
 \quad(0\ne u\in\mathbb Z^d,\ u\cdot x=0).
$$
Only $K$ and $\eta$ are shared across scales.

There are absolute positive constants $C_1,C_2$ and positive
$C_\eta,K_\eta$ depending only on $\eta$ for which the following
hold whenever $K\ge K_\eta$.

**Separated scales.** Take admissible $T_1<\cdots<T_s$ with
rational pairwise ratios and $\ln T_1\ge C_\eta K^4\ln K$. Then
$$
 T_{i+1}/T_i\ge\exp(C_1 K\ln K)\quad(1\le i<s)
 \quad\Longrightarrow\quad s<2^{38}K^2.                 \tag{7}
$$

**Grid.** For each positive integer $n$ with
$\ln n\ge C_\eta K^4\ln K$, set $T_j=n20^{-j}$ for integers $j\ge0$.
Then
$$
 \#\{j:T_j\ge\sqrt n,\ T_j\text{ admissible}\}
 \le C_2 K^3\ln K.                                       \tag{8}
$$

## What it says

The estimate counts scales even when the data at one scale
depend on all the others. For a point with no zero coordinates,
order the coordinates by binary valuation. Gaps of at least
$\eta T/K$ suffice for the relation bound. With smaller
coefficients the first participating term would have uniquely
least valuation.

[[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_index|L15366 uses (8) for sparse windows of the Syracuse walk]].
The count leaves many windows in which to test cancellation
without enumerating a common collection of possible weights.

## What it does not give

A bound on the number of widely separated scales gives no
location for the last such scale. The estimate needs a relation
test on each point. Independence of different points does not
supply it. The argument gives neither a numerical starting
threshold nor a conclusion about termination of an orbit.

## What was on file and what is new

[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493 counts admissible windows with increasing hop lengths]].
There the bound is exponential in the hop count. A determinant
uses growth of each hop across windows to prove independence.
Here the exclusion within each point permits a polynomial count
in the dimension bound under the size and separation conditions.

For comparison,
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_3|Evertse and Ferretti's Theorem 3.3]]
gives height intervals outside a distinguished subspace for a
fixed system.
[[../library/stephan_2026_exponent_half_complexity/theorem_2_1|Stephan's Theorem 2.1]]
allows a family of weights on fixed forms with a common bound.
The count in (7) allows all three bases to change, with the
particular coefficient, weight, and relation limits above.

With dimension fixed,
[[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/_index|L15387 adapts the scale argument to a list of modulus factors]].
For $r$ generators prime to six and $P=3+r$, at most
$O(P)$ positive indices $\lfloor\ln\log_2 X\rfloor$
can admit failures of the progression comparison at fixed
tolerance. One list serves throughout the count. The generators
can share prime factors. The bound counts indices without
locating the last one.

**The search behind "new".** On 2026-12-26 the search covered
the ledger, theory, research, and library Markdown for sparse
or simultaneous scales, three-place forms, short integral
relations, increasing hop windows, and $K^3\ln K$. The
comparisons concern these results and the linked interval
theorems. No separate literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The statement and
method come from a supplied working text. An anonymous reader
reported checks of the arithmetic argument and finite examples.
That reader's model and independence from the writer and the
card author are unestablished. Two separate Astra readers
examined the working text. One reconstructed the local length,
elimination, weight, matching, and nesting arguments. The other
checked those arguments and their use in the walk, including
the parameter losses. The card author rederived the arithmetic
proof through (8), including the common multiplicity and the
height of the coefficients before matching. No reported finite
check is used as a premise. No formal proof or independent
verification record is filed.

**Dependency roles.** The proof is self-contained. The window
count and interval theorems are comparisons. The joint decay
estimate is an application.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_proof|the proof of the scale and grid bounds]].
The [[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/evidence/_index|finite checks]]
test determinant multiplicities, dependence across cuts,
quotient weights, and matching of derivatives. They do not
reach the eventual theorem. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/evidence/main.py
```

## Roadmap

With the same admissibility test,
[[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_index|L15388 (A)]]
keeps the count in (7) for $T_1\ge1$ and arbitrary real
ratios satisfying the same separation condition. It gives
(8) for every integer $n\ge1$, counting all $T_j\ge1$.
Both bounds allow new constants. The relative height
estimate charges each dimension lost along the nested
components only once.

The exponential mixing question in
[[theory/models_computation/tao_power_rate/L1178_fixed_height_fourier_window/_index|L1178's fixed composition window]]
requires uniform control at prescribed totals. The scale count
alone contains no such estimate.
