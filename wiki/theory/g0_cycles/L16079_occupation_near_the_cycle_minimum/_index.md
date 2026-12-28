---
name: theory/g0_cycles/L16079_occupation_near_the_cycle_minimum
desc: |
  Above an explicit length, more than 6.57 percent of odd
  sites exceed twice the cycle minimum, and more than 5.13
  percent miss any octave starting at most sixteen times
  that minimum. Eventually the minimum is below 96.4 percent
  of the balanced rational value. There is no bound on peaks.
tags: []
sources:
  - "Pierre Dusart, Estimates of some functions over primes without R.H., arXiv:1002.0442 (2010), Proposition 5.1."
id: L16079
statement: |
  On positive odd integers set e(x)=v_2(3x+1), S(x)=(3x+1)/2^e(x).
  Use L14700(a) on its stated inputs. For n distinct successive
  S-sites x_i>=m>=1, m real, take a row (a,E,c,d,b) with
  3m<=2^a n^E, either
  (53,98/19,0.0657,0.0513,0.3343) or
  (512,5.12,0.0664,0.0518,0.3341).
  If log_2 n>=2^24 then more than cn sites are >=2m and more
  than dn are outside [Y,2Y] for each real 0<Y<=16m.
  As m tends to infinity, limsup of the mean of m/x_i is
  strictly below 3b ln 2 in each row. For an S-cycle of least
  period K put m=min x_i, A=sum e(x_i), Delta=A-K log_2 3,
  u=K/gcd(A,K). For n=K or u and log_2 n>=2^24 the first row
  applies to every n-site block. The second applies too assuming
  sum_(p prime <=y) ln p < (1+1/36260)y for all real y>0, via
  L15504. With the same respective inputs, as K tends to infinity
  we have eventually m Delta/K<b and m<0.964 Z, where
  Z=sum_(0<=j<K) 3^(K-1-j) 2^floor(j A/K)/(2^A-3^K)
  is the balanced rational minimum. [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L14700, L15504]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16079_occupation_near_the_cycle_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/_proof|_proof]]: Recover a final state modulo a power of three. Count both
signs of the integer levels by a geometric weight, and use
four future steps to bound the loss in reciprocal height.

[[theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/evidence/_index|evidence/]]: Certify both occupation rows and the integral bounding
reciprocal heights. Check the two signs of the level on
short binary carry lists.

***

**More than $6.57$ percent of the odd sites of a sufficiently
long integer cycle exceed twice its minimum. Eventually the
minimum is less than $96.4$ percent of the corresponding
balanced rational minimum.**

## Statement

Write $\log=\log_2$, $e(x)=v_2(3x+1)$ for the exponent of two,
and $S(x)=(3x+1)/2^{e(x)}$ on positive odd integers. Use
L14700(a) on its stated inputs. Take $n$ successive distinct
$S$-sites $x_i\ge m\ge1$, with $m$ real. Choose a row
satisfying $3m\le 2^a n^E$.

| $a$ | $E$ | $c$ | $d$ | $b$ |
| ---: | ---: | ---: | ---: | ---: |
| $53$ | $98/19$ | $0.0657$ | $0.0513$ | $0.3343$ |
| $512$ | $5.12$ | $0.0664$ | $0.0518$ | $0.3341$ |

For $\log n\ge 2^{24}$,
$$
   \#\{i:x_i\ge2m\}>cn,\qquad
   \#\{i:x_i\notin[Y,2Y]\}>dn\quad(0<Y\le16m).                    \tag{1}
$$
Also, uniformly in such segments as $m\to\infty$,
$$
          \limsup\frac1n\sum_i\frac m{x_i}<3b\ln2.                \tag{2}
$$

Now take an $S$-cycle of least period $K$, with
$$
 m=\min_i x_i,\qquad A=\sum_{i<K}e(x_i),\qquad
 \Delta=A-K\log 3,\qquad u=K/\gcd(A,K).
$$
For $n=K$ or $n=u$ with $\log n\ge2^{24}$ the first row applies
to every circular block of $n$ sites. Since $2m$ is even, the
sites in the first count in (1) then exceed $2m$ strictly. The second row
also applies assuming Dusart's prime bound
$\sum_{p\le y,\ p\ {\rm prime}}\ln p<(1+1/36260)y$ for all $y>0$.
Under the respective inputs, for all sufficiently large $K$,
$$
 \frac{m\Delta}K<b,\qquad m<0.964 Z,\qquad
 Z=\frac{\sum_{j=0}^{K-1}3^{K-1-j}2^{\lfloor jA/K\rfloor}}
          {2^A-3^K}.                                             \tag{3}
$$
Here $Z$ is the least site of the rational cycle from the
balanced exponent list with prefix sums $\lfloor jA/K\rfloor$.

## What it says

The count in a moving octave includes exits at either edge.
Even a single return can cross many levels downwards. The proof
bounds the total weight of all possible level lists, and a
second choice of weight measures the loss in reciprocal height.
There is no restriction on the largest site or on any exponent.

## What it does not give

The explicit length in (1) is large. Equations (2) and (3) give
no numerical starting length. The counts for different octaves
may overlap. These estimates do not exclude all cycles.

## What was on file and what is new

[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_index|L14196]]
and [[theory/g0_cycles/L14495_odd_occupation_in_moving_bands/_index|L14495]]
give smaller fractions outside wider intervals under their
respective hypotheses. Here the ratio is two, the length in
(1) is explicit, and both signs of the level enter the count.
The balanced rational comparison in
[[theory/models_computation/L12780_balanced_word_height_stability/_index|L12780]]
bounds a minimum by $Z$. Here the shortfall for long integer
cycles is a fixed fraction of $Z$.

**Scope of the comparison.** The ledger and the indicated
cards were checked for occupation, moving bands, and balanced
minima. No outside priority claim is made.

## Standing

Author-recorded at tier 0. The card author (GPT-6) read the
working arguments on integer levels and the loss in reciprocal
height, and derived the segment and cycle proofs below. The
four-step calculation uses integer interval bounds. The inputs
to the logarithm estimates were not rederived.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
separates the phase cuts for both rows and gives the first
height bound for cycles, on its prime, continued fraction, and
finite inputs. The second height bound for cycles uses only
the large-argument logarithm clause of
[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]].
That clause uses [[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart, Proposition 5.1]]
on all positive reals. The library records the statement as
checked. The spread assertion of L15504 and its finite cycle
exclusion are unused.

## How to verify

Check the two ends of the trimmed segment in the [proof](_proof.md),
the reversal of negative levels, and the direction of the normalized
sum comparison. Run the
[[theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/evidence/_index|finite checks]]
for the two rows and the integral estimate.

## Roadmap

The bounds are complete on their inputs. A bound for all octaves
with the same positive fraction would have to cover starting
heights far larger than the minimum.
