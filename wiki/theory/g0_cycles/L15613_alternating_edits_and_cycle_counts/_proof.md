---
name: theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_proof
desc: |
  Insertions and deletions give the same affine increments in two
  phases. Local mismatches certify primitivity, edit distance and
  multiplicity.
tags: []
sources: []
created: 2026-12-26T19:33:26Z
updated: 2026-12-26T23:01:27Z
---

# theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_proof

***

We prove
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_index|L15613]].
Use
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]]
for the required coprime factors and
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|L15601]]
for the matching upper estimates. First take the comparison word
$001$.

On rationals with odd denominator use the shortcut map
$x\mapsto x/2$ for even numerator and $x\mapsto(3x+1)/2$ for odd
numerator. Write W for the parity word of a cycle of least period n,
b for its reduced denominator and d for the fewest individual
insertions, deletions or substitutions taking a rotation of W to a
power of $B=001$. Count cycles up to rotation. Use natural
logarithms. Put
$$
\beta=\log2,\qquad C=d\log b/n,\qquad
T_j=\beta(1+\sqrt j)^2,\qquad \xi=\log3-1 .
$$

Fix even $j\ge2$ and $t\ge T_j$. Put $\nu=2$ at equality and $\nu=1$
otherwise. For fixed $0<s<\nu\xi$ and $0<\alpha<1$ write
$H=(\log n)^\alpha$. We seek $H/\log H\le\log d\le H$ and
$|C-t|\le H^{-s}$.

## Construction

Choose coprime positive integers u and v with u even. Let g tend to
infinity, and put
$$
m=guv,\quad n=3m,\quad P=gv,\quad Q=gu.
$$
Use $B^m$ as source, indexing copies from zero. Divide them into
blocks of g copies. Choose
$$
g/8<a<r_1<\dots<r_j<3g/8
$$
with each variable in its own fixed closed subinterval after
division by g. Take disjoint subintervals of positive length in
$(1/8,3/8)$ in the indicated order. All placements are in source
coordinates.

**First schedule.** At copies $a+iP$ for $0\le i<u$, insert a one
before the last one for i even, and delete that last one for i odd.
The first schedule is called active from each such insertion until
the next such deletion.

**Second schedule.** In each of the v blocks beginning at $kQ$ for
$0\le k<v$, group the positions $kQ+r_i$ into successive pairs. The
first schedule has constant status throughout these positions and
the following copies. When active, insert a one before the last one
of the first copy of each pair and delete the last one of the second
copy. When inactive, use the copies *immediately following* the two
specified copies. Delete the first zero of the first and insert a
zero at the start of the second.

All changes are separated by $\gg_j g$ letters. Every pair restores
length and weight, and u is even, so the resulting word W has length
n and weight m. Every partial displacement in length is bounded by
two. The key point is that the second schedule produces the same two
affine increments in either case.

## An exact interaction of two periods

For a letter e define $f_e(x)=(2x-e)/3^e$. For a nonempty word V,
let $f_V$ be the composition of its letters, with the first letter
outermost. Its slope is $2^{|V|}/3^{k(V)}$, where $k(V)$ counts
ones. Its fixed point $x_V$ has odd denominator, as follows by
clearing the powers of three. This denominator divides
$|2^{|V|}-3^{k(V)}|$. The first letter gives the parity of the fixed
point by reduction modulo two, and rotation gives all the other
parities. Thus a primitive word gives a cycle of the same least
period, and the denominator is constant since it cannot increase on
any step of a cycle.

Put $R=8/3$. We have $x_B=4/5$, with successive states $4/5,2/5,1/5$
before the three letters of B.

**Lemma 1.** The construction gives
$$
x_W=\frac45-\frac85\frac{R^a}{1+R^P}
-\frac{16}{15}\frac{\sum_{i=1}^j(-1)^{i-1}R^{r_i}}{1-R^Q}.   \tag{1}
$$
In particular, uniformly in the indicated choices,
$$
\log b=3\beta(P+Q)+O_j(g).   \tag{2}
$$

**Proof.** Read the source and output together. At any cut, evaluate
the inverse map of the output prefix at the baseline state of the
source cut. A matched letter changes nothing, since $f_e$ takes the
next baseline state to the current one. An insertion at state x adds
$f_e(x)-x$ multiplied by the slope of the output prefix. A deletion
adds the next state minus the current state, with the same
multiplier.

Write the output slope as the source prefix slope times a factor
$\lambda$. At an inserted one, $\lambda$ is multiplied by $2/3$, and
at a deleted one by $3/2$. At an inserted or deleted zero the
multipliers are 2 and $1/2$ respectively. For a change at copy r in
the following table we divide the increment by $R^r$. In the last
two rows the zero is at the start of the next copy, so the source
slope divided by $R^r$ is R. Before the last one of copy r the
corresponding slope is 4.
$$
\begin{array}{l|c|c|r}
\text{action} &\lambda\ \text{before}&
\text{increment divided by }R^r & \lambda\ \text{after}\\ \hline
\text{first, insert one}&1&4(-2/5)=-8/5&2/3\\
\text{first, delete one}&2/3&4(2/3)(3/5)=8/5&1\\ \hline
\text{active, insert one}&2/3&4(2/3)(-2/5)=-16/15&4/9\\
\text{active, delete one}&4/9&4(4/9)(3/5)=16/15&2/3\\ \hline
\text{inactive, delete zero}&1&R(-2/5)=-16/15&1/2\\
\text{inactive, insert zero}&1/2&R(1/2)(4/5)=16/15&1
\end{array}
$$
For example, $f_1(1/5)-1/5=-2/5$, and a deletion at that place
changes the source state by $4/5-1/5=3/5$. The last four rows
explain the equality of the two responses.

Summing the increments gives $f_W(x_B)-x_B$. As $f_W$ has slope
$R^m$, divide by $1-R^m$ to get $x_W-x_B$. The first schedule
contributes the sum of $(-R^P)^i$ for $0\le i<u$, with common
multiplier $-8R^a/5$. Since u is even its ratio to $1-R^m$ is
$1/(1+R^P)$ before the multiplier. The second uses the sum of
$R^{kQ}$ for $0\le k<v$. This proves (1).

Set $D_1=8^P+3^P$, $D_2=8^Q-3^Q$. The first nonconstant term in (1)
has reduced denominator $b_1$ with $\log b_1=\log D_1+O(1)$, since
$D_1$ is prime to six and $a<P$. In the second term put
$$
M=\sum_i (-1)^{i-1}8^{r_i}3^{r_j-r_i}.
$$
This is nonzero since the terms before clearing denominators pair
into strictly negative differences. Also $|M|\le j8^{r_j}$. As
$r_j<Q$, the second term's denominator $b_2$ satisfies
$\log b_2=\log D_2+O_j(g)$. Indeed after clearing powers of three
the only possible loss from $D_2$ divides $16M$, and the prefactor
adds at most a fixed denominator.

The common part of $D_1,D_2$ divides
$8^{\gcd(2P,Q)}-3^{\gcd(2P,Q)}=8^{2g}-3^{2g}$ by the gcd formula for
differences of coprime powers. For a sum of two reduced fractions
the denominator lies between $b_1 b_2/\gcd(b_1,b_2)^2$ and $b_1b_2$,
by comparing prime valuations. The common factor costs $O(g)$ in the
logarithm and the constant $4/5$ costs $O(1)$. Now
$\log D_1+\log D_2=3\beta(P+Q)+O(1)$, which proves (2).

## Least periods and the number of choices

**Lemma 2.** For fixed j and sufficiently large g all the
constructed words are primitive. They satisfy $d=u+jv+O(1)$ and
yield at least $\gg_j g^{j+1}/n$ distinct cycles at fixed $u,v,g$.

**Proof.** Record
$$
\mathcal D(W)=\{i\bmod n: W_i\ne W_{i-3}\}.
$$
Outside a bounded neighborhood of the output location of each edit,
the word is locally periodic of period three. Every edit produces a
member of $\mathcal D(W)$ in that neighborhood. In fact, on the two
sides of a single insertion or deletion the phases of the repeating
$001$ differ by one. If all comparisons across the edit agreed, two
clean blocks of length three on opposite sides, starting at
congruent indices modulo three, would agree. This contradicts
primitivity of $001$. It suffices to use blocks starting six letters
before and six letters after the output cut at the edit.

Thus the mismatch positions lie within a fixed distance of $3(a+iP)$
or $3(r_i+kQ)$, and each such center is represented. This also uses
the bound of two on the partial displacement. Modulo $3g$ the set
lies in a single arc of length less than half the circle. Any cyclic
period must therefore be divisible by $3g$. Otherwise this arc would
contain a full orbit of a nonzero translation, which consists of two
or more equally spaced points.

Number the blocks of $3g$ output letters from zero. Inside each
block look in the separate neighborhoods of $3a$ and $3r_1$, in
local coordinates. The first has mismatches exactly in blocks
divisible by v, the second exactly in blocks divisible by u. These
neighborhoods are disjoint from all others and stay away from the
ends of the blocks. A period in block units must be divisible by u
and v, hence by $uv$. This proves primitivity. The positions in the
first block also recover $a,r_1,\ldots,r_j$ up to $O_j(1)$ choices,
since the subintervals are separated. There are $\gg_j g^{j+1}$
tuples. Dividing the word count by n bounds the number of distinct
cycles from below.

Take one interval $[i-3,i]$ per edit with $i\in\mathcal D(W)$. These
intervals are disjoint and at most one is split by a rotation cut.
Each intact interval needs an edit at a letter or internal gap,
since an unchanged interval in a power of B would have equal
endpoints. Reversing the edits gives the other bound, so
$u+jv-1\le d\le u+jv$.

## Counting cycles at the target

For u and v comparable and tending to infinity, Lemmas 1 and 2 give
$$
C=G_j(\log(u/v))+O_j(1/v),\qquad
G_j(z)=\beta(1+j+e^z+j e^{-z}),
$$
where the implicit constant may depend on the comparison bounds. The
minimum is $T_j$ at $z_j=\tfrac12\log j$. Choose fixed $z\ge z_j$
with $G_j(z)=t$.

Write $n=6M$ and take $X/2<M\le X$. Put $H_0=(\log X)^\alpha$ and
choose $s/\nu<\sigma<\xi$. Use the factor-pair theorem
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]]
with scale $H_0/2$, width parameter $(\log H_0)/4$, target
$z-\log 2$ and exponent $\sigma$. The lower construction there uses
primes above $\exp((\log\log X)^3-O(1))$ in its transfer to
integers. Thus, apart from $o(X)$ values of M, it supplies odd
coprime $u',v$ with $u'v\mid M$ and
$$
\frac{2H_0}{\log H_0}\le\log u',\log v\le H_0/2,\qquad
|\log(u'/v)-(z-\log 2)|\le (H_0/2)^{-\sigma}.
$$
Use $u=2u'$ and $g=M/(u'v)=n^{1-o(1)}$. Then $m=guv=2M$ and all the
construction hypotheses hold. Since $H/H_0\to1$, the bounds for d
imply the required logarithmic window. The cost error is
$O_{t,j}(H_0^{-\nu\sigma}+1/v)$ by Taylor's theorem, using
$G'_j(z_j)=0$ at the left endpoint. It is $o(H^{-s})$. The lower
count follows from Lemma 2. Dyadic summation proves the relative
density assertion.

For the upper bound choose $t<A<T_{j+1}$. Then
$1+\lfloor(\sqrt{A/\beta}-1)^2\rfloor=j+1$. The state count
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|L15601]]
gives at most $n^{-1+o(1)}(n/D)^{j+1}$ cycles at cost at most A and
$D\le d\le2D$, for $D\to\infty$, $D\ll\sqrt n$. The estimate applies
uniformly in the required range by choosing a worst dyadic interval
along any exceptional sequence. The stated window has $n^{o(1)}$
such intervals with $D=n^{o(1)}$. Summing proves the upper bound.

## Two local patterns suffice

**Extension to two patterns.** Let B be any fixed word whose
periodic extension contains both $00$ and $101$. Write U for its
primitive root, $l=|U|$, $k=k(U)$, $h=k/l$ and
$\beta=\max(\log2,h\log3)$. Define d using powers of B. Then the
count for 001 holds with this $\beta$ for almost every multiple of
$2l$. It holds also when one counts only cycles of odd fraction
exactly h.

**Proof.** Use $U^m$ as source and $n=lm$. Set $R=2^l/3^k$. Choose
an occurrence of $00$ starting in one copy of U, and one of $101$,
allowing either to cross the boundary into the next copy. Write x
and y for the respective baseline states at their starts and S and L
for the slopes of the inverse prefixes from the start of the copy to
those positions. Both patterns occur far from every other selected
edit when used in their assigned copies.

Use the same schedule indices and ordering as before. For the first
schedule alternate insertion of a zero before the first zero of $00$
and deletion of that first zero. The active factor is now 2.
Dividing out $R^r$ in copy r, the alternating increments are
$Sx,-Sx$.

For each successive pair of positions in the second schedule, use
$00$ at the first and $101$ at the second. If inactive, change the
second zero of $00$ to one and the last one of $101$ to zero. If
active, insert a one before $00$ and delete the first one of $101$.
Each pair restores both length and weight.

The inactive substitution at $00$ has slope multiplier $2S$ before
the change and state $x/2$. The active insertion has slope
multiplier $2S$ and state x. The two increments are both
$-2S(x+1)/3$. Before the second change the factors $\lambda$ are
$1/3$ and $4/3$ respectively. In the inactive branch the last one of
$101$ has state $(3y+1)/4$ and source prefix slope $4L/3$. The two
increments are therefore
$$
\frac13\frac{4L}3\left(2\,\frac{3y+1}4+1\right)
=\frac43 L\,\frac{y+1}2
=\frac{2L(y+1)}3 .
$$
As in Lemma 1, all increments here are given after removal of the
respective power of R. The exact formula is
$$
x_W=x_U+Sx\frac{R^a}{1+R^P}
+\frac{\sum_{i=1}^j c_i R^{r_i}}{1-R^Q},
\qquad
c_i=\begin{cases}
-2S(x+1)/3 & i\text{ odd},\\
2L(y+1)/3 & i\text{ even}.
\end{cases}
$$
The coefficients are nonzero, since the fixed orbits of $0$ and $-1$
have constant parity. Since $R\ne1$ and the exponents are separated
by $\gg_j g$, one end term dominates the sum for large g, even when
$R<1$. Its cleared numerator has size at most $\exp(O_{B,j}(g))$.
Thus the proof of (2) with bases $2^l,3^k$ gives
$\log b=l\beta(P+Q)+O_{B,j}(g)$.

For the mismatch test in Lemma 2 use distance l. Insertions and
deletions change the phase by one, which is detected by primitivity.
A substitution itself disagrees with the letter l positions earlier.
The same arc and block argument proves primitivity and gives
$\gg_{B,j} g^{j+1}/n$ cycles. The distance to powers of U is
$u+jv+O(1)$, and replacing U by B changes this distance by at most
$|B|$ by appending copies of U. The count proof now applies with
$n=2lM$. The constructed cycles have odd fraction h, and the upper
bound holds even without imposing that restriction.

The pattern hypothesis holds for a fraction tending to one of words
as their length tends to infinity. On disjoint blocks of three
letters, it suffices to see both $001$ and $101$, so the exceptional
fraction is at most $2(7/8)^{\lfloor |B|/3\rfloor}$. The conclusion
is for B fixed before n tends to infinity. For each rational $0<h<1$
one can choose a fixed B of that fraction by appending letters to
$00101$ to reach sufficiently large proportional counts of both
symbols. The construction therefore treats both positive and
negative rational cycles.
