---
name: theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse
desc: |
  The distance from the projected start to the nearest exact
  inverse has a sharp exponential threshold. The same one
  works for whole intervals of subexponential length. The
  frequency below the threshold and a transition just above
  distance one need no Subspace Theorem.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L15664
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positives and let J_j count odd
  departures before j. Use binary logs, theta=log 3, h(b)=b H_2(1/b)
  for binary entropy H_2, h(b_*)=theta, a_*=b_*-theta. As integer
  r tends to infinity let M>=0 be integral with log(2+M)=o(r).
  Fix any positive n prime to three. At date j set P=2^j n/3^r
  and u=2^j n mod 3^r in [0,3^r). Count centers x at distance
  P-x<=R for which every integer z in [x-M,x+M] is positive
  with T^j z=n and J_j(z)=r. Write C_a for the count at R=2^(ar).
  Sample j uniformly in any H>=2*3^(r-1) consecutive positive
  integers. The estimates are uniform in n and the interval.
  For fixed a>=0 the mean of C_a is at most
  2^((h(theta+a)-theta+o(1))r). For fixed 0<a<=a_*,
  log Pr(C_a>0)=(h(theta+a)-theta+o(1))r.
  For 0<=a<=a_* the same log probability holds for some integer
  |k|<=2^(ar) giving a nonpositive value just after the rth odd
  departure of k-u/3^r with T on rationals of odd denominator.
  For fixed a>a_* put g=h(theta+a)-theta. For each epsilon>0
  Pr(C_a>=2^((g-epsilon)r))=2^(-o(r)). Assuming the rational
  Subspace Theorem at infinity, two and three, C_a>=2^((g-o(1))r)
  for every j>=(theta+a)r and log C_a=(g+o(1))r outside o(H)
  dates. The nearest center then has distance 2^((a_*+o(1))r)
  outside o(H) dates.
  For M=0, j>=3r, R=1+Delta with Delta bounded and nonnegative,
  put W=(3/2)^r Delta, q=min(r,floor(log_(3/2)(2+W))).
  The number of residues u admitting a center has binary log
  q h(theta)+O(log(2+q)). It equals two when W<1/4 and four
  when W=1, for large r. At R=1 and j>=r+1 the two residues are
  -2^r and -2^(r-1) mod 3^r, and M>=1 gives no centers.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14046, L14505, L15534]
created: 2026-12-26T22:57:58Z
updated: 2026-12-26T23:12:45Z
---

# theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/_proof|_proof]]: A carry fixes the distance and a unit residue. Rotate gap
compositions and bound collisions by a power sum. For every
target use a short merging prefix and strict suffixes. Near
distance one only a final group of ones can be delayed.

[[theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/evidence/_index|evidence/]]: Compare carries with actual orbits, count all small
displacements near distance one, and check the first
integral remainder and two prefixes with common shifts.

***

**Even when a whole interval must reach the same target at
the same date with the same odd count, the nearest center
typically lies $2^{(a_*+o(1))r}$ below the projected start,
where $a_*=0.05683\ldots$.** This conclusion uses the
finite-place rational Subspace Theorem.

## Statement

Take $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Let $J_j(x)$ count the odd $T^i x$ for $0\le i<j$.
Use binary logarithms and put
$$
 \theta=\log 3,\quad h(b)=bH_2(1/b)\quad (b>1),\quad
 h(b_*)=\theta,\quad a_*=b_*-\theta ,
$$
where $H_2$ is binary entropy in bits. Since
$h'(b)=\log(b/(b-1))>0$ and $h(\theta)<\theta<h(2)$,
we have $\theta<b_*<2$.

Take integers $r\to\infty$, $M\ge0$ with $\log(2+M)=o(r)$,
and a positive integer $n$ prime to three. At date $j$ put
$$
 P=\frac{2^j n}{3^r},\qquad u=2^j n\bmod 3^r,\quad 0<u<3^r.
$$
An **exact inverse** is a positive integer $z$ with
$T^j z=n$ and $J_j(z)=r$. A **center** is an integer $x$
such that all integers in $[x-M,x+M]$ are exact inverses.
Every center lies below $P$. For fixed $a\ge0$ let
$$
 C_a(j)=\#\{x\text{ a center}:P-x\le2^{ar}\},\qquad
 g(a)=h(\theta+a)-\theta .
$$
Sample $j$ uniformly over any interval of $H\ge2\cdot3^{r-1}$
consecutive positive integers. The results are uniform in $n$
and the interval, which may vary with $r$.

**Frequency.** For $0<a\le a_*$,
$$
              \Pr(C_a(j)>0)=2^{(g(a)+o(1))r}.                  \tag{1}
$$
For $a>a_*$ and each $\epsilon>0$,
$$
 \Pr(C_a(j)\ge2^{(g(a)-\epsilon)r})=2^{-o(r)} .                \tag{2}
$$
Here $2^{-o(r)}$ means that the logarithm divided by $r$
tends to zero. For all $a\ge0$ the mean of $C_a$ is at most
$2^{(g(a)+o(1))r}$.

**Typical distance.** Assume the rational Subspace Theorem
at infinity, two and three. For every fixed $a>a_*$,
$$
 \begin{aligned}
 C_a(j)&\ge 2^{(g(a)-o(1))r} &&(j\ge(\theta+a)r),\\
 \log C_a(j)&=(g(a)+o(1))r &&\text{outside }o(H)\text{ dates}.
 \end{aligned}                                                   \tag{3}
$$
Outside $o(H)$ dates the minimum of $P-x$ over centers is
$2^{(a_*+o(1))r}$. Only (3) and this conclusion need the
Subspace Theorem.

**Rational displacements.** Use $Tz=z/2$ or $(3z+1)/2$ on
rationals of odd denominator according to parity modulo two.
For $0\le a\le a_*$, the probability that some integer
$|k|\le2^{ar}$ gives a nonpositive value just after the
$r$th odd departure from $k-u/3^r$ is
$$
                        2^{(g(a)+o(1))r}.                       \tag{4}
$$
In particular below $a_*$ all these values are positive
integers outside an exponentially small fraction of dates.

**Distances close to one.** Take $M=0$. At distance at most
one the two possible $u$ for $j\ge r+1$ are $-2^r$ and
$-2^{r-1}$ modulo $3^r$. For $M\ge1$ no center is this close.

Let $0\le\Delta\le C$ with $C$ fixed and $j\ge3r$. Count
the residues $u$ admitting an exact inverse at distance at most
$1+\Delta$, allowing $n$ to range through the units modulo
$3^r$. Write $N_r(\Delta)$ for this number. For large $r$
it is independent of $j$. Put
$$
 W=(3/2)^r\Delta,\qquad
 q=\min\{r,\lfloor\log_{3/2}(2+W)\rfloor\}.
$$
Then
$$
            \log N_r(\Delta)=q\,h(\theta)+O_C(\log(2+q)).      \tag{5}
$$
For $W<1/4$ the count is two. For $W=1$ it is four.

## What it says

At $\Delta=2^{-\tau r}$ with fixed $0\le\tau<\log(3/2)$,
(5) gives
$$
 \log N_r(\Delta)
      =(1-\tau/\log(3/2))h(\theta)r+O(\log r).
$$
At any fixed positive $\Delta$ the coefficient is $h(\theta)$.
A shrinking excess can also leave $q$ growing much more slowly
than $r$. The error in (5) depends on $q$ in that case.

## What it does not give

At $a=a_*$ the exponent zero in (1) does not determine the
limiting probability. The count fixes both the date and the
number of odd steps. Nearer points may meet the target at
other dates or belong to its component.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]]
gives the threshold $b_*$ for the worst minimum duration.
[[theory/models_computation/tao_power_rate/L13845_common_inverse_offsets/_index|L13845]]
tests membership of a fixed real offset in a closed inverse
section. Here we fix the clock and odd count and measure the
displacement of an integer start from $P$. The lower bounds
allow intervals centered at that start. The transition at
one concerns the ordinary inverse alone.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library pages and pending changes were searched
for nearest inverses, exact predecessors, projected centers,
smallest offsets, shortest duration, delayed ones, carries,
$0.05683$, $bH_2(1/b)$ and simultaneous strict visits.
The comparison concerns this corpus. No outside priority
claim is made.

## Standing

Recorded at tier 0. An Astra writer supplied the working
argument for the distance, displacement exclusion and transition
at one. A separate Astra reader, independent of the writer
and the card author, read these arguments, suggested the
larger interval range and checked the modulus in the transition.
The Astra card author read the working text and derived the
proof here, including the power sum argument for (1) and (2),
the matching frequency in (4) and the reduction in (5).
The stated inputs below are used at their recorded standing.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_index|L15534 (1)]]
supplies a short prefix merging all translates with a common
odd count. [[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
bounds the power sums at a fixed count for the lower frequencies.
[[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505 (2)]]
provides strict arrivals with a prescribed start class in (3).
These claims are tier 0. The last uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimension at infinity, two and three. The library
checked the statement against the printed page. Its proof
and the proofs of the three claims are not rederived here.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/_proof|proof]] check the admissibility test at
the actual target after the auxiliary odd target is discarded.
In (5) keep the full modulus even when only $q$ ones are free.
The [[theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/evidence/_index|finite tests]] compare inversions
with carries, including the small-radius cases and merged shifts.

## Roadmap

The frequency at $a_*$ and the size of the fluctuations of the
nearest distance on a finer scale remain undetermined.
