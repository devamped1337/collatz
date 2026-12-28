---
name: theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets
desc: |
  When about half the departures are odd, a harmonic sum over
  both signs has a term for each balanced cycle of the offset map.
  Periodic tests of the final site see the separate cycles.
  At offset one the reflected half contributes only the
  harmonic background.
tags: []
sources: []
id: L15521
statement: |
  Fix q>=1 coprime to six. On nonzero integers use T_q(x)=x/2
  on evens and (3x+q)/2 on odds. Let J_j count odd departures
  before date j and p_j(r)=2^(-j) binom(j,r), zero off range.
  For N>=0, integer K, X>0 and |B|<=1 let U(N,K,X,B) sum
  [J_N(x)=K]B(T_q^N x)/|x| on 0<|x|<=X. Let H(X,B) sum
  B(x)/|x| there. Set g(y)=3[2y=q mod 3]/|y-q/2|,
  w(y)=g(y)-1/|y| and F(y,Y)=g(y)[|y-q/2|<=Y]-[|y|<=Y]/|y|.
  Then U equals p_N(K)H(X3^K/2^N,B) plus half the sum over
  0<=j<N and nonzero y of p_(N-1-j)(K-1-J_j(y)) B(T_q^j y)
  F(y,X2^(j-N)3^(K-J_j(y))). On any interval in
  2^(b-1)<|y|<=2^b, b>=1 integral, summing w(y) or
  F(y,Z3^(-J_j(y))) times G(T_q^j y,J_j(y)), |G|<=1, Z>0,
  gives O_(q,i,A)((1+b)^(-A)) for every A>0 if j>=b/4 or
  G is periodic in its first argument modulo q2^i, i>=0 fixed.
  For bounded invariant f the sum of w(y)f(y) in order of
  absolute value equals ln(4/3)d(f), where d(f) is the limit
  of the sum of f over 0<|y|<=X divided by X. Balanced cycles
  C with equal odd and even counts are finite in number and
  positive with minimum at most q. Their basin indicators
  have d_C>=c/q for absolute c>0.
  Put n=2k, p_n=p_n(k). As k tends to infinity, uniformly
  for N=n+O(log n), K=k+O(log n), log_2 X=n+O(log n)
  and B periodic modulo q2^i with i fixed, U/(n p_n) equals
  ln(3) mean(B) + ln(4/3) sum_C d_C mean_C(B) + o(1).
  At q=1 write d_1 for the density of positive starts reaching one.
  With N=n, K=k and B=1 the negative part at X=2^(bn)
  divided by n p_n equals max(b-1+log_2(3)/2,0) ln 2 + o(1)
  uniformly on 0<=b<=1. The positive part at X=2^n divided
  by n p_n tends to ln(3)/2+ln(4/3)d_1.
  [map: shortcut T_q on nonzero integers]
status: proved
tier: 0
depends_on: [L14710, L15322]
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_proof|_proof]]: Expand the two inverse branches with a common reciprocal
weight. Remove its large corrections by a residue sum.
The binomial masses average the terminal test over each
balanced cycle. Invariance identifies the remaining weights.

[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/evidence/_index|evidence/]]: Compare the expansion at each count and terminal site to
direct rational sums. Check the reflected representatives
of all balanced words at small even lengths.

***

**A periodic test of the last site separates the contributions
of balanced cycles to a harmonic sum.**

## Statement

Fix an integer $q\ge1$ prime to six. On the nonzero integers use
$$
 T_q x=\begin{cases}x/2&x\text{ even},\\
                     (3x+q)/2&x\text{ odd}.\end{cases}
$$
Write $J_j^q(x)$ for the number of odd departures before date
$j$ and $p_j(r)=2^{-j}\binom jr$, zero outside $0\le r\le j$.
Take a real test $|B|\le1$, integers $N\ge0$, $K$, and real $X>0$.
Put
$$
 \begin{aligned}
 H(X,B)&=\sum_{0<|x|\le X}\frac{B(x)}{|x|},\\
 U(N,K,X,B)&=\sum_{0<|x|\le X}
       \frac{[J_N^q(x)=K]B(T_q^N x)}{|x|}.
 \end{aligned}
$$

### Exact formula and tails

For $y\ne0$ and $Y>0$ set
$$
 \begin{aligned}
 g_q(y)&=\frac{3[2y\equiv q\bmod3]}{|y-q/2|},
 & w_q(y)&=g_q(y)-\frac1{|y|},\\
 F_q(y,Y)&=g_q(y)[|y-q/2|\le Y]-\frac{[|y|\le Y]}{|y|},
 & Y_j(y)&=X2^{j-N}3^{K-J_j^q(y)} .
 \end{aligned}
$$
Then
$$
 \begin{aligned}
 U(N,K,X,B)&=p_N(K)H(X3^K/2^N,B)\\
 &\quad+\frac12\sum_{j=0}^{N-1}\sum_{y\ne0}
       p_{N-1-j}(K-1-J_j^q(y))\\
 &\hspace{75pt}{}\cdot F_q(y,Y_j(y))B(T_q^j y).
 \end{aligned}                                                   \tag{1}
$$

Let $b\ge1$, $i,j\ge0$ be integers. Take any interval $I$ in
$2^{b-1}<|y|\le2^b$, $|G|\le1$, and $Z>0$. Write $W(y)$ for
either $w_q(y)$ or $F_q(y,Z3^{-J_j^q(y)})$. For every $A>0$,
$$
 \left|\sum_{y\in I}W(y)G(T_q^j y,J_j^q(y))\right|
                    \ll_{q,i,A}(1+b)^{-A}                         \tag{2}
$$
if $j\ge b/4$ or $G$ is periodic in its first argument
modulo $q2^i$. In the first case the bound is independent
of $i$. For $B$ periodic modulo $q2^i$, restricting the
second term of (1) to $|y|\le2^b$ therefore costs
$O_{q,i,A}(\sqrt N(1+b)^{-A})$ uniformly in $K,X$.

### The limit near balance

For any bounded real $f$ with $f(T_q y)=f(y)$ the following
limits exist. Use increasing absolute value for the series and
put $\lambda=\ln(4/3)$. Then
$$
 d(f)=\lim_{X\to\infty}\frac1X\sum_{0<|y|\le X}f(y),
 \qquad
 \sum_{y\ne0}w_q(y)f(y)=\lambda d(f).                             \tag{3}
$$
In particular $d(1)=2$.

A cycle is **balanced** if it has equally many odd and even
sites in one least period. Count such cycles $C$ once each.
There are finitely many. All are positive with minimum at
most $q$. Write $d_C$ for $d(f)$ of the indicator of eventual
entry into $C$. Then $d_C\gg 1/q$ with an absolute constant.

Take $n=2k$, $p_n=p_n(k)$, and let $k\to\infty$. Fix $i\ge0$.
For $B$ periodic modulo $q2^i$ let $\overline B$ be its mean
over a period. Uniformly for such $|B|\le1$ and
$$
 N=n+O(\log n),\qquad K=k+O(\log n),\qquad
 \log_2 X=n+O(\log n)
$$
with fixed implied constants,
$$
 \frac{U(N,K,X,B)}{np_n}
   =\ln3\,\overline B
     +\lambda\sum_C\frac{d_C}{|C|}\sum_{y\in C} B(y)+o(1).         \tag{4}
$$

### Reflection at offset one

For $q=1$ let $d_1$ be the natural density of positive starts
reaching one. Denote by $U_n^+(X),U_n^-(X)$ the contributions
from positive and negative starts to $U(n,k,X,1)$. Put
$\gamma=1-\tfrac12\log_2 3$. Uniformly for real $0\le b\le1$,
$$
 \begin{aligned}
 \frac{U_n^-(2^{bn})}{np_n}&=(b-\gamma)_+\ln2+o(1),\\
 \frac{U_n^+(2^n)}{np_n}&=\tfrac12\ln3+\lambda d_1+o(1).
 \end{aligned}                                                    \tag{5}
$$
Here $u_+=\max(u,0)$. The negative sum is also the positive
sum for the map with odd branch $(3x-1)/2$.

## What it says

For $q=1$ the two signs contribute the same harmonic term at
$X=2^n$. Only the positive side contributes a cycle term. For
larger $q$ a negative start may enter a positive cycle. For
example $T_7(-1)=2$ and $T_7(2)=1$, which reaches the balanced
cycle through five. This is why (4) counts both signs in $d_C$.

## What it does not give

The asymptotic in (4) fixes the period of the test. It gives
no rate of convergence or value for $d_1$. The bound in (2)
uses cancellation within each interval. It gives no summable
bound for the absolute values of the individual weights.

## What was on file and what is new

The [[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_proof|proof of L14039, (3) and (4)]]
gives the count tail and component sum on positive starts for
$w_1/2$. The signed row in
[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_index|L14206]]
uses the last two departures.
[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]]
compares positive and reflected reciprocals under a restriction
on every prefix.
[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]]
recovers $d_1$ on a thin interval.
[[theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date/_index|L15030]]
considers the unrestricted reciprocal mass at counts of slope
strictly greater than $1/2$. Here (1) keeps the shifted cutoff
and the final site on the whole signed interval. Formula (4)
retains each balanced cycle at fixed offset and fixed period.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library Markdown were searched for balanced
rows, balanced counts, balanced cycles, signed offsets, signed
sources, harmonic corrections, $J_{2N}(x)=N$, $J_n(x)=n/2$,
$3[2y\equiv q\bmod3]$, and $\ln(4/3)d_1$, including variants.
The comparison concerns the corpus. No external literature
search was made.

## Standing

Recorded by Plasma AI at tier 0. An Astra writer supplied a
working argument on balanced harmonic sums and reflection.
A separate Astra reader, independent of the writer and the
card author, read the expansion, the limit with shifted
parameters, the density calculation, and the reflection.
The card author (Astra) derived the proof below, using the
existing density theorem to evaluate (3) and to bound $d_C$.
No step of the working argument is taken on a reading alone.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710 (b) and (c)]]
gives the invariant densities at offsets $q,-q$ and the
positive lower bound at a cycle minimum.
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322 (c)]]
gives the interval sum at modulus three for (2). It uses
the estimate `ternary_digits_interval_sum` in
`paper/parts/p07_machinery/ternary_digits.tex`.
Only the residue estimate is used here. Both inputs are at
tier 0 and their proofs are taken as given.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_proof|proof]]
check the odd predecessor on both sides of zero, the
displacement of its cutoff, and the factor from summing
the central binomial masses. The
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/evidence/_index|finite checks]]
compare (1) to direct summation by terminal site and test
the reflection on whole parity rows.

## Roadmap

The fixed-period limit is proved on the stated inputs.
A separate question is whether the positive limit in (5)
attains its upper bound $\tfrac12\ln3+\lambda$.
