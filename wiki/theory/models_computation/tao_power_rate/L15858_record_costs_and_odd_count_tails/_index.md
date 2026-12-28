---
name: theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails
desc: |
  The lower tail of the odd count has two rates. In the
  smaller range of starts the first visit to one concentrates
  at a prescribed date. The same record estimate gives
  positive odd minus even counts at a positive fraction of
  cutoffs. It leaves the sign at individual cutoffs open.
tags: []
sources: []
id: L15858
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. Let J_H
  count odd departures before H and tau be the first date at
  one, including zero, infinity on a miss. Use binary logs,
  theta=log 3, h binary entropy, f(p)=h(p)-theta p.
  (1) As H grows take j/H in a compact subset of (0,1/2).
  For real X>=1 put L=log X, a=H-2j, D=H-theta j. Count
  starts through X with either J_H=j or J_H<=j. Both counts
  vanish for L<a. For a<=L<=D put k=(L-a)/(2-theta),
  r=a+2k. Each log count is r f(k/r)+o(H) here and
  L-H(1-h(j/H))+o(H) for L>=D. In either uniform sample,
  for fixed e,t>0, the following exceptions have probability
  exponentially small in H. For L>=D+eH the exception is
  tau<=H. For a+eH<=L<=D it is abs(min(tau,H)-r)>tH,
  using tau itself also if L<=D-eH.
  (2) Put U(x)=(3x+2^v_2(x))/2, Y_b=rho 2^b, X_b=(2/3)^m Y_b
  with 1<=rho<2 and positive integers b,m. Let L_b count
  starts through X_b with U^m(x)>Y_b and Phi_b be odd minus
  even starts with U^m(x)<=Y_b. For n=b+m growing with m/n
  in a compact subset of (0,1/2], log L_b=n f(m/n)+o(n).
  Fix 1<=u<v, rho common across floor(um)<b<=floor(vm)
  and its left endpoint, F(w)=(1+w)h(1/(1+w))-theta,
  A=(F(v)-F(u))/(v-u). For 0<d<1-A at least a fraction
  1-A/(1-d)-o(1) of these dates have L_b<=2^(1-d)L_(b-1)
  and Phi_b>=(2-2^(1-d)-o(1))L_(b-1)>0 as m grows.
  The longest run with Phi_b<=0 is o(m).
  (3) Assume the rational Subspace Theorem at infinity,
  two, and three. In (1) for L>=a+eH one may prescribe any
  class modulo odd q with log q=o(H). In (2) one may restrict
  starts to any nonempty set of classes modulo odd q with
  log q=o(n), doubling the set at each successive b in
  the sign assertion. For fixed u,v,d a positive fraction
  with the displayed margin still holds for q<=2^(cm)
  for some c>0. All estimates are uniform in the stated
  ranges. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14505, L15430]
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/_proof|_proof]]: A tangent to the count exponent prices a prefix ending
at a record. Count the possible sites at that cut, then
use strict arrivals and the cycle through one to match
the bound. Doubling turns the loss rate into a sign test.

[[theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/evidence/_index|evidence/]]: Check exact cutoff crossings, the change of class on
doubling, and the inequalities at a record in small
rows of the odd-count tail.

***

**The cost of a low odd count changes when the available
starts become too small for a full inverse row.**

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Let $J_H(x)$ count the odd sites $T^i x$ at $0\le i<H$,
and let $\tau(x)$ be the first date at one, including
date zero and taking infinity on a miss. Write $\log=\log_2$,
$\theta=\log 3$, $h$ for binary entropy in bits with
$0\log 0=0$, and $f(p)=h(p)-\theta p$.

### The lower tail

As integers $H\to\infty$, take $j/H$ in a fixed compact
subset of $(0,1/2)$ with $j$ integral. For real $X\ge1$ put
$$
 L=\log X,\qquad a=H-2j,\qquad D=H-\theta j.
$$
Let $C$ count $x\le X$ with $J_H(x)=j$, or instead
$J_H(x)\le j$. In either case $C=0$ for $L<a$. Otherwise
$$
 \begin{aligned}
 \log C&=\begin{cases}
 r_* f(k_*/r_*)+o(H) & a\le L\le D,\\
 L-H(1-h(j/H))+o(H) & L\ge D,
 \end{cases}\\
 k_*&=(L-a)/(2-\theta),\qquad r_*=a+2k_* .
 \end{aligned}                                                   \tag{1}
$$
For a uniform start in either count and fixed
$\epsilon,\delta>0$, the following exceptions have
probability at most $2^{-cH}$ for some $c>0$ and all
large $H$ in the indicated range.
$$
 \begin{array}{c|l}
 L\ge D+\epsilon H & \tau\le H\\
 a+\epsilon H\le L\le D & |\min(\tau,H)-r_*|>\delta H\\
 a+\epsilon H\le L\le D-\epsilon H & |\tau-r_*|>\delta H .
 \end{array}                                                       \tag{2}
$$
In the last line a miss is exceptional.

### Losses at successive cutoffs

For positive integers $m,b$ and $1\le\rho<2$ define
$$
 \begin{aligned}
 U(x)&=(3x+2^{v_2(x)})/2,\qquad n=m+b,\\
 Y_b&=\rho 2^b,\qquad X_b=(2/3)^m Y_b,\\
 L_b&=\#\{x\le X_b: U^m(x)>Y_b\},\\
 \Phi_b&=\sum_{U^m(x)\le Y_b}(-1)^{x+1}.
 \end{aligned}
$$
Here $v_2(x)$ is the exponent of two in $x$. For $n\to\infty$
with $m/n$ in a fixed compact subset of $(0,1/2]$,
$$
                 \log L_b=n f(m/n)+o(n).                        \tag{3}
$$

Fix $1\le u<v<\infty$ and put $b_0=\lfloor um\rfloor$,
$b_1=\lfloor vm\rfloor$. Use one $\rho$ on $[b_0,b_1]$,
allowing it to vary with $m$. Write
$$
 F(w)=(1+w)h(1/(1+w))-\theta,\qquad
 \bar A=\frac{F(v)-F(u)}{v-u}.
$$
For every fixed $0<\delta<1-\bar A$, at least a fraction
$1-\bar A/(1-\delta)-o(1)$ of dates $b_0<b\le b_1$
satisfy
$$
 L_b\le2^{1-\delta}L_{b-1},\qquad
 \Phi_b\ge(2-2^{1-\delta}-o(1))L_{b-1}>0 .                       \tag{4}
$$
In particular the lower limit of the positive fraction is
at least $1-\bar A$. The longest run with $\Phi_b\le0$ is
$o(m)$.

### Prescribed classes

Assume the rational Subspace Theorem at infinity, two,
and three for the following extensions.

* For $L\ge a+\epsilon H$ both (1) and (2) hold in every
  single class modulo odd $q$ with $\log q=o(H)$.
* For (3) one may restrict to any nonempty set $S_b$
  of classes modulo odd $q$ with $\log q=o(n)$. The sign
  and run assertions hold on restricting both counts at
  each date to $S_b=2^{b-b_0}S_{b_0}\bmod q$, with any
  nonempty initial set and $\log q=o(m)$.
* For fixed $u,v,\delta$ there are $c,\eta>0$ such that
  with this same doubling rule and odd $q\le2^{cm}$,
  at least a fraction $\eta$ of dates satisfy (4) for
  all large $m$.

All estimates are uniform in the indicated data. A
sublinear log modulus permits any prescribed sublinear
upper bound. The dates giving (4) can depend on the set.

## What it says

At $L=D$ both formulas give $H f(j/H)$. Below this scale
the matching family arrives at one near date $r_*$, then
uses the cycle to fill the remaining time. At $L=a$
the start $2^a$ suffices. For the cutoffs in (3) the
fraction removed has log $-n(1-h(m/n))+o(n)$, also in
the prescribed sets under the stated hypothesis.

## What it does not give

The class extension of (1) needs linear slack above $a$.
At $L=D$ the concentration concerns the truncated time.
The loss rate leaves the sign at a prescribed date
undetermined. Bounded $X_b$ as $m$ grows would require
$m/n\to1/\theta>1/2$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]] already gives
the inverse estimates at a record, including at moving
addresses, and the rate at small targets.
[[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/_index|L15431]] treats entropy
and prediction under suffix constraints.
[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_index|L15469]] gives rates for
exponential moments on one octave. Here the record site
can vary with the start. Counting its possible values
gives the two rates with a hard upper cutoff, and the
same estimate controls the losses in (3).

**The search behind "new".** On 2026-12-27 the ledger,
related theory and research pages, and library cards
were searched for odd-count tails, strict arrivals,
cutoff losses, completed height, and odd minus even counts.
This is a comparison within the corpus. No outside
literature search was made.

## Standing

Proved, tier 0. The argument comes from working notes
on odd departures and cutoff losses. The card author
(Codex, GPT-6) derived the record estimate from the
weighted inequality, reconstructed the cutoff and class
arguments, and derived both concentration bounds. The
input estimates are used as stated. No independent
verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
supplies the weighted bound at zero slope and the
constant-profile construction. [[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505 (2)]]
supplies strict arrivals in prescribed classes at
exponent zero. Only those extensions use its
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem premise]]
at infinity, two, and three, in fixed dimension.
The library records the statement as claims checked
and imports the theorem.

## How to verify

In the [proof](_proof.md) check the two ways of cutting
at a record, the count spent on the final cycle, and
the first odd step used to prescribe a class.
The [[theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/evidence/_index|finite checks]]
compare the crossing and doubling identities and the
bounds at the first record reaching the cutoff.

## Roadmap

The stated estimates are proved. A sign at each date
would require more control of consecutive loss counts.
