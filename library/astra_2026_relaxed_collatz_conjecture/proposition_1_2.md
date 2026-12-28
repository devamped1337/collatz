---
name: astra_2026_relaxed_collatz_conjecture/proposition_1_2
title: "A sufficient interval for prescribed counts"
desc: |
  A strip in the ratio of the two multipliers and the
  normalized offset guarantees a relaxed path with the given
  numbers of upward steps and halvings.
tags: []
sources: []
created: 2026-12-26T23:04:24Z
updated: 2026-12-26T23:04:24Z
---

# A sufficient interval for prescribed counts

[[astra_2026_relaxed_collatz_conjecture/_index|Source digest]]

***

**Read status: proof partially verified.**

## Statement

Use the [[astra_2026_relaxed_collatz_conjecture/_index|unshortened operations]]
of the paper. Let $x,y$ be positive integers with $3\nmid y$.
For $a\ge2,b\ge0$ integers put
$$
 r=2^b/3^a,\qquad d=ry-x-1/2,\qquad \rho=133/200 .
$$
In the [interval data](https://github.com/Leeham06972452/relaxed-collatz-conjecture/blob/a6790f95a53b4ff213d022bc57b35788e68a719a/windows.txt)
use row $x\bmod128$. After its index take consecutive pairs
$l,h$ as closed intervals $[l/200,h/200]$. Write $W_x$ for
their union. Each of the 128 rows contains an interval of length at least
$17/200$ and lies in $[11/200,240/200]$, by inspection of the
endpoints. Proposition 1.2 on p. 1 states that
$$
    r\ge\rho,\quad d\in W_x
    \quad\Longrightarrow\quad
    x\text{ reaches }y\text{ with exactly }a\text{ upward
    steps and }b\text{ halvings}.
$$
In general one must allow an upward step at an even input.
For example, $8$ reaches $10$ by $DUUDD$, with $a=2$, $b=3$,
and $d=7/18$ in row eight. Its ordinary path misses $10$.

## Argument in the source

A word with $i$ upward steps and $k$ halvings acts as
$(3^i z+c)/2^k$. Its possible offsets are
$$
           c=\sum_{\nu=1}^i 3^{i-\nu}2^{f_\nu},
   \qquad 0\le f_1\le\cdots\le f_i\le k
$$
for integral $f_\nu$. The positions count previous halvings.
An illegal halving would leave a dyadic denominator which no
later step could remove. This proves the endpoint test (1),
p. 2.

Double $y$ and remove a final halving as long as $r\ge2\rho$.
This keeps $d$ fixed and brings $r$ into $[\rho,2\rho)$.
For a prefix $(i,k,c)$ and a suffix $(j,v,e)$ in the same
notation, remove the two words. The new data are
$$
 \begin{aligned}
 X&=(3^i x+c)/2^k,&Y&=(2^v y-e)/3^j,\\
 r'&=r3^{i+j}/2^{k+v},&
 d'&=\frac{3^i}{2^k}
     \left(d-\frac{c+2^k/2}{3^i}+\frac12-\frac{re}{2^v}\right).
 \end{aligned}
$$
Require integral $X,Y$, $3\nmid Y$, $r'\ge\rho$, and $d'\in W_X$.
Then $Y>0$. Lemma 2.2 on p. 2 supplies such a pair with
$1\le i+j\le15$ and $k+v\le24$. For $a\ge17$ there remain
at least two upward steps and a nonnegative number of halvings
by $r'\ge\rho$. For $2\le a\le16$ the paper either leaves at
least two upward steps or supplies an offset in Table 1.
Induction on $a$ finishes the proof.

## Separate check of the sufficient condition

The two files of data at the cited revision specify intervals
and [pairs of words](https://github.com/Leeham06972452/relaxed-collatz-conjecture/blob/a6790f95a53b4ff213d022bc57b35788e68a719a/cuts.txt.gz).
The following checks were computed independently of the
programs in the source. Two runs of the separate computation
gave the same counts. They verify the input needed for
the induction and use a different base case. The programs
in the paper were not run and the separate numerical program
is not part of this collection.

* For each of the 71,958 records, check the two offsets by
  stripping the first $u$ upward steps and one halving.
  The required form is $c=(3^i-3^{i-u})/2+2c'$ with $c'$
  an offset for $(i-u,k-1)$. Try all $0\le u\le i$ and use
  $(3^i-1)/2$ at $k=0$. Check the bounds on $i+j,k+v$
  and integrality on the specified binary and ternary
  classes. The binary precision is at least $k$. For $j>0$
  the ternary precision is at least $j+1$, so it also tests
  $3\nmid Y$. For $j=0$ a doubling preserves the unit condition.
* Intersect the rows for all compatible residues of $X$.
  Keep each common cell of length $1/200$ with both endpoints.
  Omitting isolated common points can only reduce the cover.
  On each retained interval, the two inequalities for $d'$
  give a closed strip with affine boundaries in $r$.
  Start each of the eight input classes modulo eight with
  all unit targets. Accumulate strips from the current and
  coarser classes. Check that their union covers every
  compatible interval of $d$ throughout $[\rho,2\rho)$.
  To do so take a chain from its lower to its upper end,
  extending the covered interval by increasing lower boundary
  immediately to the right of the current $r$, ordering ties
  by slope. Each joining
  overlap persists up to the crossing of its two boundaries.
  The last upper boundary cannot decrease. Move to the first
  possible loss of an overlap, then rebuild the chain.
  All comparisons are rational. Closed strips include each
  crossing point.
* On failure of that test refine the input or target class
  by one digit. At binary and ternary precisions $s,t$ choose
  the binary digit if $s<10$ and either $t=7$ or $2s\le3t+1$.
  Otherwise choose a ternary digit, excluding zero in the units
  place. The check completed at 8,510 leaves in 14,736 nodes
  with $s\le10,t\le7$. These are the counts for this traversal,
  which tests whole intervals at each node.
* For each $2\le a\le16$ there is one normalized $b$. Form
  the offset sets directly, adding one summand at a time in
  order of increasing $\nu$ and allowing repeated $f_\nu$.
  At index $f$ store all partial sums with last exponent at
  most $f$. Positivity permits discarding sums above the
  largest required offset. In row $u$, for each $[l/200,h/200]$,
  test all integers $c$ with
  $$
     (100+l)3^a\le200c\le(100+h)3^a,\qquad
     c\equiv-3^a u\pmod{2^{\min(7,b)}},\qquad 3\nmid c .
  $$
  All 21,671,439 combinations passed. The wanted offset
  $2^b y-3^a x$ necessarily occurs in this test.

This checks the reduction with direct enumeration at the
small exponents. It does not check the exact residual list
in Table 1, the traversal statistics in §3, or any formal
proof. The [[../wiki/research/models_computation/relaxed_paths/high_departures|height and cost bounds]]
use this criterion. The [[../wiki/research/models_computation/relaxed_paths/prescribed_counts|lower bound on extra moves]]
uses its specific interval on the class two modulo eight.
