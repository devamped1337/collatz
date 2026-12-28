---
name: theory/g2_divergence/L15359_stopped_hankel_windows/_proof
desc: |
  Shift a stopped row up to the last required legal date. Invert
  a padded triangular matrix to count the full windows. Use terminal
  rows to reduce the finite comparisons to short lists of starts.
tags: []
sources: []
created: 2026-12-26T05:32:42Z
updated: 2026-12-26T05:32:42Z
---

# theory/g2_divergence/L15359_stopped_hankel_windows/_proof

***

For [[theory/g2_divergence/L15359_stopped_hankel_windows/_index|L15359]]
we use elementary linear algebra over $\mathbb F_2$ and the
[finite enumeration](evidence/_index.md). Write $x_i=f^i(x)$,
$e_i=x_i\bmod b$ and use the readout $v_x$ of the statement.

## Digits and orders

A lift of $x$ to $x+q b^i$ leaves the first $i$ digits unchanged
and adds $q(b+1)^i$ to $x_i$. Indeed, at each earlier date the
difference is divisible by $b$ and the map multiplies it by
$(b+1)/b$. As $q$ ranges from zero through $b-1$, each possible
next digit occurs once. Thus words of length $k$ correspond
bijectively to residues modulo $b^k$.

For every date $t$ prescribe legal digits before $t$ and digit
$b-1$ at $t$. Take a representative $x\ge2$. Its last one occurs
exactly at $t$. Taking one such row for each $t=n,\ldots,n+m-1$
gives a triangular minor with diagonal ones. Hence the order is
finite. It equals the maximum order of vanishing at zero of a
nonzero linear combination of the column series
$G_{n+i}(X)=\sum_{s\ge0}v_{s+2}(n+i)X^s$, $0\le i<m$.
Indeed a vector of coefficients annihilating the rows before
$a_m(n)$ exists, and no nonzero vector also annihilates that row.

To see the identification with the operator in
[[research/kills_and_linear_floor/open_leads|Lead 2]], put
$t=1+u$ and let $\Lambda$ extract coefficients of
$u^{bj+b-2}$ as coefficients of $u^j$. Write
$UF=t\Lambda(F(t^{b+1}-1))$ and $\ell(F)=[u^{b-3}]F$.
For $(b+1)s=bQ+r$, $0\le r<b$, the substituted power is
$(1+u^b)^Q(1+u)^r$. Its section vanishes unless $r=b-2$ or
$b-1$, when it is $t^Q$. These two cases are exactly legality
of $s+2$, and then $Q+1=f(s+2)-2$. Finally $\ell(t^s)=1$ exactly
when $s\bmod b$ is $b-3$ or $b-1$, by expanding $t^s$ as a
product of $1+u^{2^j}$ over its exponent's set bits. Thus
$\ell(U^i(t^s))=v_{s+2}(i)$, including the first illegal digit.

## The shifted minor

If $H$ is invertible its last row contains a one. All dates
strictly before $n+d$ are therefore legal. For each $0\le j\le d$
the restart at $f^j(x)$ omits only legal digits. The row at index
$f^j(x)-2$ in columns $n$ through $n+d$ is precisely row $j$ of
$H$, with zeros after termination. These indices are nondecreasing
and must be distinct by invertibility. This proves (a)'s bound for
ordinary $x\ge2$. The ordering has no counterpart for an arbitrary
$b$-adic seed.

For $b=4,x=164,n=6,d=3$ the four rows in reading order are
$1100,1001,0010,0100$, at indices $162,203,254,318$. They are
independent. Eliminating all rows from zero through 318 gives
$a_1(6)=162$, $a_4(6)=267<324$. For the danger of reading after
termination take $b=8,x=8,n=1,d=5$. The raw six rows encoded
with first bit low are $1,32,16,8,4,2$. The stopped matrix has
rank one. Using the raw matrix would give $a_6(1)\le11$, whereas
the finite calculation below gives $9663$.

## Counting stopped windows

By the digit bijection, after fixing the legal prefix the next
$2d+1$ raw digits are independent uniform digits. Put
$w_i=v_x(n+i)$ in this window. If there is no one or the last
one is at $\ell<d$, the last row is zero. At $\ell=d$, reversing
columns gives a triangular matrix with diagonal ones.

Suppose $\ell=d+k$ with $1\le k\le d$. Given this event the
earlier bits are independent fair bits. Indeed the earlier raw
digits must all be legal, and subject to this the event depends
only on digits from $\ell$ onward. Put $w_i=0$ for $i>\ell$.
Form $A=(w_{i+j})_{0\le i,j\le\ell}$ and let $J$ reverse columns.
The matrix $AJ$ is unit upper triangular Toeplitz, with generating
polynomial $h(z)=1+\sum_{j=1}^\ell w_{\ell-j}z^j$.
The inverse of $AJ$ has diagonals given by
$g=1/h\bmod z^{\ell+1}$ by convolution. Hence $A^{-1}$ has
entries $g_{i+j-\ell}$, with negative indices read as zero.

The leading square $H$ is singular precisely when the trailing
$k$-square of $A^{-1}$ is singular. In fact $A$ must then map
a nonzero vector supported on the first $d+1$ coordinates to
one supported on the last $k$, and applying the inverse reverses
this test. That trailing square uses indices $d+2-k$ through
$d+k$ of $g$, all positive. Taking the reciprocal is a bijection
on the free coefficients, so these $2k-1$ bits are independent
and fair.

For a Hankel square on ordinary independent fair bits the
nonsingularity probability is $1/2$ by induction on its size.
The size-one case is immediate. The same last-one reduction
applies, and each smaller trailing square has probability $1/2$.
The total from $\ell=d$ and $\ell>d$ is
$2^{-d-1}+(1-2^{-d})/2=1/2$. This also proves the conditional
half needed for the stopped window when $\ell>d$.

Put $p=2/b$. Given survival up to window date $j$, let $q_j$
be the probability of a one at or after $j$ within the window.
Then $q_{2d+1}=0$ and $q_j=p+q_{j+1}/b$, since only a legal
zero can postpone the first one. A one at or after date $d$
has probability $p^d q_d$. The cases with a one strictly later
have only half the success probability. Thus
$$
\Pr(\det H=1)=p^d q_d-\tfrac12 p^{d+1}q_{d+1}=p^{d+1}.
$$
This includes $d=0$. A fixed schedule translating both the legal
set and the readout set preserves the counting argument by the
same digit bijection. Restarting a time-dependent schedule at
date zero need not preserve the shifted rows.

## Native enumeration

For $b=8$ list every $2\le x<B_n=2^{2n+7}$ legal for $n$
digits, $0\le n\le48$. Below 16 the program takes both legal
lifts at each date, dropping representatives at least $B_n$.
Once the modulus reaches $B_n$ it can check the sole possible
representative directly. If the word ends first, include all
representatives in range. This also handles $n=0$.

For $16\le n\le48$, set $Q=8^n$. Unrolling
$8x_{i+1}=9x_i-e_i$ gives
$$
x\equiv\sum_{i<n}e_i c_i\pmod Q,\qquad
c_i=[8^i9^{-i-1}]_Q,
$$
with least nonnegative residues. The digit bijection makes this
sufficient as well as necessary. We have $B_n<Q$, so at most
one start per word can qualify.

Set $P=2^{48}$, $U=Q/P$ and $w_i=\lfloor c_i/U\rfloor$.
Both $U$ and $B_n/U=2^{55-n}$ are integers. For
$S=\sum e_i w_i$ the exact unscaled sum is $US+R$ with
$0\le R<nU$. Thus if the reduced start is below $B_n$, for
some integer $j$ we have
$$
1-n\le S-jP < B_n/U.
$$
The program splits the word at $\lfloor n/2\rfloor$ and sorts
the second half sums modulo $P$, keeping every index, including
ties. For a first half sum $r$ take the circular half-open
interval starting at $[1-n-r]_P$ of length $B_n/U+n-1<P$.
Two lower bounds in the sorted list give all matching indices,
adding the list length to the second index on a wrap. Every
pair so obtained is reduced with the original $c_i$ in exact
integers and tested for the specified range. Hence rounding can
only add candidates before the exact test. The first half is
batched in groups of at most $2^{18}$ words. Each half sum is
below $24P$, and all endpoint calculations have magnitude below
$50P<2^{63}$. Array arithmetic is exact.

## Why these lists suffice

For every $t\le48$ the program finds a listed row with digit 7
at $t$. The terminal rows through $t$ span the vectors supported
on columns zero through $t$, even with any later columns present.
Consider a row absent from the union of lists. If its last one in
columns zero through 48 is at $t$, its start was legal before $t$,
so it is at least $B_t$. All the spanning rows precede it since
the bounds increase. Projection onto any column interval within
these 49 columns preserves that dependence. Zero rows do not
affect rank.

Insert the retained rows by increasing index, eliminating at the
leftmost one. Each pivot has zeros before its column. Hence after
projection onto the first $m$ columns starting at $n$ the rank
of a row prefix equals the number of its pivots in that interval,
when elimination starts at $n$. The maximum insertion index of
those $m$ pivots is $a_m(n)$. This gives 990 exact ratios with
$n+m\le44$, with minimum and minimizers as in (c).

For the other 235 pairs put $a=a_m(n)$. The program checks
$2a+1<B_{48}$. Every row below $2a$ has start at most $2a+1$.
If legal for 48 digits it is present. Otherwise its last possible
one is before 48 and the same terminal rows span it even through
the additional columns. The rank below $2a$ in the first $m+5$
columns at $n$ is deficient by at least four in all these cases,
which proves doubling.

Finally the first listed start at depth 48 and the first nonzero
row there give the two different minima of (c). At every depth
the search checks $2a_1(n)+1<B_n$. Earlier death forces a zero
window, so filtering the list by the two cutoffs and eliminating
each square gives all 63 legal pairs and the stated histogram.
The upper cutoff gives $f^5(x)\le (9/8)^5x\le 2a_1(n)+1$.
No lower cutoff follows just from invertibility.
