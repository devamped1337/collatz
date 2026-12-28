---
name: theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums
desc: |
  One finite positive sum detects a miss through its slope.
  Two separated depths recover the escaping contributions.
  The supremum and total variation at a typical odd site have
  the same tail and the same constant after clipping.
tags: []
sources: []
id: L15434
statement: |
  Use T(2v)=v,T(2v+1)=3v+2 and odd return S on positives.
  Write lambda_y for natural density visiting y, c=ln(4/3)/2,
  tau(u) for odd time to one, infinite on a miss. For independent
  gaps of mass 2^(-g), g>=1, put H_i=sum_(l<=i)g_l,
  Y_n=sum_(i<=n)3^(i-1)2^(-H_i) and r the least positive odd
  representative of Y_n mod 3^n. Set R_j(u)=3^j Pr(Y_j=u mod 3^j)
  at depth j>=0 and d_j(u)=R_j(u)/(u(3u+1)), zero at negative
  indices. Use R_+,d(u) for the limits on positive odds. All
  site sums are on odds. Put k_n(y)=3^n E([r=y,H_n<=8n] Y_n/
  (y(y-Y_n))) for y>1, zero off the event, k_0=0 and K_n=sum_y k_n(y).
  Then K_n tends to sum_(u>1,3 not dividing u)(tau(u)-1)d(u)
  allowing infinity, and K_(n+1)-K_n has finite variation and
  limit sum_(tau(u)=infinity)d(u), positive iff some start misses.
  Write Gamma(y)=sup_n k_n(y), V(y)=sum_(n>=0) abs(k_(n+1)(y)-k_n(y)).
  Gamma is infinite exactly on extra cycles. Else V(y)<<lambda_y^2.
  In each escaping component E choose v_i=S^i v and define a(u)
  by S^(i+a(u))u=v_i eventually. Then k_(i+j)(v_i) differs from
  P_E(j)=sum_(u in E)d_(j-a(u))(u) by o(1) as i,i+j grow.
  At each fixed t>0, nonperiodic sites with Gamma>t agree up to
  finitely many sites with the rays having sup P_E>t. For N=ceil X,
  H any positive integers tending to infinity, maximize the sum of
  min(k_N,k_(N+H)) over odd subsets of (X,2X] having no S-return
  in 1 through N+H steps. The limit is sum_E sum_(u in E)d(u)
  on escaping components. With at most l sites use the l largest
  component sums. The sum of k_N(y)/N over 1<y<=X returning to
  themselves within N+H steps tends to c times relative odd density
  entering extra cycles. For odd y uniform in (X,2X] let Z be
  y^2 times Gamma, V or k_n for any site-dependent n>=ceil(log_3 X).
  With beta=1/(8d0), d0=(3/4) ln 3-ln 2 and the same real constant
  C for all three, s E[f [Z>s]]=beta E f+o(1) and
  E[f min(Z,s)]=(beta ln s+C) E f+o(1) for s diverging up to
  X^a for some a>0 and all tests abs(f)<=1 of the endpoint and
  odd count at floor((log_2 X)/10) steps. For Z=R_+(y)^2 or
  (c y lambda_y)^2 use beta=E[AB]/d0 and another common constant,
  where A=R(2z)/2,B=R(z)-A and R is the Haar limit of R_j on Z_3.
  The laws allow restriction to any subinterval of length at least
  X^(1-eta) and any prescribed initial parity word beginning with
  one through eta log_2 X for some eta>0.
  [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L13779, L13797, L13897, L14028, L14132, L14169, L15433]
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_proof|_proof]]: The loss at one odd departure supplies a summable majorant.
It gives the two limits, follows a shift on an escaping ray,
and bounds the variation by the square of a visitor density.

[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/evidence/_index|evidence/]]: Compare the first two positive lifts with their forward paths,
the loss on each endpoint with its departure expansion, and the
two branch recursion with finite ternary tables.

[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/haar_tail|haar_tail]]: A bound along each inverse word controls its real offset by the
ternary density. The resulting first moment and the squared
density admit the same two shifts in their clipped means.

[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/integer_comparison|integer_comparison]]: At most sites in an octave every long path has small reciprocal
mass outside its last short segment. The same finite trit tests
approximate the supremum, the variation, and every late row.

***

**The slope of a finite positive sum is zero exactly when
all starts reach one. At individual sites two different
scales describe its large terms.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers, $J_t$
the number of odd departures in $t$ steps, and $S$ the odd
return. Write $\lambda_y$ for the natural density of all
starts ever visiting $y$ and $\tau(u)$ for the first odd
time with $S^{\tau(u)}u=1$, infinite on a miss. Allow date
zero in both definitions. Site sums below are on positive
odds. Components group orbits meeting at possibly unequal
times. Put $c=\tfrac12\ln(4/3)$.

Take independent gaps with probabilities $2^{-g}$ at
$g=1,2,\ldots$. Set
$$
 H_i=\sum_{l=1}^i g_l,\qquad
 Y_n=\sum_{i=1}^n 3^{i-1}2^{-H_i},\qquad
 R_n(u)=3^n\Pr(Y_n\equiv u\bmod3^n).
$$
Use modular inverses of two for the congruence. Otherwise
$Y_n$ is real. Take $R_0=1$, $d_j(u)=R_j(u)/(u(3u+1))$
for $j\ge0$ and $d_j=0$ for $j<0$. Write $R_+(u)$ and $d(u)$
for the respective pointwise limits on the positive odds.

Let $r$ be the least positive odd representative of $Y_n$
modulo $3^n$. For $n\ge1$ and odd $y>1$ form the finite
rational sums
$$
     k_n(y)=3^n\!\!\sum_{\substack{H_n\le8n\\r=y}}
                     2^{-H_n}\frac{Y_n}{y(y-Y_n)},\qquad
     K_n=\sum_{y>1}k_n(y),\qquad k_0(y)=K_0=0 .
$$
Each denominator in the sum is positive.

### The two limits

We have
$$
 \begin{aligned}
 \lim_n K_n&=\sum_{\substack{u>1\\3\nmid u}}(\tau(u)-1)d(u)
                                &&\text{in }[0,\infty],\\
 \lim_n(K_{n+1}-K_n)&=\lim_n K_n/n
                    =\sum_{\tau(u)=\infty}d(u),\\
 \sum_{n\ge0}|K_{n+2}-2K_{n+1}+K_n|&<\infty.
 \end{aligned}
$$
The slope is positive precisely when there is a miss.
A least miss $m$ forces slope $\gg m^{-2}$.

### Fixed positive thresholds

Set
$$
 \Gamma(y)=\sup_{n\ge0} k_n(y),\qquad
 V_y=\sum_{n\ge0}|k_{n+1}(y)-k_n(y)|.
$$
Exactly on extra cycles $\Gamma(y)=\infty$. On every
nonperiodic site $y>1$,
$$
 \Gamma(y)\le V_y\ll\lambda_y^2,\qquad
          \lim_n k_n(y)=c\lambda_y-R_+(y)/y .
$$

For each escaping component $E$ choose an odd $v\in E$,
put $v_i=S^iv$ and let $a(u)$ be the integer satisfying
$S^{i+a(u)}u=v_i$ eventually for $u\in E$. Define
$$
 P_E(j)=\sum_{u\in E}d_{j-a(u)}(u),\qquad
 \Lambda_E=\sup_{j\in\mathbb Z}P_E(j),\qquad
 h_E=\sum_{u\in E} d(u).
$$
Then $P_E(-\infty)=0$, $P_E(+\infty)=h_E>0$ and
$\sum_E\sqrt{\Lambda_E}<\infty$. We have
$$
 k_{i+j}(v_i)=P_E(j)+o(1)\quad(i,i+j\to\infty),\qquad
 \Gamma(v_i)\le\Lambda_E,\quad \Gamma(v_i)\to\Lambda_E .
$$
For each fixed $t>0$ the nonperiodic sites with $\Gamma(y)>t$
differ by only finitely many sites from the union of the rays
$(v_i)_{i\ge0}$ with $\Lambda_E>t$. In particular the maximum
of $\Gamma(y)$ over nonperiodic odds of $(X,2X]$ tends to
$\max_E\Lambda_E$, zero if there is no escape.

### Recovering the two parts of the slope

Take $X\to\infty$, $N=\lceil X\rceil$ and any positive integers
$H\to\infty$. The same conclusions hold for
$N=\lceil X^{1-\epsilon}\rceil$ for all sufficiently small
fixed $\epsilon>0$. Allow subsets $I$ of the odd sites in
$(X,2X]$ with $S^r y\notin I$ for every $y\in I$ and every
$1\le r\le N+H$. Then
$$
 \begin{aligned}
 \max_I\sum_{y\in I}\min(k_N(y),k_{N+H}(y))
                 &\longrightarrow\sum_{E\ {\rm escaping}} h_E,\\
 \frac1N\sum_{\substack{1<y\le X\\ S^r y=y\ \text{for some }1\le r\le N+H}}
                          k_N(y)
                 &\longrightarrow c\,\rho_{\rm cyc}.
 \end{aligned}
$$
Here $\rho_{\rm cyc}$ is the relative density among odds of
those entering **extra** cycles. The limits add to the slope.
With $|I|\le l$ fixed the first limit is the sum of the $l$
largest $h_E$, padded with zeros.

### A smaller scale on ordinary odd sites

Choose $y$ uniformly among the odds in $(X,2X]$. For the
first group of observations take any of
$$
 Z=y^2\Gamma(y),\qquad y^2 V_y,\qquad y^2 k_{n(y)}(y)
       \quad\text{with }n(y)\ge\lceil\log_3 X\rceil .
$$
The depth can depend arbitrarily on the site. Use $F=M$,
the real first moment in
[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/haar_tail|Section 3 of the Haar calculation]],
and $\beta_M=1/(8d_0)$ where $d_0=\tfrac34\ln3-\ln2$.

For the second group take $Z=R_+(y)^2$ or $(cy\lambda_y)^2$.
Use $F=R^2$ with $R$ the Haar limit of $R_j$ on $\mathbb Z_3$
and
$$
 \beta_{R^2}=\frac{\mathbb E_m AB}{d_0},\qquad
 A(z)=R(2z)/2,\qquad B(z)=R(z)-A(z)
$$
under Haar probability $m$. For each group the same constant
$C_F$ from [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/haar_tail|equation (20)]]
works for all observations in it.

There are absolute $a,\eta>0$ such that, uniformly for
$s\to\infty$, $s\le X^a$, and every real test $|f|\le1$
of $(T^t y,J_t(y))$ at $t=\lfloor(\log_2 X)/10\rfloor$,
$$
 \begin{aligned}
 s\,\mathbb E(f[Z>s])&=\beta_F\mathbb E f+o(1),\\
 \mathbb E(f\min(Z,s))&=(\beta_F\ln s+C_F)\mathbb E f+o(1).
 \end{aligned}
$$
The sample may be restricted to any subinterval of length
at least $X^{1-\eta}$ and any prescribed initial parity word
of length at most $\eta\log_2 X$ beginning with one. Use the
actual finite sample mean of $f$.

On the full octave the same tail and clipped mean hold
conditionally on visiting any fixed odd unit or belonging
to any fixed component. This includes visits to one and,
if $m$ is the least miss, to the odd unit $Tm$.

## What it says

Boundedness of $K_n$ along even one cofinal subsequence
requires universal convergence and the finite time moment
$\sum_{u>1,\ 3\nmid u}(\tau(u)-1)\lambda_u/u<\infty$.
Together these are also sufficient. They imply
$\sum_x\tau(x)/x^2<\infty$ over the odds.

The tail for $y^2\Gamma(y)$ isolates the sites that could
support positive slope. For sufficiently small fixed $a'>0$
the set $\mathcal B=\{y>1:y^2\Gamma(y)>y^{a'}\}$ has
$O(X^{1-a'})$ sites in $(X,2X]$. For every $\delta>0$,
$$
        \sum_{y>1,\ y\notin\mathcal B} y^{1-\delta}\Gamma(y)<\infty .
$$
Indeed use the tail at $X^{a'}$ for the count and the clipped
mean at $(2X)^{a'}$ for the sum, giving $O(X^{-\delta}\ln X)$
on the octave. Thus the remaining sites contribute a bounded
amount uniformly in depth.

## What it does not give

At a fixed positive threshold for $\Gamma$ the scaled level
is of order $y^2$. The tail formula reaches only a small power.
It leaves open both a persistent ray and an additional cycle.
An infinite unscaled limit alone does not exhibit a miss.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_index|L13846]]
uses $Y_n/r^2$ in its escape test. Relative to this card that
factor suppresses repeated laps by $(r-Y_n)/r$. Here the
exclusion $r>1$ keeps repeated laps at every extra cycle.
[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]]
uses the sum of $d_j$ in a centered harmonic increment.
Here the loss at $u$ is followed for each remaining number
of steps, recording its endpoint and omitting arrivals at one.

[[theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals/_index|L15102]]
and [[theory/models_computation/tao_power_rate/L15103_rank_cutoff_on_escaping_components/_index|L15103]]
place a signed reciprocal difference on moving paths.
[[theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_index|L15104]]
takes a growing cutoff on those differences and
[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105]]
uses differences of adjacent trit densities.
[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]]
separates cycles and escape with windows of signed arrivals.
The positive rows here keep each actual loss and can recover
each ranked escaping contribution using two depths.

[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315]]
gives the inverse square tail of $y\lambda_y$ and describes
the ancestry at an exceedance.
[[theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_index|L15317]]
compares signed tests and evaluates a constant in the
entropy sum. The present comparison keeps the constant in
a clipped square on ordinary sites. The constant for the
rational sums has a separate formula from their real offsets. The
comparison applies to all late rows at once and controls
their full variation.

**The search behind "new".** On 2026-12-26 I searched
`wiki/lemmas.md`, theory, research, and library Markdown
for positive gap sums, unsigned rows, rational summands,
the factors $Y/(r(r-Y))$, $1-q_n$ and $1/(u(3u+1))$,
critical tails, clipped means and squares, separated depths,
variation and suprema over depth, and references to L13797,
L13846, L14169, L14191, L14315, L15020, L15049, L15105
and L15317. I found no matching combination of the loss
sum, two-depth maximum and tail at ordinary sites. This
comparison is confined to the corpus.

## Standing

Recorded at tier 0. Astra writers supplied the unsigned sum,
the two regimes for its large terms, and the real moment
renewal. A second Astra reader independent of the writers
and card author examined the core limits, integer comparison,
variation and two-depth argument. The card author (Astra)
read those arguments and derived these proofs, using the
strict columns to give a common finite trit approximation
directly for the weighted rows. The second reading concerns
the working arguments. It carries no verification status.
No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
gives the summed variation of $d_j$ and the density identity
on cyclic basins. [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
and [[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
supply the visitor lower bound and the reciprocal limit
on first visits. [[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_index|L15433]]
supplies the simple path bound, the strict columns and the
cut estimates.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
gives the Haar density convergence and its tail bound.
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
supplies the mixed moment needed for the constant term.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
compares the later state in each trit class. All these
inputs are recorded at tier 0.

## How to verify

Check the [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_proof|lift and loss equations]] first.
For the limit before dividing by depth, the domination in
(6) is needed over the extra time variable. In the
[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/haar_tail|Haar calculation]] check the mass of
the unused branch and the grouped difference in the
renewal. In the [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/integer_comparison|integer comparison]]
check the order of the choices of $J,N,a,\eta$ and the jump
at the first possible depth. The
[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/evidence/_index|finite checks]] compare the inverse
and forward paths, the loss expansion and the two branch
terms of the first moment.

## Roadmap

The outstanding estimate is on the exceptional high sites
in the original positive rows. The clipped formulas alone
cannot bound their combined contribution to the slope.
