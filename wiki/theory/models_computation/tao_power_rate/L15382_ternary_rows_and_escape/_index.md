---
name: theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape
desc: |
  Positive peaks of signed ternary increments follow one tail
  per escaping component above the chosen threshold. A second
  observation of the gap words measures how many phases of each
  tail eventually stay in a prescribed set.
tags: []
sources: []
id: L15382
statement: |
  Let S take a positive odd x to the odd part of 3x+1. Use
  relative natural densities on positive odds. Put c=ln(4/3)/2.
  Take independent gaps with Pr(g=j)=2^(-j), j>=1, partial
  sums h_i, Y_i=sum_(k=1..i) 3^(k-1)2^(-h_k), A_i=3^i/2^(h_i).
  Put R_i(y)=3^i Pr(Y_i=y mod 3^i), R_0=1 and
  a_n(y)=[y<=3^n](R_(n+1)(y)-R_n(y))/y for odd y>0, n>=0.
  In each escaping component C under meeting at possibly unequal
  dates choose one ray z_(C,k), k>=0. Give x in C level k-j
  if S^j x=z_(C,k). Put p(x)=product_(i>=0) 3S^i x/(3S^i x+1).
  (a) The sums v_(C,q) of p(x)/x at integer level q are finite.
  The difference u_(C,q)=v_(C,q-1)-v_(C,q) equals the sum
  of ((x mod 3)-1)p(x)/x at level q. These differences are
  absolutely summable over C,q. Their signed sum on C is c
  times the mean of [x in C]p(x), at least 20c/29 times
  the positive density of C. As n tends to infinity,
  a_n differs by o(1) in sum norm from the masses u_(C,q)
  at z_(C,n+q) with n+q>=0. The maximum of a_n through 3^n
  tends to sup({0} union {u_(C,q)}), zero iff no orbit escapes.
  (b) Use f(s)=max(s,0) or |s| and m_C=max_q f(u_(C,q)).
  The peaks m_C are positive and summable. Write
  H(y)=sup_(n>=0) f(a_n(y)) and P_e={y:H(y)>e}.
  As k tends to infinity H(z_(C,k)) tends to m_C.
  For e>0, P_e lies in the rays with m_C>=e up to finitely
  many exceptions and contains the rays with m_C>e up to
  finitely many omissions. Part (b) holds also dropping the
  cutoff y<=3^n in H.
  (c) For fixed integer b>=1 sum over gap words of length N=bn
  with h_N<=8N and odd y in [1,3^N] congruent to Y_N mod 3^N.
  Put x_i=(y-Y_i)/A_i and t=sum_(k=1..n) 3^(-x_(bk)).
  The sum of 1/x_N times the indicator of [t,t+3^(-y)),
  divided by bc, tends in local L^1 on [0,infinity) to a
  probability survival function. Its atom at infinity is the
  cyclic basin density. Its finite part codes a measure nu_b
  on subsets K of odd sites via sum_(x in K) 3^(-x).
  For finite nonempty F, nu_b{K:F is a subset of K} is zero
  unless F lies on an escaping S^b path. Then it is 1/b
  times the density visiting the first site of F under S.
  For any set D of odd sites, as e decreases to zero the
  nu_b mass with K intersect P_e infinite and all but finitely
  many of that intersection in D tends to sum_C d_C r_C/b,
  with d_C the density of escaping C and r_C the number of
  residue classes of k mod b eventually in D along its ray.
  For b=2 and D={9,11 mod 16}, r_C<=1 and the limit is positive
  iff some integer M>=2 starts an infinite integral path
  8M'=9M-d with all digits d in {0,1}. [map: odd return S]
status: proved
tier: 0
depends_on: [L13778, L13889, L14158, L14169, L14170, L15105]
created: 2026-12-26T10:14:22Z
updated: 2026-12-27T07:08:27Z
---

# theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/_proof|_proof]]: Transport the signed sources to their levels on escaping rays.
Group the reciprocal sources into blocks to sample at any fixed
stride. First visits identify the code law on finite sets.

[[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/evidence/_index|evidence/]]: Recover five signed ternary rows by discounting parents, check
three sampling strides, and realize short binary words.

***

**Above any fixed positive threshold, late entries of the signed
row lie on finitely many escaping tails. Their locations select
the forward part of a sampled path.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. On positive
odds write $Sx=(3x+1)/2^{v_2(3x+1)}$ and
$$
 c=\tfrac12\ln(4/3),\qquad
 p(x)=\prod_{i\ge0}\frac{3S^ix}{3S^ix+1}.
$$
Sites and starts below are positive odd integers. Use their relative
natural densities and means. Members of a component meet at possibly
different dates. Each component either reaches a cycle or escapes to
infinity. Write $d_C$ for its density, $E$ for the set of escaping
starts and $d_E$ for their total density.

Take independent positive integer gaps with probabilities $2^{-g}$.
Put $h_i=\sum_{k=1}^i g_k$ and
$$
 Y_i=\sum_{k=1}^i3^{k-1}2^{-h_k},\qquad A_i=3^i2^{-h_i}.
$$
Use modular inverses of two in the congruences. Define
$$
 \begin{aligned}
 R_i(y)&=3^i\Pr(Y_i\equiv y\bmod 3^i),\qquad R_0=1,\\
 D_i(y)&=R_i(y)-R_{i-1}(y)\quad(i\ge1),\\
 a_n(y)&=[y\le3^n]D_{n+1}(y)/y\quad(n\ge0).
 \end{aligned}
$$

**(a) Location and sign.** In each escaping component $C$ choose
a ray $z_{C,k}=S^k z_{C,0}$, $k\ge0$. For $x\in C$ put
$L(x)=k-j$ when $S^jx=z_{C,k}$. For $q\in\mathbb Z$ let
$$
 v_{C,q}=\sum_{x\in C,\ L(x)=q}\frac{p(x)}x,\qquad
 u_{C,q}=v_{C,q-1}-v_{C,q}.
$$
The level sums are finite. The signed differences are absolutely
summable over $C,q$, and
$$
 \begin{aligned}
 u_{C,q}&=\sum_{x\in C,\ L(x)=q}
                 ((x\bmod3)-1)\frac{p(x)}x,\\
 \sum_q u_{C,q}&=c\,d(1_C p)\ge\tfrac{20}{29}c\,d_C>0 .
 \end{aligned}                                                     \tag{1}
$$
Here $d(f)$ denotes the mean of $f$ including zeros outside its
support. With $\delta_y$ a unit point mass and the norm the sum
of absolute values,
$$
 \left\|a_n-\sum_{C,q:\ n+q\ge0}
              u_{C,q}\delta_{z_{C,n+q}}\right\|_1\to0.           \tag{2}
$$
In particular
$$
 \lim_{n\to\infty}\max_{y\le3^n}\frac{D_{n+1}(y)}{y}
   =\sup\big(\{0\}\cup\{u_{C,q}\}_{C,q}\big).                    \tag{3}
$$
A zero lower limit is equivalent to absence of escape. Each fixed
site gives limit zero in either case.

**(b) Large sites.** Use $f(s)=\max(s,0)$ or $f(s)=|s|$. Set
$$
 m_C=\max_q f(u_{C,q}),\quad H(y)=\sup_{n\ge0} f(a_n(y)),
 \quad P_e=\{y:H(y)>e\}.
$$
Each $m_C$ is positive, $\sum_C m_C<\infty$, and
$H(z_{C,k})\to m_C$. For every $e>0$, up to finitely many
sites on either side,
$$
 \bigcup_{m_C>e}\{z_{C,k}:k\ge0\}
 \ \subseteq\ P_e\ \subseteq\
 \bigcup_{m_C\ge e}\{z_{C,k}:k\ge0\}.                            \tag{4}
$$
All assertions about $H,P_e$ also hold with $D_{n+1}(y)/y$
in place of $a_n(y)$.

**(c) Sampling every $b$ returns.** Fix an integer $b\ge1$.
At $N=bn$, $n\ge1$, use all gap words with $h_N\le8N$.
Take every odd $y\le3^N$ congruent to $Y_N$ modulo $3^N$.
For each such word $w$ and site put
$$
 x_i=(y-Y_i)/A_i,\qquad t=\sum_{k=1}^n 3^{-x_{bk}} .
$$
These $x_i$ are positive odd integers with $x_0=y$. Define
$$
 J_{n,b}(s)=\frac1{bc}\sum_{w,y}
            \frac{[t\le s<t+3^{-y}]}{x_N}.                      \tag{5}
$$
Sum once per word and site. The weights already include the gap
probabilities. On every bounded interval of $s\ge0$ the functions
converge in $L^1$ to $\Pr(Z_b>s)$ for a law on $[0,\infty]$.
Its mass at infinity is $1-d_E$. The finite part is the image of
a measure $\nu_b$ on subsets $K$ of the odd sites by the injective map
$$
 K\longmapsto \sum_{x\in K}3^{-x}.
$$
For nonempty finite $F$, $\nu_b\{K:F\subseteq K\}=d(y)/b$
if $F$ lies on an escaping $S^b$ path with first member $y$
of $F$, and zero otherwise. Here $d(y)$ is the relative density
of starts ever visiting $y$ under $S$.

For any fixed set $D$ of odd sites, let $r_C$ count those
$i\in\{0,\ldots,b-1\}$ with $z_{C,i+bk}\in D$ for all large $k$.
Let $E_e(D)$ be the event that $K\cap P_e$ is infinite and
$(K\cap P_e)\setminus D$ is finite. For either sign convention
and either cutoff in (b),
$$
 \lim_{e\downarrow0}\nu_b(E_e(D))=\sum_C d_C\,r_C/b .             \tag{6}
$$
The sum is over escaping components. For $b=2$ and
$D=\{9,11\bmod16\}$ one has $r_C\le1$. The limit is positive
exactly when some integer $M_0\ge2$ admits an infinite sequence
of integers with
$$
                 8M_{i+1}=9M_i-d_i,\qquad d_i\in\{0,1\}.
$$

## What it says

Any escaping orbit forces a positive limiting peak even though
the increment at every fixed positive odd site tends to zero.
By (2), for any fixed tolerance all but that much absolute
mass lies on a finite list of rays at fixed offsets from the date,
for all sufficiently large dates. Summing (1) and (2) gives
$$
 \lim_n\sum_y a_n(y)=c\,d(p),\qquad
 \lim_n\sum_y |a_n(y)|=\sum_{C,q}|u_{C,q}|.
$$
For the first identity use the summable component densities to
truncate $0\le p\le1$, which vanishes on cyclic components. By
equation (2) in the proof of
[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105 on the same signed sources]],
the signed limit is also
$$
                 c-\sum_y\frac{\lim_n R_n(y)}{y(3y+1)}.
$$
The restriction on $a_n$ matters for sums of absolute values.

The law in (5) determines the measure on sets without ordering
their sites. Intersecting with $P_e$ keeps a forward tail in
each selected component. In the binary case (6) is half the
density of starts in components admitting a tail in the blocks
$101$ and $110$ of shortcut parities. Indeed successive odd gaps
$(2,1)$ and $(1,2)$ give just those blocks. In an infinite
concatenation each next block starts odd, fixing the last gap
of the preceding block.

## What it does not give

Fixed-site convergence alone cannot decide (3). Nothing here
forces the peak limit to be zero or rules out extra cycles.
The event in (6) concerns the limiting measure. Testing infinite
intersection on any finite list of sampled sites would always
give zero. The result does not turn arbitrarily long finite
binary words at varying starts into one infinite path.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_index|L13808]]
maximizes the drop to a minimum over lifts. Formula (3) uses the
signed change at the same positive integer. The proof of
[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105]]
already groups the signed sources by eventual equality at a common
date and computes the limiting sum of squares. Formula (1) gives
each coefficient from the level itself and (4) describes all
sites where any row is large.
[[theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_index|L14536]]
uses reciprocal masses without the product discount and takes
differences of threshold counts.

[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
already detects escape by the scalar defect above.
[[theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_index|L15320]]
recovers the same first product moment at fixed shortcut length
with varying odd count. Here (5) and (6) distinguish phases of
a tail at a prescribed stride in odd returns. The two binary
blocks and the change of variable are those in the roadmap of
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 on a single integer start]].

**The search behind "new".** On 2026-12-26 the search of the
ledger, theory, research, and library Markdown covered ternary
densities, lifts, adjacent rows, signed sources, discounted levels,
path codes, escape masks, and the binary recurrence with coefficients
eight and nine. The comparison also used the inverse mass and odd
first visit arguments in Part IV of the paper. No literature search
was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The supplied working
text gives the signed peak, the large-site description, and the
sampled mask test. An anonymous reader examined those arguments.
The writer's and reader's models and the reader's independence
from the writer and the card author are unestablished. The card
author (Astra) read the working proof and rederived the signed
row and mask results. A separate Astra reader also derived the
discounted level identity and the equal phase weights. The card
author grouped the sources into blocks, obtained the finite set
probabilities and proved that at most one binary phase qualifies.
A further Astra reader checked all three parts against their
stated inputs.
No independent verification record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives positive component densities with sum one.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction on a nonrepeating orbit.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the natural first-visit measure at a unit.
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
recovers this measure at each fixed target with reciprocal
weights. The proof of
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]]
supplies the reciprocal sources and their masses on components.
The proof of
[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105]]
supplies the discounted sources and their signed sum.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/_proof|proof of the level identities and the law on sets]].
The [[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/evidence/_index|finite checks]]
compare five ternary rows with parent transport, test three
strides and check the binary mask. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/evidence/main.py
```

## Roadmap

A subsequence on which the signed maximum in (3) tends to zero
would prove
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529 on escaping orbits]].
The peak criterion concerns one row. For a different target
involving accumulated harmonic excess see [[research/kills_and_linear_floor/open_leads|item 9 on density tests]].
The complementary
[[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/_index|L15383 uses positive crossings to recover cyclic mass]].
A related sum at finite depth over all odd starts is given in
[[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/_index|L14723 (b), the signed form at depth n]].
With $p_n(x)=\prod_{i<n}3S^ix/(3S^ix+1)$, the sum of
$((x\bmod3)-1)p_n(x)/x$ over the positive odd $x\le X$ tends to
$c-\sum_yR_n(y)/(y(3y+1))$ as $X$ tends to infinity.

For [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the two-block exclusion]]
it suffices to prove zero mass in (6) for $b=2$ and the stated
mask. One approach would be to find thresholds $e_j\downarrow0$
for which almost every sample with infinite intersection at $e_j$
contains infinitely many selected sites outside the mask.
