---
name: theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay
desc: |
  Sum the parity sign at date n over all starts with reciprocal
  weights. Its size up to constants and bounded errors is the
  mean truncated time to one from the tilted minimum. Two
  endpoint cutoffs separate extra cycles from escape.
tags: []
sources: []
id: L15479
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, e(y)=2[y odd]-1, theta=log_2 3,
  gamma=1-theta/2, c=gamma ln 2, and a=2 ln 2/ln(10/3)-1.
  Let pi be the limiting law in L13778 of the first tilted
  minimum at tilt 1/128. Write tau for the first time at 1,
  zero allowed, infinity on a miss. For n>=1 and nonincreasing
  f on positive integers into [0,1], put g=e f. Then
  B_n(f)=sum_(x>=1) g(T^n x)/x converges in increasing x and
  equals c sum_v pi(v) sum_(0<=j<n) g(T^j v)+O(1) uniformly.
  For every D>0 and u>=0 the tail on any interval above
  2^(gamma n+u) is O_D(n^(-D)+sqrt(n) exp(-b u^2/n))
  for an absolute b>0. For B_n=B_n(1), W_n=E_pi min(n,tau),
  ca W_n-O(1)<=B_n<=c W_n+O(1). A least positive miss m gives
  B_n>=c_0 n/m-O(1) with absolute c_0>0. All starts reach 1
  iff liminf B_n/n<=0, equivalently B_n-B_(n-2) tends to zero.
  An upper-bounded subsequence exists iff E_pi tau is finite,
  in which case B_n has finite limits along both parity classes
  and max_(x<=X) tau(x)=o(X). For f_n(y)=exp(-y/n) or [y<=n],
  B_n(f_n)/(cn) tends to the sum over extra cycles C of
  d_C(2 alpha_C-1), with d_C the natural density of their
  respective basins and alpha_C the odd fraction in C.
  For the set E of escapes, (B_n-B_n(f_n))/(cn) equals
  (2/theta-1) pi(E)+2/(n ln 3) sum_(v in E) pi(v) ln(T^n v)
  +o(1). The two normalized expressions have lower limit
  zero iff there are no extra cycles, respectively no escapes.
  For fixed real z set X_n=2^(gamma n+z theta sqrt(n)/2),
  S_n(z)=sum_(x>X_n) e(T^n x)/x and q=theta sqrt(n)/(2 gamma).
  Let h_j=Phi(-z-j/q) for the standard normal distribution Phi,
  K(z)=(ln 3)/2 times the integral of Phi(-v) from z to infinity,
  and M=sum_C d_C(2 alpha_C-1) over extra cycles. Then
  S_n(z)=sum_(j>=1) (h_(j-1)-h_j) B_j+o(sqrt(n)).
  Its ratio to K(z) sqrt(n) has lower limit at least
  M+(2/theta-1) pi(E) and upper limit at most M+pi(E).
  The limits of S_n(0)/sqrt(n) and B_n/n exist together and
  the first then equals K(0)/c times the second.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13790, L13901, L14006, L14132, L15063]
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_proof|_proof]]: Control one increment by strict arrivals and then sum in
time. On a moving input interval integrate reciprocal windows
of ratio three. The resulting weights give the whole series
again at dates of order the square root of the original date.

[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/evidence/_index|evidence/]]: At depth 33 the sign sum through 11231 is positive and
the full harmonic series is negative. Bound the infinite
tail using sign counts on progressions and alternation.

***

**The parity of the endpoint alone detects the mean remaining time
to one when the starting weights are reciprocal.**

## Statement

On positive integers take $T(2x)=x$, $T(2x+1)=3x+2$. Put
$$
 e(y)=2[y\text{ odd}]-1,\quad
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 c=\gamma\ln2,\quad a=\frac{2\ln2}{\ln(10/3)}-1>0.
$$
Write $\tau(x)$ for the first time at one, allowing zero and infinity.
Let $\pi$ be the limiting law for uniform starts through $X$ as
$X\to\infty$ of the site at the first minimum of $2^{i/128}T^i x$
over $i\ge0$.

For any nonincreasing $f$ on the positive integers with $0\le f\le1$,
write $g(y)=e(y)f(y)$. For $n\ge1$ the series in increasing input order
satisfies
$$
 B_n(f)=\sum_{x\ge1}\frac{g(T^n x)}x
       =c\sum_v\pi(v)\sum_{j<n}g(T^j v)+O(1),                  \tag{1}
$$
where times start at zero. The error is absolute. For all $u\ge0$,
$2^{\gamma n+u}\le X<Y\le\infty$, and every $D>0$,
$$
 \left|\sum_{X<x\le Y}\frac{g(T^n x)}x\right|
 \ll_D n^{-D}+\sqrt n\,\exp(-b u^2/n)                         \tag{2}
$$
with an absolute $b>0$. Both estimates allow $f$ to vary with $n$.

Write $B_n=B_n(1)$ and $W_n=\mathbb E_\pi\min(n,\tau)$. Then
$$
             ca W_n-O(1)\ \le B_n\le c W_n+O(1).               \tag{3}
$$
If $m$ is the least positive miss, $B_n\ge c_0 n/m-O(1)$ at every
date with an absolute $c_0>0$. The following are equivalent.

- Every positive start reaches one.
- $\liminf_{n\to\infty}B_n/n\le0$.
- $B_n-B_{n-2}\to0$ as $n\to\infty$.

An upper-bounded subsequence of $B_n$ exists exactly when
$\mathbb E_\pi\tau<\infty$. In that case $B_n$ has finite limits
on both parity classes and $\max_{x\le X}\tau(x)=o(X)$.

Let $C$ run over shortcut cycles, $d_C$ be the natural density of
the basin of $C$, and $\alpha_C$ the fraction of its sites that are odd.
Put $M=\sum_{C\ne\{1,2\}}d_C(2\alpha_C-1)$. Let $E$ be the set of
starts whose orbits tend to infinity. For either $f_n(y)=\exp(-y/n)$
or $f_n(y)=[y\le n]$,
$$
 \begin{aligned}
 \lim_{n\to\infty}\frac{B_n(f_n)}{cn}&=M,\\
 \frac{B_n-B_n(f_n)}{cn}
  &=\left(\frac2\theta-1\right)\pi(E)
     +\frac{2}{n\ln3}\sum_{v\in E}\pi(v)\ln(T^n v)+o(1).
 \end{aligned}                                                  \tag{4}
$$
The first limit vanishes exactly when there is no extra cycle.
The second line has lower limit zero exactly when there is no escape.

The scale $\sqrt n$ in (2) at $u=0$ has a test of its own. For
each fixed real $z$, with $\Phi$ the standard normal distribution
function, put
$$
 \begin{aligned}
 X_n(z)&=2^{\gamma n+z\theta\sqrt n/2},&
 S_n(z)&=\sum_{x>X_n(z)}\frac{e(T^n x)}x,\\
 q&=\frac{\theta\sqrt n}{2\gamma},&
 h_j&=\Phi(-z-j/q),\qquad
 K(z)=\frac{\ln3}2\int_z^\infty\Phi(-s)\,ds .
 \end{aligned}
$$
The tail is a weighted average of the full sums at shorter
typical dates, with weights of total mass $\Phi(-z)$.
$$
 S_n(z)=\sum_{j\ge1}(h_{j-1}-h_j)B_j+o(\sqrt n).                \tag{5}
$$
In particular
$$
 M+(2/\theta-1)\pi(E)\le
 \liminf_n\frac{S_n(z)}{K(z)\sqrt n}
 \le\limsup_n\frac{S_n(z)}{K(z)\sqrt n}
 \le M+\pi(E).                                                  \tag{6}
$$
Thus a miss forces a positive lower limit in (6) even when
$z$ is large and positive. If all starts reach one, that ratio
tends to zero.

Moreover $S_n(0)/\sqrt n$ has a limit if and only if $B_n/n$
has a limit. When they exist the former is $K(0)/c$ times
the latter.

## What it says

Any prescribed infinite set of dates works in the lower limit
test of (3). The finite rational number
$$
           P_n=\sum_{x=1}^{2^n}\frac{e(T^n x)}x
$$
satisfies $|P_n-B_n|\le1$ for all $n$. By (2) the difference in
fact decays faster than any inverse power, even for a cutoff of
$2^{\gamma n+n^{1/2+\epsilon}}$ with fixed $0<\epsilon<1/2$.
Thus $P_n$ also satisfies (3), gives the same criteria involving
$B_n$, and can replace $B_n$ in (4). At $2^{\gamma n}$ the error
$O(\sqrt n)$ still suffices for tests normalized by $n$.

The exponential weight in (4) evaluates
$\sum_{x\ge1}z^{T^n x}/x$ at $z=-\exp(-1/n)$ and changes the sign.
The indicator weight uses only $x\le n2^n$. In (5) one can keep
only dates $1\le j\le n$ since $B_j=O(j)$ and the other weights
are in a Gaussian tail. One can also stop the sum defining $S_n(z)$
at $2^n$ by (2).

## What it does not give

There is no upper estimate here showing that $B_n/n$ or
$S_n(z)/\sqrt n$ has lower limit zero. Neither (4) nor (5)
assumes an asymptotic speed of escape. A bound based only on
sign reversal under translation by $2^n$ and the known cycle
would also apply to a map with linear drift. Knowing each
generating function only up to a polynomial also loses the drift.
[Two examples](_proof.md) give the precise changes of map.
Even on the original map the sign can depend on where the input
sum stops, as the [finite checks](evidence/_index.md) illustrate.

## What was on file and what is new

The finite sign criterion is
[[../library/freund_2026_ordinary_collatz_trajectories/one_date|Freund's one-date test]].
[[theory/models_computation/tao_power_rate/L15064_one_date_with_reciprocal_weights/_index|L15064]]
uses the opposite sign, divides by $n$, and allows general words
and residues. See also the corollary labeled
`terminal_sign` in [the paper](../../../../../paper/parts/p04_backward_tree/inverse_mass.tex).
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
uses two prescribed odd counts to separate escape and cycles.
[[theory/models_computation/tao_power_rate/L13789_terminal_bits/_index|L13789]]
and [[theory/models_computation/tao_power_rate/L15065_parity_at_several_cutoffs/_index|L15065]]
study parity on uniform intervals.
[[theory/models_computation/tao_power_rate/L15027_delay_moments_at_four/_index|L15027]]
uses arrivals at four to measure delays for a different tilt.

Here the bounded error before dividing by $n$ detects a finite
first moment. Endpoint weights separate the two types of miss
without prescribing an odd count. The tail identity (5) gives a
test even after removing the inputs through $2^{\gamma n}$.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for harmonic parity,
parity sums, terminal parities, odd probabilities, radial limits,
signed harmonic rows, harmonic endpoints, $(-1)^{T^n x}$,
$(2[T^n x\text{ odd}]-1)/x$, $e(T^n x)/x$, and $B_n-B_{n-2}$.
The comparison includes the reciprocal one-date law and the
standing of its sign criterion. The bounded-error comparison and
the tail identity were not found. No outside literature search
or priority claim is made.

## Standing

Proved at tier 0. An Astra working text gave the harmonic sums,
delay estimates, exponential weight, and comparison maps. A
separate reader (GPT-6), distinct from the writer and the card
author, checked that argument and the uniform cutoff estimate.
The reader also obtained the Gaussian weights on individual
orbits in (5) and proposed the equivalence of limits. The card
author (GPT-6) read the parity argument throughout, derived the
claims from the inputs below, extended the comparison to monotone
weights, and derived (5) in terms of the sums $B_j$ themselves.
No step rests on a reading alone. These are author-level checks.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the head law, atom bounds, and invariant densities.
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
supplies the periodic decomposition, moments, and signed row
estimate at tilt $1/128$ in (1).
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790, proof §1]]
allows one fair departure followed by a fresh start for (2).
[[theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_index|L15063]]
with a single bit, modulus one, and reciprocal weights gives
the Gaussian law used in (5). For the single-site change only,
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006, proof §4]]
gives the limiting first-visit mass with both costs one, and
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives positive density of visits to a target prime to three.
All six inputs are used at tier 0.

## How to verify

In the [proof](_proof.md), check the two orders of summation,
the periodic part above the output cutoff, and the cost of
changing each length $n-h+1$ to $n$. For (5), use a reciprocal
window of ratio three and keep the scaling of its logarithmic
width. Run the [finite checks](evidence/_index.md).

## Roadmap

An upper bound making either normalized sign test vanish along
an unbounded sequence would prove convergence. The comparison
maps in the proof show why cancellation on full periods or
fixed-date singularity data alone leave a gap.
