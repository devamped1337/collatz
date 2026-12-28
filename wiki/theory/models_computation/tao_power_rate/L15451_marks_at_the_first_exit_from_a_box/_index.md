---
name: theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box
desc: |
  In the upper half of a finite box, the marked exit and cycle
  masses follow the laws at tilted minima up to a sharp cutoff.
  A random walk gives the full boundary error. A small start
  missing one forces many starts at its own label. The needed
  upper bound remains open.
tags: []
sources: []
id: L15451
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2. At integer
  B>=3 let F_B(y) label the first site above B, including time
  zero, or else the eventual cycle minimum. Let D_B(y) be the
  product of 3x/(3x+1) over odd departures before exit and zero
  if there is no exit. In B/2<y<=B take w(y)=1/(2y) or L(2y)
  where L(x)=k_ceil(log_3 x)(x)/x, k_0=1 and
  k_(i+1)(x)=k_i(2x)/2+(3/2)[x=2 mod 3]k_i((2x-1)/3),
  omitting the second term unless integral. Let S_z(t) sum w(y)
  at F_B(y)=z, D_B(y)<=t. For heads v with 2^(j/128) T^j v>=v
  for all j>=0 let mu_v be the limiting law as h tends to
  infinity of h-step products with mass 1/x from T^h x=v,
  T^i x>2^((h-i)/128)v for all i<h. Put H_z(t)=sum over heads
  of label z of mu_v{D:D D_B(v)<=t}. Set kappa=ln(4/3)/2,
  gamma=1-(log_2 3)/2, 0<lambda<1/(4 ln(1/gamma)),
  E=exp(-lambda (ln ln B)^2). With independent fair bits e_i
  indexed from zero let g_j=3^(sum_(i<j)e_i)/2^j,
  c_j=sum_(i<j)e_i/(3g_i), tau(r)=first j>=1 with r g_j>1.
  Integrate the law of c_tau/r on finite crossings against
  dr/(2r) on (1/2,1] to give m. It is atomless with total
  ln(3/2)/2 and tail m([s,infinity)) comparable to 1/(1+s)
  for s>=0. As B tends to infinity, uniformly for 0<=t<=1,
  both sum_z sup_(0<=u<=t)|S_z(u)-H_z(u)| and sum_z(S_z(t)-H_z(t))
  equal m([B(1-t),infinity))+O_lambda(E). In particular the
  former tends to zero iff B(1-t) tends to infinity.
  For fixed 0<beta<1 the mass on D_B>1-B^(-beta) with
  B(1-D_B)<=s equals m([0,s])+O_(lambda,beta)(E) uniformly in s.
  Up to that error the layer consists of exits by date
  floor((1-beta)log_2 B/4). At weight L(2y) its label masses
  differ from sum_(x<=B<Tx, Tx=z) L(x) by O_(lambda,beta)(E)
  in sum of absolute values. If x<=X, F_B(x)!=1 and
  B>=(2X)^129, S_(F_B(x))(1-B^(-1/2))>=c/X-O_lambda(E) for
  absolute c>0. For t tending to one with B(1-t) tending to
  infinity the sums of S_z(t) over exit labels and over cycle
  labels other than one tend to kappa times the densities of
  escape and of the union of extra cycle basins respectively.
  Uniformly in z, sup_(0<=u<=1)|S_z(u)-H_z(u)|=O_lambda(E).
  For any t tending to one in [0,1], sort S_z(t) decreasingly
  separately on exits and cycle labels other than one and pad
  by zeros. Compare with kappa times the sorted corresponding
  component densities, using meeting at arbitrary dates. Both
  distances tend to zero in every fixed l^p for 1<p<=infinity.
  In l^1 the cycle distance tends to zero and the exit distance
  is m([B(1-t),infinity))+o(1). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14021]
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_proof|_proof]]: Cancel consecutive rows with the mark retained. A ternary
digit estimate at varying depth removes the weights. Count
early crossings to determine the sharp range of thresholds.

[[theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/evidence/_index|evidence/]]: Compare signed measures at every mark and label by direct
iteration, by tilted cuts and at the box boundary. Check
the first crossing intervals of the parity words.

***

**The sum of the marked label errors up to a moving cap
$t_B$ tends to zero exactly when $B(1-t_B)\to\infty$.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
For an integer $B\ge3$ let $\tau_B(y)$ be the first date
at a site above $B$, including date zero, with infinity
if there is no such date. Label $y$ by $F_B(y)$, the
first site above $B$ or, if the path stays inside, the
minimum of the eventual cycle. Let $D_B(y)$ be the product
of $3v/(3v+1)$ over odd departures before exit. Set it
equal to **zero** when the path stays inside. Thus for
$y>B$ the label is $y$ and the product is one.

On $B/2<y\le B$ take either of the weights
$$
 w(y)=\frac1{2y}\quad\text{or}\quad w(y)=L(2y),\qquad
 L(x)=k_{\lceil\log_3 x\rceil}(x)/x ,
$$
where $k_0=1$ and
$$
 k_{i+1}(x)=\tfrac12 k_i(2x)
     +\tfrac32[x\equiv2\bmod3]k_i((2x-1)/3).
$$
Omit the second term unless its argument is integral.

A head $v$ satisfies $2^{j/128}T^jv\ge v$ for all $j\ge0$.
A strict arrival at $v$ in $h$ steps has $T^hx=v$,
$T^ix>2^{(h-i)/128}v$ for $0\le i<h$. Write $\mu_v$ for
the limiting measure as $h\to\infty$ placing mass $1/x$
at the $h$-step product from each strict arrival. At a
head this has mass $\kappa\pi(v)$, where $\kappa=\ln(4/3)/2$
and $\pi$ is the limiting law of the site at the earliest
minimum of $2^{i/128}T^ix$ for uniform starts through a
growing cutoff.

For positive integer labels $z$ set
$$
 \begin{aligned}
 S_z(t)&=\sum_{B/2<y\le B,\ F_B(y)=z,\ D_B(y)\le t}w(y),\\
 H_z(t)&=\sum_{v\ {\rm head},\ F_B(v)=z}
                      \mu_v\{D:D\,D_B(v)\le t\},\\
 \mathcal D_B(t)&=\sum_z\sup_{0\le u\le t}|S_z(u)-H_z(u)|.
 \end{aligned}
$$
All three depend on $B$. Each label may choose its own
threshold in the last sum.

### The cutoff law

For independent fair bits $\epsilon_i$, $i\ge0$, put
$$
 g_j=3^{\sum_{i<j}\epsilon_i}/2^j,\qquad
 c_j=\sum_{i<j}\epsilon_i/(3g_i),\qquad
 \tau(r)=\inf\{j\ge1:r g_j>1\}.
$$
Define the finite measure
$$
 \mathfrak m(A)=\int_{1/2}^1
       \Pr\{\tau(r)<\infty,\ c_{\tau(r)}/r\in A\}\frac{dr}{2r}.
$$
It is atomless with total mass $\ln(3/2)/2$ and
$\mathfrak m([s,\infty))\asymp1/(1+s)$ for $s\ge0$.

Let $\gamma=1-(\log_2 3)/2$,
$0<\lambda<1/(4\ln(1/\gamma))$ and
$E_\lambda(t)=\exp(-\lambda(\ln t)^2)$.
As $B\to\infty$, uniformly for $0\le t\le1$,
$$
 \begin{aligned}
 \mathcal D_B(t)&=\mathfrak m([B(1-t),\infty))
                   +O_\lambda(E_\lambda(\ln B)),\\
 \sum_z(S_z(t)-H_z(t))&=\mathfrak m([B(1-t),\infty))
                   +O_\lambda(E_\lambda(\ln B)).
 \end{aligned}                                                   \tag{1}
$$
In particular for every sequence $0\le t_B\le1$,
$\mathcal D_B(t_B)\to0$ if and only if $B(1-t_B)\to\infty$.

Fix $0<\beta<1$ and put $t_\beta=1-B^{-\beta}$.
Uniformly for real $s$,
$$
 \sum_{\substack{B/2<y\le B,\ D_B(y)>t_\beta\\
                   B(1-D_B(y))\le s}} w(y)
   =\mathfrak m([0,s])+O_{\beta,\lambda}(E_\lambda(\ln B)).
 \tag{2}
$$
Use an empty interval for $s<0$. The same formula holds
with the product restriction $D_B(y)>t_\beta$ replaced by
$\tau_B(y)\le\lfloor(1-\beta)\log_2 B/4\rfloor$. For large
$B$ these early exits belong to the upper layer and the
rest of that layer has only the stated error in mass.
For the ternary weight $w(y)=L(2y)$ we also have
$$
 \sum_z\left|S_z(1)-S_z(t_\beta)
       -\sum_{x\le B<Tx,\ Tx=z} L(x)\right|
      \ll_{\beta,\lambda}E_\lambda(\ln B).                       \tag{3}
$$

### A lower bound at the same label

For every $1\le x\le X$ with $F_B(x)\ne1$ and
$B\ge(2X)^{129}$, under either weight,
$$
 S_{F_B(x)}(1-B^{-1/2})\ge c/X-O_\lambda(E_\lambda(\ln B))
 \tag{4}
$$
with an absolute $c>0$ and uniform error. If there is a
least start $m$ never reaching one then **every sufficiently
large box** has $\gg B/m$ starts in $(B/2,B]$ with its
label and product at most $1-B^{-1/2}$.

Whenever $t_B\to1$ and $B(1-t_B)\to\infty$, the sums
of $S_z(t_B)$ over $z>B$ and over $1<z\le B$ tend to
$\kappa$ times the respective natural densities of escape
and entry into any extra cycle. Their sum tends to
$\kappa$ times the density of starts missing one.

### Individual labels and ordered masses

For each weight there is also a bound on the full range
of products,
$$
 \sup_z\sup_{0\le u\le1}|S_z(u)-H_z(u)|
           \ll_\lambda E_\lambda(\ln B).                         \tag{5}
$$
For **any** $0\le t_B\le1$ tending to one, sort the
masses $S_z(t_B)$ in decreasing order separately for
$z>B$ and $1<z\le B$. Compare with $\kappa$ times
the descending densities of escaping components and of
individual extra cycle basins respectively. Components
use paths meeting at arbitrary dates. Pad all lists by
zeros as needed.

For every fixed $1<p\le\infty$ the two distances in
$\ell^p$ tend to zero. In $\ell^1$ the cycle distance
tends to zero and the exit distance is
$\mathfrak m([B(1-t_B),\infty))+o(1)$. In particular
the largest masses recover the corresponding largest
densities times $\kappa$ even at $t_B=1$. A maximum
on an empty list is zero.

## What it says

The window near product one contains a positive mass of
early exits. At $t=1-1/B$ even the signed total misses
a positive constant if one uses the head masses alone.
Below $1-B^{-\beta}$ with $\beta<1$ fixed the error
in the full label comparison is
$O_{\beta,\lambda}(E_\lambda(\ln B))$. The comparison uses the very same
cutoff for each sampled path and each head. The sums
over sampled starts require only finite paths.

## What it does not give

An exit from one box does not certify escape. Even a
start reaching one can have a nonordinary label at a
small cutoff. The least miss, if any, need not be assumed
to lie on a cycle. The lower bound (4) supplies no upper
bound on the late mass at its label. The error in (4)
can dominate the main term for growing $X$. The density
limits use no speed of escape and give no rate for
deciding the eventual type of a given start.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/signed_row|L13901, signed row]]
subtracts consecutive dates at a common cutoff for
unmarked labels. [[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021, Section 2]]
retains a strict product on a crossing curve.
[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|L14192]]
filters the upper octave by date. The early exits in
[[theory/models_computation/tao_power_rate/L14318_entropy_at_a_growing_height_cut/_index|L14318]]
contribute to an entropy calculation.
[[theory/g2_divergence/L14314_first_hits_of_exit_and_cycle_labels/_index|L14314]]
estimates first hits at specified dates for labels from
small generators.
[[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_index|L14029]]
recovers the maxima and totals of component densities
after a low visit with both a date and count prescribed.
[[theory/models_computation/tao_power_rate/L14323_common_cover_for_stopped_corrections/_index|L14323]]
covers products stopped at the first visit to the label,
including cycle minima, and
[[theory/models_computation/tao_power_rate/L14528_least_source_exit_corrections/_index|L14528]]
takes the least source per exit.

Here the octave is filtered by the product up to exit,
with zero on paths staying inside. Formula (1) gives
the sharp error for separate thresholds with both
weights. Formula (2) identifies the missing mass at
the scale $1/B$. The digit calculation retains the rate
through the passage to ordinary reciprocal weights.
For the present octave, even without filtering, (5)
gives convergence of the ordered masses in the supremum
norm when combined with the finite head comparison.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for first
exit and cycle labels, marked strict arrivals, upcrossings,
filtered octaves, moving thresholds, $F_B(y)$, $D_B(y)$,
$B(1-t)$, correction products, ordered label masses
and largest exit masses. The comparison is limited
to that corpus. No outside literature search or
claim of priority is made.

## Standing

Recorded at tier 0. The label comparison, lower bound,
weight removal and sharp cutoff law came from Astra
working notes. A separate Astra reader, independent of
the writer and the card author, read the source argument
and Sections 1 through 8 of the proof here. The Astra
card author read the same source and rederived the full
argument, using an offset recurrence for the marked rate
in place of the source's reverse prefix truncation. The card author derived the
additional individual and ordered mass conclusions in
Section 9 from the early word count. The input results
below were read at their stated scope. Their proofs are not rederived
here. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the head probability law, the lower bound for
heads prime to three and the allocation to invariant
sets. [[theory/g2_divergence/L14021_first_crossing_curve/_index|L14021]]
gives the limiting strict measures, atomlessness and
the normalization at heads in Section 2 of its proof.
The fair gap split and entropy bound are
`eng_digit_split_budget` in
`paper/parts/p07_machinery/ternary_digits.tex` with
auxiliary modulus one. We adapt the index argument
`lem_index_digit` there, the split scale of
[[theory/g2_divergence/L14005_signed_crossing_rows/_proof|L14005, (5)]],
the offset recurrence `strict_bands_error` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
and the signed subtraction of L13901. The proof gives
the needed versions, including the stronger marked rate
and the varying number of ternary digits.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_proof|proof]] check the estimate
at a varying digit excess, the first failed height test
and the common suffix in the subtraction. Check both
ends of the threshold comparison after removing the
weights. Finally check the walk tail and the passage
from one total mass to the separate suprema. For the
ordered lists check both the early mass at one label
and the merging of each finite set of heads. The
[[theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/evidence/_index|finite checks]]
compare every signed atom by three constructions and
check the first-exit words as exact rational measures.

## Roadmap

An upper bound $o(B)$ for the number of starts at the
largest nonordinary label below $1-B^{-1/2}$ along an
unbounded sequence of boxes would contradict (4) for
any fixed miss. By (5) one can also test the unfiltered
largest count outside label one. Its decay after division
by $B$ along any unbounded sequence is equivalent to the
conjecture since the ordinary weights lie between $1/(2B)$
and $1/B$ and every component has positive density.
