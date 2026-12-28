---
name: theory/models_computation/L16218_longest_chains_of_two_blocks
desc: |
  A maximum over the chains in Subbarao's finite rows
  either falls arbitrarily far behind its linear bound
  or eventually equals one fixed rounded linear function.
tags: []
sources: []
id: L16218
statement: |
  For coprime integers p>q>=2 put r=p/q. On positive heights
  take steps qh'=ph+(p-q)s with s in {0,1}. Fix integral B>=2,
  beta=log_r B and arbitrary nonnegative integers n_m.
  Let L_m be the largest number of heights below B^m admitting
  n_m steps on any one chain, or zero if none. One may omit
  whole chains if each fixed root is eventually retained. If
  there is no infinite path then beta*m-L_m tends to infinity.
  Otherwise from the least infinite start a let eta be the limit
  of h_j/r^j. Eventually L_m=ceil(beta*m-log_r eta). Hence
  absence of an infinite path is equivalent to the existence
  at arbitrarily large m of k>=1 with |L_(m+k)-L_m-k*beta|>=1.
  At 9/8 test the two parity blocks 110,101 with B=64,n_m=3m-2.
  [map: rational paths, positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/L16218_longest_chains_of_two_blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L16218_longest_chains_of_two_blocks/_proof|_proof]]: Follow the least start, and count its visits exactly when
it survives forever.

[[theory/models_computation/L16218_longest_chains_of_two_blocks/evidence/_index|evidence/]]: Compare chain lengths with minima obtained by residue
enumeration for four bases.

***

**The least infinite start attains the maximum in every
sufficiently late row.** Only that chain is needed for
the test. The total number of starts may fluctuate.

## Statement

Let $p>q\ge2$ be coprime integers, $r=p/q$. On positive
integers allow
$$
               qh'=ph+(p-q)s,\qquad s\in\{0,1\}.
$$
A root is a height without a positive predecessor. A chain
consists of that root and all its successors. Let $M_n$ be
the least positive height with $n$ steps available.

Choose an integer $B\ge2$, write $\beta=\log_r B$, and let
$n_m\ge0$ be arbitrary integers. In row $m\ge1$
count heights below $B^m$ admitting $n_m$ steps, grouping
them by root. Keep any set of groups, subject to retaining
each fixed root eventually. Write $L_m$ for the largest
retained count, with value zero for an empty selection.

1. If no path is infinite, $\beta m-L_m\to+\infty$.
2. Otherwise from the least infinite start $a$, let
   $\eta=\lim_i h_i/r^i$. Then $a<\eta<a+1$ and eventually
   $L_m=\lceil\beta m-\log_r\eta\rceil$.
3. Thus the first case holds if and only if for arbitrarily
   large $m$ some $k\ge1$ gives
   $|L_{m+k}-L_m-k\beta|\ge1$.

If row $m$ retains every root $h$ with $h+1<R_m$,
the finite version is
$$
 \begin{split}
 \min\{\log_r R_m,\beta m-L_m\}
        &\le\log_r(M_{n_m+L_m}+1),\\
 \log_r(M_{n_m+L_m-1})-1 &<\beta m-L_m\quad(L_m>0).
 \end{split}
$$
Here $R_m>0$ and we allow infinity. The first inequality
also holds with the retained total in place of $L_m$.

## What it says

Take $r=9/8$, $B=64$, $n_m=3m-2$. Then $35<\beta<36$.
An infinite positive path would give eventually only increments
35 and 36, with the increases across intervals of the same
length differing by at most one. The row means every legal
height, including those whose successor fails the next test.

For the shortcut $T$ halve evens and send odd $x$ to
$(3x+1)/2$. The special case is exactly the question of
whether a positive start can follow $110,101$ in any order
forever, with the first bit of each block at a multiple of
three. See [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]].

## What it does not give

There is no proof that the discrepancies of the maxima are
unbounded. Even if they are, the result concerns a proper
family of words. It alone does not exclude all unbounded
orbits or any other sources of failure.

## What was on file and what is new

Muralidhara Subbarao gives
[[../library/subbarao_2026_collatz_companion/proposition_7_1|the population test]]
and [[../library/subbarao_2026_collatz_companion/proposition_9_3|the interval test]].
He groups the visits by root in Chapter 11 and tests the
largest excess lifetime on p. 59. Here the largest visit
count gives a two-sided test and an exact formula in one
alternative. The
[[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_index|power bounds in L15576]]
apply to counts on whole intervals and do not reach this scale.

## Standing

Proved, tier 0. The proof gives the finite inequalities,
the limiting dichotomy, and the two-block dictionary directly.

## How to verify

Check the strict upper endpoint $B^m$, and keep all steps
from a fixed root together when dropping chains. The
[[theory/models_computation/L16218_longest_chains_of_two_blocks/evidence/_index|checks]]
compare enumeration with the minimum test by integer arithmetic.
An independent mathematical reader (GPT-6) rederived the
alternative and checked both the finite tests and the block map.

## Roadmap

Subbarao's displaced relations can be discarded in this
test. See [[theory/models_computation/L16220_displaced_relations_on_two_block_paths/_index|L16220]].
