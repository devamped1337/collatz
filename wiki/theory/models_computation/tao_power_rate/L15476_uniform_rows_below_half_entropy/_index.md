---
name: theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy
desc: |
  Below the bias where binary entropy equals twice the
  trit cost, normalized inverse counts converge uniformly
  at every root. The leaf test keeps an entire history of
  counts on a fixed grid. The endpoint is excluded.
tags: []
sources: []
id: L15476
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Let h be binary entropy in nats and h(p2)=2p2 ln 3, 0<p2<1.
  For p in a compact interval I inside (0,p2), q=1-p, set
  A_p g(y)=q g(2y)+3p [y=2 mod 3] g((2y-1)/3) on Z_3.
  Use supremum norm, also Wiener norm when I lies inside (0,1/5).
  Rapid means O_A((1+m)^(-A)) for every A>0 uniformly on I.
  (a) With s_j the one positions from 1 of independent bits of
  bias p, sum 3^(j-1)2^(-s_j) has continuous Haar density F_p,
  smooth in p in the indicated norm, zero on 3 Z_3 and bounded
  below by a positive constant on the units uniformly on I.
  A_p^m g converges to F_p times the Haar mean of g rapidly
  with every fixed p derivative for fixed locally constant g.
  For fixed continuous g convergence holds in supremum norm.
  (b) Record cumulative counts V at positive dates m,m-B,...
  for every sufficiently large fixed integer B. At p=1/4
  alone every B>=258 suffices.
  On each possible history v with total i let D_v(b,u) be 3^(i+b)
  times the conditional probability given v of y equal to the
  m-bit offset plus 3^i 2^(-m)u mod 3^(i+b). Write D_v=D_v(0,0).
  The sum over v of the supremum over p in I, integers b>=0 and
  residues u mod 3^b of p^b Pr_p(V=v) ||D_v(b,u)-D_v|| is rapid.
  This includes recording only the total i.
  (c) Let M_B be the essential supremum of the Haar density of
  the offset given all successive B-bit counts, infinity if no
  bounded density exists. For v>0 and all sufficiently large B
  depending on v and I, sup_(p in I) E_p M_B^v is finite iff
  3^v max I<1. If 3^v max I>=1 it is infinite for every B.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15477]
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_proof|_proof]]: Pair neighboring blocks at a fixed count grid. Average
the oscillation of the resulting density, and force ones
after the cut to translate the source class. Keeping the
forcing cost inside the sum permits all precisions at once.

[[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/evidence/_index|evidence/]]: Check the rational entropy comparison at spacing 258.
Compare every leaf class on short words with the affine
formula and the translation from a string of ones.

***

**The normalized inverse count has a continuous leading coefficient at
every root, including one, throughout an interval of biases.**

## Statement

Assume the rational Subspace Theorem at infinity, two, and three.
Use natural logarithms. Let $h(p)=-p\ln p-(1-p)\ln(1-p)$ and
define $p_2$ by $h(p_2)=2p_2\ln3$ in $(0,1)$. Fix a compact
interval $I$ inside $(0,p_2)$ and put $q=1-p$. For $p\in I$ let

$$
 A_p g(y)=qg(2y)+3p\,\mathbf1_{y\equiv2\bmod3}g((2y-1)/3)
 \quad (y\in\mathbb Z_3).
$$

Use the supremum norm, and also the Wiener norm if
$I\subset(0,1/5)$. The latter sums the absolute Fourier
coefficients over all characters of $\mathbb Z_3$. Use Haar
probability $\lambda$ on the whole ring. A bound in $m$ is
*rapid* if it is $O_A((1+m)^{-A})$ for every $A>0$, uniformly
on $I$ at fixed auxiliary parameters.

**(a) Uniform rows.** In independent bits of bias $p$ let $s_j$
be the positions of ones starting at one. Put

$$
 Y_m=\sum_{s_j\le m}3^{j-1}2^{-s_j},\qquad Y=\lim_m Y_m.
$$

The law of $Y$ has a continuous density $F_p$ with respect to
$\lambda$. It vanishes on $3\mathbb Z_3$ and has a strictly positive
lower bound on the units, uniform on $I$. The map $p\mapsto F_p$
is smooth in the indicated norm. For every fixed locally constant
$g$ and nonnegative integer $k$,

$$
 \left\|\partial_p^k
       \left(A_p^m g-F_p\int g\,d\lambda\right)\right\|
       \ll_{I,k,g,A}(1+m)^{-A}.
$$

For every fixed continuous $g$ the same convergence at $k=0$
holds in supremum norm, without a rate.

**(b) Keeping counts on a grid.** For a fixed positive integer
$B$ record the cumulative counts $V$ at the positive dates
$m,m-B,\ldots$ in the bit sequence. Include the empty history
at $m=0$. Given a possible history $v$ with total $i$, set

$$
 D_v(b,u)(y)=3^{i+b}\Pr\left(
   y\equiv Y_m+3^i2^{-m}u\bmod 3^{i+b}\mid V=v\right),
 \qquad D_v=D_v(0,0).
$$

The conditional law is uniform on the words with that history.
For every sufficiently large fixed $B$ depending only on $I$,

$$
 \sum_v\sup_{\substack{p\in I,\ b\ge0\\u\bmod3^b}}
     p^b\Pr_p(V=v)\|D_v(b,u)-D_v\|
    \ll_{I,B,A}(1+m)^{-A}                                       \tag{1}
$$

where $b$ ranges over the integers. For $I=\{1/4\}$ every
$B\ge258$ works. One may also keep just the total. In particular
write $D^{b,u}_{m,i}$ for the corresponding function given only
the total $i$, and $D^0_{m,i}$ at $b=0$. For fixed $C>0$,

$$
 \sum_{i=0}^m\sup_{p\in I}\binom mi p^i q^{m-i}
   \max_{\substack{0\le b\le C\ln(m+2)\\u\bmod3^b}}
         \|D^{b,u}_{m,i}-D^0_{m,i}\|
   \ll_{I,C,A}(1+m)^{-A}.                                        \tag{2}
$$

**(c) Conditioning on the counts.** Give the count in each of
the successive disjoint blocks of $B$ bits starting at bit one.
Let $M_B$ be the essential supremum of the resulting conditional
density, set to infinity if no bounded density exists. For each
$v>0$ and all sufficiently large $B$ depending on $v,I$,

$$
 \sup_{p\in I}\mathbb E_p M_B^v<\infty
           \quad\Longleftrightarrow\quad 3^v\max I<1 .
$$

When the strict test fails, the supremum is infinite for
every $B\ge1$.

## What it says

Use $T(2z)=z$, $T(2z+1)=3z+2$ on positive integers. Let $J_m$
count odd departures before step $m$. At every positive integer
$y$ the full row is

$$
 A_p^m1(y)=q^m\sum_{T^m x=y}(3p/q)^{J_m(x)}.
$$

At $p=1/4$ all paths have equal weight. On the units,
$F_p(y)$ gives a relative asymptotic for this row. On multiples
of three the row is exactly $q^m$. The estimate (1) permits the
root and the residue test to vary with the history.

## What it does not give

The estimate is weighted by the probability of each history
and by $p^b$. It need not give a relative error on a rare
history or a small absolute error for many prescribed digits.
The grid bound at $1/4$ is sufficient. No sharp grid threshold,
limit at $p_2$, or conclusion on convergence of forward orbits
is asserted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
gives exponential rates for weighted levels.
[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
gives rapid expansions on a wider bias interval at almost every
root. At $1/4$ the signed input of
[[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075]]
gives a stronger rate $\exp(-c\ln^2(m+2))$ for its grid of spacing
$2^{60}$, and
[[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076]]
uses that input for derivatives.
Here the whole grid estimate has an independent derivation,
every sufficiently large fixed spacing is allowed, and the
bias varies in an interval containing $1/4$.
[[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/_index|L15474]]
gives a shorter route to Wiener convergence at fixed $p<1/5$.

**The search behind "new".** On 2026-12-26 the ledger and
the theory, research, and library Markdown were searched for
L14177, L15043, tilted rows, $3p/q$, prescribed roots, fixed
targets, Wiener norm, uniform weighted levels, and $0.26153$.
The comparison also uses the grid and derivative statements
above. No outside literature search was made.

## Standing

Author-recorded, tier 0. Astra working arguments supplied the
two groups, interpolation, and sending an all-ones word after
the cut. A second Astra reader examined the source proofs and
the extension to histories, and suggested pairing neighboring
blocks and the entropy estimate at $1/4$. The Astra card author
read the source arguments for these steps, derived the uniform
grid bound and the derivative estimate, and checked the rational
comparison. No independence is assumed. No verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_index|L15477]]
gives rapid conditional Fourier tails and tests the conditional
supremum moment in all three parts. These results use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at infinity, two, and three in fixed dimension at each use. The
library has checked the statement and imports the theorem.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_proof|proof from conditional densities]].
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/evidence/main.py
```

The [[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/evidence/_index|finite checks]]
test the entropy comparison and the root and leaf formulas.

## Roadmap

The two-group proof requires $h(p)>2p\ln3$. At $p=1/3$ a
continuous density is impossible. The interval between $p_2$
and $1/3$ would require a different estimate.
