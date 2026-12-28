---
name: research/models_computation/relaxed_paths/word_substitutions
title: "Replacing parts of an ordinary word"
desc: |
  A surplus of odd over even departures before the last zero
  gives exponentially many legal words with the same counts and
  affine map. The estimate allows a cutoff on changes.
tags: []
sources: []
created: 2026-12-27T00:03:00Z
updated: 2026-12-27T00:03:00Z
---

# Replacing parts of an ordinary word

***

This is the combinatorial part of the
[[research/models_computation/relaxed_paths/matching_words|matching-word test]].
For a binary word of length $n$, replace $0$ by $D$ and $1$
by $UD$. Read the operations from left to right. Let $M_n$
be the number of words with the same numbers of the two
letters and the same affine map. Write $J_m$ for the number
of ones through the last zero, and $m$ for the length through
that zero. If there is none put $m=J_m=0$. Then
$$
                \log_2 M_n\ \ge\ (2J_m-m-8)/6.                \tag{1}
$$
Only the prefix ending in zero is used. This is essential.
A string of ones alone is realized by the minus map at one
and has a unique match by the product at that point.

## Interchangeable words

For $U(z)=3z+\sigma$ and $D(z)=z/2$, a word with $a$ upward
steps and $d$ halvings has affine map
$$
 \frac{3^a z+\sigma C}{2^d},\qquad
 C=\sum_{j=1}^a 3^{a-j}2^{f_j},\qquad 0\le f_1\le\cdots\le f_a\le d.
$$
Here $f_j$ counts the halvings before the $j$th upward step.
The list and $d$ determine the word. For the ordinary word
the list consists of the one positions numbered from zero.
Any nondecreasing list with the same counts and $C$ works
on every integer realizing the original word. Indeed the
endpoint is integral, and a reduced even denominator would
persist under both operations. For $\sigma=\pm1$ positive
integers stay positive.

Write the prefix through $m$ as successive blocks $1^r0$,
allowing $r=0$. The following replacements retain all three
data. In a pattern beginning with $b$, either bit is allowed.
The lists shown are for $b=0$. Prepend a zero to both lists
when $b=1$.

* For $b0\,1^r0$, $r\ge3$, replace $(2,\ldots,r+1)$ by the
  concatenation of
  $$
     (3j,3j)_{0\le j<k},\qquad (3k+2,\ldots,r+1),\qquad
     k\text{ copies of }r+3
  $$
  for $1\le k\le\lfloor r/3\rfloor$. The middle range can be
  empty. Before prepending, the three contributions to $C/4$ are
  $3^r-3^{r-2k}2^{3k}$, $3^{r-2k}2^{3k}-3^k2^r$, and
  $2^r(3^k-1)$. The sum is $3^r-2^r$, as required.
* For a block with $r=2$ use the following three identities.
  The last column gives $C$ before prepending.

| Pattern | Ordinary list | Replacement | $C$ |
| --- | --- | --- | ---: |
| $b110110$ | $1,2,4,5$ | $0,0,1,7$ | 170 |
| $b01010110$ | $2,4,6,7$ | $0,0,3,9$ | 572 |
| $b11010110$ | $1,2,4,6,7$ | $0,0,1,5,9$ | 734 |

Long blocks admit replacements using no preceding bits.
Split the ones into singletons and groups of ten. Leave a
singleton ordinary. In a group of ten use ten halvings and
either of the lists
$$
               (0,0,0,1,1,1,5),\qquad (0,0,0,1,2,2,3).
$$
Each has $C=1163=3^7-2^{10}$. For the minus map each fixes
one. After the final halving of the block restore the missing
three upward steps per group of ten. Indeed on input one for
the minus map this formal halving gives $1/2$, which every
restored step fixes. Equality of slopes and of values at one
proves the affine identity. The same $C$ then works for the plus
map. The argument at $1/2$ establishes an identity only.

The three pieces are distinguished at the second or sixth
raw letter. Thus the number $B_r$ of these choices, including
no change, satisfies
$$
      B_0=\cdots=B_9=1,\qquad B_r=B_{r-1}+2B_{r-10}\quad(r\ge10).
$$

## Counting disjoint replacements

Mark intervals ending at the ends of blocks. Each mark earns
a credit $e$ toward the excess $2J_m-m$. In the following
rules the length of a run is its number $r$ of ones, which
may be zero.

1. At $r\ge11$ mark the block alone, using the $B_r-1$
   alternatives and $e=r-1$. Use the same rule for $r=10$
   with fewer than two preceding bits, with $e=7$.
2. For $3\le r\le10$ with two preceding bits, include those
   bits in the mark. Use the $\lfloor r/3\rfloor$ choices
   from the first identity. At ten add both groups of ten
   with the preceding bits left ordinary. Put $e=r-1$, or
   $e=r-2$ immediately after an empty run.
3. At $r=2$ use the table if the required bits are present.
   Look back four bits after at least two ones in the preceding
   run. Look back six bits if that run has length one and the
   run before it is nonempty. In both cases put $e=1$.

In rule 2 after a run of at least three ones, extend the mark
back four bits instead of two if $r=5,8,9,10$. Keep the old
choices, leaving the extra bits ordinary. On $b110\,1^r0$
use also
$
             (0,0,1,6,\ldots,r+3,r+5)
$
and at nine add $(0,0,1,4,4,9,10,11,12,14,14)$. As before
prepend a zero when $b=1$. For $b=0$ the ordinary and first
new offsets are $26\cdot3^r-16\cdot2^r$ by summation, and
the last list gives the same value $503566$ at nine.

Each block contributes $r-1$ to $2J_m-m$. An unmarked two
can spend the negative unit of an empty run immediately
preceding, or separated by a single run of length one.
Those units and the ones used in rule 2 are all distinct.
A missed run of three through nine because of missing
initial bits costs at most eight and leaves enough bits
for every later eligible mark. A ten with fewer than two
preceding bits loses just two units and also leaves enough
bits. Otherwise at most two unpaired twos lack the necessary
bits, since each starts before position six, indexed from
zero. Thus total credit is at least $2J_m-m-8$.

Select pairwise disjoint marks and use one nonordinary choice
on each. The resulting words are distinct. Locate the first
departure from the ordinary letters by counting halvings
before it. It replaces a halving with at least six bits
remaining through the end of the mark, counting the bit of
that halving. No later mark reaches that far back into the
block. Indeed any six-bit extension includes a whole intervening
block $10$. The first departure thus identifies the selected
mark. Its raw length is fixed, so one can read off the choice.
The new four-bit choices in rule 2 depart earlier than the old
ones. Continue on the unused suffix.

## The count by induction

Order marks by their ends. Write $A_i$ for the number of
selections through mark $i$, $E_i$ for the sum of the credits
of all marks through $i$, and set $A_{-1}=A_0=1$, $E_0=0$.
With $c$ alternatives at the new mark and $j$ the last earlier
mark disjoint from it, or zero if none, we have
$
                         A_i=A_{i-1}+cA_j.
$
For $(X,Y)=(A_i,A_{i-1})2^{-E_i/6}$ we maintain
$
    X+qY\ge L_q,\qquad
    (q,L_q)=(0,1),(2,2),(3,9/4),(5,17/6).                     \tag{2}
$
These inequalities hold at zero. Here are the inductive checks.

* In rule 2 at most one earlier mark overlaps. The new pair
  is at least $(X+cY,X)/2^{e/6}$ in both coordinates, with
  $X,Y$ now the old pair. Except just after a run of length
  one or two it suffices to consider
  $
           (e,c)=(3,1),(6,2),(7,3),(8,5),(9,6).
  $
  For $q=0$ the old bounds give $3/2,2,9/4,17/6,17/6$ on
  $X+cY$, respectively. For $q=2,3,5$ use
  $(1+q)X+cY\ge1+q+c/2$, by (2) at zero and two since
  $c\le2(1+q)$. These bounds are at least $2^{e/6}L_q$.
  After a one or two, the disjoint term $A_j2^{-E_{i-1}/6}$
  is at least $2^{-1/6}>7/8$, since the overlap costs at most
  one unit. Use $1+q+7c/8$ on the additional rows
  $(4,1),(7,2),(8,3),(9,5)$.
* Rule 1 gives $(B_r+q)X/2^{e/6}$ on the left. The values
  $B_{10},\ldots,B_{19}=3,5,7,9,11,13,15,17,19,21$ suffice
  at these lengths with the stated credits. For $r=20,\ldots,29$
  the values $27,37,51,69,91,117,147,181,219,261$ give
  $B_r\ge(17/6)2^{(r-1)/6}$. This propagates by the recurrence
  since $2^{-1/6}+2\cdot 2^{-10/6}>1$.
* In rule 3 only $q=0$ needs checking, since
  $1+q\ge2^{1/6}L_q$ at the others. At most two earlier marks
  overlap and, if two do, the nearer one has credit one.
  Indeed at most four bits reach into earlier marked blocks.
  For total overlapping credit $s\le18$ use
  $1+2^{-18/6}\ge2^{1/6}$. Otherwise the earliest overlap
  has credit $e\ge18$ and $B_{e+1}\ge2^{(e+2)/6}$ covers
  the at most two later units, including the current one.

All finite comparisons follow by taking sixth powers.
The first inequality in (2) now yields (1) by keeping
the trailing ones ordinary.

The loss eight is necessary. For $1^9 0$ evaluate a formal
match at one in the minus map. Its endpoint is $1/2$. The
first illegal halving must be the last halving, since later
halvings would increase the exponent of two in the reduced
denominator. It must be from one, since $1/2$ is fixed by
$U$ and is its only preimage of itself. Thus the first nine
halvings complete returns to one. By the
[[research/models_computation/relaxed_paths/matching_words|minimum halving count for a nonelementary return]]
they are elementary and exhaust the upward count. The word
is unique and its excess is eight.

## A lower cutoff on changes

Fix a positive lift for either sign. Let $W(X)$ count ordinary
shortcut departures at most $X$ through the given word.
Requiring every change to occur at an input at least $Y\ge9$
loses at most $O(W(2^{15}Y))$ in the bound (1).

Discard any mark of type 2 or 3 whose start is below $2^{15}Y$.
Every such interval uses at most 15 halvings, and each upward
step increases a positive input. In type 1 take ordinary
singletons until the first start at least $Y$, or until the
ones run out. Each subsequent singleton or group of ten stays
above the cutoff. For plus this follows from the nonnegative
offsets and the prefix slopes, all at least one. For minus,
at each prefix the value from $z$ is $w+\mu(z-1)$ where $w$
is the value from one and $\mu$ the prefix slope. The two lists
give $w\ge1$ and $\mu\ge1$ throughout. A group of ten finishes
at $1+(3^7/2^{10})(z-1)\ge2z$ when $z\ge9$, and for plus its
final value is larger still. Hence if any group of ten was
used, the final halving leaves the restored steps above cutoff.

Reducing the options at one mark from $c$ to $c'$ loses a
factor at most $(1+c)/(1+c')$. Every selection compatible with
this mark also occurs among the selections omitting it. A
discarded short mark thus costs at most seven, and delaying
$k$ singletons costs at most $3^k$ by the recurrence for $B_r$.
Each delayed singleton belongs to a different position of the
original word. At most a bounded number of short intervals start
at any bit, since their lengths are bounded. This proves the loss.

## Scope

This is a research argument. The substitution identities are
independent of the offset. The cutoff proof uses that the two
signed upward steps increase every positive integer. The
estimate gives a lower bound on the multiplicity of a given
word. It imposes no upper bound at a fixed positive start.
