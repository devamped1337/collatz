---
name: theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits
desc: |
  Centered digits in base 4/3 give an upper bound for the
  coalescence length. The rational Subspace Theorem gives a
  reverse bound up to a subpower and a sharp height exponent
  of 1/4 for rational translations. An elementary argument
  gives every exponent below 0.17365 and a lower bound in
  probability. The optimal integer exponent remains open.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, finite-place rational Subspace Theorem on p. 741"
id: L15407
statement: |
  For T(2x)=x, T(2x+1)=3x+2 on Z_2, x Haar, J_t counting odd
  inputs before t, put D_t=J_t(x+q)-J_t(x) and N_* the total
  moves from D_t=0 to nonzero D_(t+1). L(q)=lim E|D_t|=E N_*
  is finite exactly for q in Z[1/3]. Take such q nonzero.
  Use binary logs and h the log of the larger absolute numerator
  and positive denominator in lowest terms. Put b0=2-log 3,
  delta=1/(2 log(21/4)), p=1/(2(1-delta)), a=(1/2-b0+p b0)/2.
  For 0<beta<a, L(q)>>_beta (1+h)^beta. The expected number of
  waits of length >=w at tied counts before a departure is
  O_beta(w^(-beta)L(q)) for w>=1, one wait per departure.
  For 0<beta<delta/2 there is eta>0 with
  Pr(N_*<h^beta)<<_beta h^(-eta) for h>=2.
  Take u_i=4^(-i)[3^i q] mod 4^i with the residue in
  [-4^i/2,4^i/2) taken before division. For i>=0 put
  c_i=4u_(i+1)-3u_i, S(q)={i:c_i!=0}. These are integral digits
  of magnitude <=3, q=sum_i c_i(4/3)^i/3 and 1+max S(q)
  is comparable to 1+h. For Y>=2 let H_Y be the least total
  cost of integer intervals [u,v], u>=0, covering S(q) up to Y
  at cost sqrt(v-u+1+sqrt(v+1)) each. H is the full cost.
  L(q)<<H, H_Y>=sqrt(#(S(q) up to Y)), L((4/3)^j)<<(1+j)^(1/4)
  for integers j>=0. For integer q at large h let E_q be the
  indices i>=0 where q(3/4)^i is at least 1/8 from Z. If m
  intervals of length sqrt h cover E_q then L(q)<<m h^(1/4).
  Fix 0<c<1<C, 0<beta<delta/2. If E_q in [ch,Ch] contains n>=1
  indices spaced by >=ch/n then L(q)>>_{c,C,beta} min(n h^beta,sqrt h).
  Assume the finite-place rational Subspace Theorem for the rest.
  Uniformly H_Y<=U(Y)L(q), H<=U(2+h)L(q), U(V)=V^o(1), hence
  L(q)>>_epsilon(1+h)^(1/4-epsilon) for all epsilon>0.
  For fixed distinct odd primes p_1,...,p_k, k>=1, write
  q_e=q prod p_i^e_i. For integer M>=2 the sum of L(q_e)^(-2k)
  over 0<=e_i<M and the sum of L(2^r)^(-2) over 0<=r<M are
  each <=U(M). For 0<alpha<1/2 the count with length <=M^alpha
  in this cube is <=M^(2k alpha+o(1)), sharp in the power at q=1.
  Among those r the count is M^(2 alpha+o(1)). If p_1=3 then
  the count of distinct +/-2^n 3^b prod_{i>1} p_i^e_i with
  n,e_i>=0, b integral, and L<=X is X^(2k+4+o(1)). Exponents
  are integers throughout.
  Alternatively all arithmetic conclusions hold with
  U(V)<<E(V)^O(1), E(V)=exp(t ln ln t/ln t),
  t=ln(V+exp(exp(e))), assuming just the following for each
  prime list used, including three alone. For M consecutive
  integer exponents per prime with all q_e in Z[1/3] and finite
  interval I in [0,infinity) meeting every S(q_e), enlarge I
  by 10M sum log p_i each way to I^+. Assume the sum of
  #(S(q_e) intersect I^+)^(-k) over that cube is <<E(M)^O(1)
  uniformly with constants depending only on the primes.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15406]
created: 2026-12-26T08:18:26Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_proof|_proof]]: Group centered digits into intervals for an upper bound.
Force activity near each large mark by varying the exponent
of three. A cover selected by departure mass gives the reverse
bound and reciprocal moments along prime directions.

[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/active_windows|active_windows]]: Compare the active dates produced by different odd counts
after a wait. Refining interval covers gives a power lower
bound in probability. An area bound for disjoint triangles
improves the power for the mean.

[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/digit_packing|digit_packing]]: At fixed dimension, earliest and latest bases account for
every nonzero prefix. Comparing two digit rows then bounds
the sum of inverse support sizes in an exponent cube.

[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/evidence/_index|evidence/]]: Check signed centered residues, isolated marks at late
positions, and both endpoints of each interval cost inequality
by exact rational arithmetic.

***

**A cover of the nonzero digits of a translation in base $4/3$
estimates its coalescence distance up to a subpower of its
logarithmic height under the rational Subspace Theorem.**

## Statement

For $T(2x)=x,\ T(2x+1)=3x+2$ on $\mathbb Z_2$, let $J_t$
count odd inputs before $t$. For Haar $x$ and a translation $q$
write
$$
 D_t=J_t(x+q)-J_t(x),\quad
 N_*=\#\{t\ge0:D_t=0,\ D_{t+1}\ne0\},\quad
 L(q)=\lim_t\mathbb E|D_t|=\mathbb E N_* .
$$
The limit is finite exactly on $\mathbb Z[1/3]$. Below take
$0\ne q\in\mathbb Z[1/3]$. Write $h=h(q)$ for the binary
logarithm of the larger of its absolute numerator and positive
denominator in lowest terms. Use binary logarithms except for
$\ln$.

### Elementary bounds

Put
$$
 b_0=2-\log 3,\quad\delta=\frac1{2\log(21/4)},\quad
 p=\frac1{2(1-\delta)},\qquad
 \alpha_*=\frac{1/2-b_0+pb_0}{2}=0.1736565... .
$$
For every $0<\beta<\alpha_*$,
$$
 L(q)\gg_\beta(1+h)^\beta .
$$
The expected number of waits lasting at least $w$ steps is
$O_\beta(w^{-\beta}L(q))$ for $w\ge1$. A wait begins at the
initial tie or the next return to equal counts, and ends just
before a departure. Omit the final absorbed tie. For each
$0<\beta<\delta/2=0.1045011...$ there is $\eta>0$ with
$$
 \Pr(N_*<h^\beta)\ll_\beta h^{-\eta}\quad(h\ge2).
$$

Define
$$
 u_i(q)=4^{-i}[3^iq]^\pm_{4^i},\qquad
 c_i(q)=4u_{i+1}(q)-3u_i(q),\qquad
 S(q)=\{i\ge0:c_i(q)\ne0\}.
$$
Use the inverse of the odd denominator and the representative
in $[-4^i/2,4^i/2)$. The digits are integers of magnitude at
most three,
$$
 q=\tfrac13\sum_i c_i(q)(4/3)^i,\qquad
 1+\max S(q)\asymp1+h .
$$
For $Y\ge2$ let $\mathcal H_Y(q)$ be the least total cost of
covering $S(q)\cap[0,Y]$ by nonnegative integer intervals,
charging $[u,v]$ the amount $\sqrt{v-u+1+\sqrt{v+1}}$.
Write $\mathcal H$ for the full cost. Then
$$
 L(q)\ll\mathcal H(q),\qquad
 \sqrt{\#(S(q)\cap[0,Y])}\le\mathcal H_Y(q).
$$
For $q=(4/3)^j$ with integer $j\ge0$, $L(q)\ll(1+j)^{1/4}$.

Under the finite-place rational Subspace Theorem,
[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_index|L15786]]
gives the limiting constant for $(4/3)^j$. Among
translations in successive unit height intervals it
identifies the optimal square-root correction to the
exponent of three in the reduced denominator.

For an integer $k$ of large height $h=\log|k|$, set
$$
 E_k=\{i\ge0:\|k(3/4)^i\|_{\mathbb R/\mathbb Z}\ge1/8\}.
$$
If $m$ intervals of length $\sqrt h$ cover $E_k$, then
$L(k)\ll m h^{1/4}$. Fix $0<c<1<C$ and $0<\beta<\delta/2$.
If $E_k\cap[ch,Ch]$ contains $n\ge1$ indices with pairwise
separation at least $ch/n$, then
$$
 L(k)\gg_{\beta,c,C}\min(nh^\beta,\sqrt h).
$$

### Arithmetic bounds

Assume the finite-place rational Subspace Theorem. Uniformly,
$$
 \mathcal H_Y(q)\le Y^{o(1)}L(q),\qquad
 \mathcal H(q)\le(2+h)^{o(1)}L(q),\qquad
 L(q)\gg_\epsilon(1+h)^{1/4-\epsilon}\quad(\epsilon>0).
 \tag{1}
$$
For fixed distinct odd primes $p_1,\ldots,p_k$ with $k\ge1$,
write $q_e=q\prod_i p_i^{e_i}$. For integers $M\ge2$,
$$
 \sum_{0\le e_1,\ldots,e_k<M}L(q_e)^{-2k}\le M^{o(1)},
 \qquad \sum_{0\le r<M}L(2^r)^{-2}\le M^{o(1)} .
 \tag{2}
$$
For fixed $0<\alpha<1/2$, at most $M^{2k\alpha+o(1)}$ members
of the cube have $L(q_e)\le M^\alpha$, with matching power
at $q=1$. For $0\le r<M$ the count with $L(2^r)\le M^\alpha$
is $M^{2\alpha+o(1)}$. If $p_1=3$, as $X\to\infty$,
$$
 \#\left\{q=\pm2^n3^b\prod_{i=2}^k p_i^{e_i}:
          n,e_i\ge0,\ b\in\mathbb Z,\ L(q)\le X\right\}
     =X^{2k+4+o(1)}
$$
for integer exponents.

An alternative, quantitative hypothesis is the following local
packing bound. For each prime list used, including three alone,
take a cube of $M$ consecutive integer exponents in each direction,
allowing negative exponents if every $q_e\in\mathbb Z[1/3]$.
Suppose a finite interval $I\subset[0,\infty)$ meets every
$S(q_e)$. Enlarge it by $10M\sum_i\log p_i$ at each end to
obtain $I^+$. Assume uniformly
$$
 \sum_e\#(S(q_e)\cap I^+)^{-k}\ll E(M)^{O(1)},\qquad
 E(M)=\exp\left(\frac{t\ln\ln t}{\ln t}\right),\qquad
 t=\ln(M+\exp(\exp(e))).
 \tag{3}
$$
Here $e$ in the constant is Euler's number. Constants may depend
on the fixed primes. Under (3) alone the arithmetic conclusions
hold with each subpower loss $V^{o(1)}$ in (1)–(2) replaced by
$O(E(V)^{O(1)})$ for $V=Y,2+h,M$ respectively.

## What it says

A short interval of late digits can cost much less than the
square root of its final index. The initial common steps leave
a binomially varying exponent of three. Its typical deviation
has square-root size, and the distance bound takes another
square root. Conversely, each large digit forces activity near
twice its index. An interval selected by the mass of departures
pays for that digit and any nearby digits.

[[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_index|L15785]]
reaches the quarter power at a finite deadline under the
same Subspace Theorem premise. It also bounds the additional
cost when the log numerator differs from twice the exponent
of the denominator by much more than the square root of
the height.

The rational examples show that the exponent $1/4$ cannot be
raised uniformly. The reciprocal sums allow exceptional
translations, but bound how many can occur along prime powers
and powers of two.

## What it does not give

The optimal lower exponent for integer shifts is unresolved.
The spacing test would give square-root order for sufficiently
many well-separated indices. No such uniform supply is proved.
The qualitative proof gives no effective threshold. The explicit
loss requires (3), which is taken as a hypothesis.

## What was on file and what is new

L14665 averages the shift constant after halving an integer
shift. L14666 bounds a set of exceptional shifts and L14667
gives the typical size. L14682 extends the metric and the
one-step relations to rational translations. L14694 and L14695
study carries in other digit expansions. L15406 proves finite
balls and the sharp volume and extremal rates, with a weaker
elementary pointwise power in its proof. Here the weighted
interval argument improves that power and gives a probability
estimate. The centered digit cost, its converse, and the counts
in multiplicative families give information at individual
translations and in sparse sets.

**The search behind "new".** On 2026-12-26 the ledger, theory
and research pages, and library were searched for coalescence
length and distance, finite balls, rational digits, base $4/3$,
digit packing, $4u_{i+1}$, $3x_i-4x_{i+1}$, holds at a tie,
long waits, powers of two, infinite distance, and early and late
bases. Related shift and carry cards were read for comparison.
No outside literature search was made.

## Standing

Author-recorded, tier 0. The interval refinement, triangle
estimate, digit formula, and arithmetic reductions came from
working arguments by Astra. A separate Astra reader read those
texts independently of the writer and the card's author, and
checked the outline including the fixed-dimensional substitution.
The card's author, Astra in a separate context, derived the
arguments here, including that substitution, the count of long
waits by disjoint intervals, and the powers-of-two corollary
suggested by the reader. The last two deductions and the final
transcription are the author's responsibility. These roles
use the same model family. No independent verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
supplies the metric and the pair estimates, departure identity,
uniform excursion tail, height obstruction to early agreement,
and binomial restart of its proof, Sections 1–3. These statements
were used as given. For the qualitative arithmetic bounds we
assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier on page 741, held at claims
checked with the proof imported. At fixed dimension at least
two we use infinity, two, and the finitely many odd primes in
the moduli, with fixed rational bases and a positive exponent
in the [packing proof](digit_packing.md). The library statement
was read and the theorem itself was not derived. The explicit
estimate (3) is an alternative hypothesis. It is not inferred
from the fixed-dimensional result.

## How to verify

Check the [digit and cover proof](_proof.md), especially the
disjoint count events at each date and the final selection by
departure mass. In [digit packing](digit_packing.md) check that
each nonzero prefix contributes a rank and the dimension stays
fixed until after the limit in $M$. For the
[elementary estimates](active_windows.md) check both endpoints
of a group, the area integral, and the truncation of the observed
excursions. Run the
[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/evidence/_index|finite checks]]
for the exact digit and cover identities.

## Roadmap

Decide whether the exponent $1/4$ can be raised for every
integer shift. Determine whether $L(2^r)$ has square-root
order for each large $r$.
