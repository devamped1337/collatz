---
name: theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit
desc: |
  For the least start missing one inside an odd interval,
  large delays before a smaller unit visits the orbit occur
  on whole families of ceilings. A normalized moment grows
  at least as a positive power of the number of ceilings.
tags: []
sources: []
id: L16219
statement: |
  For positive odd S and N>=3, let A_N be the least start
  coprime to 6 failing to reach 1 while staying at most 3^N
  on S. Put gamma=log_3(3/2), theta=log_2 3, k=nu2(A_N+1).
  Let W_N be the first h>=0 with S^(k+h)A_N visited by an
  S-orbit from a smaller positive unit, infinity if none.
  For all large d, every interval of 2^(9d+1) consecutive
  integers N>=d+floor(d/75)+3 has proportion at least
  2^(d/500)/3^d with A_N+1<=2^(N-d) and W_N>d/gamma.
  On every interval of H consecutive N>=3 for large H
  some W_N>=log_2 H-O(1), and the averages of
  (2^N/(A_N+1))^theta, (3/2)^W_N and
  (2^N m_(3^N)(0))^theta from L16216 are >> H^(1/4500).
  [map: odd Syracuse S, positive shortcut T]
status: proved
tier: 0
depends_on:
- L16216
- L16221
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_proof|_proof]]: Vary Subbarao's initial multiplier and detect an excursion
by one tilted parity count. A separate lifting argument
gives a longer delay at an individual ceiling.

[[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/evidence/_index|evidence/]]: Verify the period, the odd excursion, the affine formula,
and the threshold inequalities.

***

**There are large delays on many of the actual minima.**
The result counts ceiling indices. One failing unit could
account for all the late indices.

## Statement

Take the odd part of $3x+1$ at each step of $S$. A unit
here is a positive integer prime to six. For $N\ge3$ let
$A_N$ be the least unit failing to reach one while all
odd sites through arrival stay at most $3^N$. This includes
starts above the ceiling. Write $k=\nu_2(A_N+1)$ and let
$W_N$ be the least $h\ge0$ for which $S^{k+h}A_N=S^j x$
for some unit $x<A_N$ and some $j\ge0$. An empty minimum
is infinite. Put $\theta=\log_2 3$ and $\gamma=\log_3(3/2)$.

1. For every sufficiently large integer $d$ and every
   interval of $2^{9d+1}$ consecutive integers
   $N\ge d+\lfloor d/75\rfloor+3$, at least the fraction
   $2^{d/500}/3^d$ satisfy
   $$
                A_N+1\le2^{N-d},\qquad W_N>d/\gamma .
   $$
2. In every interval $I$ of $H$ consecutive $N\ge3$ with
   $H$ sufficiently large there is an $N$ with
   $$
        A_N+1\ll 2^N H^{-\gamma},\qquad W_N\ge\log_2 H-O(1).
   $$
3. On every such interval, each of
   $$
    \left(\frac{2^N}{A_N+1}\right)^\theta,\qquad
    (3/2)^{W_N},\qquad
    \left(2^N m_{3^N}(0)\right)^\theta
   $$
   has mean at least $c H^{1/4500}$ with an absolute $c>0$.
   The last expression uses the largest initial mass of an
   unresolved class in
   [[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_index|L16216]].

## What it says

The first bound uses a family of initial odd multipliers
on a long rise. It improves the factor $3^{-d}$ from a single
fixed multiplier by an exponential factor in $d$. The second
bound uses just one multiplier to force a larger individual
delay, possibly at only one index of the interval.

## What it does not give

The estimates concern contact with smaller units. The
competitor has no time limit. There is no claim of a large
delay against competitors divisible by three, nor a proof
that different minima occur infinitely often.

## What was on file and what is new

Muralidhara Subbarao introduced these minima and delays
in [[../library/subbarao_2026_collatz_companion/theorem_18_3|Theorem 18.3]].
His multiplier $15$ suffices for the second bound after
a choice of the terminal height. The first and third use
many multipliers on the same interval of indices.
[[theory/g2_divergence/L16036_large_peaks_before_first_contact/_index|L16036]]
obtains large peaks for a sequence of starts before any
smaller orbit meets them. It does not require those starts
to be the least unresolved units for any specified ceilings.
[[theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/_index|L16222]]
gives a larger fraction on longer intervals and a larger
exponent for the means.

## Standing

Proved, tier 0. The simultaneous parity estimate
[[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/_index|L16221]]
enters (1), and L16216 is used only for the last mean in
(3). Part (2) is elementary.
An independent mathematical reader (GPT-6) rederived the
three mean bounds and checked the progression and the
different deadlines for the two paths.

## How to verify

Check the different times of the two visitors and the
location of an odd site before the high shortcut value.
The [[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/evidence/_index|checks]]
verify the lift and the height comparisons in integers.

## Roadmap

A bound making the largest initial mass tend to zero on
a subsequence would suffice for convergence to one.
The lower bounds here leave that possibility open.
