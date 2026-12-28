---
name: theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations
desc: |
  Average the signed product of two count gaps over distinct
  dilations of one input. Half the result has the parity
  disagreements of a fixed offset with one as its binary digits.
  Higher absolute products distinguish a visit from a miss in
  their growth for typical slopes. No miss is excluded.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), p. 741, finite-place rational Subspace Theorem"
id: L15454
statement: |
  Use T(2u)=u, T(2u+1)=3u+2, p_h(x)=T^h x mod 2 and
  J_t=sum_(0<=h<t) p_h for nonnegative integer dates.
  A visitor reaches one, a miss never reaches one, and escape
  means the sites tend to infinity. Fix a positive integer a. Put
  D_t(x)=J_t(x+a)-J_t(x+1), b_h=D_h(0), e_h=b_(h+1)-b_h,
  xi_h=b_h-e_h, w_h=2^(-h-1). For U Haar binary and u Haar
  odd let d_h=lim_t E_u abs(D_t(2^h u)). Fix integer r>=1 and
  distinct positive integers c_i prime to six. Let W_r(c),
  V_r(c) be the limits as t tends to infinity of
  E_U product_i abs(D_t(c_i U)) and E_U product_i D_t(c_i U),
  respectively. These limits exist. Let S_t require unequal
  records (T^t x,J_t(x)) for the two rows in each pair
  c_i U+a,c_i U+1. The limits also equal the limits of
  (sqrt(pi t)/2)^r times the mean of its indicator, weighted
  for V_r by the product of signs of the gaps at t (sign
  zero is zero). Choose c_i uniformly without replacement
  through C among integers prime to six. Then
  M_r=lim_C E_c W_r=sum_h w_h d_h^r and
  N_r=lim_C E_c V_r=sum_h w_h xi_h^r. Keeping k gaps signed
  and r-k absolute gives sum_h w_h xi_h^k d_h^(r-k).
  For two independent uniform odd slopes mod 2^(t+1) also
  independent of U, the finite signed product mean is
  sum_(h<t) 2^(-h)e_h^2, and for the increments D_(t+1)-D_t
  it is 2^(-t)e_t^2. Thus N_2/2 has digits e_h^2 and
  determines the full orbit. It is dyadic,
  rational nondyadic or irrational according as a visits one,
  enters another cycle or escapes. A(z)=sum_h w_h z^xi_h
  is respectively a Laurent polynomial, rational with a pole
  away from zero, or of outer radius R in (1,infinity) with a
  nonpolar singularity on that circle.
  Write theta=log_2 3, gamma=1-theta/2, beta=gamma/theta.
  limsup_r (M_r/r!)^(1/r)=(limsup_h J_h(a)/h-1/2)/ln 2.
  For a visitor d_h has finite range, M_r<=K_a^r and
  limsup_C Pr(W_r>(2K_a)^r)<=2^(-r) for some K_a>=1.
  For a second cycle of odd frequency rho, 1/2<rho<1/theta
  and M_r is comparable up to factors depending on a to
  r! ((rho-1/2)/ln 2)^r. On escape M_r is
  at least a positive constant depending on a times
  r! (beta/ln 2)^r (r (ln r)^3)^(1/(2s gamma)) for large r,
  s=binary entropy at 1/theta. One can also take s=0.906311
  under the finite-place rational Subspace Theorem and the
  three vector inequalities of L14098. For any miss and
  epsilon>0, limsup_C Pr(abs(W_r/M_r-1)>=epsilon)
  is O_a(epsilon^(-2)r^(-2)) for large r. For each fixed r,
  max_c W_r(c)=(2 Gamma(1+r/2) M_1/sqrt(pi)+o(1))
  (log_2 C)^((r-1)/2).
  Under the finite-place rational Subspace Theorem the same
  W_r,V_r are limits on a uniform integer X<=n<2X. Use any
  binary mark f invariant outside a fixed finite set with
  natural mean p in (0,1). Require any prescribed opposite
  bits on each pair c_i n+a,c_i n+1. Scale the mean indicator
  by (sqrt(pi log_2 X/gamma)/(2p(1-p)))^r. For V_r multiply
  inside by the product of gap signs at any common integer
  date tending to infinity at most eta log_2 X for fixed
  0<eta<1. The same sign limit holds for a fixed date sent
  to infinity after X. Take the slope limit last. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14098, L14125, L14132, L14135, L14401, L15343]
created: 2026-12-26T08:21:23Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/_proof|_proof]]: Fixing the valuation of the common input gives the signed means
exactly. A uniform product estimate allows averaging after the
limits. The second moment telescopes to binary digits, and a
recurrence test detects an escape on the outer circle.

[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/evidence/_index|evidence/]]: Check the signed and absolute conditional means on whole binary
periods, both exact products of order two, the dyadic choices,
and examples separating the three kinds of equality.

[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/joint_survival|joint_survival]]: The first agreement within any of several groups has an ordered
Gaussian limit. Stopping only at ties within groups allows different
groups to cross. A bound for slopes growing with the observation
date controls products even after a fixed prefix test.

[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/marks|marks]]: On one interval of integers, transfer opposite prescribed marks
in several pairs, including a sign observed at a growing date.
For larger lists use the separation between the two color classes.
An occurrence for the indicator of missing one forces positive
leading mass.

[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/slopes|slopes]]: Control the variance in the multipliers by separating their
characters according to conductor. The largest product instead
comes from slopes agreeing through nearly all their binary digits.
The same maximum formula holds for repeated splits of a finite list.

***

**The mean signed product over two dilations of one random
input determines the parity word of a fixed positive integer.**

## Statement

Use the shortcut map $T(2x)=x$, $T(2x+1)=3x+2$.
Call a start a visitor if it reaches one and a miss otherwise.
Escape means that the sites tend to infinity. For fixed
positive integer $a$ and nonnegative integer dates put
$$
 \begin{aligned}
 p_h(x)&=T^h x\bmod2,\qquad J_t(x)=\sum_{0\le h<t}p_h(x),\\
 D_t(x)&=J_t(x+a)-J_t(x+1),\qquad Q_t=D_{t+1}-D_t,\\
 b_h&=D_h(0),\qquad e_h=p_h(a)-p_h(1),\\
 \xi_h&=b_h-e_h,\qquad w_h=2^{-h-1}.
 \end{aligned}
$$
Use $U$ with independent fair low bits. At a finite date
$t\ge0$ take two independent uniform odd multipliers
$c_1,c_2$ modulo $2^{t+1}$ independent of $U$. Then
$$
 \begin{aligned}
  \mathbb E D_t(c_1U)D_t(c_2U)&=\sum_{h<t}2^{-h}e_h^2,\\
  \mathbb E Q_t(c_1U)Q_t(c_2U)&=2^{-t}e_t^2 .
 \end{aligned}
$$
In particular the second experiment reads one specified
disagreement digit exactly.

### Averages after the depth limit

Fix an integer $r\ge1$ and distinct positive integers $c_i$
prime to six. Define
$$
 \begin{aligned}
 W_r(c)&=\lim_{t\to\infty}\mathbb E_U\prod_{i=1}^r|D_t(c_iU)|,\\
 V_r(c)&=\lim_{t\to\infty}\mathbb E_U\prod_{i=1}^r D_t(c_iU).
 \end{aligned}
$$
Both limits exist. Equivalently let $S_t$ require different
records $(T^t x,J_t(x))$ for the two rows of each tested
pair $c_iU+a,c_iU+1$. Write
$Z_t(x)=\prod_i\operatorname{sgn}D_t(c_i x)$ with
$\operatorname{sgn}0=0$. Then
$$
 \left(\frac{\sqrt{\pi t}}2\right)^r
 \mathbb E_U[\mathbf1_{S_t}(1,Z_t(U))]
                         \longrightarrow(W_r(c),V_r(c)).
$$
Only ties inside a tested pair enter its sign. The event
of a tie between groups somewhere in a proportional time
interval can retain positive scaled mass, as
[Section 2 shows](marks.md).

Now sample the slopes uniformly without replacement from
the integers in $[1,C]$ prime to six. Let $u$ be Haar odd
and $d_h=\lim_t\mathbb E_u|D_t(2^h u)|$. These limits exist
and
$$
 \begin{aligned}
 M_r=\lim_{C\to\infty}\mathbb E_c W_r(c)&=\sum_{h\ge0} w_h d_h^r,\\
 N_r=\lim_{C\to\infty}\mathbb E_c V_r(c)&=\sum_{h\ge0} w_h \xi_h^r .
 \end{aligned}
$$
The slopes become random only after the depth limit at
a fixed tuple. Keeping any $k$ gaps signed and the remaining
$r-k$ absolute gives $\sum_h w_h \xi_h^k d_h^{r-k}$.
In particular
$$
                       \frac{N_2}{2}=\sum_{h\ge0} w_h e_h^2 .
$$
This number determines the parity word and the start $a$.
Put $N_0=M_0=1$ and $A(z)=\sum_{h\ge0}w_h z^{\xi_h}$.
Then $\sum_{r\ge0}N_r y^r/r!=A(e^y)$ near zero.

| Orbit of $a$ | $N_2/2$ | $A$ |
| --- | --- | --- |
| Visits one | Dyadic | Laurent polynomial |
| Enters another cycle | Rational and nondyadic | Rational with a pole away from zero |
| Escapes | Irrational | Nonpolar singularity at outer radius $1<R<\infty$ |

### Growth and choice of slopes

Put $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$\beta=\gamma/\theta$. For all $a$,
$$
       \limsup_{r\to\infty}(M_r/r!)^{1/r}
          =\frac{\limsup_{h\to\infty}J_h(a)/h-1/2}{\ln2}.
$$
For a visitor the law of $d_h$ under weights $w_h$ has
finite support. With $K_a=\max(1,\sup_h d_h)$ we have
$M_r\le K_a^r$ and
$\limsup_C\Pr_c(W_r(c)>(2K_a)^r)\le2^{-r}$.
For entry into a different cycle of odd fraction $\rho$,
$$
  1/2<\rho<1/\theta,\qquad
  M_r\asymp_a r!\left(\frac{\rho-1/2}{\ln2}\right)^r.
$$
On escape, with $s$ the binary entropy at $1/\theta$,
$$
        M_r\gg_a r!\left(\frac{\beta}{\ln2}\right)^r
                  \big(r(\ln r)^3\big)^{1/(2s\gamma)}
                    \qquad(r\to\infty).
$$
One may take $s=0.906311$ under the finite-place rational
Subspace Theorem and the three integer checks in L14098.

For either kind of miss and each $\epsilon>0$, for large $r$,
$$
 \limsup_{C\to\infty}\Pr_c\left(\left|W_r(c)/M_r-1\right|
                             \ge\epsilon\right)
                   \ll_a\epsilon^{-2}r^{-2}.
$$
For every $a$ at each fixed $r$ the maximum satisfies
$$
 \max_c W_r(c)=
 \left(\frac{2\Gamma(1+r/2)}{\sqrt\pi} M_1+o(1)\right)
                    (\log_2 C)^{(r-1)/2}.
$$
The [same maximum formula](slopes.md) holds for a repeated
split of a finite list, with $M_1$ replaced by its limiting
one-group width.

### One integer and one mark

For this interpretation assume the finite-place rational
Subspace Theorem. Use any binary $f$ on positive integers
with $f(Tx)=f(x)$ outside a finite set and natural mean
$p\in(0,1)$. For example one may test whether the orbit
ever visits five. Take a single uniform integer
$n\in[X,2X)$, $B=\log_2 X$. Require a prescribed pair
of opposite bits for $f(c_i n+a),f(c_i n+1)$ in every
group. Call the joint event $E$. For any common observation
date $\ell=\ell(X)\to\infty$ with $\ell\le\eta B$ for fixed
$0<\eta<1$,
$$
 \left(\frac{\sqrt{\pi B/\gamma}}{2p(1-p)}\right)^r
           \mathbb E_n[\mathbf1_E(1,Z_\ell(n))]
                 \longrightarrow(W_r(c),V_r(c)).
$$
Take this limit for each fixed tuple before the slope
average. The sign formula also holds by taking $X$ to
infinity at fixed $\ell$ and then increasing $\ell$.

## What it says

The finite test for $Q_t$ has its whole mean on the two
residues $0,2^t$ modulo $2^{t+1}$. In the iterated limit
the effect of the fixed start survives even after averaging
over distinct ordinary slopes. At an interior dyadic value
one binary reading would force an odd site to map to one.
This leaves only the reading with two even sites at the
switch. For example $a=4$ gives $1/2$ with digits $1000\ldots$,
whereas $a=8$ gives $3/4$ with digits $1011\ldots$.

The [extension to lists of affine starts](marks.md) gives
the leading probability of any prescribed binary pattern
using the product of the gaps between its two color classes
within each group. Groups are determined by the part of
the slope prime to six. If a least miss exists, one actual
occurrence for the indicator of missing one suffices for
a positive leading coefficient. The adjacent offsets
$m-1,m,m+1$ at a least miss give a growing gap on a
prescribed prefix. A moving center $2^h$ gives a growing
gap even though that center visits one.

## What it does not give

A finite approximation to $N_2/2$ gives no test here for
dyadicity or rationality of its exact value. The main term
in the concentration estimate contains the fixed orbit
itself. The maximum grows already for $a=2$ and $r=2$.
There is no uniformity in $r$ in the slope limit, and
these results exclude neither kind of miss.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]]
compares a single parity bit after optimizing a translation.
[[theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_index|L14548]]
uses a growing sign observation for a single affine pair.
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
gives the first merger law for one group and
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
gives its final split weights. Here several groups share
one input, only internal mergers count, and one averages
products over distinct multipliers after the depth limit.
The dilated inputs share the valuation of $U$. Conditioning
on it gives the disagreement digits in the second signed
product.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for
joint survival, slope groups, signed gaps, parity
disagreement, dilation and slope averages, nonpolar
singularities, and formulas including $D_t(c_i U)$,
$J_t(x+a)$, $J_t(x+1)$, $W_r(c)$, and $2D_h$.
The comparison concerns this corpus. No outside
literature search was made.

## Standing

Author-recorded at tier 0. An Astra writer proposed the
joint product and mark limits, concentration, and analytic
test in a working text. A second Astra reader, separate
from that writer and the card author, checked the arguments
under their stated inputs and supplied the order-two
decoding and the maximum calculation. The reader was a
contributor to those last two results. The Astra card author
read both texts in full, derived the proofs here, used a
direct Gaussian comparison for the last interval, and
retained the logarithm in the occupation estimate.
The separate reading carries no claim of formal independence.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds survival at each restart. Section 1 of the proof of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
bounds the limiting absolute gap for an integral intercept.
Section 2 of the proof of
[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|L15343]]
bounds occupation of a nonrepeating path.
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
supplies its optional smaller exponent under its three
integer bounds and the Subspace Theorem.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes a ternary class of log size at most $\gamma/4$
times the remaining log length. The proposition
`tracks_normal_averages` in
`paper/parts/p02_two_starts/several_tracks.tex`
averages a mark against fixed normal shifts at the final
scale. [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives the visitor densities for the examples and for
the occurrence argument. These inputs were read at their
uses and taken at author-recorded standing. Their proofs
are not derived here.

The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
enters through the progression comparison for integer marks
and the optional occupation bound. These uses take fixed
dimension and fixed forms at infinity, two and three. The
moduli here are powers of three. The library checked the
printed statement against the page image and imports the
theorem. No such input is used for fair bits with the
entropy exponent.

## How to verify

In the [proof](_proof.md) check the last term in (16),
the two possible binary expansions in Section 4, and
the repeated scaled vector in Section 6. In the
[joint comparison](joint_survival.md) check the bound
on intercept mass before conditioning on survival and
the restriction to internal ties. In the
[slope estimates](slopes.md) check the mean term before
using character orthogonality. In the [mark transfer](marks.md)
check that the first comparison already carries a survival
factor. The [[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/evidence/_index|integer checks]]
enumerate the finite means and distinguish ties from mergers.

## Roadmap

For a fixed $a$, a bound exponential in $r$ on more than
half the slope tuples in the limit for arbitrarily large
$r$ would force a visit to one, by concentration and the
growth bounds. The missing estimate must control the
valuation means without assuming the future of that
same $a$.
