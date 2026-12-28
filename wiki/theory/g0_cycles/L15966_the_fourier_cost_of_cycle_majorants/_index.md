---
name: theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants
desc: |
  Even after cancellation within triangular frequency blocks,
  estimating a full cycle histogram by absolute values costs
  a power of the word count. Polynomial unblocked cost at
  one target requires nearly a grid's worth of total mass.
tags: []
sources: []
id: L15966
statement: |
  Take p>1, p log_2 3<S<7p/4, D=2^S-3^p. For primitive binary
  words of length S, weight p, let N=sum over ones i of
  2^i 3^(p-1-j_i), j_i the number of earlier ones, starting at
  index 0. Write C_F for the histogram of N mod D. For P on
  this grid, A_H(P;r) sums absolute values of real Fourier
  inversion at r after adding separately with weights
  (H-j)/(H+1),(j+1)/(H+1) in each block k=lH+j, 0<=j<H,
  truncated to centered frequencies. Normalize by D.
  Use also the positive cosine sum P_F defined below.
  (a) Fix m cyclic one-runs with m^5>S^3, m=o(S),
  0<S ln 2-p ln 3<=(1+ln p)/9. Let B count all such marks,
  F all or just N>=D/2. At every residue r, H=B^(theta+o(1)),
  theta>=0 fixed, P>=C_F everywhere with sum P<=B^O(1)
  implies A_H>=B^(1/2-theta-o(1)). For C_F,P_F the unblocked
  exponent is exactly 1/2. Products of size B^(1-o(1)) attain
  the blocked exponent for their exact histograms at zero
  along S=ceil(p log_2 3).
  (b) Throughout the strip pool all primitive marks starting
  with one with at least two runs of ones. For C_F,P_F,
  H<=2^(S/1000), A_H>=2^(S/4000) everywhere eventually.
  (c) In either full setting, P>=C_F everywhere and
  A_1(P;r)<=S^O(1) at one residue imply sum P>=D^(1-o(1)),
  sharp in exponent.
  (d) At S=301994,p=190537,m=1941 the full and masked costs
  for C_F,P_F exceed 2^3900 at H=2^1000. On a rectangle
  the unblocked cost exceeds 2^3250 in eight tests. Kernel
  weighting retains this in two and suppresses the other six.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L15910, L15965]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/_proof|_proof]]: Test real Fourier inversion against a representative of
each necklace. Control additive collisions one column
at a time, then exhibit a product with matching cost.

[[theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence/_index|evidence/]]: Test both triangular windows with outward rounding and
check the two moduli by integer inequalities.

***

**A polynomial bound on the absolute cost at a single
target requires total mass at least $D^{1-o(1)}$ for
a majorant on the whole grid.** The exact count at
that target can be zero.

## Statement

Use binary logs. Fix integers $p>1$, $p\log 3<S<7p/4$,
$q=S-p$, $D=2^S-3^p$. Use chronological binary words
$w$ of length $S$, weight $p$ and least period $S$
under rotation. Write $m$ for the cyclic number of
one-runs and put
$$
 j_i=\sum_{0\le h<i}w_h,\qquad
 N=\sum_{i:w_i=1}2^i3^{p-j_i-1},\qquad x=N/D.
$$
For a family $F$ count $N\bmod D$ in $C_F$. With
$u_i=3^{j_i}2^{-i}\bmod D$, set
$$
 \begin{aligned}
 A&=S(p+1)(\lfloor p2^S/(3D)\rfloor+3),\\
 \ell&=4\lceil\log(100AS)\rceil,\\
 P_F(v)&=\sum_{w\in F}\prod_{i<S}
  \cos^{2\ell}(\pi u_i(N-v)/D).
 \end{aligned}
$$

For nonnegative $P$ on the grid write $M=\sum_v P(v)$,
$R_r(k)=\sum_v P(v)\cos(2\pi k(v-r)/D)$ at any residue
$r$. For integer $H\ge1$ write $k=lH+j$, $0\le j<H$.
Only use $|k|\le(D-1)/2$, truncating the two ends.
Put
$$
 \mathcal A_H(P;r)=\frac1D\sum_l\left(
 \left|\sum_j\frac{H-j}{H+1}R_r(k)\right|
 +\left|\sum_j\frac{j+1}{H+1}R_r(k)\right|\right).
$$
Without absolute values the result is $P(r)$.
All bounds below are uniform in $r$ unless specified.

**(a) Fixed runs.** Let $m^5>S^3$, $m=o(S)$ and
$0<S\ln 2-p\ln 3\le(1+\ln p)/9$. Let $B$ count all
these words at fixed $S,p,m$. Use all $B$ for $F$ or
retain just $x\ge1/2$. For fixed $\theta\ge0$ and
$H=B^{\theta+o(1)}$,
$$
 P\ge C_F,\quad M\le B^{O(1)}
 \quad\Longrightarrow\quad
 \mathcal A_H(P;r)\ge B^{1/2-\theta-o(1)}.
$$
For $C_F,P_F$ the cost at $H=1$ is $B^{1/2+o(1)}$,
even after deleting any $DB^{-\epsilon}$ frequencies
or fewer for fixed $\epsilon>0$. For these two choices of $P$ and
$\theta<1/2$, each sign separately contributes at least
$B^{1/2-\theta-o(1)}$ before deletion.

At $S=\lceil p\log 3\rceil$ there are subfamilies $U$
of the masked family, products at a fixed cut with
each side of size $B^{1/2+o(1)}$, for which
$$
 \mathcal A_H(C_U;0)=B^{1/2-\theta+o(1)},\qquad
 \sum_{w\in U}K_B(x)\le B^{-1+o(1)},
 \quad K_B(x)=\frac1{1+B^2\|x\|^2}.
$$
Here $\|x\|$ is distance to the nearest integer.

**(b) Pooled runs.** In the whole strip take all words
as above with $w_0=1$, $m\ge2$, without a drift or
density restriction beyond the strip. Eventually for
$P=C_F,P_F$ and $H\le2^{S/1000}$,
$\mathcal A_H(P;r)\ge2^{S/4000}$.
Each sign contributes exponentially in $S$.

**(c) Total mass.** For either full choice in (a)
or the pool in (b), suppose $P\ge C_F$ everywhere.
If $M\le D^{1-\epsilon}$ for fixed $\epsilon>0$ then
$\mathcal A_1(P;r)$ is at least $2^{\Omega_\epsilon(m)}$
in (a) and $2^{\Omega_\epsilon(S)}$ in (b).
Polynomial cost at even one residue requires
$M\ge D^{1-o(1)}$. Mass $D S^{O(1)}$ suffices.

**(d) Finite witnesses.** Use $(S,p,m)=(301994,190537,1941)$.
For both choices of $F$ in (a) and $P=C_F,P_F$,
$\mathcal A_{2^{1000}}(P;r)>2^{3900}$.
Section 6 of the proof specifies a rectangle of more
than $2^{22531}$ words in the mask, a larger family
containing it, a second modulus and four numerator maps.
On either family each of the eight histograms has
$\mathcal A_1(C;0)>2^{3250}$. After weighting each bin
$v$ by $K_B(v/d)$ at its own modulus $d$, this persists
for the backward rotation at the second modulus and
the inverse power at $D$. In the six other cases the
cost is at most $2^{34+11281}/B^2$.

## What it says

The cost permits all cancellations at a frequency and
inside each of the two sums per block. The lower bound
also applies if products of two exponential sums are
bounded by their magnitudes before pooling at a frequency.

## What it does not give

No such conclusion follows here for signed combination
across blocks or for domination imposed only at the
test residue. The products in (a) are subfamilies.
Neither the full kernel bound nor exclusion of a
nontrivial cycle follows.

## What was on file and what is new

[[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740(b3)]]
treats an unsigned primitive frequency obstruction.
[[theory/g0_cycles/L15910_odd_marks_and_residue_peaks/_index|L15910(d)]]
bounds the nonconstant second moment of the pooled
histogram. Here we bound the real absolute cost on the
complete grid after signed additions, including for
majorants. The localized peak in
[[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_index|L15965]]
concerns a restriction on the words. No such restriction
is imposed on the populations in (b) or (c).

## Standing

Proved at tier 0, recorded by Plasma AI. The card author
(GPT-6) reconstructed the proof from *Physical rotation
peaks and the cost of absolute Fourier bounds*. The first
independent source report supplied the four-word example
and the repair at quota exhaustion. A second report
checked the repaired proof and finite checks. Two further
source readings covered the mass tradeoff, product
construction and numerical comparisons. These readings
do not certify this text or constitute formal verification.

**Dependency roles.** L15910(a) at tier 0 bounds
$2^S/D$. The proof of L15965 at tier 0 supplies the
positive cosine estimates, the per-lift quota argument
and the rational separation estimate at multiplier one.
Only the product upper bound and kernel estimate in (a)
use the latter Matveev input.

## How to verify

In the [[theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/_proof|proof]]
check the parity charge at a forced change, the difference
diagonal after symmetrizing the first window, and the
choice of growing moment in (c). The
[[theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence/_index|finite checks]]
include both moduli and the integer fourth moment bounds.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence/main.py
~~~

## Roadmap

Can signed estimates across blocks bound the zero bin
of the full pool by less than $p$ on every feasible pair?
