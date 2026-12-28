---
name: theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites
desc: |
  At large odd depth, product crossings far below the transition
  have a periodic profile at each odd cycle site. On an extra
  cycle the least period equals the log lap product. The sum of
  the profiles on each cycle is constant. Whether an extra
  cycle exists remains open.
tags: []
sources: []
id: L15383
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers and its
  odd return S. Put ell(y)=ln(1+1/(3y)) on odds, c=ln(4/3)/2,
  B=ln(29/20), Q_n(x)=exp(sum_(i<n) ell(S^i x)) on odd x.
  At integer n>=1 and t>=B sum 1/x on odd x with
  Q_n(x)<=exp(t)<Q_(n+1)(x) at y=S^n x to get M_(n,y)(t).
  It vanishes off periodic sites. For each cycle C write p
  for its odd count, d_C for its natural basin density,
  L=sum_(odd y on C) ell(y) and b_C=L/p. At such a y let
  eta_(m,y) give 1/x at 1/Q_m(x) on odd first visitors at
  S-depth m. On all positive visitors through X place unit
  mass at ln Q up to first arrival modulo L, ignoring initial
  halvings. Let nu_y be the weak limit after division by X
  as X tends to infinity.
  (a) With s=t-n b_C the mass equals the sum over m>=0,
  m=n mod p, of eta_(m,y) on [exp(-mb_C-s),exp(-mb_C-s+ell(y))).
  Sum_C sup_(n,t) sum_(odd y on C) M_(n,y)(t) is finite.
  At one the profile in s has infinitely many jumps in
  (0,ln(4/3)) for n>=2.
  (b) Put g_y(t)=c nu_y((t-ell(y),t] mod L), using a full
  circle when ell(y)=L. For levels t=t_(n,C)>=B with
  |t-n b_C| tending to infinity on every fixed C, the masses
  differ in sum norm by o(1) from [t<n b_C]g_y(t) over all
  odd cycle sites as n tends to infinity. Each g_y is continuous
  with derivative zero almost everywhere and mean c d_C ell(y)/L.
  Their sum on C is c d_C. At y>1 the least period is L.
  The same comparison holds averaging both profiles in t+u
  against 2 exp(-u) on 0<=u<=ln 2, with the original indicator.
  The averaged g_y has the same least period at y>1.
  Restricting starts to total duration <=8n shortcuts for the
  n odd returns preserves these limits. For full or restricted
  sharp masses the vector converges in sum norm at t=ln 2 to
  g_y(ln 2) on odd cycle sites, zero elsewhere. At
  t=floor(sqrt n) ln 2 it converges in sum norm iff there
  is no extra cycle. At either level the total tends to c
  times the density of bounded orbits.
  (c) Keep odd x with y=S^n x<2*3^n and duration <=8n.
  Let a>=0 and r>=1 be integers depending on n with r tending
  to infinity. Use F=1_[0,1) or F(u)=max(0,1-|u-2|). Set
  P_r(v)=sum_(i=1)^r v^i/i, d_r(y)=P_r(1/(3y+1))/P_r(1/2).
  Place d_r(y) F((floor(log_2 Q_n(x))-a)/r)/(r x) at y.
  The vector differs by o(1) in sum norm from the measure
  giving each odd cycle site c d_C ell(y)/L times the integral
  of F up to (n b_C-a ln 2)/(r ln 2), and zero elsewhere.
  For the tent or a>=1 the finite mass is zero off cycles.
  With a=0 and r=floor(sqrt n) the tent eventually gives
  positive mass at every fixed odd periodic site. For this
  same tent, if a positive start x misses one, the limiting
  mass at one is below c by at least an absolute positive
  constant times 1/x.
  [map: positive odd return S of shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13797, L13889, L14158, L14169]
created: 2026-12-26T10:17:02Z
updated: 2026-12-26T10:17:02Z
---

# theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/_proof|_proof]]: First visits resolve the phase at each cycle site. Consecutive
product intervals at a strict arrival cut give a summable bound
over cycles. Averaging and rounding give the rational windows.

[[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/evidence/_index|evidence/]]: Test the ordinary transition at its jumps, compare four
observations in forward and inverse order, and check the
arc convention on a separate three-site lap.

***

**A sharp crossing keeps each odd cycle site's phase, while a
growing window divides basin mass in proportion to the
logarithmic correction at each site.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. On positive
odds put $Sx=(3x+1)/2^{v_2(3x+1)}$. Write
$$
 \ell(y)=\ln(1+1/(3y)),\qquad
 Q_n(x)=\exp\left(\sum_{i=0}^{n-1}\ell(S^i x)\right).
$$
An even start first goes to its odd part without any charge.
Set $c=\frac12\ln(4/3)$ and $B=\ln(29/20)$. For an integer
$n\ge1$ and a real log level $t\ge B$ form
$$
 M_{n,y}(t)=
 \sum_{\substack{x\ {\rm odd},\ S^n x=y\\
                 Q_n(x)\le e^t<Q_{n+1}(x)}}\frac1x .
$$
All sums over starts are on positive integers. Use the sum of
absolute values for the norm of a site vector.

For each cycle $C$ of $T$, let $C_o$ be its odd sites and $d_C$
the natural density of all starts eventually reaching $C$. Write
$p=|C_o|$, $l=|C|$, and
$$
 L=\sum_{y\in C_o}\ell(y)=l\ln2-p\ln3,\qquad b_C=L/p .
$$
Symbols $L,p,l$ are local to $C$. The cycle of one is $\{1,2\}$.
Every other cycle is called extra.

**(a) Exact profile.** Only periodic sites have positive mass.
Let $\eta_{m,y}$ give mass $1/x$ at $1/Q_m(x)$ for each odd
start whose first visit to $y$ occurs at odd depth $m$, including
$m=0$. For $y\in C_o$ put $s=t-nb_C$. Then
$$
 \begin{aligned}
 I_m(s)&=[e^{-mb_C-s},e^{-mb_C-s+\ell(y)}),\\
 M_{n,y}(t)&=\sum_{\substack{m\ge0\\m\equiv n\bmod p}}
                  \eta_{m,y}(I_m(s)).
 \end{aligned}                                                   \tag{1}
$$
Even for $y=1$ and $n\ge2$ there are infinitely many jumps in
$0<s<\ln(4/3)$. There is a common bound
$$
 \sum_C\sup_{n\ge1,\ t\ge B}\sum_{y\in C_o} M_{n,y}(t)<\infty .
                                                                    \tag{2}
$$

**(b) Site phases.** For $y\in C_o$ consider all starts through
$X$ that visit $y$. At first arrival put unit mass at the natural
log of the product up to but excluding $y$, reduced modulo $L$.
Divide the measure by $X$. Write $\nu_y$ for its weak limit as
$X\to\infty$. It has mass $d_C$. Define
$$
 g_y(t)=c\,\nu_y\big((t-\ell(y),t]\bmod L\big).
$$
An arc of length $L$ denotes the full circle. Each $g_y$ is
continuous with derivative zero almost everywhere, and
$$
 \sum_{y\in C_o}g_y(t)=c d_C,\qquad
 \frac1L\int_0^L g_y(t)\,dt=c d_C\,\frac{\ell(y)}L .
$$
At every odd site of an extra cycle the least positive period
of $g_y$ is $L$.

For log levels $t=t_{n,C}\ge B$ chosen separately by cycle, assume
$|t_{n,C}-nb_C|\to\infty$ on each fixed cycle. Then as $n\to\infty$,
$$
 \sum_C\sum_{y\in C_o}
 \left|M_{n,y}(t)-[t<nb_C]g_y(t)\right|\to0 .                      \tag{3}
$$
The same holds replacing both $M_{n,y}$ and $g_y$ by their
averages under
$$
 f(t)\longmapsto\int_0^{\ln2}2e^{-u}f(t+u)\,du
$$
with $[t<nb_C]$ unchanged. The averaged $g_y$ still has least
period $L$ on every extra cycle. Thus for either observation
the vector of cycle totals differs by $o(1)$ in sum norm from
$(c d_C[t<nb_C])_C$.

The limits hold also if the first $n$ odd returns must take at
most $8n$ shortcut steps. At a common rational $R=e^t$ the
restricted sums, sharp or averaged, use only rational arithmetic.

At $R=2$ the sharp site vector tends in sum norm to
$(g_y(\ln2))_y$, extended by zero off cycles. At
$R=2^{\lfloor\sqrt n\rfloor}$ it converges in sum norm exactly
when there is no extra cycle. In both cases its total tends to
$c\sum_C d_C$, with or without the duration bound.

**(c) Rational windows.** Take integers $a=a_n\ge0$ and
$r=r_n\ge1$ with $r_n\to\infty$. Put
$$
 \begin{aligned}
 A&=a\ln2,\qquad W=r\ln2,\\
 P_r(v)&=\sum_{i=1}^r v^i/i,\qquad
 d_r(y)=\frac{P_r(1/(3y+1))}{P_r(1/2)} .
 \end{aligned}
$$
Use either $F=\mathbf1_{[0,1)}$ or $F(u)=(1-|u-2|)_+$, and set
$H(v)=\int_{-\infty}^v F(u)\,du$. For each odd $x$ with $y=S^nx$
below $2\cdot3^n$ and duration at most $8n$ for those $n$ returns,
put mass
$$
 \frac{d_r(y)}{rx}\,
 F\left(\frac{\lfloor\log_2 Q_n(x)\rfloor-a}{r}\right)
                                                                    \tag{4}
$$
at $y$. As $n\to\infty$ this measure differs in sum norm by $o(1)$
from the measure supported on odd cycle sites with masses
$$
 c d_C\,\frac{\ell(y)}L\,
 H\left(\frac{nb_C-A}{W}\right),\qquad y\in C_o .                    \tag{5}
$$
This allows $nb_C$ inside the window. The tent, or a rectangle
with $a\ge1$, gives zero off cycles at every depth.

## What it says

For the tent with $a=0$ and $r=\lfloor\sqrt n\rfloor$, every
fixed periodic odd site eventually receives positive mass.
The limiting mass at one is $c$ times the density reaching one.
The limiting mass above one is $c$ times the density reaching
extra cycles. Subtracting the limiting total from $c$ gives $c$
times the density of escape. The same three scalar limits hold
for the sharp sums at $R=2$. If any positive start $x$ misses
one, the limiting mass at one is below $c$ by at least a
constant times $1/x$, with an absolute positive constant.

One finite implementation uses reversed gaps $g_i\ge1$. For
each word with partial sums $h_i=\sum_{j=1}^i g_j$ and $h_n\le8n$
compute
$$
 Y=\sum_{i=1}^n3^{i-1}2^{-h_i},\quad
 v=y-Y,\quad x=2^{h_n}v/3^n ,
$$
using the unique odd $y$ in $(0,2\cdot3^n)$ congruent to $Y$
modulo $3^n$. The sharp test is $y/v\le R<(y+1/3)/v$.
For (4) use $Q_n(x)=y/v$, taking the floor of its binary
logarithm by integer comparisons. Neither calculation needs
the list of cycles.

## What it does not give

At bounded distance from $nb_C$ the indicator in (3) can fail
even on the cycle of one. A single phase need not give the
period average at an extra site. The estimates give no uniform
date at which all periodic sites are seen, and no proof that
the limiting mass at one reaches $c$.

## What was on file and what is new

[[theory/g2_divergence/L14053_moving_levels_of_first_crossings/_index|L14053]]
gives moving levels at a fixed shortcut time. Its profile on a
bounded interval of offsets has finitely many steps. Formula (1)
uses odd depth, where a single site can have infinitely many
parents. [[theory/g2_divergence/L14052_cycle_densities_from_fixed_differences/_index|L14052]]
tests extra cycles by convergence of six-step differences of
polygonal terminal measures. Here the test uses positive
masses at one depth.

[[theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_index|L13846]]
uses the same representative and gives a weak law after scaling
the log product by depth.
[[theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums/_index|L14521]]
recovers basin densities using $Q_n>n+1$, with uniform limiting
mass among the odd sites of each cycle. Here each sharp site
has a phase function, and averaging over a growing log interval
gives weights proportional to $\ell(y)$ even when the width
grows arbitrarily slowly.

**The search behind "new".** On 2026-12-26 a search of the
ledger, theory, research, and library Markdown covered moving
levels, first crossings at odd depth, logarithmic laps, and the
product comparisons with $29/20$. The comparison above concerns
those results. No literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. A supplied working text
gives the averaged component law and the square-root tent.
An anonymous report examined those arguments. The source writer
and reader models and the reader's independence from the writer
and the card author are unestablished. A separate Astra reader
rederived both results, obtained the rectangular extension, and
derived a sharp component test by signed sums. The card author
(Astra) checked these arguments and derived the exact transition,
the site phases and their least periods, the bound (2) by strict
arrivals, and the window limits from the sharp test. No independent
verification record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the positive component densities and their sum.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the product before repetition away from one.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the first-arrival law, its null support, and its generators.
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
gives interval convergence at each fixed periodic odd target.
Its proof also yields the strict arrival bound for (2) in
`paper/parts/p04_backward_tree/odd_first_visits.tex`.
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
bounds the contribution of low product values when $a=0$.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/_proof|proof of the profile and the window limits]].
Run the [[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/evidence/_index|finite arithmetic checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/evidence/main.py
```

## Roadmap

Proving convergence of the sharp site vector at
$R=2^{\lfloor\sqrt n\rfloor}$ would settle
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 on extra cycles]].
Proving a total mass with upper limit at least $c$ at $R=2$
would settle [[theory/spine_potential/L529_no_divergent_orbit/_index|L529 on escape]].
For the full conjecture it suffices to reach that upper limit
at one alone. Equivalently, for every $k\ge1$ the mass at site
one under the square-root tent must exceed $P_k(1/4)/2$ at
some depth $n\ge k$.
