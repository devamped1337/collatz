---
name: theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth
desc: |
  One exact generation of the decreasing map gives odd
  representatives of uniform Dyck words. Their reciprocal
  mean separates a Catalan term from the contribution of
  escaping paths. Extra cycles are allowed.
tags: []
sources: []
id: L15873
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. Let P fix
  odd x and send even x to (3x+2^(v_2(x)))/4, with 2^(v_2(x))
  the largest power of two dividing x. Let p be its terminal.
  For m>=1 let b_m(v) count starts first reaching odd v under
  P at step m. Use words of length 2m with m ones and at most
  half ones in every prefix. For one positions h_1<...<h_m
  indexed from zero let r be the odd integer in [1,2*3^m)
  congruent to 4^(-m) sum_(i=1..m) 3^(m-i) 2^h_i mod 3^m.
  Then b_m(v) counts words with r=v mod 3^m. Group T paths
  meeting at possibly different times into components. For
  each escaping component E choose o_E in E and put y_(E,j)=
  p(2^j o_E), j>=0. Multiply 3u/(3u+1) over all odd departures
  u from x in E to get q(x). Put k_E=lim_(X->infinity)
  X^(-1) sum_(x<=X in E) q(x), k=sum_E k_E, c=ln(4/3),
  f(t)=sqrt(2/pi)t exp(-t^2/2). Write L_m(v)=(c/2) sum_(E,j)
  k_E f(j/sqrt(2m)) [y_(E,j)=v], G_m(v)=m(3/4)^m b_m(v)/v,
  H=2^(m^(3/5)). As m tends to infinity, all sums over v being
  on positive odds, sum_(v<=H) abs(G_m(v)-L_m(v))=o(sqrt m).
  Uniformly in finite Y>=1, sum_(v<=Y) (G_m(v)-L_m(v)) equals
  m binom(2m,m)/((m+1)4^m) sum_(v<=Y) 1/v plus o(sqrt m).
  For a uniform word, (3^m/m) E[1/r] tends to (ln 3)/2+c k.
  Also sqrt(m)(3/4)^m sum_(v<=H) b_m(v)/v tends to c k/sqrt(pi).
  Here k=0 iff no orbit escapes. [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13856, L13889, L14133, L14316]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/_proof|_proof]]: Split at the first letter. Group the signed sources by
the maximum and endpoint before taking absolute values.
Integrate a difference of counts on each escaping component
to determine its coefficient.

[[theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/evidence/_index|evidence/]]: Check least odd representatives against descent and compare
each odd root count with a signed sum of reflected counts.

***

**The least odd representative of a uniform Dyck word has
a reciprocal mean whose excess over the main harmonic term
detects escape.**

## Statement

Use positive $T(2x)=x$, $T(2x+1)=3x+2$. Let $P$ fix odd
$x$ and take even $x$ to $(3x+2^{v_2(x)})/4$. Let $p$
be the eventual fixed point. For odd $v$ and $m\ge1$ let
$b_m(v)$ count the positive starts first reaching $v$ under
$P$ at step $m$.

Use words $w$ of length $2m$ with $m$ ones and at most half
ones in every prefix. With the positions $h_i$ of the ones
in increasing order, numbered from zero, put
$$
 A(w)=\sum_{i=1}^m3^{m-i}2^{h_i},\qquad
 r(w)\equiv4^{-m}A(w)\pmod{3^m},\qquad
 1\le r(w)<2\cdot3^m,\quad r(w)\text{ odd}.
$$
Then $b_m(v)$ counts words with $r(w)\equiv v\bmod3^m$.

Two paths are in the same component if they meet, allowing
unequal dates. In every component $E$ without a cycle choose
$o_E\in E$ and put $y_{E,j}=p(2^j o_E)$ for $j\ge0$. For
$x\in E$ multiply $3u/(3u+1)$ over all odd departures $u$
to form $q(x)$. Define
$$
 \kappa_E=\lim_{X\to\infty}\frac1X
               \sum_{\substack{x\le X\\x\in E}}q(x),\qquad
 \kappa=\sum_E\kappa_E,\qquad c=\ln(4/3).
$$
The sum is over escaping components only. Put
$$
 \begin{aligned}
 f(t)&=\sqrt{2/\pi}\,t e^{-t^2/2},\qquad H=2^{m^{3/5}},\\
 G_m(v)&=m(3/4)^m b_m(v)/v,\\
 L_m(v)&=\frac c2\sum_{E,j}\kappa_E f(j/\sqrt{2m})[y_{E,j}=v].
 \end{aligned}
$$
All sums over $v$ below use positive odd integers. As
$m\to\infty$,
$$
 \sum_{v\le H}|G_m(v)-L_m(v)|=o(\sqrt m).                    \tag{1}
$$
Uniformly over finite $Y\ge1$, with $C_m=\binom{2m}m/(m+1)$,
$$
 \sum_{v\le Y}(G_m(v)-L_m(v))
   =\frac{m C_m}{4^m}\sum_{v\le Y}\frac1v+o(\sqrt m).         \tag{2}
$$
Consequently, with the expectation over uniform words,
$$
 \frac{3^m}m\mathbb E\frac1{r(w)}\longrightarrow
   \frac{\ln3}{2}+c\kappa,\qquad
 \sqrt m(3/4)^m\sum_{v\le H}\frac{b_m(v)}v
        \longrightarrow\frac{c\kappa}{\sqrt\pi}.              \tag{3}
$$

## What it says

The mean in (3) uses an unnormalized product mean on each
component. It includes the density of that component.
Either excess in (3) vanishes exactly when every positive
orbit enters a cycle.

## What it does not give

The result permits additional cycles. It supplies no upper
bound forcing $\kappa=0$. The error in (2) is for the scalar
sum. Only (1) allows absolute values at individual sites.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_index|L13846]]
uses independent gaps and a weight involving the real affine
shift. [[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]]
weights binary starts under a prefix restriction. Here a
fixed generation gives the ternary class, and the reciprocal
uses its least positive odd representative.

**The search behind "new".** On 2026-12-27 the ledger,
theory, research, and library were searched for Dyck words,
odd representatives, exact generations, and harmonic sums.
This is a corpus comparison only.

## Standing

Proved, tier 0. A Codex (GPT-6) working argument supplied
the Dyck law and the signed recurrence. The Codex (GPT-6)
card author read the argument and derived the proof here,
including both truncations and the component constant. No
independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** All inputs are tier 0.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
controls a signed input trit grouped by the endpoint, excess,
and maximum.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the product away from zero on escape.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive component density.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
gives weak convergence of the product on each such component.
The author checked these inputs at the stated scopes and
did not derive them here.

## How to verify

Check the first forbidden departure, the signed term in
(5), the two ranges of short dates, and the grouping before
integrating in the [proof](_proof.md).
The [[theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/evidence/_index|finite checks]]
compare direct descent, word inversion, and the signed recurrence.

## Roadmap

An upper bound of $(\ln3)/2$ on the lower limit of the
first statistic in (3) would exclude escape.
