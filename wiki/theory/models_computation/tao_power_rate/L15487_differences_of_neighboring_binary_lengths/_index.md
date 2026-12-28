---
name: theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths
desc: |
  Order two neighboring starts by their counts of odd steps.
  Three limiting phase values of a single length increment
  separate escape from periodicity.
  Two readings per start distinguish the extra cycles.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L15487
statement: |
  Assume the finite-place rational Subspace Theorem over Q
  at infinity, 2 and 3. Use T(2x)=x, T(2x+1)=3x+2, J_t
  the odd count before shortcut date t, R(y)=3y+2^v_2(y)
  and L_j(y)=floor(log R^j(y)) with binary logs. Put
  theta=log 3, c=2-theta, gamma=c/2, B=log X,
  N=floor(B/gamma), W=sqrt(N/2), m=floor((B-B^.90)/gamma).
  Take x uniform on the integers in [X,2X) and order x,x+1
  as y+,y- by decreasing J_m with x first on ties. Put
  D_j=L_j(y+)-L_j(y-), U_j=max(D_j,0). Let
  A=sqrt(2/pi) lim_t E|J_t(v+1)-J_t(v)| on uniform
  v in [1,2^t]. Components under eventual meeting at
  arbitrary dates have positive natural densities. Write
  d,b*,e for the masses reaching one, entering other
  cycles and escaping. Put a_C=(p_C/q_C-theta)/c with
  p_C,q_C the length and odd count of the least shortcut
  lap, zero slope on escape. Draw slopes a,b independently
  by component mass. Independently take G standard normal
  and R0 standard Rayleigh. For p>=0 let
  T(p,l,u)=E(cu-G-l R0)_+^p with power zero a strict
  positive indicator. For p>0 and (j-N/2)/W tending
  to a finite u, W^(1-p) E U_j^p tends to
  H_p(u)=A E[1_(a>b) (a-b)^p T(p,(a+b)/(a-b),u)].
  H_p/T(p,1,.) is strictly increasing iff b*>0, otherwise
  constant A d e. E sqrt(|D_j|) tends to zero whenever
  (j-N/2)_+=o(N). At j=N, W E(U_(N+1)-U_N) has a limit
  D(s) along every sequence with B+theta N tending to
  phase s modulo one. Every phase occurs. With t=log(8/7),
  14D(t)-13D(0)-D(c)=Ae(1-e), D(t)-D(0)>=Ae(1-e)/14
  and D(c)>=Ac E(a-b)_+. Convergence without phase
  selection is equivalent to e=0. At j=floor(N/2) put
  I_i=[L_(j+3)(y_i)-L_j(y_i)=6], Z_i=[L_j(y_i)>=2j+2],
  E=[I_+=1,I_-=0]. Then W times the two probabilities
  of E with Z_-=1 and with Z_-=0 tend respectively to
  A(2-sqrt(2))d/4 times b* and e. For X=(4/3)^j,
  sqrt(j) times the probability the smaller length is
  2j+1 and the larger at least 2j+2 tends to zero iff
  e=0. [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L13795, L13889, L14130, L14131, L14135, L14150, L14401]
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_proof|_proof]]: Compare the two corrections through their predicted arrival
counts. Conditional moment bounds give the whole-octave
limits. A strictly increasing ratio of Gaussian integrals
detects an additional cycle.

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/evidence/_index|evidence/]]: Check the plateau and product bound on four octaves.
Integrate over the angle exactly for 165 measures of
three possible marks and compare the three-phase identity.

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/increments|increments]]: At one step the rounded reading retains a periodic function
of the starting scale. Three choices of this phase give
a fixed multiple of the product of the escape and cycle masses.

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/pair|pair]]: Restart two fair paths to get the normal and Rayleigh limits.
A delayed comparison transfers the limits to integer starts.
Common changes of scale make each cycle phase uniform
separately, which is enough for the length increments.

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/tests|tests]]: Three further odd steps detect arrival at one. A second
length threshold separates extra cycles from escape in
the limit. One count suffices for an escape test on
a prescribed sequence of octaves.

***

**Two length comparisons on neighboring integers give
separate limits for extra cycles and escape. A single
increment also detects escape by its dependence on phase.**

## Statement

Assume the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]]
over $\mathbb Q$ at infinity, $2$ and $3$. We take the
manuscript results and claims identified under Standing as
inputs, including the finite product bounds there.

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Let $J_t$ count odd departures before date $t$.
Use binary logs and define
$$
 \mathcal R(y)=3y+2^{v_2(y)},\qquad
 L_j(y)=\lfloor\log\mathcal R^j(y)\rfloor ,
$$
where $v_2$ is the exponent of two. Thus the length
reading is the binary length minus one. Set
$$
 \begin{gathered}
 \theta=\log 3,\qquad c=2-\theta,\qquad\gamma=c/2,\qquad
 B=\log X,\\
 N=\lfloor B/\gamma\rfloor,\qquad W=\sqrt{N/2},\qquad
 m=\left\lfloor(B-B^{0.90})/\gamma\right\rfloor,\qquad
 u_j=(j-N/2)/W .
 \end{gathered}
$$
Take $x$ uniformly among integers of $[X,2X)$ as real $X$
tends to infinity. Order $x,x+1$ as $y_+,y_-$ by decreasing
$J_m$, putting $x$ first on ties. For integers $j\ge0$ write
$$
 \begin{aligned}
 D_j&=L_j(y_+)-L_j(y_-),& U_j&=(D_j)_+,\\
 V_j&=\left(\log\frac{\mathcal R^j(y_+)}{\mathcal R^j(y_-)}\right)_+,
 &\Delta U_j&=U_{j+1}-U_j .
 \end{aligned}
$$
Similarly define $\Delta V_j$. The two starts and their
order stay fixed in taking each increment.

Components are classes under meeting at arbitrary dates.
They have positive natural densities $d_C$ summing to one.
Each component either has a cycle or escapes to infinity.
Indeed an infinite orbit with no repeat leaves each bounded
set. Let $d,b_*,e$ be the masses reaching one, entering
other cycles and escaping, respectively. The slope of
a cyclic component is
$$
 a_C=(p_C/q_C-\theta)/c
$$
with $p_C,q_C$ the duration and odd count of the least
shortcut lap. This slope equals one on the component of
one and lies strictly between zero and one on every other
cycle. Set $a_C=0$ on escape. Draw two slopes $a,b$
independently with these component masses.

For $v$ uniform on $1,\ldots,2^t$ put
$$
 L=\lim_{t\to\infty}\mathbb E|J_t(v+1)-J_t(v)|,\qquad
 A=L\sqrt{2/\pi},\qquad p_0=(2-\sqrt2)/4 .
$$
Here $1\le L<\infty$.

### 1. Two readings and one reading

At $j=\lfloor N/2\rfloor$ put
$$
 \begin{aligned}
 I_i&=[L_{j+3}(y_i)-L_j(y_i)=6],&
 Z_i&=[L_j(y_i)\ge2j+2]\qquad (i=+,-).
 \end{aligned}
$$
For $X\ge15$, **any** row with $I_i=0$ and $Z_i=1$
certifies a nontrivial cycle. With $E=\{I_+=1,I_-=0\}$,
$$
 \begin{aligned}
 W\Pr_X(E,Z_-=1)&\to A p_0 d b_*,\\
 W\Pr_X(E,Z_-=0)&\to A p_0 d e,\\
 W\Pr_X(Z_+=Z_-=1,I_+\ne I_-)&\to 2A p_0 d b_* .
 \end{aligned}
$$
The last event needs no ordering. The first and third
limits vanish exactly when there are no extra cycles.
The second vanishes exactly when there is no escape.

For escaping $y$ put $r=\lim_j F_j(y)$ with
$F_j(y)=\log(\mathcal R^j(y)/(3^j y))$. Let $\nu$ be the
weak limit of the distribution of this mark restricted to
escape on the uniform octave, without renormalizing. It
exists, has mass $e$ and is supported on $[0,\log(7/6)]$.
Put $\kappa=\int 2^{-r}\,d\nu(r)$. If $e>0$ then
$0<\kappa<e$.

Take $X=(4/3)^j$ for positive integers $j\to\infty$ and
read just $\ell=L_j(x)$, $\ell'=L_j(x+1)$. Then
$$
 \sqrt j\Pr_X(\min(\ell,\ell')=2j+1,\ \max(\ell,\ell')\ge2j+2)
       \to 4A p_0(1-e)(e-\kappa).
$$
Vanishing is again equivalent to absence of escape.

### 2. Differences across the transition

Independently of the slopes take independent $G$ standard
normal and $R$ of density $r e^{-r^2/2}$ on $r>0$. Put
$$
 T_{p,\lambda}(u)=\mathbb E(cu-G-\lambda R)_+^p,\qquad
 P(u)=T_{0,1}(u)
$$
for $p\ge0$, $\lambda\ge1$, with $z_+^0=[z>0]$.
In slope averages use $\lambda=(a+b)/(a-b)$ on $a>b$
and set the entire integrand to zero elsewhere when
this ratio occurs.

For each fixed $p>0$, whenever $u_j\to u$ finite,
$$
 \begin{aligned}
 W^{1-p}\mathbb E_X |D_j|^p
    &\to A\mathbb E\big|a(cu-G-R)_+-b(cu-G+R)_+\big|^p,\\
 W^{1-p}\mathbb E_X U_j^p
    &\to H_p(u)=A\mathbb E[\mathbf1_{\{a>b\}}(a-b)^p T_{p,\lambda}(u)].
 \end{aligned}
$$
Both scaled moments tend to zero for $u_j\to-\infty$.
For $u_j\to+\infty$,
$$
 \frac{W}{(j-N/2)^p}\mathbb E_X |D_j|^p
     \to A c^p\mathbb E|a-b|^p .
$$
In particular $\mathbb E_X\sqrt{|D_j|}\to0$ whenever
$(j-N/2)_+=o(N)$, regardless of the component masses.

The derivative
$$
 H_1'(u)=Ac\mathbb E[\mathbf1_{\{a>b\}}(a-b)T_{0,\lambda}(u)]
$$
and the moments give the normalized quantities
$$
 M_0(u)=H_1'(u)/(cP(u)),\qquad
 M_p(u)=H_p(u)/T_{p,1}(u)\quad(p>0).
$$
For every $p\ge0$, $M_p$ is strictly increasing if there
is any extra cycle. Otherwise it is constant $Ade$.
At every fixed finite $u$, $M_p(u)=0$ if and only if
all starts reach one.

### 3. Single increments

Define $h$ of period one and the signed measure $\mu$ by
$$
 \begin{aligned}
 h(s)&=
  \begin{cases}
   (2/3)2^{-s}-(\theta-1),&0\le s\le c,\\
   c-(2/3)2^{-s},&c\le s\le1,
  \end{cases}\\
 d\mu(r)&=\big(\nu([0,r))-\nu((r,\infty))-(1-e)\big)\,d\nu(r),\\
 C(s)&=\int h(s+r)\,d\mu(r).
 \end{aligned}
$$
Uniformly over deterministic integers $j\ge0$,
$$
 \begin{aligned}
 W\mathbb E_X\Delta V_j&=H_1'(u_j)+o(1),\\
 W\mathbb E_X\Delta U_j&=H_1'(u_j)+A P(u_j)C(B+\theta j)+o(1).
 \end{aligned}
$$
At $j=N$ every phase $s$ occurs as a subsequential
limit of $B+\theta N$ modulo one. On any such subsequence
$$
 W\mathbb E_X\Delta U_N\to D(s)=Ac\mathbb E(a-b)_++A C(s).
$$
Writing $s_*=\log(8/7)$ gives
$$
 \begin{aligned}
 14D(s_*)-13D(0)-D(c)&=Ae(1-e),\\
 D(s_*)-D(0)&\ge Ae(1-e)/14,\qquad
 D(c)\ge Ac\mathbb E(a-b)_+ .
 \end{aligned}
$$
Thus convergence without phase selection is equivalent
to absence of escape. The value $D(c)$ is zero exactly
when all starts reach one.

## What it says

The order by odd count distinguishes the later arrival
at small sites on the scale of $\sqrt N$. Using its
plateau at one first separates the two obstructions,
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|extra cycles]]
and [[theory/spine_potential/L529_no_divergent_orbit/_index|escape]].
Even without the plateau comparison, the dependence of
one rounded increment on the phase gives the product of
the total escaping and periodic masses times $A$.

## What it does not give

These formulas leave the masses unevaluated. The escape
tests have no finite escape certificate here. Even a
vanishing unscaled mean square root near the transition
is compatible with positive exceptional mass in the formulas.

## What was on file and what is new

In `paper/parts/p01_one_random_start/critical_time.tex`,
`critical_time_law` gives the single-start limit,
`critical_time_plateau` gives equality of adjusted lengths
three odd counts apart and `critical_time_tests` uses
individual raw moments. The plateau criterion itself is
already there. [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives independent labels on permanent disagreement.
[[theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals/_index|L14081]]
recovers gaps of the escape corrections using site
probabilities under changes of the sampling interval.

The additions here are the ordered positive-part moments
and their strict normalized comparison, the uniform
single increments with the explicit three-phase identity,
and the paired length tests at the critical count.
The absolute moments are included to locate the scale
at which the unscaled square root can detect a difference.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for binary
lengths, odd counts, permanent disagreement, ordered
variation, Rayleigh limits, critical times, derivatives
and tests with two readings. The relevant passages in
Parts I and II of the paper were compared. This is a
comparison within that corpus. No outside priority is claimed.

## Standing

Recorded at tier 0. An Astra writer supplied the length
arguments. An Astra reader, independent of the
card author, examined the single increments assuming the
joint count, label and visit estimates, and derived the
three-phase identity. Independence from the original writer
is unconfirmed. The Astra author of this card read both
texts, derived the arguments here and supplied the pair
estimates from the inputs below.
The earlier reading did not cover that derivation. No
independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the fair survival constant.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls the removal of shifts and the cycle phase comparison.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
supplies first-hit and component laws.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives positivity of visitor densities and
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
supplies timing at bounded sites.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the correction on distinct segments.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
supplies the explicit product bounds, including its finite
checks. They are taken as given.

The [pair estimates](pair.md) use `fair_walk_coupling`
in `paper/parts/p01_one_random_start/fair_walk_coupling.tex`.
In `paper/parts/p02_two_starts/` they use
`tracks_coalescing_rows` in `several_tracks.tex`,
`pair_law_cutoff` and `pair_law_visit` in `pair_law.tex`,
and `lem_separated_scales` in `shifts_and_residues.tex`.
These inputs were read for their stated roles and assumed.
For `lem_occupied_cells` in the last file the arithmetic
input is the finite union of proper subspaces in
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]]
with fixed dimension at least two, coordinate forms at
infinity, $2$ and $3$, replacing the last form at infinity
by the sum, and $\epsilon=1/8$. This supplies
the separated-scales comparison for the component and visit
labels. The library records the statement as checked. The
published proof was not verified.

## How to verify

Check the restart, the error after dividing by survival
probability and the single phase comparison in the
[pair estimates](pair.md). Check moment tails and strict
increase in the [proof](_proof.md), both orders of escape
marks in the [increment calculation](increments.md), and
the finite bound and initial angle in the [tests](tests.md).
The [[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/evidence/_index|finite checks]]
use exact integers and rational integrations.

## Roadmap

For $X=(4/3)^j$ bound the number of adjacent pairs with
smaller reading $2j+1$ and larger reading at least $2j+2$
by $o(X/\sqrt j)$. The first section shows why this would
rule out escape independently of additional cycles.
