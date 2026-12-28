---
name: theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare
desc: |
  Among the shifts k below 2^r all but r^2 2^(r H(mu)) have
  L(0,k) at least sqrt(2 mu r/pi)-3, for every mu up to 1/2 and H the
  binary entropy. The leading factor is smaller than the true one for
  typical shifts. No single exceptional shift is identified.
tags: []
sources: []
id: L14666
statement: |
  Use T(2x)=x, T(2x+1)=3x+2. For an integer k>=1 let L(0,k)
  be the constant of L14311 for the pair u, u+k, the limit
  of the fair mean of |J_m(u+k)-J_m(u)| with J_m the number
  of odd inputs before step m. Let
  H(mu)=-mu log_2 mu-(1-mu) log_2(1-mu).
  (a) For every real 0<mu<=1/2 and every integer r>=1 at
  most r^2 2^(r H(mu)) of the integers k with 1<=k<2^r have
  L(0,k)<sqrt(2 mu r/pi)-3.
  (b) For every integer r>=150 at most 2^r e^(-r/16) of the
  integers k with 1<=k<2^r have L(0,k)<sqrt(r/(2 pi))-3. For
  all sufficiently large r at most 2^r e^(-r^(1/5)) of them
  have L(0,k)<sqrt(r/pi)-5 r^(1/10).
  (c) For every real rho>0 there is C_rho such that for all
  X>=2 at most C_rho (log X)^(c+2) of the integers k with
  1<=k<=X have L(0,k)<rho, where c=pi (rho+3)^2/2.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14558, L14664]
created: 2026-12-24T10:32:11Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/_proof|_proof]]: On a dyadic shell of shifts the two parity words are
independent. Markov's inequality over the shifts bounds how
many have few moves with sizeable probability. The others
are compared with a simple walk of fixed length.

[[theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/evidence/_index|evidence/]]: Enumeration of all starts and all shifts of a dyadic shell
checks the binomial law of the moves, the exact mean gap and
the comparison for each shift. Integer powers check the
entropy bound for the binomial sum.

***

**The shifts whose constant is much smaller than the square root
of their number of binary digits form an explicitly small set.**

## Statement

On the integers let $T(2x)=x$, $T(2x+1)=3x+2$ and let $J_m(x)$
count the odd inputs $T^ix$ for $0\le i<m$. For an integer
$k\ge1$ let $L(0,k)$ be the constant of L14311 for the pair
$u,\ u+k$. It is the limit of the fair mean of
$|J_m(u+k)-J_m(u)|$. Let
$H(\mu)=-\mu\log_2\mu-(1-\mu)\log_2(1-\mu)$.

* **(a)** For every real $0<\mu\le\tfrac12$ and every integer
  $r\ge1$,
  $$
   \#\bigl\{1\le k<2^r:\ L(0,k)<\sqrt{2\mu r/\pi}-3\bigr\}
        \le r^2\,2^{rH(\mu)} .                                     \tag{1}
  $$
* **(b)** For every integer $r\ge150$ at most $2^re^{-r/16}$ of the
  integers $1\le k<2^r$ have $L(0,k)<\sqrt{r/(2\pi)}-3$. For all
  sufficiently large $r$ at most $2^re^{-r^{1/5}}$ of them have
  $L(0,k)<\sqrt{r/\pi}-5r^{1/10}$.
* **(c)** For every real $\rho>0$ there is $C_\rho$ such that for
  all $X\ge2$ at most $C_\rho(\log X)^{c+2}$ of the integers
  $1\le k\le X$ have $L(0,k)<\rho$, where $c=\pi(\rho+3)^2/2$.

## What it says

Follow $x$ and $x+k$ for as many steps as $k$ has binary digits
after the first. When $k$ runs over all integers with that many
digits, the two parity words are independent uniform words. So the
number of dates at which the parities differ is binomial over all
pairs $(x,k)$. A shift with few such dates for a sizeable share of
the starts $x$ is rare, and for every other shift the gap of the
odd counts behaves like a simple walk of the usual length.

By L14558, $L(0,k)$ is a distance between the identity and the
shift by $k$. Clause (c) says that the shifts within a fixed
distance of the identity have at most a power of $\log X$ members
up to $X$.

## What it does not give

The factor in (b) is not the true one for typical shifts, which is
$1/\sqrt{\gamma\pi}$ with $\gamma=1-\tfrac12\log_23$ instead of
$1/\sqrt\pi$:
[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667]].
The argument stops at the date where the digits of $k$ are used up
and does not see the moves made later. Its gain over L14667 is the
size of the exceptional set, which has no rate there. The
argument here names no exceptional shift. Its bound in (c) grows
with $X$ even at a fixed radius $\rho$.

## What was on file and what is new

The
[[research/basin_section_rigidity/kernel_geometry|average over shifts]]
gives the mean over $0\le k<2^m$ of the fair mean gap at date $m$
exactly, as $m\binom{2m}m4^{-m}$. It follows that $L(0,k)$ is
unbounded and that its mean and its maximum over $k\le X$ have order
$\sqrt{\log X}$. L14558 (d) gives $L(0,k)\ge1$ for each $k\ne0$. The
mean and the upper bound together give the order $\sqrt{\log k}$ for
a positive proportion of shifts.
[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]]
(b) gives, under the Subspace Theorem, that all but $o(K)$ of the
$k\le K$ have $L(0,k)$ within a factor $1+o(1)$ of
$\sqrt{\log_2K/(\pi\gamma)}$. That is a larger lower bound for most
shifts, with no bound for the number of exceptions. New here is a
lower bound of the same order outside a set whose size is bounded
explicitly, proved without the Subspace Theorem. Averaging over
a shell of shifts makes the two parity words independent. Markov's
inequality then bounds the number of exceptional shifts. For a fixed
shift such as $2^w$ the first $w$ parities agree.

**The search behind "new".** On 2026-12-24 the ledger, the theory
and research pages, the library cards and the manuscript were
searched for the notations $L(0,k)$, $L(0,1)$, $L_{0,k}$ and $b(p)$,
for average over shifts, exceptional shift, almost every shift,
almost all shifts, typical shift, shift constant, and for small
constant and ball of radius on the pages that speak of coalescence.
No page bounds the number of shifts $k\le X$ with $L(0,k)$ below a
given size. No literature search was made.

## Standing

Proved, tier 0. No verification record is filed, and no reading
named below is a review under the verification rules.

**Origin and readers.** The statement and its argument come from a
working text written by a language model, Claude Opus. A second
reader, a separate session that started without the writer's context
and was charged to refute the text, read it. The card's author,
another separate session, took no part in the working text or in its
check and derived the [proof](_proof.md) for this card. A further
separate session, also without earlier context, rederived each step
of that proof and ran the evidence program before the card was filed.
All of them are Claude Opus (versions 5.5 and 5.6). Every reader is a
language model in its own context, and none is a human reader. The
writer, the readers and the card's author are one model family in
separate contexts.

**Derived and read.** The card's author derived the lower bound for
one shift, the independence of the two parity words on a dyadic
shell, the count of poor shifts over the shells below $2^r$, the
constants of (b) and the entropy step of (c). The entropy bound for
a binomial sum is taken from the manuscript as stated.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
(d) supplies that $L(0,k)$ is the nondecreasing limit of the fair
mean gaps, so the mean gap at any one date is a lower bound.
[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_index|L14664]]
supplies, in Sections 3 and 4 of its proof, the simple walk of the
moves, the second moment of its time at zero and the bounds for
$\mathbb E|S_m|$. These sections use the manuscript lemma
`eng_pair_chain` at tier 0. The proof also cites the entropy bound
`lem_binomial_estimates` (i) of the manuscript. No published
theorem beyond textbook probability is used, and the Subspace
Theorem is not used.

## How to verify

In the [proof](_proof.md) check that a dyadic shell
$[2^w,2^{w+1})$ is a complete residue system modulo $2^w$, so that
$x$ and $x+k$ are independent uniform residues. Check also that
Markov's inequality is applied over $k$ and the comparison with a
walk of fixed length for each $k$. Then run the
[[theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/evidence/_index|evidence program]],
which checks both steps for every shift from 2 to 2047.

## Roadmap

[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
proves $L(0,k)\to\infty$ as $|k|\to\infty$. For each fixed $0<v<1$
it counts $X^{v^2+o(1)}$ integers $1\le k\le X$ with
$L(0,k)\le v\sqrt{\log_2 X/(\pi\gamma)}$. This gives an upper bound
when the threshold uses $\log_2 k$ in place of $\log_2 X$.
