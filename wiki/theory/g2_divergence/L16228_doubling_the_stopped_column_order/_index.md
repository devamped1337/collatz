---
name: theory/g2_divergence/L16228_doubling_the_stopped_column_order
desc: |
  Eventual doubling from one to six stopped columns
  forces exponential growth of the least survivor.
  An infinite path would force more than logarithmically
  many exceptions. The full doubling test passes through
  n+m=86, even with four extra columns.
tags: []
sources: []
id: L16228
statement: |
  Let f(x)=x+floor(x/8), x>=2. Set v_x(j)=1 when the
  first j digits f^i(x) mod 8 belong to {0,1} and the
  next is 1 or 7, and v_x(j)=0 otherwise. Let a_m(n)+2
  be the first x at which rows 2 through x on dates
  n,...,n+m-1 span F_2^m. Let E(N) be the least x with
  N legal digits. If a_6(n)>=2a_1(n) eventually then
  log_2 E(N)>=(15/16)(1/5-log_2(9/8))N-O(1).
  Under the rational finite-place Subspace Theorem, an
  infinite survivor forces, for each fixed d>=1, more
  than logarithmically many n<N with a_(d+1)(n)+2
  <=f^d(a_1(n)+2), meaning their number divided by
  ln N tends to infinity. For d=5 these are eventually
  failures of doubling. For n>=0,m>=1,n+m<=86,
  a_(m+d)(n)>=2a_m(n) holds for every d>=4, and
  for d=3 iff n+m is neither 11 nor 15.
  [map: stopped digits at 9/8]
status: proved
tier: 0
depends_on:
- L15090
- L15359
- L16223
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16228_doubling_the_stopped_column_order

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16228_doubling_the_stopped_column_order/_proof|_proof]]: Project the last column and count nonsingular Hankel
squares by a predictor on their complementary intervals.

[[theory/g2_divergence/L16228_doubling_the_stopped_column_order/evidence/_index|evidence/]]: Compare exact ranks by eliminating from the last
column. Test the recurrence on singular windows.

***

**At width one the doubling test would give a rate.
An infinite path would violate the test repeatedly.**

## Statement

For integers $x\ge2$ put $f(x)=x+\lfloor x/8\rfloor$.
The digit at date $j$ is $f^j(x)\bmod8$. Write $E(N)$
for the least start whose first $N$ digits are all zero
or one. Put $v_x(j)=1$ if the first $j$ digits are legal
and the digit at $j$ is $1$ or $7$, and zero otherwise.
Let $g_m(n)=a_m(n)+2$ be the least $y$ for which the
rows with $2\le x\le y$ span all $m$ columns
$v_x(n),\ldots,v_x(n+m-1)$ over $\mathbb F_2$.

* **One to six.** If $a_6(n)\ge2a_1(n)$ for all sufficiently
  large $n$, then
  $$
      \log_2 E(N)\ge\frac{15}{16}
      \left(\frac15-\log_2\frac98\right)N-O(1).
  $$
* **Exceptional dates.** Suppose one start survives forever.
  Assume the finite-place rational Subspace Theorem as in
  L15090. Then for every fixed $d\ge1$,
  $$
   \frac{\#\{0\le n<N:g_{d+1}(n)\le f^d(g_1(n))\}}{\ln N}
                                      \longrightarrow\infty .
  $$
  At $d=5$ these dates eventually satisfy $a_6(n)<2a_1(n)$.
  Thus even $O(\ln N)$ failures up to arbitrarily large $N$
  would exclude an infinite path.
* **Finite check.** For $n\ge0$, $m\ge1$, and $n+m\le86$,
  the inequality $a_{m+d}(n)\ge2a_m(n)$ holds for every
  $d\ge4$. For $d=3$ it fails exactly at $n+m=11,15$.
  The actual thresholds $g_m(n)$ through $g_{m+3}(n)$
  on those two diagonals are
  $$
   \begin{array}{c|rrrr}
    11&4679801&5545024&7017921&7017921\\
    15&891711489&1003175425&1269643897&1269643897 .
   \end{array}
  $$

## What it does not give

The test concerns an infinite sequence of blocks $110,101$,
with an odd site after each block. Its exclusion would leave
other parity words open. We have no bound of order $\ln N$
on the number of failures. No extrapolation from a
distribution of short plateaus is used.

## What was on file and what is new

In [issue 62](https://github.com/plasma-ai/collatz/issues/62),
r0c0y uses a diagonal of ranks to explain short failures
of the [[research/kills_and_linear_floor/open_leads|amplification test]].
The two exceptional diagonals are his examples. At 15 the
first and last entries differ by three iterations of $f$.
The intermediate entries need not follow the orbit one
step at a time. Indeed the first three bits at date 14 of
the first three shifts are $101,011,110$, whose sum vanishes.
A run of repeated minima alone does not certify full rank.

For $1\le L\le30$ the order $g_m(n)$ on $n+m=L$ varies
precisely at $L=4,13,14,17,18,21,23$. In particular 23
diagonals are constant. At the comparison omitted by the
sample cutoff the two orders are
$a_5(17)=23165394936262$ and $a_{10}(17)=73557359209971711$.

L15359 checked doubling with five more columns for
$n+m\le49$. The minima calculated by Muralidhara Subbarao's
four-list method in L16223 let a single rank bound handle
each longer diagonal. Combining the stopped rows with the
prediction estimate gives the exceptional-date conclusion.

## Standing

Proved, tier 0.
[[theory/g2_divergence/L15359_stopped_hankel_windows/_index|L15359]]
identifies the orders with the power series, including
the terminal seven.
[[theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_index|L15090]]
is used only for the frequency of exceptional dates.
The finite part uses the
[[theory/models_computation/L16223_two_block_heights_through_depth_86/_index|L16223]]
enumeration of minima and populations. The exponential
implication itself is elementary. An independent reader
(GPT-6) checked the proof and the finite comparisons
using the L16223 height table.

## How to verify

Read the proof for the two distinct uses of the last
nonzero column. The [[theory/g2_divergence/L16228_doubling_the_stopped_column_order/evidence/_index|check]]
combines the complete small ranks with a list of spanning
rows and a last-column obstruction on each longer diagonal.

## Roadmap

It suffices to bound the number of failures for the single
comparison $a_6(n)\ge2a_1(n)$. Independent lifts lose the
shift relation $v_{f(x)}(i)=v_x(i+1)$ on legal starts.
