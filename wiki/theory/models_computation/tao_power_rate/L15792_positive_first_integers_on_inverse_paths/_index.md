---
name: theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths
desc: |
  A long enough unread suffix predicts the entire
  remaining affine row in mean conditional variation.
  At a prescribed positive root the higher shifted
  row samples ordinary component densities.
tags: []
sources: []
id: L15792
statement: |
  On binary integers T halves evens and sends odd x to
  (3x+1)/2. Let J_t count prior odd inputs. For fair u
  and fixed g(u)=3^a u+I, a integral, I in Z[1/3], put
  D_t=a+J_t(gu)-J_t(u), L=lim E|D_t|, M_±=(L±a)/2.
  (a) sqrt(n) Pr(±D_n>z sqrt(n)) tends to
  2M_± exp(-z^2)/sqrt(pi) for z>=0.
  (b) At nonzero gap write higher site = 3^d times
  lower site + A in adjusted count order, d=|D_n|.
  For fixed sign with M_±>0, given that sign at n,
  (d,A) has o(1) total variation error from ceil(sqrt(n) Z)
  followed by normalized weights 3^(-d) f(-A/3^d) R_d(A)
  on integral A. Here Z has density 2z exp(-z^2), z>0,
  and f,R_d are the real and ternary offset densities.
  For sqrt(n)=o(s), s=o(n), m=n-s, give the sign at m
  and the first m low bits. In mean conditional variation
  keep that sign, round N(|D_m|,s/2) to a positive d,
  then use the same weights. For s=o(sqrt(n)) the
  mean distance to this rule tends to one.
  (c) From fixed positive v in Z[1/3] use n fair inverse
  letters ending forward at v. Let E(B) mean u,gu>0,
  D_n>0 and T^n(gu) a positive integer in component set B.
  For sqrt(n)=o(s), s=o(n), uniformly over B and events F
  on the first m low bits, Pr(F,E(B)) equals
  H(v) rho(B) Pr(F,D_m>0)+o(1/sqrt(n)), H(v)=int_0^v f,
  rho the natural component law. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13786, L14130, L14135, L14563, L15456]
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_proof|_proof]]: Count moves at the absolute dates, then use the
remaining bits to make the ordered intercepts equal.
Approximate balance removes the last block.

[[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/evidence/_index|evidence/]]: Check rational predecessors and the intercept
updates in both directions. Sum the geometric
gap law exactly on small ternary grids.

***

**Fix the endpoint and draw the inverse path.** When a
second row has more adjusted odd steps, its terminal site
samples ordinary integer components after selecting for
positivity. The assertion retains nearly the entire
forward parity word.

## Statement

Take $T(2x)=x$, $T(2x+1)=3x+2$. Use parity at two on
$\mathbb Z[1/3]$ and on the binary integers. Write $J_t$
for the count of odd inputs before date $t$. Fix
$g(u)=3^a u+I$ with $a\in\mathbb Z$, $I\in\mathbb Z[1/3]$.
For Haar $u$ on the binary integers set
$$
 D_t=a+J_t(gu)-J_t(u),\qquad
 L=\lim_t\mathbb E|D_t|,\qquad M_\pm=(L\pm a)/2 .
$$
Let $\mathcal F_m$ reveal the first $m$ low bits of $u$,
equivalently its first $m$ shortcut parities.

**(a) Signs.** For either sign and every $z\ge0$,
$$
 \sqrt n\,\Pr(\pm D_n>z\sqrt n)
      \longrightarrow 2M_\pm e^{-z^2}/\sqrt\pi .              \tag{1}
$$
The corresponding first moments converge as well,
$\mathbb E(\pm D_n)_+\to M_\pm$. For $m=n-s$ with
$0\le s=o(n)$ the sign events at $m,n$ differ with
probability $o(n^{-1/2})$.

**(b) The ordered row.** At $D_t\ne0$ put $d=|D_t|$.
Call $T^t(gu)$ the upper site for $D_t>0$ and $T^t u$
the upper site for $D_t<0$. The other is the lower site.
Record the sign, $d$ and
$$
                 A=\text{upper site}-3^d\text{lower site}.
$$
These are determined by the prefix. At zero gap record
one separate symbol, irrespective of the sites.

For independent fair bits $b_i$ and $S_j=\sum_{i\le j}b_i$,
$S_0=0$, take the real and ternary values $Y,V$ of
$$
                    \sum_{i\ge1} b_i3^{S_{i-1}}2^{-i}.
$$
Use the left-continuous density $f$ of $Y$, extended by
zero on nonpositive arguments. Set
$R_d(A)=3^d\Pr(V\equiv A\bmod 3^d)$.
At positive integer $d$ normalize the weights
$$
 \nu_d(A)=3^{-d}f(-A/3^d)R_d(A),\qquad A\in\mathbb Z.          \tag{2}
$$
Their sum is $1+O_B(d^{-B})$ for every fixed $B>0$.

Take either sign with $M_\pm>0$. Given that sign at $n$,
the law of $(d,A)$ has $o(1)$ total variation distance
from drawing $d=\lceil\sqrt n Z\rceil$ with $Z$ of density
$2z e^{-z^2}$ on $z>0$, then using (2). One may also
keep any fixed number $l$ of final upper parities, using
the row that is upper at $n$. Draw those bits uniformly
and replace $R_d$ in (2) by the ternary density conditional
on those bits as $b_1,\ldots,b_l$ in reverse chronological
order. In particular on the negative sign these are the
last parities of the identity row.

There is also a prediction given the low bits. Use an
integer $0\le s=o(n)$ and put $m=n-s$. For each prefix
in $\mathcal F_m$ of the chosen sign at $m$, predict the
final record by retaining the sign and drawing
$$
      d=\max(1,\lfloor |D_m|+\sqrt{s/2}\,G+1/2\rfloor),
                       \qquad G\sim N(0,1),
$$
then drawing $A$ from (2). Compare with the actual law
given the prefix. The mean total variation distance
over those prefixes tends to
$$
 \begin{cases}
  0 & \sqrt n=o(s),\\
  1 & s=o(\sqrt n).
 \end{cases}                                                  \tag{3}
$$
One may further restrict the average to any fixed interval
of $|D_m|/\sqrt n$ of positive limiting conditional mass.
Total variation is the supremum over events. Without the
interval restriction, for $s/\sqrt n\to c<\infty$ the
lower limit is at least $\exp(-(c/\log_2 3)^2)$.

**(c) Positive adjusted gap at a prescribed endpoint.**
Fix $v>0$ in $\mathbb Z[1/3]$. Apply $n$ independent
fair choices of $y\mapsto2y$ or $y\mapsto(2y-1)/3$
starting from $v$ to obtain $u$. Then $T^nu=v$ and the
first $m$ forward parities correspond to the last $m$
inverse choices in reverse order.

Let two positive integers belong to the same component
if their trajectories meet at possibly different dates.
Write $\rho$ for the natural component law and
$H(v)=\int_0^v f(t)\,dt$. For a set $B$ of components
let $E_n(B)$ require $u,gu>0$, $D_n>0$ and $X_n=T^n(gu)$
a positive integer in a component of $B$. For
$\sqrt n=o(s)$ and $s=o(n)$,
$$
 \sup_{B,\ F\in\mathcal F_m}
 \big|\Pr(F\cap E_n(B))-H(v)\rho(B)\Pr(F,\ D_m>0)\big|
                     =o(n^{-1/2}).                            \tag{4}
$$
The probability that $D_n>0$ and exactly one of the two
conditions $u,gu>0$ and $X_n\in\mathbb Z_{>0}$ holds
is $o(n^{-1/2})$. When both hold, $X_n$ belongs to the
component of the first integer on the trajectory from $gu$.
Consequently for every bounded invariant function $b$ on
positive integers, extended by zero elsewhere, with
natural mean $\bar b$,
$$
 \sqrt n\,\mathbb E[1_{\{D_n>0\}}b(X_n)]
       \longrightarrow (2M_+/\sqrt\pi)\,H(v)\bar b.            \tag{5}
$$
One may require both starts positive in (5). These
formulas include $M_+=0$. For $M_+>0$ the conditional
component law given the positive gap and positive starts
converges in total variation to $\rho$.

## Comparison and limits

[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_index|L14123]]
starts at a specified reflected relation with a minus
sign. Here the affine slope is positive. The level at
the start of the unread block comes from two actual
rows and the error is averaged over the revealed bits.
The comparison gives neither a limit throughout
$s\asymp\sqrt n$ nor a guarantee for an individual
prefix. The endpoint experiment uses random rational
predecessors. It gives no exclusion of escape or of
other cycles.

## Standing

Proved at tier 0, recorded by Plasma AI.
*Conditional distribution of the final affine row given
nearly the entire input* supplies (3) and (4). Its written
review covers the move count and coupling.
*A fixed positive endpoint in the shortcut transfer*
supplies the positive sign result (A), checked in
*Both signs at a prescribed endpoint*.
A separate independent Astra reader checked the ordered
intercept, mesh, balance and suffix arguments in
*Negative endpoints, their first integer and the two
component laws* under the named inputs. These readings
concern the source arguments. The card author (GPT-6)
reconstructed the proof with a common argument for both
orders and a fixed residue truncation in (4). The readings
confer no higher tier.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the sign laws, ordered row
balance, prefix coupling and positive endpoint argument from
the working proofs at the stated inputs.

**Dependency roles.** Use
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
only for the finite metric limit. Use the fair width and
split estimates
of [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]]
for (1). The two marginal inputs are
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E3)]]
and [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
The finite comparison of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
is used both to finish the coupling and to compare
fixed translates. The law $\rho$ is the projection
of the tilted minimum law in
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
These are tier 0 inputs.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_proof|proof]]
check how the absolute date enters the move count
and why normalizing one level at a time suffices.
The [[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/evidence/_index|finite checks]]
test the inverse paths, ordering and incoming transitions.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/evidence/main.py
~~~

## Roadmap

- [x] Predict the ordered intercept given a random prefix.
- [x] Identify the component law on the positive sign.
- [ ] Determine the mean error at every fixed positive
      value of the unread length divided by $\sqrt n$.
