---
name: research/models_computation/relaxed_paths/halving_interval
title: "Which halving counts occur at each large upward count?"
desc: |
  For fixed endpoints the possible halving counts eventually
  form an interval with a computable upper end. The lower end
  equals the elementary lower bound outside a set of density zero.
tags: []
sources: []
created: 2026-12-27T00:49:43Z
updated: 2026-12-27T00:49:43Z
---

# Which halving counts occur at each large upward count?

***

Take $U(z)=3z+1$ at any input, or $D(z)=z/2$ at an even input.
Fix positive integers $x,y$ with $3\nmid y$.
For a word from $x$ to $y$ with $a$ upward steps and $b$ halvings,
write
$$
 R=2^b y/3^a,\qquad q=2a-b,\qquad L=x+1/2.
$$
Let $q_*(x,y)$ be the least $q$ of a word from $x$ to $y$
passing through one. Either endpoint can count as that visit.
We use the [[../library/astra_2026_relaxed_collatz_conjecture/proposition_1_2|prescribed-count criterion]]
at its stated partial verification status.

## One interval at each large count

Fix $\epsilon>0$. For all sufficiently large $a$ the following
statements hold simultaneously for **all** nonnegative $b$.

* Every feasible pair satisfies $R\ge L-1/(2\cdot3^a)$ and
  $q\ge q_*(x,y)$.
* Every pair with $R\ge L+\epsilon$ and $q\ge q_*(x,y)$ is
  feasible.

In particular put
$$
              B_a=\left\lceil\log_2\frac{(2x+1)3^a-1}{2y}
                           \right\rceil .
$$
At each sufficiently large $a$ the possible halving counts are
**all the integers in an interval**. Its upper end is $2a-q_*$
and its lower end is $B_a$ or $B_a+1$. The latter alternative
occurs on a set of $a$ of natural density zero.

### The upper end

The [[research/models_computation/relaxed_paths/matching_words|product identities]]
give, with multiplicities at the upward inputs $z$,
$$
       R=x\prod_z(1+1/(3z)),\qquad
       2^q x/y=\prod_z 4z/(3z+1).                              \tag{1}
$$
Hence $q\ge\log_2(y/x)$ and every upward step away from one
costs a factor at least $8/7$ in the second product.
Relaxed reachability supplies words through one, so the integer
minimum exists. For $q<q_*$ and large $a$, (1) forces an upward
step at one, a contradiction.

The minimum can be found by finite search. Use any word through
one for an upper bound. Erase elementary returns $UDD$ at one.
This preserves $q$ and a visit at one. Each remaining first
return has an upward step away from one, so (1) bounds the
number of such returns and then the remaining counts. This
also supplies a finite list for each **fixed** $q$.

For $q\ge q_*$ fixed the number of words, as a function of $a$
with $b=2a-q$, is eventually a polynomial of degree $q-q_*$.
Indeed a reduced word with $k$ first returns and $a'$ upward
steps contributes $\binom{a-a'+k}{k}$ by inserting elementary
returns in its $k+1$ slots at one. Any non-elementary first
return costs at least one in $q$, and
$$
             1,4,13,40,20,10,5,16,8,4,2,1
$$
costs exactly one. Deleting the $k$ returns proves $k\le q-q_*$.
Insert $q-q_*$ copies of the displayed return in a minimizing
word to achieve equality.

### Filling the range between the ends

The least possible offset is $(3^a-1)/2$ since each upward
step contributes at least the corresponding power of three.
This gives the lower bound on $R$. The
[[research/models_computation/relaxed_paths/limiting_ratios|compact interval argument]]
with height threshold one gives every pair in any fixed compact
interval inside $R>L$, for large $a$. Indeed the first even site
is either $x$ or $3x+1$, and in both cases the threshold there
is $x+1/2$.

To include **unbounded** $R$, fix a word from $x$ to one with
counts $a_0,b_0$, and set $c=2^{b_0}/3^{a_0}$. For $R\ge2c$
choose $k\ge0$ so that
$$
           2\le R'=R/(c(4/3)^k)<8/3.
$$
Use the fixed word and then $k$ elementary returns. The residual
counts $a',b'$ obey
$$
  2a'-b'=q-(2a_0-b_0),\qquad
  a'\log_2(4/3)=2a'-b'+\log_2(R'/y).
$$
Thus for $q$ above a fixed constant both residual counts are
positive and $a'$ is large enough for the compact interval
argument from one to $y$. For the finitely many smaller $q\ge q_*$
use the polynomials. This finishes the proof of both bounds.

For $b\ge B_a+1$ the ratio $R$ is at least $2L-3^{-a}$, leaving
only the first possible $b$ in doubt. If $B_a$ is omitted along
an infinite sequence, its $R$ tends to $L$ there. Thus
$a\log_2 3+\log_2(L/y)$ tends to zero modulo one on that
sequence. For each fixed $k$ the first $k$ multiples of
$\log_2 3$ are distinct modulo one. Their least circular
separation is positive for $k\ge2$. Once the omitted terms
lie in a shorter arc, at most one occurs in any $k$ consecutive
positions. This proves zero density.

## Prescribing repeated loops

Let $P$ be a nonempty legal loop based at a positive unit
(integer prime to three). If it has counts $A,B$, set
$\delta=B-A\log_2 3$ and $\eta=2A-B$. Both are nonnegative by
(1), and $\delta>0$. Among words with feasible counts $a,b$
from $x$ to $y$, the greatest number of disjoint copies of $P$
**at this site** is
$$
 \min\left\{\frac{\log_2(R/x)}{\delta},
             \frac{q+\log_2(x/y)}{\eta}\right\}
                 +O_{x,y,P}(1),                                \tag{2}
$$
omitting the second term when $\eta=0$. Indeed each copy
uses the indicated amounts from the two logarithms in (1).
For the converse, fix a path from $x$ to the base of $P$.
After the path and $j$ copies, apply the theorem from that
base to $y$. Choosing $j$ a sufficiently large constant
below the minimum leaves both logarithms large if $\eta>0$,
since the fixed path costs a constant. Their sum is the residual
upward count times $\log_2(4/3)$. If the minimum itself is
bounded, the zero lower bound suffices.

If $\eta=0$ the loop goes around $1,4,2,1$ some number of
times by (1). If $q$ is large the same construction works.
For $q$ bounded, the polynomial construction instead uses
$a-O(1)$ upward steps in consecutive elementary returns at
one. It contains $a/A+O(1)$ copies even for a rotated loop.
This agrees with (2).

These are research arguments. The interval assertion does not
require deciding whether there are infinitely many omissions
at $B_a$.
