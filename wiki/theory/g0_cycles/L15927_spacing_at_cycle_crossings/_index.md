---
name: theory/g0_cycles/L15927_spacing_at_cycle_crossings
desc: |
  Simultaneous restrictions on predecessors and successors
  give an explicit spacing bound on odd sites x paired
  with 8x+1. A separate period test isolates equality
  at the smallest possible odd peak for a pair.
tags: []
sources: []
id: L15927
statement: |
  On a positive integer cycle of T(2v)=v, T(2v+1)=3v+2
  let N be its least period, K its odd count, M and X its
  least and greatest odd sites and g=gcd(K,N). Let J count
  odd sites x such that 8x+1 is on the cycle. For X<=16M
  we have J>=g-1. Assume J>0 and X<=16M, so X>=9M+2.
  (a) If 8X<=75M and k=J-1, then
  X>=9M+2+39454179840 floor(k/2)+1071385056 (k mod 2).
  Every such x is in the 145860 classes modulo 2^16 3^26
  specified in the proof, with least representative
  123577226471.
  (b) Put e(t)=log_2(1+1/(3t)), W=K(e(M)-e(X))/4.
  If log_2((X-2)/(9M))+W<g/K then J=1, g=2,
  x=M and X=9M+2=T^(N/2)(M). If X>9M+2 then
  X-9M-2>=9M(ln 2)g/K-3K/4. Even without assuming
  J>0 or the logarithmic inequality, X=9M+2 implies
  J=1, g=2, x=M and X=T^(N/2)(M).
  [map: shortcut T on positive integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15927_spacing_at_cycle_crossings

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15927_spacing_at_cycle_crossings/_proof|_proof]]: Compare the mean and range of odd lag corrections.
Intersect inverse residues with forward binary classes
and sum the spans of two and three consecutive gaps.

[[theory/g0_cycles/L15927_spacing_at_cycle_crossings/evidence/_index|evidence/]]: Enumerate simultaneous inverse paths and binary
prefixes. Check exact bounds for the residue classes
and their spacings over a full period.

***

**Two distinct pairs $x,8x+1$ force the odd peak to
exceed $9M+2$ by at least $1071385056$ when $8X\le75M$.**
For a single pair a separate gap estimate uses the period.

## Statement

Take a positive integer cycle of $T(2v)=v$,
$T(2v+1)=3v+2$. Let $N$ be the least period and $K$
the number of odd sites in it. Let $M,X$ be the least
and greatest **odd** sites and put $g=\gcd(K,N)$.
Count by $J$ the odd sites $x$ with $8x+1$ on the cycle.

For $X\le16M$ one has $J\ge g-1$. Assume $J>0$
and $X\le16M$. Then $X\ge9M+2$.

**(a) Spacing.** If $8X\le75M$, put $k=J-1$. Then
$$
 \begin{aligned}
 X\ \ge\ 9M+2
 &+39454179840\lfloor k/2\rfloor\\
 &+1071385056(k\bmod2).
 \end{aligned}
$$
Every such $x$ belongs to the broad list in Section 4
of the [proof](_proof.md). It consists of $145860$
classes modulo $2^{16}3^{26}$ and has least nonnegative
representative $123577226471$. In particular for $g>1$
one may use $k=g-2$ in the peak bound.

**(b) Equality and strict excess.** Put
$$
 \epsilon(t)=\log_2(1+1/(3t)),\quad
 W=\frac K4(\epsilon(M)-\epsilon(X)),\quad
 a=\log_2\frac{X-2}{9M}.
$$
If $a+W<g/K$, then
$$
 J=1,\qquad g=2,\qquad x=M,\qquad X=9M+2=T^{N/2}(M).
$$
For $X>9M+2$ one has
$$
 X-9M-2\ \ge\ 9M(\ln 2)g/K-3K/4 .
$$
The equality $X=9M+2$ itself forces $J=1$, $g=2$,
$x=M$ and $X=T^{N/2}(M)$ even without the assumptions
$J>0$ and $a+W<g/K$.

## What it says

The first test compares actual lower values of pairs.
It uses two backward paths and two forward paths from
the same $x$. The second test uses the spacing of
mean durations on the odd cycle. It needs no finite
enumeration.

## What it does not give

A surviving residue does not give a cycle. The gain
in (a) vanishes at $J=1$, and the strict excess bound
in (b) can be negative for long periods. Equality has
not been ruled out. These results do not exclude all
nontrivial integer cycles or address escape.

## What was on file and what is new

[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A),(B)]]
counts nested pairs and describes the pairing of ranks
when there is one nest. In this range those nests are
exactly the pairs here. Dividing the interval
$[3(8x+1),3(8x+1)+1)$ by eight places it inside
$[3x,3x+1)$, and the restrictions there force this
form for every nest.

[[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_index|L14358]]
charges crossings to long gaps.
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542]]
selects lags using the denominator on rational cycles
and counts forced strings of gaps. The integer peak
threshold $9M+2$ and the lower count $g-1$ are shared.
Here we bound the numerical spread of the lower sites
and use proximity to the peak threshold to locate
both extrema in the half-period pairing.

## Standing

Proved at tier 0, recorded by Plasma AI. The working
note *Independent check of the simultaneous reversal
sieve* supplied the joint spacing and equality arguments,
building on *A simultaneous inverse sieve for reversals*.
A separate GPT-6 Astra source reader, independent of
the card author, checked both arguments, replayed the
earlier inverse enumeration and reproduced the joint
table. The original writers' models and their relation
to that reader are unconfirmed. The card author derived
the proofs, used complementary lags for the unique pair
and implemented the computations from the residue rules.
The source reading does not verify this card.

**Dependency roles.** No other claim is needed. The
linked results give comparisons.

## How to verify

Check the distinction between labels and their occurrences,
the strict mean comparison and the two different spacing
tests in the [proof](_proof.md). Run the
[[theory/g0_cycles/L15927_spacing_at_cycle_crossings/evidence/_index|integer enumeration]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15927_spacing_at_cycle_crossings/evidence/main.py
~~~

## Roadmap

At equality can the two halves, with $K/2$ odd returns
each and durations $N/2-3$ and $N/2+3$ between $M$ and
$8M+1$ and back, satisfy both return equations on any
of the surviving classes?
