---
name: theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping
desc: |
  At one odd count the largest endpoint group on a
  range of dyadic cutoffs tests logarithmic time to one
  by exponential decay. A square-root threshold tests
  convergence alone and, after excluding repeated sites,
  boundedness. The decay questions remain open.
tags: []
sources: []
id: L15859
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. Let J_H
  count odd departures before H and tau be the first visit
  date at one, including zero, infinity on a miss. Use binary
  logs. Put k=floor(11H/20) for positive integers H. Over
  powers of two X in [2^(H/20),2^(H/5)] and positive integer
  y let U_H be the maximum of the count of x<=X with
  T^H x=y and J_H(x)=k, divided by X. Define V_H likewise
  requiring distinct sites through H inclusive. Empty maxima
  are zero. Then tau(x)=O(log(2x)) for all x iff for every
  fixed d>0 some c>0 gives # {x<=X:J_H(x)>=(1/2+d)H}
  =O_d(X 2^(-cH)) uniformly for all real X>=1 and H,
  iff U_H=O(2^(-cH)) for some c>0. Also sqrt(H) U_H tends
  to zero iff every positive start reaches one, and sqrt(H)
  V_H tends to zero iff all positive orbits are bounded.
  In each failure case the corresponding scaled maximum
  has positive lower limit.
  Separately assume the rational Subspace Theorem at
  infinity, two, and three. Write theta=log 3, f(p)=h(p)-theta p
  with h binary entropy in bits and p_* the positive zero
  of f. Fix 0<s<1-theta/2, u=(1-s)/theta, and 1/2<P<u
  with u log(2P)+(1-u)log(2(1-P))<=s(1-h(u)).
  Take p=j/H in a fixed compact subset of [1/2,P] below p_*.
  Uniformly for odd y prime to three, odd M divisible by
  three with log M=o(H), and a mod M prime to three, there
  are 2^(H f(p)+o(H)) odd x=a mod M with T^H x=y, J_H(x)=j
  and T^i x>2^(s(H-i)) y for every 0<=i<H.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13807, L14147, L14199, L14505, L15430]
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/_proof|_proof]]: Cut at a tilted maximum. A long remaining path forces
a biased parity prefix at the cut. In the reverse
direction prepend balanced arrivals to a path avoiding
one. Uniform first visits give the square-root tests.

[[theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/evidence/_index|evidence/]]: Compare endpoint groups with the decomposition by
first visit, reconstruct balanced prefixes in both
directions, and test strict arrivals at slope 1/16.

***

**One count above half the duration tests three different
bounds on positive orbits.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Let $J_H(x)$ count odd $T^i x$ for $0\le i<H$ and let
$\tau(x)$ be the first date at one, including zero,
infinity on a miss. Logs are binary. At integer $H\ge1$
put $k_H=\lfloor11H/20\rfloor$ and
$$
 \begin{aligned}
 \mathcal X_H&=\{2^b:b\in\mathbb Z,\ H/20\le b\le H/5\},\\
 U_H&=\max_{X\in\mathcal X_H,\ y\ge1}
 \frac1X\#\{x\le X:T^H x=y,\ J_H(x)=k_H\}.
 \end{aligned}
$$
Use integer $y$ and zero for an empty maximum. Define
$V_H$ by also requiring $x,Tx,\ldots,T^H x$ all distinct.

The following assertions are equivalent.

* There is a constant $C$ with $\tau(x)\le C\log(2x)$
  for every positive start.
* For every fixed $\delta>0$ there is $c_\delta>0$
  such that, uniformly over $X\ge1$ real and $H\ge1$,
$$
    \#\{x\le X:J_H(x)\ge(1/2+\delta)H\}
                        \ll_\delta X2^{-c_\delta H}.            \tag{1}
$$

* For some $c>0$, $U_H\ll2^{-cH}$.

At the smaller required saving,
$$
 \begin{aligned}
  \sqrt H\,U_H\to0
     &\iff \text{every positive start reaches one},\\
  \sqrt H\,V_H\to0
     &\iff \text{all positive orbits are bounded}.
 \end{aligned}                                                   \tag{2}
$$
If the corresponding orbit property fails, the scaled
maximum has strictly positive lower limit.

### A count with a prescribed initial class

Write $\theta=\log 3$, $\gamma=1-\theta/2$, $h$ for binary
entropy in bits, $f(p)=h(p)-\theta p$, and $p_*$ for the
positive zero of $f$. Fix $0<s<\gamma$, $u=(1-s)/\theta$,
and $1/2<P<u$ satisfying
$$
       u\log(2P)+(1-u)\log(2(1-P))\le s(1-h(u)).                \tag{3}
$$
Such $P$ exist since the left side is zero at $1/2$.
Take integral $j$ with $p=j/H$ in a fixed compact subset
of $[1/2,P]\cap(0,p_*)$.

For this assertion assume the rational Subspace Theorem
at infinity, two, and three. Take odd $y$ prime to three,
odd $M$ divisible by three with $\log M=o(H)$, and
$a\bmod M$ prime to three. Uniformly in these data the
number of odd $x\equiv a\bmod M$ with
$$
        T^H x=y,\quad J_H(x)=j,\quad
        T^i x>2^{s(H-i)}y\quad(0\le i<H)                       \tag{4}
$$
is $2^{H f(p)+o(H)}$.

## What it says

The tests use ordinary counts with a prescribed odd total.
The maximum includes endpoints one and two. A repeated
site is allowed for $U_H$ even before reaching the endpoint.
The same estimate at a tilted record gives an upper bound
for the exponential test and for (4).

## What it does not give

The equivalences do not establish any of the three orbit
properties. The estimate with a prescribed class keeps
the strict inequalities at all earlier dates. Its rate
does not compare class sizes up to a relative error.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures/_index|L15018]] tests logarithmic
time by a pointwise bound on even departures.
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]] already
gives the weighted bound under (3), including equality,
and the strict count without a prescribed class.
[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_index|L15469]] uses exponential
moments with reciprocal weights. [[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_index|L15445]]
allows the odd count to vary when maximizing a group
above two. Here one odd count and one range of cutoffs
serve both decay tests, with every endpoint allowed.

**The search behind "new".** On 2026-12-27 the ledger,
related theory and research pages, and library cards
were searched for logarithmic stopping times, upper
tails, strict arrivals, and the fractions $11/20$ and
$1/20$ in endpoint counts. The comparison is internal.
No outside literature search was made.

## Standing

Proved, tier 0. The source is a working argument on
tilted records. The card author (Codex, GPT-6) derived
the upper-tail estimate, the construction at one count,
and the square-root tests, using the singleton law
directly under boundedness. The earlier estimates are
used at their stated scopes. No independent verification
record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
bounds inverse words at tilted records under (3).
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
prepends arrivals with equal odd and even counts.
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]]
gives uniform first-visit estimates for singletons when
all orbits are bounded. [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
compares the size of a first visitor with its two counts.
Only (4) uses [[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505 (2)]]
for the lower bound in a prescribed class, including its
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem premise]]
in fixed dimension at infinity, two, and three.
The library records the statement as claims checked
and imports the theorem.

## How to verify

Check the two cases for the last tilted maximum in the
[proof](_proof.md), the rounding of the dyadic cutoff,
and the first visit at $H+1$ when $T^H x=2$.
The [[theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/evidence/_index|finite checks]]
compare exact endpoint groups and the construction by
prepending balanced paths.

## Roadmap

The equivalences and the conditional class rate are
proved. Bounding the maxima at the stated rates remains
open.
