---
name: theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks
desc: |
  A small integer entrance at 9/8 forces many affinely
  independent aligned digit blocks. Six distinct blocks
  are needed on one logarithmic scale. With variable odd
  counts, the same weighted sums bound tile counts on
  paths spanning a large range of heights.
tags: []
sources: []
id: L16054
statement: |
  Use binary logs. (a) Put h=log(9/8). Take integer paths
  8M_(i+1)=9M_i-b e_i, b,R positive integers, R fixed,
  integer digits 0<=e_i<=R, M_0>bR. Let t tend to infinity with log M_0=o(t),
  m=o(t), m>=c log t for fixed c>0, taking c=infinity to
  mean m/log t tends to infinity. For fixed C>h/3 let
  N=floor(Ct/m), with paths through date t+Nm. The rational
  affine dimension r of the N consecutive disjoint m-digit
  blocks starting at date t satisfies
  liminf r >= (3C-h)/((1+C)(h+1/(2c))).
  For (c,C)=(1,.361),(1,9),(4,62),(100,120),(infinity,28)
  at least 3,6,12,19,19 distinct blocks respectively are
  eventually required. This applies to positive shortcut
  trajectories tiled forever by 110 and 101 on any fixed odd
  denominator b, taking M_i=b(x_(3i)+7)/2 and digits 1 and 0.
  (b) For positive integer T paths with N consecutive m-step
  words of departure parities let X_i be the N+1 boundaries,
  k_i the odd counts of the words, P the number of distinct
  words, t=ceil(log max X_i), G=max |k_i log 3-m|, n=ceil(2t/m).
  Let Gamma be log 3 times the maximum difference in odd
  counts between two intervals each of the same number of
  consecutive words, at most n. If t,m tend to infinity,
  m=o(t), G=o(m) and log(max X_i/min X_i)>=eta t for fixed
  eta>0 then P >>_eta m/(G+log t+Gamma). On a fixed unbounded
  positive integer path let J first reach at least 2^b, b
  integral tending to infinity with b=o(J), sqrt(b)=o(m),
  m=o(b). Among the complete m-step words from date zero
  through step J, bounded P implies max k_i-min k_i >> m^2/b.
  [map: shortcut T and the 9/8 digit recurrence]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/_proof|_proof]]: Separate weighted sums of integer states, then recover them
modulo a power of two from weighted sums of digits. Compare
entropies using affine coordinates or groups of equal tiles.

[[theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/evidence/_index|evidence/]]: Verify the five lower bounds for distinct blocks, and test
weighted residue recovery for octal digits and variable
shortcut words.

***

**The affine dimension of the aligned blocks at $9/8$
restricts how few words a positive trajectory can use.**

## Statement

Use binary logs and $T(x)=x/2$ on even inputs,
$T(x)=(3x+1)/2$ on odd inputs. Parity on rationals of
odd denominator is that of the reduced numerator.

**Fixed multiplier.** Put $h=\log(9/8)$. On integral paths
$$
 8M_{i+1}=9M_i-b e_i,\qquad 0\le e_i\le R,\quad M_0>bR,
$$
take positive integers $b,R$ with $R$ fixed and integral
digits. Let $t\to\infty$, $\log M_0=o(t)$, $m=o(t)$, and
$m\ge c\log t$ for fixed $c>0$, with $c=\infty$ denoting
$m/\log t\to\infty$. For fixed $C>h/3$, take
$N=\lfloor Ct/m\rfloor$ consecutive disjoint blocks of
$m$ digits starting at date $t$, requiring the recurrence
through date $t+Nm$. The dimension $r$ of their affine
hull over $\mathbb Q$ satisfies
$$
 \liminf r\ge\frac{3C-h}{(1+C)(h+1/(2c))}.
$$

| $c$ | $C$ | Eventual minimum number required |
| ---: | ---: | ---: |
| 1 | .361 | 3 |
| 1 | 9 | 6 |
| 4 | 62 | 12 |
| 100 | 120 | 19 |
| $\infty$ | 28 | 19 |

These are lower bounds. They apply to positive $T$ paths
on a fixed odd denominator $b$ tiled forever by $110,101$,
reading departure parities, with $M_i=b(x_{3i}+7)/2$ and
digits $1,0$ respectively.

**Variable odd counts.** On positive integer $T$ paths
use $N$ consecutive length-$m$ departure parity words
$W_i$, with $N+1$ boundary values $X_i$ and individual
word weights $k_i=\#1(W_i)$. Let $P$ count distinct words.
Set
$$
 t=\lceil\log\max_i X_i\rceil,\quad
 G=\max_i|k_i\log3-m|,\quad n=\lceil 2t/m\rceil .
$$
Let $\Gamma$ be $\log3$ times the maximum difference in
odd counts between two intervals each consisting of the
same number of whole consecutive words, at most $n$.
If $m,t\to\infty$, $m=o(t)$, $G=o(m)$, and
$\log(\max X_i/\min X_i)\ge\eta t$ for fixed $\eta>0$,
then
$$
 P\gg_\eta\frac{m}{G+\log t+\Gamma}.
$$

On a fixed unbounded integer trajectory let $J$ be the
first date with $x_J\ge2^b$ for integers $b\to\infty$
with $b=o(J)$. Take $\sqrt b=o(m)$ and $m=o(b)$.
Use all complete length-$m$ words from date zero through
step $J$. On any such sequence with bounded $P$,
$\max k_i-\min k_i\gg m^2/b$.

## What it says

The alphabet can vary with the sample. In particular, at
$m$ the least power of two above or equal to $\log(1024t)$,
the next $\lfloor9t/m\rfloor$ blocks must contain at least
six distinct words. The argument recovers a weighted sum
of states from weighted digit totals. Its cost depends
on dimension even if there are many words.

## What it does not give

The fixed multiplier bound holds even for the ordinary
octal recurrence $M_{i+1}=M_i+\lfloor M_i/8\rfloor$
with $M_0\ge8$. It leaves high-dimensional binary
followers unexcluded. The variable weight bound requires
the stated height range and control on the odd counts.

## What was on file and what is new

L13746(c1) excludes tilings using at most two templates over
$\lceil300t/m\rceil$ blocks at the power-of-two scale.
L13753(a2) tests common suffixes. L13775 bounds
multiplicities of state sums at restricted masses.
Here the dimension controls arbitrary templates, and
spacing the states makes their weighted sums distinct.

**The search behind "new".** The comparison covered
two-word tilings, affine rank and dimension, and aligned
blocks in the ledger, theory and research indexes,
research text, and library cards. No outside priority
search was made.

## Standing

Author-recorded at tier 0. The GPT-6 card author read the
working argument on aligned windows and derived the
entropy, residue, and first-crossing estimates. The
finite checks are author checks.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** No other claim is used. The
shortcut coordinate is derived in the proof.

## How to verify

In the [proof](_proof.md), check the atom bound (2),
the projection onto affine coordinates, and the reverse
substitution with varying partial odd counts. The
[finite checks](evidence/_index.md) test the numerical
thresholds and both weighted sums.

## Roadmap

An upper bound on possible dimensions for binary paths
would be needed to obtain exclusion by this route to
[[research/kills_and_linear_floor/critical_rate_tie|the two-block problem]].
