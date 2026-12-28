---
name: theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure
desc: |
  One finite ternary measure sums over every date of first
  arrival at one. Assuming the unequal-gap bound of L15034,
  an overlap test has exponentially small error in the trits
  observed after rescaling. There is no bound on the date.
tags: []
sources: []
id: L15541
statement: |
  For independent gaps of mass 3/4^r at integers r>=1 let
  G_i be their partial sums, Z=sum_(i>=1) 3^(i-1)2^(-G_i)
  in Z_3, nu_m=law(Z-m), nu_1^* its unnormalized part at m=1
  with first gap unequal to two, and D_a dilation by a. Put
  q_k=floor(k log_2 3), rho_0=nu_1 and, for k>=1, let rho_k
  be 3^k times D_(2^q_k/3^k) of nu_1^* restricted to 3^k Z_3.
  Use the positive odd return S(m)=(3m+1)/2^g(m) with
  g(m)=v_2(3m+1). Put H_k(m)=sum_(i<k) g(S^i m) from i=0
  and tau(m)=first k>=0 with S^k m=1, infinity on a miss.
  At a hit with k=tau(m) put w_m=3^k/2^H_k(m) and
  l_m=H_k(m)-q_k. Then rho=sum_(k>=0) rho_k is finite and
  rho_k=sum_(tau(m)=k) w_m^2 D_(2^(-l_m)) nu_m.
  For an absolute integer L>=0, 2^(-L)/m<=w_m<=1/m and
  l_m belongs to I_m=[ceil(log_2 m),ceil(log_2 m)+L].
  Put M_n(mu,lambda)=sum of the minima of their class masses
  modulo 3^n. Assume L15034, the uniform L^(1+epsilon) bound
  for the sum of products of distinct first-gap subdensities
  under fair gaps. For some c>2 eta>0, uniformly for n>=1
  and positive odd m<=exp(eta n), the sum over integers s
  in I_m of M_n(rho,D_(2^(-s))nu_m) equals w_m^2 at a hit
  and zero at a miss, up to O(exp(-cn)). The same estimate
  holds with sum_(k>=0) M_n(rho_k,D_(2^(-s))nu_m) in place
  of each M_n. [map: positive odd return S]
status: proved
tier: 0
depends_on: [L15034, L15540]
created: 2026-12-26T11:46:42Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_proof|_proof]]: Reverse the integral arrivals and bound their weights by
a count of distinct sites. A collision estimate for fair
gaps separates tilted laws at different centers and shifts.
Sum the errors over starting values.

[[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/evidence/_index|evidence/]]: Compare rescaled trit histograms from prefixes with those
from direct iteration, retaining the entire tail law at
the tested precision. Test both signs.

***

**A single measure tests all positive odd starts for a
first visit to one. The precision error is exponential
under the unequal-gap estimate.**

## Statement

For a positive odd integer $m$ put
$$
 \begin{aligned}
 g(m)&=v_2(3m+1),&S(m)&=(3m+1)2^{-g(m)},\\
 H_k(m)&=\sum_{i=0}^{k-1}g(S^i m),&
 q_k&=\lfloor k\log_2 3\rfloor.
 \end{aligned}
$$
Let $\tau(m)$ be the first $k\ge0$ with $S^k m=1$, or
infinity on a miss. At a hit write
$$
 w_m=3^{\tau(m)}2^{-H_{\tau(m)}(m)},\qquad
 \ell_m=H_{\tau(m)}(m)-q_{\tau(m)}.
$$

Let the random gaps $g_i$ be independent with probabilities
$p_r=3\cdot4^{-r}$ at integers $r\ge1$. Write
$$
 G_i=\sum_{j=1}^i g_j,\quad
 Z=\sum_{i\ge1}3^{i-1}2^{-G_i}\in\mathbb Z_3,\quad
 \nu_m=\mathcal L(Z-m).
$$
Use $D_a$ for the image of a measure by multiplication by
$a$. Write $\nu_1^*$ for the submeasure of $\nu_1$ keeping
only $g_1\ne2$, without normalization. Define
$$
 \rho_0=\nu_1,\qquad
 \rho_k=3^kD_{2^{q_k}/3^k}
     \big(\nu_1^*\!\restriction_{3^k\mathbb Z_3}\big)
       \quad(k\ge1),\qquad
 \rho=\sum_{k\ge0}\rho_k .
$$

**First arrivals.** The measure $\rho$ is finite and
$$
 \rho_k=\sum_{\tau(u)=k}w_u^2 D_{2^{-\ell_u}}\nu_u,
 \tag{1}
$$
with the sum over positive odd $u$. There is an absolute
integer $L\ge0$ such that at every hit
$$
 2^{-L}/m\le w_m\le 1/m,\qquad
 \ell_m\in I_m=\{\lceil\log_2 m\rceil,\ldots,
                      \lceil\log_2 m\rceil+L\}.
 \tag{2}
$$

**Precision hypothesis.** Use the same series with fair
gap probabilities $2^{-r}$ in place of $p_r$. Write
$b_{n,r}(a)=3^n\Pr_{\rm fair}(Z\equiv a\bmod 3^n,g_1=r)$.
Assume the bound of
[[theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_index|L15034]]
for some $\epsilon>0$,
$$
 \sup_{n\ge1}\left\|\sum_{r\ne s}b_{n,r}b_{n,s}
                 \right\|_{1+\epsilon}<\infty .             \tag{3}
$$
The sum uses ordered pairs. The norm uses uniform probability
on the $3^n$ classes.

**Test.** For finite measures on $\mathbb Z_3$ write
$M_n(\mu,\lambda)=\sum_{a\bmod3^n}\min(\mu(a),\lambda(a))$,
using the class masses. Under (3) there are constants
$c>2\eta>0$ such that, uniformly for $n\ge1$ and odd
$1\le m\le\exp(\eta n)$, both
$$
 \sum_{s\in I_m}M_n(\rho,D_{2^{-s}}\nu_m)
 \quad\text{and}\quad
 \sum_{k\ge0}\sum_{s\in I_m}M_n(\rho_k,D_{2^{-s}}\nu_m)
$$
are equal to
$$
 \begin{cases}
  w_m^2+O(e^{-cn})&\tau(m)<\infty,\\
  O(e^{-cn})&\tau(m)=\infty.
 \end{cases}                                               \tag{4}
$$

## What it says

For $m=7$ the successive gaps $1,1,2,3,4$ lead to one.
The term at $k=5$ uses $\ell_7=11-7=4$, one larger than
$\lceil\log_2 7\rceil$. Its weight is $(243/2048)^2$.
The error in (4) stays exponentially small even after
multiplication by $m^2$ throughout the stated range.

## What it does not give

Precision counts the trits **after** rescaling at each
date. Even at fixed precision the definition of $\rho$
uses infinitely many dates. There is no bound here on the
first visit time or on the date cutoff needed to evaluate
the sum. In particular no positive lower bound for the
test at a candidate miss follows from the total mass.
Section 5 of the proof gives a sign comparison at five.

## What was on file and what is new

[[theory/models_computation/pair_trace/L9184_squared_clock_affine_law/_index|L9184]]
identifies the sum of squared multipliers at inverse depth
$k$ with $3^k$ times a ternary class mass. Formula (1)
retains the rescaled tail and counts only first arrivals.
[[theory/models_computation/tao_power_rate/L14429_first_arrivals_with_independent_ternary_gaps/_index|L14429]]
uses an independent tilted gap law against a conditional
inverse law. [[theory/models_computation/tao_power_rate/L14453_relative_overlap_at_a_prescribed_odd_root/_index|L14453]]
compares two conditional laws and isolates first visits at
all dates for prescribed starts divisible by three, with
logarithmic height $o(\sqrt n)$ at precision $n$.

Here both samples use independent tilted gaps. The minimum
test covers every positive odd start in an exponentially
growing range, including starts prime to three.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
gives a sharper bound for the product used to prove (2).
Only an elementary absolute bound is needed here.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library Markdown were searched for
first arrivals, all dates, squared clocks, ternary gaps
and overlaps, common mass, Hellinger affinity, different
first gaps, and forms of $3/4^r$, $3/4^a$, and $3\cdot4^{-g}$.
This search found no all-date minimum test with (4) for
the independent law. No outside search was made.

## Standing

Tier 0. An Astra writer supplied the working argument on
first arrivals and affine overlap. A separate Astra reader,
independent of the writer and the card author, examined the
full argument, the stated collision input, and the signed
examples. The Astra card author read the whole working text
and derived (1), (2), and the implication from (3) to (4).
No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_index|L15034]]
is the tier 0 hypothesis (3), used only for the exponential
estimate. Its statement and proof were read, and the
statement was compared with `ph_fair_mixed` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
The estimate and its inputs were not rederived here. The
[[../library/freund_2026_ordinary_collatz_trajectories/split|Freund SPLIT result behind L15034]]
is held at claims checked.
[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_index|L15540]]
supplies only the bounded-duration construction in
[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_proof|Section 3 of its proof]].
The first-arrival decomposition and weight bounds use
neither input.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_proof|proof]]
check the deletion of the returning step at one, the
normalization in (3), and the two different cutoffs on
start size in the error estimate. The
[[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/evidence/_index|finite checks]]
compare the rescaled classes with first arrivals found by
forward iteration.

## Roadmap

Under (3), a positive lower limit of either test for every
fixed positive odd $m$ would prove that all these starts
reach one. Equation (4) also gives the converse. The missing
step is to force the contribution for the specified start.
