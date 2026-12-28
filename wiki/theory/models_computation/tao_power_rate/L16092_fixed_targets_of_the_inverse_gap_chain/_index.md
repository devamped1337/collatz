---
name: theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain
desc: |
  Four inverse counts have one limit at every ternary address.
  At every target of finite positive density the normalized
  inverse chain has fair gap frequencies, a sharp exponent
  for its largest visited density, and a singular real offset
  law of exact dimension one. This includes integer targets.
tags: []
sources: []
id: L16092
statement: |
  For y=(b,z) on X = odd 2-adics times Z_3 with product Haar
  probability m, let K_s sum over simultaneous P_g(u)=(2^g u-1)/3 on both
  coordinates, g positive integral with 2^g z=1 mod 3 on the
  ternary coordinate z, with weights r_g^s, r_g=3/2^g, s>0.
  For a list G in inverse order put h_j=sum_(i<=j) g_i,
  w_j=3^j/2^h_j, w_0=1, w_G the final weight. Count all
  admissible lists, including empty, and set c=ln(4/3)/2.
  (a) R_n=K_1^n 1 tends pointwise to a lower semicontinuous
  R(z) in [0,infinity], zero on nonunits, bounded below by
  a positive absolute constant on units and finite at every
  positive integer. K_1 R=R. For any continuous f, at R finite,
  K_1^n f and 2c t sum_(w_G>t) f(P_G y) both tend to
  R(z) int f dm as n tends to infinity or t decreases to zero,
  respectively, and are O(||f||_infinity (1+R)), absolutely.
  For nonnegative continuous f of positive mean both limits
  also hold at infinite R. The weighted limits hold in L^p(m)
  for 1<=p<2. Write inverse bits 0 for doubling and 1 for
  u -> (2u-1)/3 when admitted, with weights 1/2 and 3/2.
  Let N_t count all admitted finite bit words of weight >t
  and M_t those with every prefix of weight >=t including
  the empty prefix, without a final strict test. Let E_t
  sum w_G over nonempty gap lists first falling below t<1 at
  their last gap. For A the maximum prefix weight including
  empty for independent fair bits without admission tests and
  a=E(1/A), c t N_t, c t M_t/a, E_t all tend to R as t
  decreases to zero, pointwise and in the same L^p spaces.
  At a positive integer z, (1-b_z)R(z)=c z int D dmu_z
  is comparable to z times the density of visitors.
  Use T(x)=x/2 on evens and (3x+1)/2 on odds. Then b_z is
  the slope over the least shortcut period or zero
  off cycles, and mu_z is the limiting measure per start
  through a growing cutoff of D=x 3^j/(2^n z) on first visits
  from x at time n with j odd departures, including time zero.
  (b) The only K_1^*-fixed probability is m. For 0<s<1 no
  K_s^*-fixed probability exists. Every nonnegative extended
  lower semicontinuous h on X with K_1 h<=h and finite at
  one point with unit z is a finite constant times R,
  interpreting zero times infinity as zero.
  On 0<R<infinity use P f=K_1(R f)/R. From each such y
  its laws converge weakly on X to R m, its unique stationary
  probability. For some absolute alpha>0 and 1<=h<=alpha p,
  the next h gaps after gap p approach independent gaps
  of mass 2^(-g) in total variation uniformly in h. Conditional
  on w_j 2^(h_j/128)<1 for all j>=1 the error is O(p^(-6))
  uniformly in y. This event has positive probability.
  Almost surely the empirical laws of sites Y_j converge
  weakly on X to R m, gap patterns have the independent
  frequencies, the mean gap tends to two,
  ln(max_(1<=j<=n) R(Y_j))/ln n tends to one, and minus
  the log probability of the realized first n gaps divided
  by n tends to 2c, using natural logs.
  (c) At every such z the real closure of sum_(i=1..j) w_i/3
  over all lists lies in [0,C R(z)] for absolute C, has
  length zero and Hausdorff dimension one. The law of the
  infinite sum under P is singular continuous of exact
  dimension one. [map: shortcut T and inverse odd gaps]
status: proved
tier: 0
depends_on: [L13756, L13779, L13814, L14150, L14158, L14197]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_proof|_proof]]: Pass strict arrival estimates to ternary targets. Split
at the last tilted maximum to control all inverse words.
Compare long blocks with independent gaps after that cut
and use the offset grids to bound local dimensions.

[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/evidence/_index|evidence/]]: Compare the record cut and both stopping tests with
forward visits on finite positive integer trees. Check
the distinct offsets at each duration and odd count.

***

**Every fixed target of finite positive ternary density gives
the same limiting law for the sites of the inverse chain.**

## Statement

Let $X=(1+2\mathbb Z_2)\times\mathbb Z_3$, with product Haar
probability $m$. Write $m_3$ for its ternary marginal. At
$y=(b,z)$ use the branches
$$
 P_g u=(2^g u-1)/3,\quad 2^g z\equiv1\bmod3,\quad
 r_g=3/2^g,\qquad K_s f(y)=\sum_g r_g^s f(P_g y)
$$
for integers $g\ge1$ and real $s>0$. Each admitted branch acts
on both coordinates. For an admitted list $G$ in order of
application write $P_G$ for the composite, $h_j$ for the
sum of the first $j$ gaps, $w_j=3^j2^{-h_j}$, and $w_G$
for the final weight. Include the empty list of weight one.
Put $c=\ln(4/3)/2$.

**Pointwise limit.** $R_n=K_1^n1$ tends at every point to
$R=R(z)$ with values in $[0,\infty]$. It is lower
semicontinuous, zero on $3\mathbb Z_3$, bounded below by
a positive absolute constant on units, and finite at every
positive integer. We have $K_1 R=R$. For continuous $f$ and
$R(z)<\infty$,
$$
 \lim_{n\to\infty} K_1^n f(y)
 =\lim_{t\downarrow0}2ct\sum_{w_G>t}f(P_G y)
 =R(z)\int f\,dm .                                             \tag{1}
$$
Both expressions before taking limits are bounded by
$C\|f\|_\infty(1+R(z))$ for an absolute $C$. For continuous
$f\ge0$ of positive mean the limits are infinite at infinite $R$.

On the ternary coordinate use inverse bits zero and one for
doubling and $P_1$, respectively, with weights $1/2$ and
$3/2$. Use the admission test above for one. Let $N_t$ count
all admitted bit words of product weight $>t$. Let $M_t$ count
all admitted bit words with every prefix weight at least $t$,
including the final and empty prefixes. Let $E_t$ sum $w_G$
over nonempty gap lists whose first weight below $t$ is the
final one, for $0<t<1$. For independent fair bits without
admission tests let $A$ be the maximum of their prefix weights,
including the empty prefix. Write $a=\mathbb E(1/A)$. Then
$$
 \lim_{t\downarrow0} ctN_t
 =\lim_{t\downarrow0} ctM_t/a
 =\lim_{t\downarrow0} E_t=R(z).                                \tag{2}
$$
Equations (1) and (2) hold also in $L^p(m)$ for $1\le p<2$.

On positive integers take $T$ to halve evens and send odds
to $(3x+1)/2$. At a first visit from $x$ to $z$ at time $n$
with $j$ odd departures write $D=x3^j/(2^n z)$. Include time
zero. Write $\mu_z$ for the weak limit of the sum of unit
atoms at $D$ over visitors through $X_0$, divided by $X_0$,
and $\lambda(z)$ for its mass. With $b_z$ the product of
slopes over the least period at $z$, or zero off cycles,
$$
 (1-b_z)R(z)=cz\int D\,d\mu_z\asymp z\lambda(z).              \tag{3}
$$
The comparison is absolute, with both sides zero at nonunits.

**Fixed laws.** $m$ is the unique $K_1^*$-fixed probability.
For $0<s<1$ there is no $K_s^*$-fixed probability. Every
lower semicontinuous $h:X\to[0,\infty]$ satisfying $K_1h\le h$
and finite at even one point with unit $z$ equals a finite
nonnegative constant times $R$, with $0\cdot\infty=0$.

**Paths.** On $0<R<\infty$ use $P f=K_1(Rf)/R$, ignoring
zero-weight branches. From every such $y$, the laws of the
successive sites $Y_j$ started at $Y_0=y$ converge weakly in
$X$ to $R m$, the unique stationary probability. For some
absolute $\alpha>0$ the joint law of gaps $p+1,\ldots,p+h$
tends in total variation to $h$ independent gaps with masses
$2^{-g}$, uniformly for $1\le h\le\alpha p$. Conditional
on $w_j2^{h_j/128}<1$ for all $j\ge1$ the error is $O(p^{-6})$
uniformly in the starting point. This event has positive
probability.

Almost surely the empirical site measures converge weakly to
$R m$, every finite gap pattern has its independent frequency,
and $h_n/n\to2$. For the probability $p_n$ of the realized
gap prefix of length $n$,
$$
 \lim_{n\to\infty}\frac{\ln\max_{1\le j\le n}R(Y_j)}{\ln n}=1,
 \qquad
 \lim_{n\to\infty}\frac{-\ln p_n}{n}=2c.                       \tag{4}
$$

**Real offsets.** For these same targets, close the finite
sums $U_j=\sum_{i=1}^j w_i/3$ on the real line, with no
restriction on the slopes. The closure lies in $[0,C R(z)]$
for an absolute $C$, has length zero, and has Hausdorff
dimension one. The law $\rho$ of $U_\infty$ under $P$ is
singular continuous and has exact dimension one, meaning
$\ln\rho([u-r,u+r])/\ln r\to1$ at $\rho$-almost every $u$.

## What it says

For an odd positive target prime to three the chain on the
diagonal uses genuine positive odd predecessors. All stay
in the target's component and are prime to three. Each
cylinder meeting the unit part of $X$ has positive limiting
mass. Thus every positive component is dense there, since
each has an odd site prime to three. Two components, if
present, would admit the same limiting statistics on these
paths.

## What it does not give

The convergence is weak on the compact space. Countable
integer trees can be disjoint even when their limits agree.
There is no regularity assertion for the indicator of an
integer component. The conditioning estimate concerns the
strict path event only. Neither (4) nor the dimension of the
offset law gives absolute continuity of that law.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|L15547]]
gives the pointwise equation on particular dyadic trees.
[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_index|L15463]]
gives a sharper gauge identity for unrestricted sections at
positive integers and almost everywhere. Its first-visit
formula already implies (3) there by taking mass. Here (1)
and (2) include exceptional addresses, and the path and real
laws need only $0<R(z)<\infty$. The proof of nullity uses
summability of record weights themselves. It needs no
summable smaller power as in L15463, proof (11).

[[theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/_index|L14632]]
studies absolutely continuous forward invariant laws and
typical starts. [[theory/models_computation/tao_power_rate/L15026_stationary_laws_of_inverse_rules/_index|L15026]]
uses finite choices and a bounded number of trits. Here
there are infinitely many possible gaps, and the selection
rule uses the pointwise density at their endpoints.

**The search behind "new".** The comparison covers the claim
ledger, nearby proofs, the paper's backward tree results,
and the library index for ternary densities, inverse chains,
capped trees, and strict sections. It gives no outside
priority claim.

## Standing

Recorded at tier 0. The GPT-6 card author read the working
arguments on inverse laws and on stopped counts, and derived
the stated results, including the passage to individual
targets and the bounds on the largest density. The cited
estimates were read as inputs and are not reproved. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
supplies the strict counts, the packing bound, and the
comparison of successive strict rows with prescribed digits.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756, (E3)]]
controls the change of an unrestricted extension by one gap.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
gives integrability and the upper and lower ternary tails.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
supplies the weak limit of the marks at integer units.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the reciprocal sum in (3) by its elementary estimate.
[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_index|L14197]]
gives the nullity of the strict sections used in the final
cover.

## How to verify

In the [[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_proof|proof]]
check the normalization of odd words versus all words, the
record sum at a specified address, and the comparison of
finite and infinite strict paths. The
[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/evidence/_index|finite checks]]
compare the record decomposition and stopping tests with
direct inverse words and physical integer visits.

## Roadmap

The stated laws are proved. Their common weak limit does
not decide whether all positive starts meet.
