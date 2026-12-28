---
name: theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts
desc: |
  Among affine starts with a common binary input, many
  atypical counts of odd departures cannot coincide on most
  of their input classes.
tags: []
sources: []
id: L16221
statement: |
  For large b let B=2^b, take 600b<=n<=700b divisible by 4,
  and let U be any nonempty set of odd integers in [B,2B).
  For v in U let z_v=c_v+a v Z with positive integer c_v and
  one fixed positive odd a. Under uniform Z modulo 2^n the
  probability some z_v has 3n/4 odd departures in the first
  n shortcut steps is at least an absolute constant times
  #U / (n^2 2^(b/4) (27/16)^(n/4)). [map: positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/_proof|_proof]]: Under the biased law for one slope, exclude distant
competitors by a likelihood ratio and nearby competitors
by a count of residues within short blocks.

[[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/evidence/_index|evidence/]]: Test the change of measure on every branch of small
binary trees with shared input and several slopes.

***

**A single input can test many slopes.** At a large count
of odd departures, most of the contribution comes from
inputs shared by comparatively few of those slopes.

## Statement

Let $T$ halve even integers and send odd $x$ to $(3x+1)/2$.
For $b$ a sufficiently large positive integer set $B=2^b$.
Let $600b\le n\le700b$ be a multiple of four. Take any
nonempty set $U$ of odd integers in $[B,2B)$, a positive
odd integer $a$, and positive integers $c_v$ for $v\in U$.
Choose $Z$ uniformly from $0,\ldots,2^n-1$, let
$z_v=c_v+avZ$, and write $J_n(x)$ for the number of odd
sites among $x,Tx,\ldots,T^{n-1}x$.

Put $E_v=\{J_n(z_v)=3n/4\}$ and $M=(27/16)^{n/4}$. Then
$$
  \Pr\Big(\bigcup_{v\in U} E_v\Big)
                 \gg\frac{\#U}{n^2 2^{b/4}M}.
$$
In fact for each $v$, conditional on $E_v$, with probability
$1-O(\exp(-c b))$ at most $200(n+1)2^{b/4}$ of the events
hold. The constants are absolute.

## What it says

For one slope the probability is between $1/((n+1)M)$
and $1/M$. The union estimate retains an exponential gain
over a single slope when $\#U\asymp B$. No independence
between the slopes is assumed.

## What it does not give

The result concerns parity counts at one specified length.
It does not bound the probability of a later return or
determine the limiting distribution of a maximum.

## What was on file and what is new

The change of measure from fair bits to bits with probability
$3/4$ of an odd departure occurs in the paper's largest-rise
law. To use many multipliers in Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/theorem_18_3|minimum argument]]
we also need a bound for the number of simultaneous events.
Here the two inputs for that bound are the number of
disagreements and the number of equal short words.

## Standing

Proved, tier 0. The proof derives the parity and probability
calculations from the shortcut rule.
An independent mathematical reader (GPT-6) checked the
conditional probabilities, the count of equal words, and
the resulting bound for several slopes.

## How to verify

The [[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/evidence/_index|checks]]
compare both laws on small binary trees, including branches
where two different slopes agree for many steps.

## Roadmap

Use a common varying power of three as input in
[[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_index|L16219]].
