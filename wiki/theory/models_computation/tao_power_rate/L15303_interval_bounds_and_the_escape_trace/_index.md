---
name: theory/models_computation/tao_power_rate/L15303_interval_bounds_and_the_escape_trace
desc: |
  Interval sums of signed arrivals give a bounded operator
  on nonperiodic sites for every finite p. On all sites above
  one, consecutive dates give a bounded trace detecting escape.
  The trace is not shown to vanish.
tags: []
sources: []
id: L15303
statement: |
  For positive odd x put Sx=oddpart(3x+1), D(x)=sum_(Su=x) 1/u-1/x
  over all odd parents. For X>=1, j>=0 and odd y>=1 let U_X(j,y)
  be the supremum over intervals I in (X,infinity) of the absolute
  value of the sum of D(x) over odd x in I with S^j x=y. For b>0
  the row l2 norms are O_b((1+log X)^(-b)) uniformly in j. On
  columns y never returning to themselves, the operator from sites
  to dates has lp norm O_(p,b)((1+log X)^(-b)) for 1<=p<infinity.
  For H consecutive dates a_H+i, 0<=i<H, a_H>=0 arbitrary,
  form A(i,y)=sum_(x<=X_(i,y), S^(a_H+i) x=y) D(x) for odd y>1.
  Allow cutoffs in [1,infinity] depending on H, with only o(H)
  rows having any cutoff below M for each fixed M. Put G=A A*,
  R=G(I+G)^(-1). For each fixed k>=0 the sum of R(i,i+k)
  for 0<=i<H-k divided by H has a limit r_k independent of
  dates and cutoffs. The normalized trace limit r_0 is zero
  iff no positive start escapes. Put kappa=ln(4/3)/2. Then
  r=lim_(m->infinity)(r_0+2 sum_(1<=k<m)(1-k/m)r_k) exists,
  0<=r<1, and r/(kappa^2(1-r)) is the sum of d_C^2 over
  escaping components C. Components use meetings at arbitrary
  dates under the positive shortcut T, with natural densities
  d_C among all starts. For one finite integer cutoff X_i per
  row the same limits hold keeping only gaps g<=ceil(2 log_2(2X_i))
  in that row's parent sums. [map: positive odd returns S]
status: proved
tier: 0
depends_on: [L13897, L14170]
created: 2026-12-25T05:55:26Z
updated: 2026-12-25T05:55:32Z
---

# theory/models_computation/tao_power_rate/L15303_interval_bounds_and_the_escape_trace

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15303_interval_bounds_and_the_escape_trace/_proof|_proof]]: Cancel whole blocks at a common date and count the possible
endpoints of cut blocks. Truncate the summable sources in
the row differences. Cycles give a finite-rank term and
escaping paths give a banded Toeplitz matrix.

***

**A bounded function of the Gram matrix of consecutive
signed arrival rows detects escape without identifying
which sites are cyclic.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
On positive odd integers put $Sx=(3x+1)/2^{g(x)}$ with
$g(x)=v_2(3x+1)$. Form
$$
 D(x)=\sum_{Su=x}\frac1u-\frac1x
$$
before cutting the sources. All source and parent sums
use positive odd integers, including multiples of three.
Count every visit. Use counting measure on sites and
on dates.

**Intervals.** For $X\ge1$, $j\ge0$, and odd $y\ge1$, put
$$
 U_X(j,y)=\sup_{I\subseteq(X,\infty)}
       \left|\sum_{x\in I,\ S^jx=y}D(x)\right|,
$$
where $I$ ranges over intervals, including unbounded ones.
Let $P$ retain the columns $y$ for which $S^h y\ne y$
at all $h\ge1$, including transient predecessors of cycles.
For every $b>0$,
$$
 \sup_{j\ge0}\|U_X(j,\cdot)\|_2\ll_b(1+\log_2 X)^{-b},
 \qquad
 \|U_XP\|_{\ell^p\to\ell^p}\ll_{p,b}(1+\log_2 X)^{-b}
 \quad(1\le p<\infty).                                          \tag{1}
$$
The operator acts from sites to dates. The first estimate
keeps all sites, even one. At $p=1$ the second controls
the sum over all dates for each nonperiodic target. Each
entry can take a different interval.

**Consecutive dates.** Let $H$ tend to infinity through
positive integers. Take any integer $a_H\ge0$. For
$0\le i<H$ and every odd $y>1$ form
$$
 A(i,y)=\sum_{x\le X_{i,y},\ S^{a_H+i}x=y}D(x),\qquad
 G=AA^*,\qquad R=G(I+G)^{-1}.
$$
The cutoffs $X_{i,y}\in[1,\infty]$ may change with $H$.
For each fixed $M$ require that only $o(H)$ rows have
any cutoff below $M$. For every fixed integer $k\ge0$
the limit
$$
 r_k=\lim_{H\to\infty}\frac1H\sum_{0\le i<H-k} R(i,i+k)
                                                                    \tag{2}
$$
exists independently of the dates and cutoffs. In
particular $r_0=0$ exactly when no positive integer
escapes. An escape has distinct iterates. Two positive
integers are in the same component when their shortcut
orbits meet at possibly different dates. For the natural
density $d_C$ of each component among all positive
integers and $\kappa=\tfrac12\ln(4/3)$,
$$
 \begin{aligned}
 r&=\lim_{m\to\infty}
     \left(r_0+2\sum_{k=1}^{m-1}(1-k/m)r_k\right)\in[0,1),\\
 \sum_{C\text{ escaping}}d_C^2&=\frac{r}{\kappa^2(1-r)}.
 \end{aligned}                                                      \tag{3}
$$
For a single finite integer cutoff $X_i$ per row satisfying
the same condition, (2) and (3) also hold if the sum defining
$D$ in that row keeps only parents with
$g(u)\le\lceil2\log_2(2X_i)\rceil$. This gives finite
rational matrices.

## What it says

The calculation keeps both cyclic and nonperiodic
columns. Any fixed finite set of cycle columns has
vanishing effect on the normalized trace,
even if they carry substantial weight. The proof gives
the individual limits (2) as Fourier coefficients in (9).
Averaging those limits as in (3) recovers the sum of
squared component densities.

## What it does not give

A vanishing trace would still allow extra cycles.
The argument does not prove vanishing. Formula (3) takes
the row limit first. It gives no simultaneous limit
for a growing number of diagonals.
The proof of (1) needs intervals to control the number
of partial blocks. At $p=\infty$ there is no
operator bound in (1). Date zero retains every odd
multiple of three above $X$, each nonperiodic with no
parent, giving a divergent sum of absolute reciprocals.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020 separates escaping and cyclic mass]]
with two disjoint windows and first norms.
[[theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_index|L14171 averages frequencies]]
in the squared norm of a single row. Here the matrix
compares different dates at frequency zero and uses
one window. The first norm in (1) sums over dates
for each retained site.

[[theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_index|L14526]]
already recovers the sum of squared escape densities by
selecting components of a finite graph. Here it comes
from the individual diagonal limits of a matrix on dates.
[[theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_index|L15104]]
studies a common signed cutoff before transport. In (1)
each date and target can use its own interval.

**The search behind "new".** A search on 2026-12-25
covered the ledger, theory, research, and library for
`resolvent trace`, `Gram resolvent`, `nonperiodic columns`,
`Toeplitz symbol`, `signed arrival matrix`, and
`squared escape densities`. It identified no matching
trace formula. No literature search was made.

## Standing

Proved at tier 0. The [proof](_proof.md) derives the
interval bound and the consecutive-date test of the
working notes. A finite truncation of the transported
sources suffices for the diagonal limits.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
gives cancellation on whole blocks with progression
step two and modulus three.
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|Equations (1), (2), (4), and (6)]]
in the proof of
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]]
give the summable sources, the decaying remainder, and
the positive component totals at zero frequency.

## How to verify

Check the count of possible targets for the two partial
blocks of each interval, and the one-visit condition
in the column estimate. In the trace argument truncate
the source list before discarding cyclic columns.
Check the time shift of a source born at date $i$ in
the computation of (9).

## Roadmap

To exclude escape it would suffice to prove a zero lower
limit for the normalized trace on a single admissible
sequence of finite matrices.
