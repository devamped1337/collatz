---
name: theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses
desc: |
  Two inequalities on the ternary residues of a binary word
  and its prefix recover the density of starts missing one.
  Their accepted grid points approximate the missed set in
  relative count. The resulting covariance and mean square
  tests give no upper bound forcing that density to vanish.
tags: []
sources: []
id: L15319
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Let M be
  the set never reaching one, d its natural density, p_1=1-d.
  Put q=4/3, c=ln(q)/2, lambda=ln(22/21), sigma=ln(3)/(2c).
  On the first l chronological bits of a binary word let
  h_1<...<h_j be the positions of the ones from the right,
  starting at one. Put R_l=sum_(i=1..j) 3^(i-1) 2^(-h_i),
  r_l its representative in [1,3^j] mod 3^j, A_l=2^l r_l/3^j.
  The length l words give the positive grid x=2^l(r_l-R_l)/3^j
  through 2^l bijectively, with these departure parities.
  For integers 1<=m<n and real 1<=X<=Y<=2^m let A be the
  grid points of length n passing A_m<=X and A_n<=Y, K=#A.
  As X tends to infinity put u=ln(X)/c, b=n-u. If
  min(u-m,ln(Y/X)-lambda b,cb-ln(Y/X))/sqrt(u) tends to
  positive infinity, A differs from M intersect [1,X] on o(X)
  points and K/X tends to d. This includes m=n/2 for even n,
  X=q^(3n/8), Y=q^(7n/16). At X=exp(cm), n=m+h,
  Y=X exp(ch/2), let S_m count length m words with A_m<=X.
  For h tending to infinity with h=o(sqrt(m)),
  (S_m-K)/X is asymptotic to p_1 h/(2 sigma sqrt(2 pi m)).
  For h=1 and odd m the difference is zero.
  For real b_i with b_i/sqrt(i) tending to infinity and
  b_i=o(i), take X_i=2q^i, Y_i=X_i exp(c b_i/2),
  n_i=ceil(2i+b_i), m_i=ceil(log_2 Y_i). For U uniform on
  [1,2) let W_i indicate floor(q^i U) in the resulting A,
  zero for invalid parameters. E W_i tends to d and W_i differs
  from the miss indicator there with probability o(1).
  Let P_j denote conditional expectation given floor(2^j U)
  for integer j>=0, with P_infinity the identity. As N tends
  to infinity take i/N -> s>0, k/N -> t>0, j/(N log_2 q)
  -> a in [0,infinity]. Then Cov(P_j W_i,P_j W_k) tends to
  d(1-d) K_a(s,t), K_a=(2/pi) arcsin sqrt(2 min(a,s,t)/(s+t)).
  For B_N the mean of W_i through N, E[(P_j(B_(2N)-B_N))^2]
  tends to d(1-d) times the double integral of K_a against
  density -1/2 on (0,1) and 1/2 on (1,2) in both variables.
  Either moment limit at any a>0 vanishes iff all positive
  integers reach one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14131, L14133, L14158, L14316, L15318]
created: 2026-12-25T22:38:10Z
updated: 2026-12-25T22:38:15Z
---

# theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses/_proof|_proof]]: Recover the same positive start at both dates. Compare
the loss since the tilted minimum with that since first
reaching one. At the central date sum the local arrival
law before taking a difference of counts.

***

**The number of binary words passing two ternary cutoffs
recovers the density of starts missing one.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write
$\mathcal M$ for the set never reaching one, $d$ for its
natural density, and $p_1=1-d$. Put
$$
 q=4/3,\qquad c=\tfrac12\ln q,\qquad
 \lambda=\ln(22/21),\qquad \sigma=\frac{\ln3}{2c}.
$$
On the first $\ell$ chronological bits of a binary word
number positions from the right of that prefix starting at
one. For the one positions $h_1<\cdots<h_j$, set
$$
 R_\ell=\sum_{i=1}^j3^{i-1}2^{-h_i},\qquad
 r_\ell\equiv R_\ell\pmod{3^j},\quad 1\le r_\ell\le3^j,\qquad
 A_\ell=2^\ell r_\ell/3^j.
$$
Use modular inverses of two and $r_\ell=1$ if $j=0$.
The length $\ell$ words give all positive integers through $2^\ell$
bijectively by $x=2^\ell(r_\ell-R_\ell)/3^j$, with the
given departure parities.

**Two cutoffs.** For integers $1\le m<n$ and real
$1\le X\le Y\le2^m$ accept a length $n$ word if
$$
 A_m\le X,\qquad A_n\le Y.
$$
Let $\mathcal A$ be the set of grid points $x$ of accepted
words and $K=\#\mathcal A$. Take $X\to\infty$ and put
$u=\ln X/c$, $b=n-u$. If
$$
 \frac{\min\{u-m,\ \ln(Y/X)-\lambda b,\ cb-\ln(Y/X)\}}
      {\sqrt u}\longrightarrow+\infty,
$$
then
$$
 \#(\mathcal A\mathbin{\triangle}(\mathcal M\cap[1,X]))=o(X),
 \qquad K/X\longrightarrow d.
$$
In particular take $n$ even, $m=n/2$, $X=q^{3n/8}$, and
$Y=q^{7n/16}$.

**Short interval.** Take instead $X=e^{cm}$, $n=m+h$, and
$Y=Xe^{ch/2}\le2^m$. Let $S_m$ count length $m$ words
with $A_m\le X$. For $h\to\infty$ with $h=o(\sqrt m)$,
$$
 \frac{S_m-K}{X}\sim\frac{p_1 h}{2\sigma\sqrt{2\pi m}} .
$$
For $h=1$ and odd $m$ we have $S_m=K$.

**Sampling at powers of $4/3$.** For positive integer $i$
take real $b_i$ with $b_i/\sqrt i\to\infty$ and $b_i=o(i)$.
Use
$$
 X_i=2q^i,\quad n_i=\lceil2i+b_i\rceil,\quad
 Y_i=X_i e^{cb_i/2},\quad m_i=\lceil\log_2 Y_i\rceil.
$$
For uniform $U\in[1,2)$ let $W_i$ indicate that
$\lfloor q^iU\rfloor$ belongs to the accepted set at these
parameters. Set $W_i=0$ at any initial indices where the
parameters are inadmissible. Then
$$
 \Pr(W_i\ne{\bf1}_{\mathcal M}(\lfloor q^iU\rfloor))\to0,
 \qquad \mathbb E W_i\to d.
$$
Let $P_j$ be conditional expectation given $\lfloor2^jU\rfloor$
for integer $j\ge0$, with $P_\infty$ the identity.
Write $B_N=N^{-1}\sum_{i=1}^N W_i$. As $N\to\infty$ take
$i/N\to s>0$, $k/N\to t>0$, and $j/(N\log_2 q)\to a\in[0,\infty]$.
Set $w=-1/2$ on $(0,1)$ and $w=1/2$ on $(1,2)$. Then
$$
 \begin{aligned}
 K_a(s,t)&=\frac2\pi\arcsin\sqrt{\frac{2\min(a,s,t)}{s+t}},\\
 \operatorname{Cov}(P_j W_i,P_j W_k)&\longrightarrow d(1-d)K_a(s,t),\\
 \mathbb E[(P_j(B_{2N}-B_N))^2]&\longrightarrow
 d(1-d)\int_0^2\!\int_0^2 w(s)w(t)K_a(s,t)\,ds\,dt .
 \end{aligned}
$$
At any one $a>0$, either limit is zero exactly when every
positive integer reaches one.

## What it says

The count uses only the residue, the length, and the number of
ones at each date. The real offset $R_\ell$ then labels the
accepted starts. At full precision and $k=2i$, the excess
probability of accepting both samples over the product of
the probabilities tends to
$d(1-d)(2/\pi)\arctan\sqrt2$.

## What it does not give

The relative error allows individual misclassifications.
The separate density limits give no error bound on the
scale of the short interval. The sampling result
averages over a common multiplier and gives no conclusion for
one prescribed multiplier. Independently drawing the two
words would discard the overlap being measured.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_index|L13791]]
tests translated intervals at fixed odd depth, retaining the
real offset. [[theory/models_computation/tao_power_rate/L13866_two_minima_and_two_means_of_a_subset_count/_index|L13866]]
recovers the density of misses by minimizing a subset count.
[[theory/models_computation/tao_power_rate/L15066_sparse_residue_tests_at_arrival/_index|L15066]]
bounds that density using a terminal class modulo nine.
Here two inequalities on one chronological word identify the
missed set up to $o(X)$ errors. Moving the first cutoff to
the central date gives a local count of lost prefixes.

**The search behind "new".** On 2026-12-25 the ledger, theory,
research, library, and paper were searched for two ternary
residues, two cutoffs, the density of misses, correction
products, the inverse sum with terms $3^{i-1}2^{-h_i}$,
$2^n Z_n$, $3n/8$, $7n/16$, projected energy, and doubling
tests. The comparison also covered the descriptions of
pending submissions on geometric sampling and signed arrivals.
No outside literature search was made or priority claimed.

## Standing

Proved, tier 0. Plasma AI derived the grid comparison, the
separation using time and loss margins, the short interval
estimate, and the transfer to conditional means. The inputs
are used at their recorded standing.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
controls the first tilted minimum and the visit time among
visitors to one.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives existence and positivity for nonempty invariant sets.
Only the short interval uses
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
for exact first-visit dates and the proof of
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
for the uniform product estimate on distinct path segments.
Only the sampling moments use
[[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_index|L15318]]
for the projected covariance and the positive integral at
positive depth.

## How to verify

In the [proof](_proof.md) check why the second cutoff forces
the same positive representative at both dates. Compare the
loss rates after the two dates. In the short interval
check the sum over early arrivals and the uniform error per
central date. For the projected limits check the length of
each grid cell before conditioning.

## Roadmap

An $o(X)$ upper bound for the count at the displayed even
lengths along any unbounded subsequence would prove full
convergence. So would a vanishing mean square along one
subsequence at one positive scaled depth. Neither upper
bound follows here.
