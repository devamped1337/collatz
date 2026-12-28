---
name: theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_proof
desc: |
  A weak contraction fixes the extreme slope. Two orientations
  leave room for only two consecutive weak blocks. At one slope
  the positions of corresponding ones differ by at most two.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_proof

[[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_index|..]]

***

The proof of [[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_index|L16209]]
uses Subbarao's [[../library/subbarao_2026_collatz_companion/theorem_5_3|height comparison]].
The sole enumeration is the
[[../library/subbarao_2026_collatz_companion/proposition_5_4|signed graph]].
It is reproduced in the [[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/evidence/_index|check]].

## Grid and intercepts

For a word $v$ of length $l$ with $k$ ones, put
$$
 N(v)=\sum_{i:v_i=1} 2^i 3^{\sum_{j>i}v_j},\qquad D(v)=2^l-3^k .
$$
Its affine action is $(3^k x+N(v))/2^l$. The rational return
$N(v)/D(v)$ has odd denominator and starts with the correct
parity, since $N(v)\equiv v_0\bmod 2$. The next site is the
return for the cyclic shift. The denominator cannot increase
under one step, so it is the same at every rotation. It is
prime to six. For any factor with these parameters the entry
difference times $3^k$ is the exit difference times $2^l$.
Distinct forward entries therefore differ by at least $2^l/q$
and distinct exits by at least $3^k/q$. Negation preserves bits
and interchanges the two signed maps.

Let at least two slopes occur on one side of $\lambda=\log_3 2$.
All sites have one nonzero sign. Follow magnitudes forward for
a positive return and backward for a negative one. For one block,
write
$$
 Q=\max(2^l,3^k),\qquad R=\min(2^l,3^k)/Q,\qquad
 \eta=1-R,\qquad c=N(v)/Q .
$$
The update $z\mapsto Rz+c$ contracts. Every factor inside a
block has count within one of length times slope. Its multiplier
in this direction is less than three. Each odd step inserts
$1/2$ forward or $1/3$ backward. Thus even on part of a block
the total added is at most $L$, since $3k/2<l$ on the positive
side. For a lower block the multiplier from the entry never
exceeds one by the floor prefix or ceiling suffix. For an upper
block the multiplier after any insertion to the end is at most
one. Hence $c\le L/3$ for upper blocks.

In every block $c\le L/2$. It remains to check a lower block
with $k>0$. Put $a=l/k$. Its ones have positions
$\lceil ia\rceil$ for $1\le i\le k$, numbered from one.
Forward, the number of letters after the $(k-s)$th one is
$\lfloor sa\rfloor$. Thus
$$
 c=\tfrac12\sum_{s=0}^{k-1}(3/2^a)^s 2^{\{sa\}}
  \le(3k-1)/4 <l/2 .
$$
Use $2^u\le1+u$ for $0\le u\le1$ and the permutation of
$s/k$ by $\{sa\}$. Backward, with $u_i=ia-\lceil ia\rceil+1$,
$$
 c=\sum_{i=1}^k(2^a/3)^i 2^{-u_i}
 \le (2^a/3)(3k-1)/4 \le l/2.
$$
The $u_i$ permute $i/k$. Use $2^{-u}\le1-u/2$ on $[0,1]$
and $2^a\le2a$ on $[1,2]$.

## Repeated factors

Let $Z$ and $M$ be the largest magnitudes at boundaries and at
all sites, respectively. Then
$$
 (\min\eta)Z\le L/2,\qquad M\le3Z+L .
$$
The first inequality uses the block entering $Z$. For all lower
blocks we also have $M\le Z+L$.

When $L\ge3$, the first $L$ sites in a longest block are distinct.
A repetition would give a shorter period and a nonempty proper
prefix equal to a suffix. Their counts differ by one, by
coprimality. At length $r=\lfloor(L-1)/2\rfloor$ the block has
$L-r+1>r+1$ factors counting positions. Their prefix counts are
the differences of floors or ceilings with one common initial
phase. Over one period the phase has at most $r$ internal cuts,
one for each positive length through $r$. At a cut the whole
vector agrees with its right limit for floors or left limit
for ceilings, taking the phase interval $[0,1)$ or $(0,1]$.
Two equal factors therefore start at different sites. The grid
and the common sign give
$$
                         2^r<qM.
$$

## Three blocks

Set $A=\max(1,q/5)$. For $q>1$ take $L\ge8$, since $q\ge5$
suffices for all three constants through $L=7$. For $q=1$
take $L\ge2$, as two singleton slopes cannot occur on one side.
Call a block weak if $\eta<1/(AL+1)$. Then
$$
 R^L>(1+1/L)^{-L}>1/3 .
$$
If a slope on the same side were closer to $\lambda$, we would
have $1/3<R_1^{l_2}<R_2^{l_1}<1$. The ratio is a positive power
of three, a contradiction. Thus weak blocks, if present, have
one extreme slope.

At a weak block $Q/q>L$. For $q=1$ use $Q\eta\ge1$.
Otherwise $\eta<1/9$. The solutions of $|2^l-3^k|=1$ have
$Q\le9$. Indeed for $l\ge3$ the congruence modulo eight forces
$3^k-1=2^l$ with $k$ even. Factoring the difference of squares
gives consecutive powers of two differing by two, hence $2,4$.
For $l=1,2$ check directly. Thus for the weak block with $q>1$,
$Q\eta\ge5$ by coprimality to six, giving $Q/q>L$.

Each weak block changes magnitude by at most
$\max(c,\eta Z)\le L/2$, since its $\eta$ is minimal.
Three consecutive weak blocks would include two equal words.
Their entry magnitudes are at most $L$ apart. The grid
requires separation $Q/q>L$ if they differ. Equality makes
one or two weak blocks a period, forcing the extreme slope to
equal the mean. This contradicts the presence of another slope.
The same argument excludes two adjacent identical weak blocks.

Read back from $Z$ through the first block that is not weak.
Of at most three blocks, at least one is upper if there are
three. This gives
$$
 Z\le (1-1/(AL+1))Z+\tfrac43 L,\qquad M\le4AL^2+5L.
$$
For $q>1$, $qL\ge40$ gives $M<qL^2$. With one orientation
two blocks suffice. For lower blocks,
$M\le L(AL+1)+L\le qL^2/4$. For upper blocks,
$M\le2L(AL+1)+L\le qL^2/2$. Combining with the repeated
factors proves the asserted inequalities.

For $q=1$, $2^r<4L^2+5L$ fails at $25,26$, and the ratio
increases in steps of two. Thus $L\le24$ and $M\le2424$.
For each $|x|\le9464$ other than $0,-1,1,-5,-17$, iterate
the signed map at most 59 times and check that the magnitude
drops below $|x|$ or exceeds 9464. A least magnitude on our
cycle must be among the five exceptions.

Constant cycles use one slope. On the alternating cycle through
$1$ any slope above $1/2$ would give $11$, since a lower block
starts with zero and an upper block ends with zero. The mean
forces equality. On the cycle through $-5$ a slope strictly
between $\lambda$ and $2/3$ gives a prefix or suffix $010$,
absent from the repetition of $110$. The mean again forces
equality. The last cycle has word $11110111000$ with mean
$7/11>\lambda$. No block above $\lambda$ has $00$. The middle
zero of the three would require a singleton zero, impossible.
This proves the mixed-slope case.

## Corresponding ones

Suppose $m$ blocks have common slope $k/l$, with $k>0$, on
an integer return. On a positive cycle each odd step multiplies
the magnitude by at most two, so $1\le2^{m(2k-l)}$. On a
negative one $k/l>\lambda$. In either case $1\le a=l/k\le2$.
The $j$th one has zero-based offset $\lceil ja\rceil-1$ or
$\lfloor(j-1)a\rfloor$. These differ by at most two.

At the $mk$ odd magnitudes write $2^{e_i}y_{i+1}=3y_i+\sigma$
with the common sign $\sigma$. Let
$$
 h_i=l-\sum_{j=0}^{k-1}e_{i+j},\qquad B_i=y_{i+k}-2^{h_i}y_i .
$$
The first difference is the offset of a one minus that of
the corresponding one in the next block. Thus $|h_i|\le2$
and $\sum_i h_i=0$. The ratios $y_{i+k}/(2^{h_i}y_i)$ have
product one. Unless some $B_i=0$, choose
$\sigma B_i>0>\sigma B_{i+1}$. But
$$
 2^{e_{i+k}}B_{i+1}=3B_i+\sigma(1-2^{h_i}),\qquad
 0<3\sigma B_i<2^{h_i}-1 .
$$
Then $h_i>0$, so $B_i$ is integral and $h_i\ge3$, a contradiction.
At a zero, oddness forces $h_i=0$ and the same site recurs
after $l$ steps. The product repeats the first block.

For $0<k<l$ all rotations of a block have prefix counts
$\lfloor ik/l+b/l\rfloor$, with the phase $b$ running through
$0,\ldots,l-1$. This follows by starting at each offset of a
lower block, since $k$ is invertible modulo $l$. The upper
block is the last phase. Phases zero and one differ in one
interior prefix count, interchanging $01$ and $10$. The
numerators $N$ differ by $2^u3^v$ up to sign, where $u$ is
the starting position of that pair and $v$ counts later ones.
Thus integrality forces $|D|=1$. The consecutive powers
calculation above leaves the blocks $01,10,011,110$.
The singleton blocks give $0,1$, and direct iteration proves
the converse.
