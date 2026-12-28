---
name: theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes
desc: |
  A centered harmonic sum above the modulus has a limiting
  law jointly with finitely many marks. The error averages
  over integer moduli and separately prime moduli. A joint
  version and a test at exact representatives give a square
  transition governed by the odd counts. These extensions
  assume the finite-place rational Subspace Theorem.
tags: []
sources:
- Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem.
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1).
id: L15444
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. Let J_h
  count odd departures through h steps, gamma=1-(log_2 3)/2.
  For fixed bounded real f with |f(x)-f(Tx)|=O(1/x) the natural
  law mu exists as a weak limit on uniform initial intervals,
  of mean b and variance V. The series sum_{x>=1} (f(x)-b)/x
  and L_Q(i)=sum_{x>Q} f(x)(Q [x=i mod Q]-1)/x converge in
  order for all integers Q>=1, 1<=i<=Q.
  Take q uniform among all integers or all primes in [M,2M)
  as M tends to infinity and r uniform in 0,...,q-1 given q.
  Prescribe integers D=M^o(1), 1<=a<=D and put Q=Dq, I=a+Dr.
  For fixed k>=0 and finite p>=1 the conditional law at q of
  (r/q,(f(I+jQ))_{0<=j<=k},L_Q(I)) has mean over q of W_p^p
  distance tending to zero from the law of (t,(Z_j)_{0<=j<=k},
  b c(t)+sum_{j>=1}(Z_j-b)/(j+t)), where c(t) is the sum
  of 1/(j+t)-ln(1+1/j) for j>=1, t uniform on [0,1] and
  Z_j independent with law mu, independent of t. One may use
  I/Q for r/q. Conditional mean and second moment of L_Q(I)
  are 0 and V+b^2 integral_0^1 c(t)^2 dt up to o(1) in first
  mean over q. Its product with f(I+jQ)-b has conditional
  mean 0 for j=0 and V ln(1+1/j) for fixed j>=1 up to the
  same error. For the tail restricted to x>DLM at fixed L>=4
  set u=LM/q and C_u(t)=c(t)+ln u-sum_{1<=j<=u-t} 1/(j+t).
  Its conditional second moment differs in first mean by o(1)
  from V/u+b^2 integral_0^1 C_u(t)^2 dt.
  Assume for the remaining clauses the finite-place rational
  Subspace Theorem at infinity, 2 and 3. The same law holds
  jointly for any fixed finite list (D_i,a_i) with common q,r,t.
  Write D_i=2^h_i 3^k_i c_i with c_i coprime to 6. Put
  e_i=k_i+J_{h_i}(a_i). At scale X use independent systems
  for distinct c_i of standard coalescing Brownian motions
  started at 2 sqrt(gamma/log_2 X) e_i and give each cluster
  at time one an independent natural value. Use X=M with
  independent repetitions at each j. For two rows the
  conditional mean square difference of the discrepancies
  equals 2V times the probability of separate clusters, up to
  o(1) in first mean over q. If this probability stays bounded
  away from zero and V>0 the maximal conditional probability of any
  interval of vanishing length for their difference tends to
  zero in mean over q.
  For positive integers D,a with D+a=M^o(1), E_q |L_{Dq}(a)|^p
  is o((ln M)^p), also with the maximum over 1<=a<=2^l
  inside the mean for D=1 and l=o(sqrt(ln M)).
  More generally take j uniform independently on all integers
  or all primes in [W,2W) with W,M tending to infinity,
  X=MW and D_i+a_i=X^o(1) positive integer data. At a_i+D_i qj
  read the first hit of a fixed finite set or the component
  on a miss. Meetings allow unequal times. Their natural law
  exists in total variation. Center any test of the tuple by its
  expectation under the cluster law at X using natural labels.
  The mean of the centered test times separate weights u(q)v(j)
  and an interval cut on j chosen by q is o(1) uniformly for
  tests and weights of modulus at most one. This also holds for
  f and any fixed continuous test on a compact box containing
  its values, with draws from mu. Given q the label law over j
  tends to the comparison law in mean total variation. This
  persists on restricting each factor separately to any subset
  of relative size bounded below by a positive constant. At
  two starts the mean square across j equals 2V times the
  cluster separation probability at X up to o(1) in first
  mean over q, also with those restrictions. For common D and
  D+a+a'=M^o(1) with a,a' positive integers,
  put R(s)=2V erf(|J_h(a)-J_h(a')| sqrt(gamma/((1+s)log_2 M))),
  h=v_2(D). Sum (f(a+Dqj)-f(a'+Dqj))^2 through M^lambda for
  fixed lambda>0 with weight 1/j on integers or (ln j)/j on
  primes and divide by ln M. In first mean over q the result
  differs by o(1) from the integral of R over [0,lambda].
  With weight 1/j on primes and divisor ln ln M use R(0).
  For D=2^h, sqrt(log_2 M)=o(h), h=o(log_2 M), a=m fixed
  and a'=1, the harmonic difference squares and the three
  weighted profiles tend to zero if m reaches 1. Otherwise
  they tend to 2V, multiplied by lambda for the two integrals.
  The unweighted square over j at W=M tends to 0 or 2V,
  respectively. V>0 for the indicator of visiting 5.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14125, L14130, L14132, L14135, L14136, L14164, L14379]
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_proof|_proof]]: Compare a whole harmonic tail on its binary residue classes.
Bound the remaining frequencies by spacing and prime counts.
For a single prescribed class, cube estimates give the finite
lists without an arithmetic hypothesis. For several classes
use two copies in the affine comparison.

[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/affine_labels|affine_labels]]: Compare labels on moving multiples of fixed linear forms with
coalescing Brownian motions. The comparison can retain a
partition into intervals in the one-variable case. It also
applies to two samples sharing the same modulus.

[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/evidence/_index|evidence/]]: Check the projection of a class discrepancy onto binary
residues, the residual square by primitive frequencies,
and the affine identity after removing a prefix.

[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/products|products]]: Keep the starting integers fixed and sample the multipliers
from two octaves of integers or primes. Control independent
weights and an interval chosen by the first factor. Partial
summation gives the signed bound and the square profiles.

[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/sieve|sieve]]: Bound prime counts on short segments and the number of
prime fractions in a short arc. Smoothing a uniform prime or
a product of two factors gives a bounded second moment on the
corresponding integer interval. Either factor may be prime.

***

**For most moduli, harmonic discrepancies have a law given
by an independent sequence of marks and the position of the
residue in its interval. This also holds on prime moduli.**

## Statement

On positive integers use
$$
 T(2x)=x,\quad T(2x+1)=3x+2,\quad
 J_h(x)=\sum_{0\le t<h}1_{\{T^t x\ {\rm odd}\}},\quad
 \gamma=1-\tfrac12\log_2 3 .
$$
Fix bounded real $f$ with $|f(x)-f(Tx)|=O(1/x)$.
Its law on uniform integers through $Y$ has a weak limit
$\mu$ as $Y\to\infty$, called its natural law. Write $b,V$
for its mean and variance. The following series converge
in increasing order, for every positive integer $Q$ and
$1\le i\le Q$.
$$
       \sum_{x\ge1}\frac{f(x)-b}{x},\qquad
 L_Q(i)=\sum_{x>Q}\frac{f(x)}x
                       \left(Q1_{\{x\equiv i\bmod Q\}}-1\right).
$$
For a fixed finite set $F$ write $\Lambda(x)$ for its
first site visited by the path from $x$, including time
zero, or the component of $x$ on a miss, with distinct
labels for these alternatives. Components are defined by
meeting at possibly unequal dates. These labels have a
natural law in total variation.

Let $M\to\infty$. Draw $q$ uniformly from all integers
in $[M,2M)$ or from all primes there. Given $q$ draw $r$
uniformly in $0,\ldots,q-1$. All prescriptions are made
before these draws and may vary with the scales. Write
$D=M^{o(1)}$ for positive integers with $\ln D=o(\ln M)$.

### One prescribed class

Prescribe $D=M^{o(1)}$, $1\le a\le D$ integral and set
$$
                 Q=Dq,\qquad I=a+Dr .
$$
Use a uniform real $t\in[0,1]$ and independent draws $Z_j$
from $\mu$, $j\ge0$, independent also of $t$. Put
$$
 c(t)=\sum_{j\ge1}\left(\frac1{j+t}-\ln(1+1/j)\right),\qquad
 L(t)=b\,c(t)+\sum_{j\ge1}\frac{Z_j-b}{j+t}.
$$
The random series converges in each finite $p$-norm,
$p\ge1$. Use Wasserstein distance $W_p$ with the usual
Euclidean metric, the infimum of the $p$-norm of the
distance in a coupling. For fixed such $p$ and integer
$k\ge0$,
$$
 \mathbb E_q W_p^p\left(
   \mathcal L_r\big(r/q,(f(I+jQ))_{0\le j\le k}, L_Q(I)\big),
   \mathcal L\big(t,(Z_j)_{0\le j\le k}, L(t)\big)
                         \right)\longrightarrow0 .              \tag{1}
$$
One may use $I/Q$ for $r/q$. In particular with $D=a=1$
the representative is uniform on $1,\ldots,q$.

Below $o_1(1)$ means a quantity whose expected absolute
value over $q$ tends to zero. For fixed $j\ge0$,
$$
 \begin{aligned}
 \mathbb E_r L_Q(I)&=o_1(1),\\
 \mathbb E_r L_Q(I)^2&=V+b^2\int_0^1c(t)^2\,dt+o_1(1),\\
 \mathbb E_r L_Q(I)(f(I+jQ)-b)&=
 \begin{cases}
  o_1(1)&j=0,\\
  V\ln(1+1/j)+o_1(1)&j\ge1 .
 \end{cases}
 \end{aligned}
$$
For fixed $L\ge4$ let $H_{q,a}(L,r)$ be the series defining
$L_Q(I)$ restricted to $x>DLM$. With $u=LM/q$ put
$$
 C_u(t)=c(t)+\ln u-\sum_{1\le j\le u-t}\frac1{j+t}.
$$
Then $\sup_t |C_u(t)|\ll1/u$ and
$$
 \mathbb E_r H_{q,a}(L,r)^2
       = V/u+b^2\int_0^1 C_u(t)^2\,dt+o_1(1).
$$

### Several prescribed classes

**Assume the finite-place rational Subspace Theorem at
infinity, two and three for this and the following clauses.**
Take any fixed finite list of pairs $(D_i,a_i)$ as in (1)
using the same $q,r$. Write
$$
 D_i=2^{h_i}3^{k_i}c_i,\qquad (c_i,6)=1,\qquad
                e_i=k_i+J_{h_i}(a_i).
$$
Define a comparison law $\nu_X$ at scale $X>1$ as follows.
Within each group of identical $c_i$ run standard
coalescing Brownian motions from
$$
                    2\sqrt{\gamma/\log_2 X}\,e_i .
$$
Motions in a group evolve independently until contact
and move together afterwards. Use independent systems
in different groups. Assign each resulting cluster at
time one an independent draw from $\mu$, shared by its
members. For labels use the same rule drawing from their
natural law.

Equation (1) holds jointly for the whole list using common
$t$ and independent repetitions of $\nu_M$ for the vectors
$(Z_{i,j})_i$ at each $j\ge0$. In particular take two rows
and let $Y_q(r)=L_{Q_1}(I_1)-L_{Q_2}(I_2)$,
$Q_i=D_iq$, $I_i=a_i+D_i r$. Write
$$
 \rho_M=
 \begin{cases}
  1 & c_1\ne c_2,\\
  \operatorname{erf}(|e_1-e_2|\sqrt{\gamma/\log_2 M})
            & c_1=c_2 ,
 \end{cases}
 \quad
 \operatorname{erf}(z)=\frac2{\sqrt\pi}\int_0^z e^{-v^2}\,dv .
$$
Then
$$
                 \mathbb E_r Y_q(r)^2=2V\rho_M+o_1(1).          \tag{2}
$$
If $V>0$ and $\liminf\rho_M>0$, for any $\epsilon_M\downarrow0$,
$$
 \mathbb E_q\sup_{y\in\mathbb R}
      \Pr_r\big(|Y_q(r)-y|\le\epsilon_M\big)\longrightarrow0 .
$$

### Exact representatives

Continue under the same arithmetic hypothesis. For prescribed
positive integers $D,a$ with $D+a=M^{o(1)}$ we have
$$
               \mathbb E_q |L_{Dq}(a)|^p=o((\ln M)^p).           \tag{3}
$$
For $D=1$ one may take the maximum over $1\le a\le2^l$
inside the expectation whenever $0\le l=o(\sqrt{\ln M})$.
Here $a$ itself is used, with no random multiple of $D$.
Eventually $a\le Dq$ even when $a>D$.

In fact take $W\to\infty$ independently of $M$, $X=MW$.
Sample $j$ independently and uniformly from all integers
or all primes of $[W,2W)$, with either choice for $q$.
Take a fixed finite list of positive $D_i,a_i$ with
$D_i+a_i=X^{o(1)}$. Use $\nu_X$ as above with the completed
labels for any fixed $F$. Then
$$
 \mathbb E_{q,j} u_q v_j 1_{\{j\in B_q\}}
 \left[\Phi\big((\Lambda(a_i+D_iqj))_i\big)
                          -\mathbb E_{\nu_X}\Phi\right]=o(1)     \tag{4}
$$
uniformly for complex tests $\Phi$ and separate weights
$u_q,v_j$ of modulus at most one, and intervals $B_q$
chosen by $q$. Normalize by the full sample sizes.
In particular the conditional law of the label tuple
over $j$ has expected total variation distance from
$\nu_X$ tending to zero over $q$. In (4) one may instead
use $f$ and any fixed continuous test on a compact box
containing the value tuples, drawing from $\mu$ on the
clusters. In particular at two starts
$$
 \mathbb E_j (f(a_1+D_1qj)-f(a_2+D_2qj))^2
                      =2V\rho_X+o_1(1)
$$
with $\rho_X$ as in (2) at $X=MW$. The conditional label
and square estimates persist if the two samples are
restricted separately to any subsets occupying fractions
bounded away from zero in their respective families.

For positive integers $D,a,a'$ with $D+a+a'=M^{o(1)}$, put
$$
 \begin{aligned}
 h&=v_2(D),\quad \Delta=|J_h(a)-J_h(a')|,\\
 R_M(s)&=2V\operatorname{erf}
     \left(\Delta\sqrt{\frac{\gamma}{(1+s)\log_2 M}}\right),\\
 A_j(q)&=(f(a+Dqj)-f(a'+Dqj))^2 .
 \end{aligned}
$$
For every fixed $\lambda>0$,
$$
 \begin{aligned}
 \frac1{\ln M}\sum_{1\le j\le M^\lambda}\frac{A_j(q)}j
    &=\int_0^\lambda R_M(s)\,ds+o_1(1),\\
 \frac1{\ln M}\sum_{\substack{j\le M^\lambda\\j\ \rm prime}}
               \frac{\ln j}j A_j(q)
    &=\int_0^\lambda R_M(s)\,ds+o_1(1),\\
 \frac1{\ln\ln M}\sum_{\substack{j\le M^\lambda\\j\ \rm prime}}
               \frac{A_j(q)}j
    &=R_M(0)+o_1(1).
 \end{aligned}                                                   \tag{5}
$$

## What it says

At the least positive representative $i$ consider the
centered table
$$
 U_Q(i)=\sum_{x\ge1}\frac{f(x)}x
                    \big(1_{\{x\equiv i\bmod Q\}}-1/Q\big).
$$
Then $Q(U_Q(i)-f(i)/i)+\sum_{x\le Q}f(x)/x=L_Q(i)$.
Thus (1) gives the fluctuations after both the first
term and the common harmonic sum are accounted for.
It applies even if only a vanishing fraction of the
residues and moduli are sampled.

For (2) and (5) use $D=2^h$, $a=m$ any fixed positive
integer, $a'=1$, with $h=o(\log_2 M)$ and
$h/\sqrt{\log_2 M}\to\infty$. Take $V>0$. One example is
the indicator of ever visiting five. If $m$ reaches one
then all four square statistics in (2) and (5) tend to zero in
first mean. Otherwise the limit in (2) and the last limit
in (5) are $2V$, and both integral limits are $2V\lambda$.
This includes paths entering another cycle and paths
escaping arbitrarily slowly. The unweighted square over
$j$ in (4) has the same alternatives as (2) when $W=M$.
For the visitor indicator it is exactly the fraction of
different answers at $m+2^h qj$ and $1+2^h qj$. Both
factors may be prime, with the separate restrictions above.

## What it does not give

The average over $q$ allows exceptional moduli. In
particular the law does not settle the fluctuations
along powers of three. Equation (3) gives no bounded-scale
law at a fixed integer. The alternative for $m$ gives
no error rate that would decide it by a finite test,
and does not establish the existence of a miss.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_index|L14139]]
redraws a second integer in a class sampled by size in
one finite interval.
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
treats fixed polynomial arguments at one uniform integer.
The bilinear estimate in
[[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_index|L14379]]
uses one prime and normalizes by the size of the full
progression. The sums in
[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]]
sample ternary offset densities.

Here (1) controls an infinite weighted sum, keeping the
conditional law for each modulus before averaging the
error. Equation (4) normalizes by the actual number of
pairs on the chosen two scales even for two prime factors
and allows moving affine arguments. This gives (5) at the
prescribed integers.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library searches covered harmonic
sampling, series, residues and discrepancies, prime moduli,
Wasserstein distance, redrawn classes, prime products,
bilinear sums, moving affine marks and coalescing rows.
The comparison is confined to those records. There was
no outside literature search.

## Standing

Proved, tier 0. A working argument by a writer (Astra)
gave the harmonic law for uniform representatives.
A second writer (Astra) read that argument and gave the
class restriction, the binary projection, the prescribed
starts and the product argument. A reader (Astra)
independent of both writers and the card's author read
both texts and checked the proofs here, including the
prime bounds, the varying slopes and the two-copy argument.
The author (Astra) derived (1)–(5) from the inputs below,
using the cube estimate for one class and proving the
comparison on boxes for the joint assertion. The original
argument for finite lists via a separate translate law
is not used. The cited inputs were read for the indicated
estimates and are taken as given. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the hit and component densities.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
at step one controls small odd moduli.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at zero gap removes subpower shifts, and at moving gap
joins nearby rows in the affine comparison.
[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_index|L14164]]
supplies the real interval cube estimate in its proof
at every fixed order at least two.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives the positive variance example. The first law and the
example require no Subspace Theorem.

For the joint law and exact representatives,
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
erases powers of three for fixed lists of affine inputs.
We use the Fourier construction of
[[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_index|L14379]] §3 from the
rounded mark lemmas in the proof of
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]
for (4). The arithmetic input in these two arguments is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]],
also given by
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]].
The field is $\mathbb Q$, the places are $\infty,2,3$ and
the dimension and independent forms at each place are
fixed at each accuracy. Both library statements are
checked against print. Their proofs are imported.

All claim inputs are used at tier 0. The
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/affine_labels|affine proof]] also uses the
shift and normal average estimates in
`paper/parts/p02_two_starts/several_tracks.tex`
and the martingale limit, stopping and Brownian lemmas
in `paper/parts/p07_machinery/probability_and_analysis.tex`.
The [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/products|product proof]] uses the rounded
mark and expansion estimates in
`paper/parts/p02_two_starts/erased_digits.tex`
and the finite deadline for a whole interval in
`paper/parts/p02_two_starts/short_intervals.tex`.
The proof pages give the applications and parameter ranges.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_proof|main proof]] check the class step
after the binary prefix, the projection of the entire sum
before taking block norms, and the lifting of the circle
cubes. In the joint argument check the distinct forms for
two samples at one modulus. For (4) check the smoothing
costs under both prime normalizations and keep the shorter
smoothing exponent fixed while choosing the longer length.
The [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/evidence/_index|finite checks]] cover exact
identities used in the projection and prefix arguments.

## Roadmap

The joint law and the prescribed-start estimates above
use an arithmetic input. A law at each prescribed modulus
would require control of the tail there.
