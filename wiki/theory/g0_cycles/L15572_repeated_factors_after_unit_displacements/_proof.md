---
name: theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/_proof
desc: |
  A list of k gaps sees k+1 possible displacements. Count
  their incidences or bound the mean cost of their patterns.
  Repeated lists agree on a long binary factor even when the
  initial block has large discrepancy.
tags: []
sources: []
created: 2026-12-26T19:40:52Z
updated: 2026-12-26T19:40:52Z
---

# theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/_proof

***

Use the notation of
[[theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/_index|L15572]].
All logs are binary. Put $A_j^0=\lceil js\rceil$ and
$g_j^0=A_{j+1}^0-A_j^0$.

## 1. The denominator and the two ends of a factor

The binary word is primitive. A nonidentity translation of
its positions preserving the ones would rotate the cyclically
ordered ones by a nonzero offset and preserve the gap list.
Use [[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_index|L14703(2) on this binary word]].
Its reduced weight is $u$. Its discrepancy is the maximum of
$A_{i+j}-A_i-js$ over all cyclic intervals, extending
$A_{i+p}=A_i+S$. This equals the span of the periodic list
$A_i-is$. The values through $B$ include zero and all remaining
values lie in $[0,2)$, so the span is at most $W+2$.

A list of $k$ gaps at $i$ specifies the binary factor starting
at $A_i$ up to but excluding $A_{i+k}$. Its length is
$$
 A_{i+k}-A_i=A_{i+k}^0-A_i^0+
           \mathbf 1_E(i+k)-\mathbf 1_E(i)
           \ge\lfloor ks\rfloor-1 .
$$
Equal lists at different starts therefore give a forward
repeat of at least this length. The combined separation in
L14703 is at least the forward repeat length, since the
backward contribution is nonnegative. Subtracting $W+2$,
$(31/6)\log u$ and $53$ gives (1).

We will also use
$$
                         W\le (s-1)B+1.                           \tag{4}
$$
A downward step of $A_j-js$ costs at most $s-1$. If a maximum
precedes a minimum, sum this bound between them. Otherwise sum
from the maximum to the end and from zero to the minimum,
adding the endpoint difference $A_B-Bs<1$.

## 2. Counting displaced positions

There are at most $k+1$ base lists. Indeed put
$x=\lceil is\rceil-is\in[0,1)$. For $1\le a\le k$ we have
$A_{i+a}^0-A_i^0=\lceil as-x\rceil$. Each of these functions
has at most one jump on $[0,1)$ and takes its right-hand
value there. Their common partition has at most $k+1$ cells.

For a start $i$ in $[B,p-k)$ write
$$
           D_i=\{a:0\le a\le k,\ i+a\in E\},
           \qquad j_i=|D_i|.
$$
The base list and $D_i$ specify the actual list, including
its first and last gaps. Each displaced position belongs
to at most $k+1$ windows. Consequently
$$
                        \sum_i j_i\le(k+1)|E|.                      \tag{5}
$$
If no list repeats, at most $(k+1)\binom{k+1}{j}$ starts
have $j_i=j$. Then
$$
 (r+1)N-(k+1)|E|
 \le\sum_i(r+1-j_i)
 \le\sum_{i:j_i\le r}(r+1-j_i)
 \le(k+1)\sum_{j=0}^r (r+1-j)\binom{k+1}{j}.
$$
This proves (a).

## 3. Logarithmic block

Take $k=\lfloor7L\rfloor$ and $d=1/50$. Here
$N=p-O(L)$ and $1\le k<p-B$ eventually. Assign a subset
of $j$ offsets the weight $d^j(1-d)^{k+1-j}$. Summing over
all subsets gives one. If no list repeats, the sum of the
weights of the $D_i$ is at most $k+1$, since each base list
can use a given subset only once.

Write $a=(\sum_i j_i)/(N(k+1))$. The geometric mean of
these $N$ weights is therefore at most $(k+1)/N$. Taking
negative logs gives
$$
 \log\frac{N}{k+1}
 \le (k+1)\left(\log\frac1{1-d}+a\log\frac{1-d}{d}\right).
$$
By (5), $a\le dp/N\le d+O(L/p)$. The second logarithm is
positive. With $h(d)=-d\log d-(1-d)\log(1-d)$ the right
side is at most $7Lh(d)+O(1)$. The left side is
$L-O(\log L)$, whereas
$$
               7h(1/50)<1
               \quad\text{by}\quad 50^{350}<2^{50}49^{343}.
$$
This forces a repeat for all sufficiently large $p$.

By (1), (4), $u\le p$ and $s\le8/5$,
$$
 \log Q\ge\left(7s-\frac{97}{10}(s-1)-\frac{31}{6}\right)L-O(1)
         \ge\frac{16}{75}L-O(1),
$$
since the coefficient is decreasing in $s$. This proves (b).

## 4. Translated sets

Now $p=B^2+O(B)$ and $s\to\alpha=\log 3$. At
$k=\lfloor\theta B\rfloor$ for any fixed $\theta>t=1-1/\alpha$,
a repeat gives
$$
        \log Q\ge\big(\theta\alpha-(\alpha-1)+o(1)\big)B
$$
by (1) and (4). In (c1) choose $\theta>t$ so close to $t$
that the applicable strict inequality still holds at $\theta$.

Normalize every nonempty shape by translating its least
element to zero. Write $D=o(B)$ for the maximum diameter,
taking $D=0$ for an empty family. Count the translates that
meet $[i,i+k]$. Each translate with least element $a$ meets
only windows with $a-k\le i\le a+D$. If $N_j$ counts starts
meeting exactly $j$ translates, then
$$
  2N_0+N_1\ge 2N-\sum_{j\ge0}jN_j
            \ge 2N-(k+D+1)\mu B.
$$
Without a repeat $N_0\le k+1$. A window meeting one translate
is determined by its base list, the shape and the relative
offset $a-i\in[-D,k]$, even if the translate meets a boundary.
Thus $N_1\le F(k+1)(k+D+1)$. Dividing these bounds by $B^2$
would give $2-\mu\theta\le F\theta^2+o(1)$, a contradiction.

For one shape,
$3^{6956}<2^{11025}$ gives $t<1-6956/11025$. Hence
$$
         2/t-t>226544489/44860725>5.04995 .
$$

Now suppose each translate ends at some $j$ with $j+1\notin E$.
Then $g_j=g_j^0-1>0$ forces $g_j^0=2$. For a translate meeting
$[i,i+k]$ its end lies in $[i,i+k+D]$. Of the first $k$ possible
ends at most
$$
              A^0_{i+k}-A^0_i-k\le(s-1)k+1
$$
have base gap two. The base list specifies exactly which ones
they are. Allow every remaining end, including $i+k$. The shape
and relative end again specify the translate. Thus without a
repeat we now have
$$
                N_1\le F(k+1)((s-1)k+D+2).
$$
This would give $2-\mu\theta\le F(\alpha-1)\theta^2+o(1)$,
also a contradiction. At $v=4069/11025>t$ we have
$2-5.2v>(11025/6956-1)v^2$, which proves the stated allowance.

## 5. One residue class

For (c2) take $\theta=37/100$. We have $\theta>t$ since
$3^{63}<2^{100}$. Write $M=\lfloor B/m\rfloor$. Since the
shape has diameter $D=o(B)$, eventually $D+1<M$ and all
translates are separated. Their ends lie in one class modulo
$M$. For a window starting at $i$, choose the class of the
relative ends and then a subset of its offsets in $[0,k+D]$.
This specifies the displacements in the window, even if a
translate has holes. Write $k+D+1=qM+r$ with $0\le r<M$.
There are $q+1$ offsets in each of $r$ classes and $q$ in
each remaining class. Counting all subsets over classes and
base lists gives at most
$$
       (k+1)\big(r2^{q+1}+(M-r)2^q\big)=(k+1)2^q(M+r)
$$
lists. This overcounts whenever positivity restricts the subset.

For each $1\le m\le14$, write $37m=100b+e$ with $0<e<100$.
Then $q=b$ eventually and $r/M\to e/100$. On dividing the
list count by $p$, its upper bound tends to
$$
               \frac{37\cdot2^b(100+e)}{10000m}
                        \le\frac{4366}{4375}<1 .
$$
For clarity, grouping by $b=0,1,2,3,4,5$, the largest
fractions in the respective groups are
$$
 \frac{5069}{10000},\quad\frac{1369}{5000},\quad
 \frac{1813}{5000},\quad\frac{629}{1250},\quad
 \frac{6697}{8125},\quad\frac{4366}{4375}.
$$
These follow by substitution for the fourteen integers.

For $m=15,16$, each class has at most six offsets eventually,
since $(k+D+1)/M\to\theta m<6$ for each fixed $m$. For a given
base list let $a_c$ count the eligible offsets in class $c$,
again allowing all offsets from $k$ through $k+D$. By Section 4,
$\sum_c a_c\le(s-1)k+D+2$. Convexity gives
$2^a\le1+(63/6)a$ on $[0,6]$. The total number of lists
divided by $p$ is therefore at most
$$
 \frac{k+1}{p}\left(M+\frac{63}6((s-1)k+D+2)\right)
 \le\frac{\theta}{15}+\frac{63}6\cdot\frac35\theta^2+o(1),
$$
whose constant term is below one. The estimates are uniform
over the finite set of $m$. Since $N/p\to1$, a repeat follows.
This proves (c2).

## 6. Realizing the counts

Use $2B-A_B^0$ ones followed by $A_B^0-B$ twos as the first
$B$ gaps. Both numbers grow linearly with $B$. For separated
intervals of displaced indices in $[B+1,p-2]$, an interval
$[a,j]$ increases the gap at $a-1$ by one and decreases the
one at $j$ by one. Positivity is equivalent to $g_j^0=2$ at
all these ends. The base ones are isolated since $s>3/2$
eventually and every two consecutive base gaps sum to at least
three. Between two decreased gaps is an increased gap. Thus
every exterior run of ones has length at most three. The initial
long run is unique even if it extends across the cyclic seam.
This forces primitivity.

For a maximum interval length $\ell=o(B)$, the range
$[B+\ell,p-2]$ offers $S-p-O(B)$ eligible ends, as the full
base list has $S-p$ twos. Keep ends at distance at least
$\ell+1$. Each choice removes at most $2\ell+1$ possibilities,
so any fixed multiple of $B$ choices costs $o(p)$ candidates.
This realizes the equal-length count in (c1). For $0\le J<B$
take $J$ singletons. For $J\ge B$ write $J=bB+r$ with
$0\le r<B$. Take $r$ intervals of length $b+1$ and $B-r$
of length $b$. The maximum length is $o(B)$ and (c1) applies
with $F=2,\mu=1$ since $t<37/100$.

For a common length $\ell$ and modulus $M$ of Section 5,
average the eligible ends over the $M$ residue classes.
Their mean is $((\alpha-1)m+o(1))B$. Since $M>\ell$ eventually,
every subset in one class gives separated intervals, with the
starts also in a single class. This proves (d).

## 7. How many displacements can meet every window?

The following finite comparison describes a limitation of
counting only windows with few displacements. Write
$E=\{e_1<\cdots<e_J\}$ and fix an integer $h\ge1$. Every
$[i,i+k]$ with $B\le i<p-k$ contains at least $h$ points
of $E$ if and only if $J\ge h$ and
$$
 e_h\le B+k,\qquad e_{J-h+1}\ge p-1-k,\qquad
 e_{j+h}-e_j\le k+1\quad(1\le j\le J-h).
$$
The first and last windows force the end bounds. A larger
spacing leaves the window beginning at $e_j+1$ deficient.
Conversely, a first deficient window must begin just after
losing some $e_j$. It either violates the spacing bound or
there are fewer than $h$ points left even for the last window.

Summing the spacing bounds subtracts the sum of the first $h$
points from that of the last $h$. By distinctness and the end
bounds this gives
$$
                 (J-h)(k+1)\ge h(p-B-2k+h-2).
$$
For fixed $h$ and $k=\lfloor\theta B\rfloor$ in (c) this requires
$J\ge(h/\theta-o(1))B$. Meeting this coverage condition does
not preclude a repeat.
