---
name: theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities
desc: |
  The signed threshold counts for visitor densities have a
  weighted first norm approximation. It holds for all Lipschitz
  tests at once and gives the constant after the logarithm in
  the signed entropy sum. The escaping component masses remain
  in the answer.
tags: []
sources: []
id: L15317
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Let lambda_y
  be the natural density of starts ever visiting y, date zero
  included. Components group paths meeting at possibly unequal
  dates. Use d_C for their natural densities. All sums over C
  below use only components with no cycle. Put N(t)=#{C:d_C>t},
  F_X(f)=sum_(y<=X)(f(lambda_y)-sum_(Tu=y)f(lambda_u)),
  Z_X(t)=F_X([u>t]), c=ln(4/3)/2. Use Haar z in Z_3 and
  independent gaps g_i of mass 2^(-g) at integers g>=1. Put
  G_i=g_1+...+g_i and W(z)=lim_n (3^n/c) Pr(sum_(1<=i<=n)
  3^(i-1)2^(-G_i)=z mod 3^n) in Haar L^1, taking the probability
  at fixed z. Write D a=(integral_(2/3)^1 a(v)dv minus
  integral_1^2 a(v)dv)/2 and h(s)=-D Pr(W>sv). For fixed
  0<=beta<1 set w(t)=(1+max(0,ln(1/t)))^beta for t>0.
  As X tends to infinity, integral_(0,infinity)
  w(t) abs(Z_X(t)-N(t)+X h(Xt)) dt tends to zero.
  Equivalently F_X(f)=sum_C f(d_C)+X D E[f(W/(Xv))]+o(1)
  uniformly for real locally absolutely continuous f on
  [0,infinity) with f(0)=0 and abs(f')<=w almost everywhere.
  With 0 ln 0=0, F_X(u ln u)=ln X+sum_C d_C ln d_C
  +(ln^2(3/2)+ln^2 2)/(4c)-c E[W ln W]+o(1).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14315, L14411]
created: 2026-12-25T22:01:59Z
updated: 2026-12-25T22:02:04Z
---

# theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_proof|_proof]]: Bound a moment before the tilted minimum and clip the paths
starting there. Compare the signed threshold counts on the
two boundary intervals in first norm. The exact linear term
gives the constant in the entropy sum.

***

**One estimate controls all Lipschitz tests of visitor densities
at once, even when the test changes with the cutoff.**

## Statement

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Write $\lambda_y$ for the natural density of starts that visit
$y$ at any date, including zero. Components group paths that
meet at possibly different dates. Write $d_C$ for the natural
density of a component $C$. **Every sum and count over $C$ below
uses only components without a cycle.** For $t>0$ put
$$
\begin{aligned}
 N(t)&=\#\{C:d_C>t\},\\
 F_X(f)&=\sum_{y\le X}\left(f(\lambda_y)-\sum_{Tu=y}f(\lambda_u)\right),\\
 Z_X(t)&=F_X(u\mapsto [u>t]).
\end{aligned}
$$
Take $c=\ln(4/3)/2$. Use Haar probability on $z\in\mathbb Z_3$.
For independent gaps of mass $2^{-g}$ at each integer $g\ge1$
let $G_i$ be the sum of the first $i$ gaps. Take the probability
over the gaps at fixed $z$ and the limit in Haar $L^1$ in
$$
 W(z)=\lim_{n\to\infty}\frac{3^n}{c}\Pr\left(
 \sum_{i=1}^n3^{i-1}2^{-G_i}\equiv z\pmod{3^n}\right).
$$
For functions of $v$ set
$$
 D a=\frac12\left(\int_{2/3}^1 a(v)\,dv-\int_1^2 a(v)\,dv\right),
 \qquad h(s)=-D\Pr(W>sv).
$$
The probability in $h$ and the expectations below use Haar $z$.

For each fixed $0\le\beta<1$ write
$w(t)=(1+\max(0,\ln(1/t)))^\beta$. As $X\to\infty$,
$$
 \int_0^\infty w(t)\,|Z_X(t)-N(t)+Xh(Xt)|\,dt\to0.             \tag{1}
$$
Equivalently, uniformly over real locally absolutely continuous
$f$ on $[0,\infty)$ with $f(0)=0$ and $|f'|\le w$ almost everywhere,
$$
 F_X(f)=\sum_C f(d_C)+X D\,\mathbb E f(W/(Xv))+o(1).          \tag{2}
$$
For $0\ln0=0$, the signed entropy sum satisfies
$$
\begin{aligned}
 F_X(u\mapsto u\ln u)
 &=\ln X+\sum_C d_C\ln d_C\\
 &\quad+\frac{\ln^2(3/2)+\ln^2 2}{4c}
      -c\,\mathbb E[W\ln W]+o(1).
\end{aligned}                                                    \tag{3}
$$
All terms in the constant are finite.

## What it says

The first term of (2) records the escaping component masses.
The second uses the same ternary distribution for every cutoff.
Taking $\beta=0$ allows every real 1-Lipschitz function vanishing
at zero. For $f(u)=(u-r)_+$ this recovers the uniform cutoff
formula in [[theory/models_computation/tao_power_rate/L15314_moving_cutoffs_for_visitor_densities/_index|L15314 (1)]].
Indeed $h$ is the derivative of the profile there and
$D\,\mathbb E(W/v)=-1$. The derivative of $u\ln u$
grows faster at zero than
any allowed $w$. Its constant in (3) uses the exact total mass
of the visits before a tilted minimum.

## What it does not give

There is no rate here for the full error in (1). The logarithmic
leading term in (3) is the same whether or not a component
escapes. The formulas leave the escaping density undetermined
and do not exclude an additional cycle.

## What was on file and what is new

L14411 counts the escaping components at each fixed threshold
after summing over all sites. Its sharper weighted comparison
uses a choice of tilt and additional inputs. Here a weaker
integrability estimate holds at the tilt used for the
ternary approximation in L14315. The remaining signed count
has a profile on the scale $1/X$, with error tending to zero
in weighted first norm.
[[theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers/_index|L14524]]
sums a fixed power on the odd return graph restricted to escape.
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
estimates neighborhoods of first-visit marks at a target.
The tests here use the densities themselves on both parities
and over all components.

**The search behind "new".** On 2026-12-25 the ledger, theory,
research, and library were searched for visitor densities, mass,
flux, thresholds, entropy, Lipschitz tests, and the comparison
of the threshold counts for all and stopped visits. The comparison
is with the records above. No outside literature search was made.

## Standing

Proved at tier 0. The author derived the fixed-tilt comparison,
the weighted first norm estimate, and the entropy constant.
The prior estimates are taken at their recorded standing.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315]]
supplies the estimates before and after the tilted minimum,
the common approximation on ternary digits, and the law of $W$.
[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_index|L14411]]
supplies the splitting identities, the threshold count, and
the finite covering by paths. Its part (4) is not needed.

## How to verify

In [[theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_proof|the proof]]
check the pre-minimum count also at periodic sites. Check that
the clipping argument bounds the sum over all mergers. In the
last step keep the exact linear term before multiplying it by
$\ln X$. No numerical calculation is required.

## Roadmap

Recovering the escape entropy in (3) from a separate estimate
of the constant would test for escape. The sum over $C$ vanishes
in the absence of escape and is strictly negative if an escaping
component coexists with a positive-density cyclic component.
