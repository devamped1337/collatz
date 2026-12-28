---
name: theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates
desc: |
  For arbitrary translations at a common time, a fair
  binary word predicts polynomial comparisons of arrival
  dates and the first integers. With small pair valuations
  and delay spread, a second experiment preserves products
  of separate exact-date tests.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, finite-place rational Subspace Theorem on p. 741"
  - "Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques (1996), Theorem 3"
id: L15795
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, two, and three. For (b) also assume Bugeaud
  and Laurent, Theorem 3, through L15794, proof (8).
  Use T(2y)=y, T(2y+1)=3y+2 by parity at two. Start from
  the positive representative of z mod 3^n divided by 3^n.
  Let C_n(z) be the time to the first integer W_n(z),
  allowing time zero. Write Z_n(t,b)=(t+C_n(x),W_n(x))
  with x=2^(-t)(a+b) mod 3^n. For d tending to infinity
  and fixed list length l take a uniform a mod 3^d,
  integer b_i,u_i and k>=0, A=a mod 3^k, and
  (D_i,W_i)=Z_d(u_i,b_i). Data may vary with d.
  (a) If all u_i=0 and k=O(sqrt d), use 0<=b_i<3^d.
  On one uniform U mod 2^(2d) run U+b_i/3^d for 2d steps.
  Write P_i for the odd counts. Form blocks by equality
  of final sites and counts, set D'_i=4d-2P_i, and put
  one independent first integer per block on all its rows
  as W'_i, of mass f((2w-1)/3) at positive w!=2 mod 3
  and zero elsewhere, f as in L13786. Draw uniform A'
  independently mod 3^k. For Boolean combinations E_x
  of boundedly many real polynomial inequalities of
  bounded degree in l dates, chosen separately at each x,
  sum_(x,w) |Pr(A=x,D in E_x,W=w)
                -Pr(A'=x,D' in E_x,W'=w)|=o(1).
  The actual date equality partition with A,W is within
  o(1) total variation of the blocks with A',W'. With
  probability 1-o(1) tied dates have equal W_i. The
  blocks are singletons with probability 1-o(1) if all
  pair valuations v_3(b_i-b_j) are O(sqrt d).
  (b) Instead assume k+max_(i<j) v_3(b_i-b_j)=o(sqrt d)
  (empty maximum zero) and max u_i-min u_i<=d^.56.
  Take integers s,h tending to infinity, s=o(d^.25),
  h=o(s^2), h<=k, h on the sequence from d iterating
  n -> n-floor(t/2-t^.66), t=2 floor(n/6).
  Set A_0=a mod 3^floor(h/2). Keep the actual joint
  A,D. Draw independent uniform V_i in [0,s) integral,
  independent of the data, and set
  (D'_i,W'_i)=Z_h(D_i+V_i-2h,b_i).
  For arbitrary functions v,f_i of modulus at most one,
  E v(A)(prod_i f_i(A_0,D_i,W_i)
        -prod_i f_i(A_0,D'_i,W'_i))=o(1).
  This also compares equality of countable outputs, one
  per row with the same allowed arguments. Errors are
  uniform in tests at fixed complexity in (a) and over
  all these product tests in (b).
  [map: shortcut T on rationals of odd denominator]
status: proved
tier: 0
depends_on: [L13786, L15794]
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/_proof|_proof]]: Separate count gaps at the ternary boundary. Restart
at equal times with differing depths and use independent
fluctuations on distinct blocks. For exact dates compare
two averages on a common grid before copying a group.

[[theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/evidence/_index|evidence/]]: Check phase lifts, ternary numerator transport, arrival
parity, and dependence of the counted partition on the
uniform word. Count a three-row agreement event by
local shifts and by shared signs.

***

**One fair word predicts ties and first integers for
arbitrary shifts at a common starting date.** The predicted
dates are even. For exact dates a different comparison
can keep such information as parity, with restrictions
on the shifts and on how the observations are combined.

## Statement

Use $T(2y)=y$, $T(2y+1)=3y+2$ with parity at two.
Write $r_n(z)$ for the positive representative modulo
$3^n$ divided by $3^n$, in $(0,1]$. From there let
$C_n(z)$ count steps to the first integer $W_n(z)$,
including date zero. Each odd step removes one power of
three from a nonintegral reduced denominator, and a
positive even numerator can only halve finitely often.

Take $d\to\infty$, a uniform $a\bmod 3^d$, and a fixed
number $\ell\ge1$ of rows. With integer shifts $b_i$,
signed starting dates $u_i$, and integer precision $k\ge0$,
put $A=a\bmod3^k$ and
$$
 \begin{aligned}
 Z_n(t,b)&=(t+C_n(x),W_n(x)),\quad
 x=2^{-t}(a+b)\bmod3^n,\\
 (D_i,W_i)&=Z_d(u_i,b_i).
 \end{aligned}
$$
Use modular inversion. All parameters except list size
may change. Assume the finite-place rational Subspace
Theorem and the inputs specified under Standing.

**(a) One word.** Suppose $u_i=0$ for every row and
$k=O(\sqrt d)$. Reduce all shifts to $[0,3^d)$. Take
one uniform $U\bmod2^{2d}$. From $U+b_i/3^d$ record
the site and count $P_i$ of odd departures after $2d$
steps. Form blocks by simultaneous equality of both
observations. Put $D'_i=4d-2P_i$. Draw one independent
integer per block, shared within it as $W'_i$, with law
$$
 \omega(w)=[w\not\equiv2\pmod3] f((2w-1)/3),\qquad w\ge1,
$$
using the left-continuous density of L13786. Draw
$A'\bmod3^k$ independently and uniformly.

At each residue $x$ choose a Boolean combination $E_x$
of boundedly many real polynomial inequalities of bounded
degree in $\ell$ variables. Coefficients may vary freely.
Uniformly at fixed bounds,
$$
 \sum_{x,w}\left|
 \Pr(A=x,D\in E_x,W=w)
 -\Pr(A'=x,D'\in E_x,W'=w)
 \right|=o(1).                                               \tag{1}
$$
The partition by equal $D_i$, together with $A,W$, is
within $o(1)$ in total variation of the blocks with
$A',W'$. With probability tending to one all ties have
equal first integers. If every pair of distinct indices
has $v_3(b_i-b_j)=O(\sqrt d)$, all blocks are singletons
with probability tending to one.

**(b) Exact dates in products.** Instead suppose
$$
 k+\max_{i<j}v_3(b_i-b_j)=o(\sqrt d),\qquad
 \max_i u_i-\min_i u_i\le d^{0.56}.
$$
Take the empty maximum as zero and $v_3(0)=\infty$.
Use deterministic cuts starting at $d$ and iterating
$$
 t=2\lfloor n/6\rfloor,\quad j(n)=\lfloor t/2-t^{0.66}\rfloor,
 \qquad n\longmapsto n-j(n).
$$
Take integers $s,h\to\infty$ with $s=o(d^{1/4})$,
$h=o(s^2)$, and $h$ a cut. Increase $k$ to at least $h$
if necessary. Set $A_0=a\bmod3^{\lfloor h/2\rfloor}$.

Keep the actual joint law of $(A,D)$. Draw independent
uniform integers $0\le V_i<s$ independently of those
data. Using the same low $h$ trits of $A$ in every row,
set
$$
 (D'_i,W'_i)=Z_h(D_i+V_i-2h,b_i).
$$
Here the primed observations refer to this local
experiment. Uniformly over
functions of modulus at most one, possibly changing with
$d$, we have
$$
 \mathbb E\,v(A)\left(
   \prod_i f_i(A_0,D_i,W_i)
   -\prod_i f_i(A_0,D'_i,W'_i)
 \right)=o(1).                                               \tag{2}
$$
One may also compare the event that countable outputs
of the individual rows all agree, with the same arguments
as the $f_i$, requiring any separate eligibility tests.

## What it says

The first rule permits repeated shifts and polynomial
tests of differences at moving thresholds. The second
can read an entire continuation after each first integer.
For example one can require entry by deterministic dates
$t_i$ and equality of all $T^{t_i-D_i}W_i$ then.

## What it does not give

For a nonintegral start with reduced numerator $z$, put
$\chi(1)=1,\chi(2)=-1$ modulo three. Its last numerator
at denominator three is $2W-1$. Before that step each
numerator changes by division by two modulo three. Thus
$(-1)^C=-\chi(z)\chi(2W-1)$ for elapsed duration $C$.
Even the first trit of a unit input therefore matters.
Adding independent noise to dates alone loses this relation.

Equation (2) retains the actual date vector as an input.
It gives no total variation comparison for arbitrary joint
tests of exact dates. The common weight may read $A$,
while each separate factor in (2) sees only $A_0$ and its
own record. Neither comparison forces a meeting in the
integer dynamics.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_index|L14330]]
predicts a prescribed odd return from a single odd lift.
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]]
resamples completed labels on integer translates.
L15794 compares first integers with linear date tests under
the restrictions of (b). Here (a) predicts the date
comparisons themselves and the common marks at ties.
Part (b) permits arbitrary functions on each row separately.
This comparison used the claim statements on rational
grids, retained trits, translated starts, and first
integers, and the cited cards. It concerns this corpus.

## Standing

Proved at tier 0, recorded by Plasma AI. The working
arguments are *Predicting simultaneous arrivals on every
ternary grid* and *A comparison for arbitrary observations
after the first integer*. A separate Astra reader,
independent of the source writer and the card author,
read both arguments under their stated inputs, including
the unequal-depth restart, polynomial tests at ties,
two-grid averages, and transfer to products. The source
writer's model is unspecified in the reading. The card
author (GPT-6) derived the proofs here, including the
localization to positive mass and the order of the
conditional averages. The reading does not cover this
presentation or verify the inputs. No formal or independent
tier verification is claimed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the comparison at unequal
depths and the resampling for separate bounded tests from the
working proofs at the stated inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
defines the real density in (a).
[[theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/_index|L15794]]
supplies the rotation average in (a) and the single-row
restart for tightness of the duration. For (b) we use
its retained-trit restart, aligned
clock estimate, and the group and final rotation
couplings in its proof, including the arithmetic window
bound there. The latter input is unnecessary in (a).
These results are used at tier 0 without rederiving them.
We use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated on page 741 by Corvaja and Zannier, at read
status claims checked. The theorem is imported. Part (a)
uses fixed rational bases at infinity, two, and three for
the digit and interval estimates. Part (b) also uses
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud and Laurent, Theorem 3]]
at three on algebraic units of bounded degree through
the short interval estimate (8) in the proof of L15794.
The library records claims checked. Its proof is imported.
The paper's `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`
gives the rational pair estimate and its moving-gap limit.
We also use the one-block proof of
`shifts_and_residues_normal` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`
at separated exponents. These paper inputs are used
at author-recorded standing.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/_proof|proof]].
Check which comparisons retain the early counts, when
polynomials are restricted to a block, and which variables
are shared by the two copies. Run the
[[theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/evidence/_index|finite checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/evidence/main.py
~~~

## Roadmap

A comparison for arbitrary joint tests of all exact dates
would need control beyond the products in (2). Neither
L526 nor L529 is resolved.
