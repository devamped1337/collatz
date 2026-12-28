---
name: theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows
desc: |
  Among targets near minus one in their low ternary digits,
  exponentially large inverse rows at the central odd count
  can have an excess of even starts. A reflected tree gives
  the limiting row law under the rational Subspace Theorem.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L15665
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positives. For even B tending
  to infinity take r=B/2, fixed 0<delta<1/4, l=floor(delta B),
  N=B-l, q=r-l, p=(1/2-delta)/(1-delta) and alpha=1-p.
  For v in Z_3 take any positive target y=-1+3^l 2^(-l)v
  mod 3^r. Let S_B(v) count positive x with T^B x=y and
  exactly r odd departures. E_B(v) counts its even starts.
  These counts depend only on v mod 3^q. Put b_B=binom(N,q)/3^q.
  For U even halving and U(a)=(3a-1)/2 on odds, let V_h consist
  of odd positive a first reaching one with h even departures,
  allowing time zero. Put A=sum_h alpha^h #V_h. The means of
  (S_B,E_B)/b_B over all v mod 3^q tend to (A,alpha A), with
  1<=A<infinity. For each 0<epsilon<alpha-1/2, at least
  3^q 2^(-o(B)) residues have S_B>=epsilon b_B/4 and
  E_B>=(alpha-epsilon)S_B. Here b_B/(2^B 3^(-r)) grows
  exponentially in B.
  Assume additionally the rational Subspace Theorem at infinity,
  two and three. Let f_p be the density relative to Haar probability
  on Z_3 of sum_(i>=1) 3^(i-1) 2^(-H_i), H_i sums of independent
  positive gaps with Pr(g=t)=p alpha^(t-1). At common Haar v,
  (S_B,E_B)/b_B tends almost everywhere and in L^2 to (F,alpha F)
  where F(v)=sum_h alpha^h sum_(a in V_h) f_p(2^h v-a) is finite
  and positive almost everywhere. For fixed 0<eta<1, almost
  everywhere the first floor(B^(1-eta)) departure bits from a
  uniform start in the row have total variation distance o(1)
  from independent Bernoulli(p) bits. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L14046, L14451, L14506, L15033, L15052, L15054]
created: 2026-12-26T23:00:27Z
updated: 2026-12-26T23:12:45Z
---

# theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/_proof|_proof]]: The last prescribed odds give a reflected first visit
padded at one. Sum the remaining exact rows over these
suffixes. Two different second moment estimates handle
fixed excess and the tail of the sum.

[[theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/evidence/_index|evidence/]]: Compare single-step inversion at every target lift with
reflected first visits and prefix tables. Also compare
both totals with the corresponding binomial sums.

***

**At an exact odd count of half the duration, many targets
have exponentially more inverse starts than the mean over all
targets and a fixed excess of even starts.**

## Statement

On positive integers take $T(2x)=x$, $T(2x+1)=3x+2$ and
let $J_B$ count odd departures before time $B$.
For even $B\to\infty$ and fixed $0<\delta<1/4$ put
$$
 \begin{aligned}
 r&=B/2,\qquad \ell=\lfloor\delta B\rfloor,\qquad
 N=B-\ell,\qquad q=r-\ell,\\
 p&=\frac{1/2-\delta}{1-\delta},\qquad \alpha=1-p,\qquad
 b_B=\binom Nq 3^{-q}.
 \end{aligned}
$$
Let $v$ have Haar probability on the ternary integers
$\mathbb Z_3$. Take any positive integer $y$ satisfying
$$
                   y\equiv-1+3^\ell 2^{-\ell}v\bmod 3^r .
$$
This gives the uniform law on the $3^q$ lifts of $-1\bmod3^\ell$
to residues modulo $3^r$. Put
$$
 \begin{aligned}
 \mathcal X_B(y)&=\{x\ge1:T^B x=y,\ J_B(x)=r\},\\
 S_B(v)&=\#\mathcal X_B(y),\qquad
 E_B(v)=\#\{x\in\mathcal X_B(y):2\mid x\}.
 \end{aligned}
$$
The counts and the parity words depend only on $v\bmod3^q$.

For the reflected map $U$ halve even integers and send odd $a$
to $(3a-1)/2$. Let $V_h$ be the positive odd starts whose
first visit to one has exactly $h$ even departures. Include one
at time zero. Define $A=\sum_{h\ge0}\alpha^h\#V_h$.

**Averages and exceptional lifts.** We have $1\le A<\infty$ and
$$
              b_B^{-1}\mathbb E(S_B,E_B)\to(A,\alpha A).
                                                                    \tag{1}
$$
For every $0<\epsilon<\alpha-1/2$, at least $3^q2^{-o(B)}$
distinct lifts satisfy
$$
             S_B\ge\epsilon b_B/4,\qquad
             E_B\ge(\alpha-\epsilon)S_B .                      \tag{2}
$$
The ratio $b_B/(2^B3^{-r})$ grows exponentially in $B$.

**Law on the lifts.** For the remaining assertions assume the
rational Subspace Theorem at infinity, two and three. Let $f_p$
be the density with respect to Haar probability on $\mathbb Z_3$
of $\sum_{i\ge1}3^{i-1}2^{-H_i}$, where $H_i$ are partial sums
of independent gaps of probabilities $p\alpha^{t-1}$ at $t\ge1$.
Set
$$
          F(v)=\sum_{h\ge0}\alpha^h
                    \sum_{a\in V_h} f_p(2^h v-a).
$$
Then $0<F<\infty$ almost everywhere. Using the same $v$ for
all $B$, almost everywhere and in $L^2$,
$$
                   (S_B,E_B)/b_B\to(F,\alpha F).              \tag{3}
$$
For fixed $0<\eta<1$ let $m=\lfloor B^{1-\eta}\rfloor$.
At almost every $v$, for a uniform $x\in\mathcal X_B(y)$
the first $m$ departure parities have total variation distance
$o(1)$ from $m$ independent Bernoulli bits of parameter $p$.

## What it says

Here $1/3<p<1/2$. Thus $\alpha>1/2$, and at the lifts in (2)
at least $(2\alpha-2\epsilon-1)S_B$ even starts lack their
neighbor in the row in each specified direction. Each odd
start can serve as a neighbor of at most one even start in
that direction.

For every integer $n>0$ prime to three, each lift is the
target class of $2^j n$ for one class of dates modulo
$2\cdot3^{r-1}$. Indeed two generates the units, since
cubing inductively gives $v_3(4^{3^i}-1)=i+1$. Thus the
conclusion applies on every such power ray. The mean over
all target residues is $\binom Br3^{-r}$ by counting words.

With the added hypothesis, outside a vanishing fraction of
the selected lifts the even fraction tends to $\alpha$ and
$\log_2 S_B=\log_2 b_B+o(B)$ by (3). This statement concerns
lifts inside a class of vanishing Haar probability.

## What it does not give

Failure to meet at the specified date and count does not
exclude a later meeting. These estimates do not give a
limit for any prescribed ordinary target. They do not assert
that every positive integer reaches one.

## What was on file and what is new

[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903]]
uses positive targets congruent to minus one for a weighted
law on all gap totals. The reflected series in
[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|L15547]]
uses the same sets $V_h$ for pointwise limits on a dyadic ray.
Here we keep both the duration and odd count exact and leave
$q$ ternary digits free. The result of
[[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_index|L15054]]
concerns almost every fixed root. We use it at the roots
remaining after stripping the suffix known from the low digits.
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
has a restriction on logarithmic target size in its fixed-count
estimate. The present target classes may require exponential size.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library and pending changes were checked for
exceptional lifts, ternary classes, the negative fixed point,
reflected predecessors, inverse rows, even bias, first-bit
laws, fixed excess and prescribed odd counts. This comparison
does not establish outside priority.

## Standing

Recorded at tier 0. An Astra writer's working argument gave
one large lift with a surplus of even starts for small $\delta$.
A separate Astra reader, independent of the writer and the
card author, read that argument, suggested keeping multiple
lifts and checked the common-parameter construction for small
$\delta$ in first norm. The Astra card author read the working
text and derived the results here, including the full range
$0<\delta<1/4$, the second norm and the initial parity law.
The inputs below are used at tier 0 without rederiving their
proofs. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_index|L14451 (1)]]
bounds the number of suffixes at each excess.
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
gives the fixed-count second moment exponent for (2).
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]]
bounds the second moment for fair gaps in the tail of (3).
[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506 (3)]]
gives the biased density and its positivity on units.
[[theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_index|L15033]]
gives smoothness in second norm below bias one half.
[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
gives the normalized size with a square integrable error bound,
and [[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_index|L15054 (2)]]
gives the initial parity law at each remaining root.
These last four inputs use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three in fixed dimension. The library
checked the theorem statement against the printed page.
We use it only for (3) and the initial parity law.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/_proof|proof]] check the padding at the
reflected fixed point, the split at $3\delta B/4$ and the
normalization of the conditional probabilities. The
[[theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/evidence/_index|finite checks]] compare exact
inverse rows to the sums over the reflected tree.

## Roadmap

At $\delta=1/4$ the coefficient $\alpha$ reaches $2/3$.
The exponential upper bound on the numbers $\#V_h$ then
ceases to give summable domination.
