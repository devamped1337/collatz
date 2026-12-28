---
name: theory/g2_divergence/L16143_recognizing_escaping_value_sets
desc: |
  A positive escaping orbit of the shortcut 3x+c rule has a
  nonregular language of values in every base supported on
  two and three. A rotation bounds visits to prescribed leading
  digits for every odd multiplier, with separate time indices
  in bases that are powers of two.
tags: []
sources: []
id: L16143
statement: |
  For odd integers a>=3 and c use T(x)=x/2 for even x,
  (ax+c)/2 for odd x. Let x_t be an orbit of positive integers
  tending to infinity. Fix integers b>=2, d>=1 and i,j>=0
  with b^d=2^i a^j. Use the sequence y_t=x_t when j>0
  and the successive odd sites y_t of this orbit when j=0.
  Put H=i+j, Q=j for j>0, and H=1, Q=i for j=0.
  For any finite union U of circle arcs of measure |U|,
  limsup as N tends to infinity of the supremum over integers
  r>=0 of the proportion of r<=t<r+N with log_b y_t modulo
  one in U is at most H Q |U|. Hence for a set A of positive
  integers with o(b^n) distinct leading n-digit blocks among
  its canonical base-b numerals of length at least n, visits
  y_t in A have upper Banach density zero. This applies to
  every base-b recognizable A of natural density zero.
  If the set V of all x_t is accepted on canonical base-b
  numerals by a q-state complete deterministic automaton
  rejecting all other words, then #(V intersect [1,X])
  exceeds b^(1-2q) X for every real X>=b^(2q-2).
  For a=3 no such automaton exists in any base 2^i 3^j>=2.
  [map: positive shortcut ax+c]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16143_recognizing_escaping_value_sets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16143_recognizing_escaping_value_sets/_proof|_proof]]: Project the two logarithmic steps onto one irrational rotation.
Count a long block by comparison with a rational grid. Reachable
automaton states then supply many short accepted extensions.

[[theory/g2_divergence/L16143_recognizing_escaping_value_sets/evidence/_index|evidence/]]: Compare projected logarithmic steps by rational products.
Count parity words on whole binary octaves and check the
two automaton cases by enumerating accepted words.

***

**In every base whose prime factors are two or three, no finite
automaton recognizes the set of values of a positive escaping
$3x+c$ orbit.**

## Statement

Let $a\ge3$ and $c$ be odd integers, allowing either sign of $c$.
Use $T(x)=x/2$ on even integers and $T(x)=(ax+c)/2$ on odd
integers. Suppose $x_t=T^t x_0$ is positive at every date and
$x_t\to\infty$. Let $V=\{x_t:t\ge0\}$. Fix integers
$$
 b\ge2,\qquad d\ge1,\qquad i,j\ge0,\qquad b^d=2^i a^j.
$$
For $j>0$ put $y_t=x_t$, $H=i+j$, and $Q=j$. For $j=0$ take
$y_t$ to be the successive odd sites, starting at index zero, and
put $H=1$, $Q=i$.

For any finite union $U$ of arcs of the unit circle, with either
endpoint convention and with Lebesgue measure $|U|$,
$$
 \limsup_{N\to\infty}\sup_{r\ge0}\frac1N
 \#\{r\le t<r+N:\log_b y_t\bmod1\in U\}
 \le H Q |U| .                                               \tag{1}
$$
The indices $r,t,N$ are integers. For a set $A$ of positive integers
write $P_n(A)$ for the leading $n$-digit blocks of its canonical
base-$b$ numerals of length at least $n$. If $|P_n(A)|=o(b^n)$,
$$
 \lim_{N\to\infty}\sup_{r\ge0}\frac1N
       \#\{r\le t<r+N:y_t\in A\}=0.                          \tag{2}
$$
In particular (2) holds if $A$ has natural density zero and is
recognizable in base $b$. Recognizability means that a complete
deterministic finite automaton reads most significant digit first
and accepts exactly the canonical numerals, excluding the empty word
and any word beginning with zero.

If such an automaton with $q$ states recognizes $V$, then
$$
            \#(V\cap[1,X])>b^{1-2q}X
                  \qquad(X\ge b^{2q-2}\text{ real}).           \tag{3}
$$
For $a=3$ the set $V$ is unrecognizable in every base $2^i3^j\ge2$.

## What it says

A digit restriction that leaves a vanishing fraction of leading
blocks captures a vanishing fraction of a long orbit window,
uniformly in its starting date. The base determines whether to
count every shortcut step or only the odd sites. For example,
base six admits every step, while in base four (2) counts odd
sites. The automaton conclusion concerns the whole set of values
in either case.

## What it does not give

The estimate gives no shortcut-time conclusion for powers of two
and no equidistribution assertion when $HQ>1$. It does not cover
base five for $3x+1$, or decide whether a positive orbit escapes.

## What was on file and what is new

[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|L874]]
gives the binary odd-site law for $3x+1$.
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
bounds occupation below a height for this rule.
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
tests automaticity of the parity at a given date. Here the input
to the automaton is a proposed value, and recognition requires
membership anywhere on one orbit. The estimate also treats bases
mixing factors of two and the odd multiplier.

**Search scope.** The comparison uses the ledger and the pages on
positional sparsity, occupation, automatic sequences, and automatic
invariants. It makes no claim of priority outside the corpus.

## Standing

Author-recorded. A working argument on recognizable value sets
supplied the leading-block criterion, the two time indices, and the
automaton estimate. The card author (GPT-6) derived the proof below,
including the bound for arcs under $b^d=2^i a^j$ and a direct
count below a height for both signs of $c$. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof derives the rotation, counting,
and automaton estimates directly.

## How to verify

Check the two choices of integer rotation times in the
[proof](_proof.md), the order of the limits over blocks, and the
shortest extension of a prefix to acceptance.
The [[theory/g2_divergence/L16143_recognizing_escaping_value_sets/evidence/_index|finite checks]]
use integer products, parity words, and complete automata.

## Roadmap

The assertions are proved. Recognition in bases without the
displayed relation to two and $a$ remains outside this argument.
