---
name: theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time
desc: |
  At a fixed shortcut time, the reciprocal losses by odd
  count and endpoint converge in first norm to a binomial
  law times a weighted ternary density. The total loss has
  finite variation. Its limiting deficit measures the
  finite completed heights. The formula does not decide
  whether any positive orbit escapes.
tags: []
sources: []
id: L15646
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2. At n>=0 let J_n
  count odd departures before n, Z_n(x)=2^n 3^(-J_n(x)) T^n x,
  Q=lim Z_n allowing infinity, W_n=1/Z_n-1/Z_(n+1),
  D'_n=sum_(x>=1) W_n(x), c=ln(4/3)/2, chi(x)=3[x=2 mod 3]-1.
  Then D'_n=c-(1/2)sum_x chi(x)/Z_n(x) in increasing order
  and D'_(n+1)-D'_n=(1/2)sum_x chi(x)W_n(x). For positive
  odd y and integer j put w(y)=1/(y(3y+1)), R_(n,j)(y)=
  3^j 2^(-n) times the number of starts reaching y at n
  with J_n=j, allowing earlier visits. Use zero at
  impossible indices. Let M_(n,j)=R_(n,j)-
  (R_(n-1,j)+R_(n-1,j-1))/2 with R_(-1,j)=0. The sum
  over n,j,y of w(y) abs(M_(n,j)(y)) is finite. Use R(y)
  of L13797 at each positive odd site. Then R(y)=
  sum_(n,j) M_(n,j)(y). The limit kappa of the count
  of starts with Q<=Y divided by Y exists as Y tends
  to infinity and is positive iff a positive orbit
  escapes. D'_n has finite total variation and tends to
  c(1-kappa)=sum_y w(y) R(y). Put b_n(j)=2^(-n) binom(n,j)
  and E_(n,j)(y)=R_(n,j)(y)-b_n(j)R(y). The sum over
  j,y of w(y) abs(E_(n,j)(y)) tends to zero. For every
  fixed 1/2<beta<log_3 2, sqrt(n) times the sum over y
  of w(y) sup_(j<=beta n) abs(E_(n,j)(y)) also tends
  to zero. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13797, L13897, L14316]
created: 2026-12-26T23:07:29Z
updated: 2026-12-26T23:07:29Z
---

# theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_proof|_proof]]: Split at the first shortcut step. A comparison modulo
three and a telescoping loss bound give a summable
error over times, counts, and sites. Sum on either
fixed time or fixed count and evaluate the remaining
signed sum by the product law on escape.

[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/evidence/_index|evidence/]]: Check the reciprocal increment, the correction modulo
three, the binomial convolution, and the reverse gap
count on finite grids. At time 39 a separate rational
bound places the full loss below one eighth.

***

**At a fixed time the reciprocal loss separates into a
binomial odd count and a weighted law on odd sites, with
vanishing total error.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Let $J_n(x)$ count the odd sites among $T^i x$ for
$0\le i<n$. Put
$$
 \begin{aligned}
 Z_n(x)&=2^n3^{-J_n(x)}T^n x,&
 Q(x)&=\lim_{n\to\infty}Z_n(x),\\
 W_n(x)&=\frac1{Z_n(x)}-\frac1{Z_{n+1}(x)},&
 D'_n&=\sum_{x\ge1}W_n(x).
 \end{aligned}
$$
The heights $Z_n$ increase weakly and the completed height
$Q$ may be infinite. For $c=\tfrac12\ln(4/3)$ and
$\chi(x)=3[x\equiv2\bmod3]-1$, at every $n\ge0$,
$$
 D'_n=c-\frac12\sum_{x\ge1}\frac{\chi(x)}{Z_n(x)},             \tag{1}
$$
where the sum uses increasing order, and
$$
 D'_{n+1}-D'_n=\frac12\sum_{x\ge1}\chi(x)W_n(x).              \tag{2}
$$

In sums over $y$ take positive odd integers. For integer
$j$ write
$$
 w(y)=\frac1{y(3y+1)},\qquad
 b_n(j)=2^{-n}\binom nj,
$$
$$
 \begin{aligned}
 R_{n,j}(y)&=3^j2^{-n}\#\{x\ge1:T^n x=y,\ J_n(x)=j\},\\
 M_{n,j}(y)&=R_{n,j}(y)
         -\tfrac12(R_{n-1,j}(y)+R_{n-1,j-1}(y)).
 \end{aligned}
$$
Allow earlier visits to $y$. Use zero for $R_{n,j}$ and
$b_n(j)$ with impossible indices, including negative times.
The differences satisfy
$$
          \sum_{n\ge0}\sum_{j,y}w(y)|M_{n,j}(y)|<\infty .    \tag{3}
$$
For independent positive gaps with $\Pr(g_i=h)=2^{-h}$,
put $H_i=g_1+\cdots+g_i$ and
$$
 R^{\rm tr}_j(y)=3^j\Pr\left(
   \sum_{i=1}^j3^{i-1}2^{-H_i}\equiv y\bmod 3^j\right)
             \qquad(j\ge0),
$$
using modular inverses of two and $R^{\rm tr}_0=1$.
Then at every positive odd $y$ the limit of
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
satisfies
$$
 R(y)=\lim_{j\to\infty}R^{\rm tr}_j(y)=\sum_{n,j}M_{n,j}(y).
$$

There exists
$\kappa=\lim_{Y\to\infty}Y^{-1}\#\{x\ge1:Q(x)\le Y\}$.
It is positive exactly when some positive orbit escapes,
meaning that its sites tend to infinity. One has
$$
 \sum_{n\ge0}|D'_{n+1}-D'_n|<\infty,\qquad
 \lim_{n\to\infty}D'_n=c(1-\kappa)=\sum_y w(y)R(y).           \tag{4}
$$
For $E_{n,j}(y)=R_{n,j}(y)-b_n(j)R(y)$,
$$
              \sum_{j,y}w(y)|E_{n,j}(y)|\longrightarrow0 .   \tag{5}
$$
For each fixed $1/2<\beta<\log_3 2$,
$$
     \sqrt n\sum_y w(y)\sup_{j\le\beta n}|E_{n,j}(y)|
                         \longrightarrow0 .                  \tag{6}
$$

## What it says

The loss $W_n$ is supported on odd endpoints, with mass
$w(y)R_{n,j}(y)$ at the pair $(y,j)$. Thus (5) permits
bounded tests changing with the time, count, and site,
with a common bound. Formula (6) resolves individual counts
on the scale of the largest binomial atom. In particular
on each fixed odd site the full loss summed over counts
converges to $w(y)R(y)$.

## What it does not give

The formulas do not show that $D'_n$ has upper limit at
least $c$. Such a bound would exclude all escape and
would still allow additional cycles. A lower bound by
$c$ at every time already fails at time 39, as shown in
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/evidence/_index|the finite check with an analytic tail bound]].
The estimate (6) is absolute and gives no relative error
when the binomial mass is exponentially small.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797, proof (2) to (6)]]
already gives summability of the corresponding differences
and a local estimate at fixed odd count. In its notation
$R_{n,j}(y)/y=\sum_{e=0}^n 2^{-e}U_j(y,n-e)$ by allowing
initial halvings. Subtracting half the preceding time row
removes those halvings. Then subtracting
$R_{n-1,j-1}(y)/(2y)$ gives
$M_{n,j}(y)/y=(U_j-CU_{j-1})(y,n)$ for $j\ge1$, exactly
its $M_j(y,n)$. At $j=0$ both differences reduce to the
initial mass. Here the proof obtains (3) directly from
one input class. It sums at fixed shortcut time, keeps
the joint error over all counts and positive odd sites,
and evaluates the deficit by the distribution of $Q$.

[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
treats normalized counts at ternary roots with integrable
bounds, and
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
gives exponential rates for weighted inverse counts at
positive targets. Neither type of estimate is used here.

**Search scope.** On 2026-12-26 the ledger and relevant
theory, research, and library pages were checked for
reciprocal loss, weighted inverse counts, ternary density,
completed heights, $y(3y+1)$, and L13797. This is a
comparison with the indicated results. No external
literature search or priority claim is made.

## Standing

Proved, tier 0. The author of the working argument
(Codex, GPT-6) derived the proof here, including the
identification with the ternary rows and the local
estimate. A separate mathematical reader (Codex, GPT-6),
independent of the author of both the argument and this
card, rederived the steps from the working text and
read the draft statement and proof. Both used the input
statements at the scopes below without reproving them.
This reading carries no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
bounds the class discrepancies after grouping by time,
count, and site, at step one and modulus three.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
gives weak convergence of the product measure on the
union of escaping components. The argument uses no
stopping rule on periodic basins.
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
defines the limit on odd sites and supplies its equality
criterion with the set of all positive odds. All three
inputs are tier 0.

## How to verify

In the [proof](_proof.md), check the two cutoffs in the
initial harmonic sum, then take absolute values after
grouping by the pair at a common time. Check the initial
run of halvings in (12) and the cutoff $k\le\beta'i$
in (14). The
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/evidence/_index|finite rows]]
compare multiplication of corrections, forward counts,
reversed gaps, and the binomial sum.

## Roadmap

The fixed-time limits are proved. To deduce
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
it would suffice to prove $\limsup_n D'_n\ge c$.
