---
name: theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/_proof
desc: |
  Protect the reference path up to its last gap. Use a second
  label map there to compare every inverse word up to a chosen
  depth. A product over distinct labels bounds the part before
  the first visit to a cycle site.
tags: []
sources: []
created: 2026-12-26T05:03:51Z
updated: 2026-12-26T05:03:51Z
---

# theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/_proof

***

Use the notation of
[[theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/_index|L15354]].
We give the elementary argument for both families. The
[finite checks](evidence/_index.md) include the exact comparisons
in part (1).

## Protecting the earlier dates

Prescribe an initial gap two followed by $k\ge1$ ones and put
$$
 R=k+2,\qquad 23q\equiv11\pmod{3^{R+1}},\qquad
 v=Sq=(3q+1)/4,\qquad w=S^k v .
$$
Since $v\equiv3\bmod4$, we have $q\equiv9\bmod16$. The trits
give $q\equiv4\bmod9$. Thus $q=12m+1$ with $3\nmid m$,
$v\equiv7\bmod12$, and
$$
 V(q)=c_0(q-1),\qquad c_0=9\sqrt3/8 .
$$

We show that no lower score reaches $w$ in at most $2R-1$
odd returns. This suffices for all the earlier dates. Indeed,
a meeting at $j<R$ with incoming depth at most $R+j$ extends
to $w$ by adding $R-1-j$ returns. In particular it covers the
test at radius $j$.

Suppose a lower unit $y$ reaches $w$ within this budget. While
$y\equiv1\bmod12$ and $J=v_2(y-1)\ge4$, advance it once.
The gap is two and $Sy-1=3(y-1)/4$, preserving the score
and lowering $J$ by two. This cannot advance past $w$ since
$w\equiv2\bmod3$ by its last incoming gap. The sink cannot
reach $w>1$. We now have $y<q$. Indeed both linear branches
give this, and at $J=2,3$ on the remaining branch the coefficient
of $y-1$ is at least $c_0$.

Read the last $k$ gaps backwards, stopping sooner if the incoming
word ends. At each reference site $u$ write the other site as
$2^h u+e$, initially with $h=e=0$. Against reference gap one,
an inverse gap $f$ gives
$$
 h'=h+f-1,\qquad 3e'=2^f e+2^{h'}-1 .
$$
At first difference $f$ is odd by reduction modulo three,
so $f\ge3$. From there $h\ge2$ and $0<e<2^h$ by induction.
The offset is odd because the two sites are odd. All reference
sites on this segment are at least $v>3q/4$. Every site after
a difference therefore exceeds $q$. The only unchanged site
below $q$ is $v$, since $Sv>q$. Its score $12v$ exceeds $V(q)$.

It remains to rule out a unit below $q$ using $k+s$ returns,
$1\le s\le R+1$. The following label calculation specializes
[[theory/g2_divergence/L14405_delayed_contact_without_extra_affine_congruences/_proof|the short visitor argument of L14405]]
to the run of ones. At the cut over $v$ start the label at
$B=14\cdot2^h+23e$. Under each of the remaining inverse gaps
$f$ replace the label $b$ by $(2^f b-23)/3$. The initial
difference from 23 times the actual site is
$$
 23(2^h v+e)-B=2^h\frac34(23q-11),
$$
divisible by $3^{R+2}$. Each step multiplies the difference
by $2^f/3$. Thus the labels after the cut are odd integers
congruent to 23 times the actual units modulo three. With
$E$ the sum of the $s$ gaps and $b$ the final label we obtain
$$
 \begin{aligned}
 c&=2^{E+h-2}/3^{s-1},\qquad 23y=b+c(23q-11),\\
 b+23/3&\le 2^E B/3^s
   =\tfrac{4c}{3}(14+23e/2^h)<50c .
 \end{aligned}\tag{A}
$$

The labels are nonzero nonsquares modulo 23 since 14 is a
nonsquare and 2 and 3 are squares. On positive odd labels let
$U(b)$ be the odd part of $3b+23$. It has cycles $(5,19)$
and $(7,11)$. From an odd nonsquare above 11 outside these
cycles, each integral inverse is positive, odd, and outside the
cycles since it maps forward to the current label. It therefore
exceeds 11, the only positive odd nonsquares through 11 being
$5,7,11$.

If $h=0$, the reverse edges from $14,11,7$ with gaps $2,2,3$
give $11,7,11$ respectively. At 7 the gap one would give $-3$,
excluded by the unit condition. Other legal choices from these
three labels give at least 51. This follows by taking the next
gap of the same parity in each case. Once such a choice is
made the labels stay above 11. For $b\ge11$ use $2^E B/3^s=56c/3$
in (A) to get $c\ge1$, hence $y\ge q$. At $b=7$ we have
$c\ge4/3$ from the two initial gaps two and the factor $32/9$
for each subsequent pair $3,2$. Again $y>q$.

If $h>0$, then $B$ is odd and at least 79, so $b>11$.
For $y<q$ we need $c<1$, which requires $s\ge2$.
The penultimate subtraction in (A) costs at least
$(23/3)(2/3)$ more. Thus $b+(23/3)(1+2/3)<50$.
The odd nonsquares from 13 through 37 are $15,17,19,21,33,37$.
Their forward paths under $U$ lie on the two cycles or the lists
$$
 \begin{aligned}
 15&\to17\to37\to67\to7,\\
 33&\to61\to103\to83\to17,\\
 21&\to43\to19 .
 \end{aligned}
$$
They cannot reach $B$. The only possible $B\le103$ is 79,
from $h=2,e=1$. This proves the earlier-date exclusion.

## Choosing the last gap

We now use a different label map. Fix positive odd units $D,b$
with $D\equiv1\bmod3$. Suppose $b$ has a cycle of least period
$P$ under the odd part of $3a-D$, with positive numerators,
gap sum $A$, and $\rho=2^A/3^P<1$. Both choices below meet
these conditions. Fix $n\ge1$, set $T=nP$, and choose $s$
with $2^s>b+2D$. Choose the last gap $g\ge2$ to satisfy
$$
 b2^{g-1}\equiv D\pmod{3^{T+1}}.                         \tag{B}
$$
The possible $g$ form one class modulo $2\cdot3^T$.
Indeed $v_3(4^{3^i}-1)=i+1$ by successive cubing, so two
generates the units. We choose $k>T$ and $g$ below to control
$$
 L=\rho^n\frac{3^{k+2}}{2^{k+g+2}} .
$$

Take $z_0\equiv-b/D\bmod 2^s$ and prescribe
$$
 (3q+5)3^{k+1}\equiv 2^{k+2}(2^g z_0+2)
                   \pmod{2^{k+g+s+2}} .
$$
This gives one binary class since the coefficient of $q$ is odd.
It forces $v_2(3q+5)=k+3$, so the first gap is two and
$v_2(v+1)=k+1$. Each gap one divides the shifted value $x+1$
by two and multiplies it by three. Hence the next $k$ gaps are
ones. At their end
$$
 w+1=\frac{(3q+5)3^k}{2^{k+2}},\qquad
 2^g z=3(w+1)-2,\qquad z=Sw=S^R q .
$$
The congruence forces this exact last gap and $z\equiv z_0\bmod2^s$.
Since $3^k\mid w+1$, (B) gives
$$
 2^s3^{T+1}\mid Dz+b .
$$
Combine the binary class with the trits of $q$ by the Chinese
remainder theorem. Along the resulting progression,
$z/q=L/\rho^n+O(1/q)$ with the parameters fixed. Discard
finitely many terms so that $z>1$.

## All incoming gaps through depth T

Starting at $(z,b)$, undo a gap $f$ by
$$
 (u,a)\longmapsto
 \left(\frac{2^fu-1}{3},\frac{2^fa+D}{3}\right).
$$
At depth $i\le T$ with total $F$ the pair $(y,a)$ satisfies
$$
 Dy+a=c(Dz+b),\qquad c=2^F/3^i .                       \tag{C}
$$
At each step the right side is still divisible by three.
Since $D$ is prime to three, integrality of either coordinate
forces that of the other, and the two are units together.
Both inverses are odd and positive when integral. Consequently
all inverse unit paths correspond in both directions. In forward
order the label step has $2^f a'=3a-D$ with exact gap $f$.

Expanding the inverse sum, the first $l$ reversed gaps contribute
at least $l$ halvings. Thus
$$
 \frac a{2^F}\le \frac b{3^i}
   +D\sum_{l=1}^i \frac{2^{-l}}{3^{i-l+1}}
 =\frac b{3^i}+D(2^{-i}-3^{-i}).
$$
In particular $0<a+D<2^{F+s}$. By (C),
$J=v_2(y-1)=v_2(a+D)$ since $D$ is odd. Here $y>1$ since
$z>1$. Write $V(y)=C(a)(y-\epsilon)$. Because $D\equiv1\bmod3$,
$$
 C(a)=
 \begin{cases}
 8 & a\equiv1\pmod3,\\
 12 & a\equiv2\pmod3,\ J=1,\\
 3(\sqrt3/2)^J & a\equiv2\pmod3,\ J\ge2 .
 \end{cases}
$$
Only the last branch has $\epsilon=1$, with zero in the others.
The bounds $a/c\le b+D(3/2)^T$ and $1/c\le(3/2)^T$ give
$$
 \frac{V(y)}q
 =\frac{C(a)c}{\rho^n}
 \left(\frac{\rho^n z}{q}
 +\frac{\rho^n}{Dq}\left(b-\frac{a+D\epsilon}{c}\right)\right)
 =\frac{C(a)c}{\rho^n}\bigl(L+O(1/q)\bigr).               \tag{D}
$$
The error inside the parentheses is uniform over all such paths,
even with unbounded $F$. The onset may depend on $n,k,g,D,b$.

Follow the labels from $a=a_0$ to the first visit $a_j=b$,
allowing $j=0$. Write $H$ for the total of these $j$ gaps.
The remaining labels make $\ell$ full laps. Put $p=n-\ell$.
Then $0\le p\le n$, $j\le Pp$, and the factor in (D) is
$$
 B(a,p)=C(a)c/\rho^n=C(a)\frac{2^H}{3^j\rho^p}.
$$
Call it the price. The labels through the first visit are distinct,
since a repeat before that visit prevents it. With $f_i$ their
forward gaps, telescoping $2^{f_i}a_{i+1}=3a_i-D$ gives
$$
 \begin{aligned}
 \frac{2^H}{3^j}
 &=\frac ab\prod_{i<j}\left(1-\frac D{3a_i}\right)\\
 &=\frac ab\prod_{i<j}
       \left(1+\frac D{2^{f_i}a_{i+1}}\right)^{-1}.
 \end{aligned}\tag{E}
$$
In every branch $C(a)\ge3/(a+D)^{1/4}$ by $2^J\le a+D$
and $\sqrt3/2>2^{-1/4}$.

## The unique shortest word

For part (1) take $D=19$, $b=115$, $P=11$, $A=17$, and $s=8$.
Direct iteration gives the cycle word $11113112213$ at 115,
primitive since 11 is prime and the gaps differ. The word
$11121112213$ goes from 67 to its first visit to 115 with
total 16. Choose the parameters in (B) so that
$$
                 483/1000<L<485/1000 .                     \tag{F}
$$
Indeed as $g$ increases along its progression, the real value
of $k$ giving the left endpoint advances by
$2\cdot3^T/\log_2(3/2)$, irrational by unique factorization.
The fractional parts are dense, so an integer $k>T$ lies
strictly inside the required interval for some $g$.

We show that the price 4 occurs just at $a=67$, $p=1$,
and every other price exceeds $81/20$. Every positive odd unit
below 67 under the label map reaches 19 or a nonpositive value
within 50 steps without hitting 115. The label 19 is fixed.
Hence each $a_i$ through first visit is at least 67.
Use the source labels $a_0,\ldots,a_{j-1}$ in (E). In increasing
order they are at least $67+2t$, starting at $t=0$. Thus
$$
 R_p=\rho^p\prod_{0\le t<11p}\frac{201+6t}{182+6t},
 \qquad B(a,p)\ge\frac{3a}{115R_p(a+19)^{1/4}} .          \tag{G}
$$
The [exact comparisons](evidence/_index.md) give $R_p<25/4$
through $p=40$ and $R_{40}<1/32$. For $p\ge40$ the ratio of
successive values is at most
$$
 \rho\left(\frac{201+6\cdot440}{182+6\cdot440}\right)^{11}<1 .
$$
Since $a/(a+19)^{1/4}$ increases, the two cutoffs follow from
$$
 (3a)^4>(115r\cdot81/20)^4(a+19)
 \quad\text{at } (a,r)=(10001,25/4),\ (67,1/32).
$$
The first excludes $a\ge10001$ and the second excludes $p\ge40$.

For each odd unit $67\le a\le10000$ iterate until the first
visit to 115, stopping at a nonpositive value, repetition, or
after $429=11\cdot39$ gaps. Include the initial date. At each
visit take $p=\lceil j/11\rceil$ to minimize the price at this
label. The 417 hits have the following two smallest squared
prices. The three branches use $C(a)^2$ equal to $64$, $144$,
and $9(3/4)^J$ respectively.
$$
 \begin{aligned}
 16 &\quad (a,j,H,p)=(67,11,16,1),\\
 282429536481/17179869184 &\quad (a,j,H,p)=(185,12,19,2).
 \end{aligned}
$$
The second exceeds $(81/20)^2$, and increasing $p$ at the
winner costs at least $4/\rho>81/20$. This proves separation.
By (F) and
$$
 4\cdot485/1000<c_0<(81/20)\cdot483/1000
$$
the uniform estimate (D) puts precisely the first choice below
$V(q)/q=c_0(1-1/q)$ for all sufficiently large $q$. The
winning label path uses its first 11 gaps and $n-1$ full laps,
giving depth $T=11n<2R$. Its inverse determines exactly one
unit source by (C). This proves part (1) with the earlier-date
exclusion.

## Compulsory interruptions

For part (2) fix odd $G\ge7$. Use the word and parameters
$$
 W=(1^{2G},2,2,3,1,G),\qquad P=2G+5,\qquad A=3G+8,
 \qquad D=3^P-2^A .
$$
The ratio $3^P/2^A$ exceeds one at seven and increases by
$9/8$ for each increment of $G$. Also $D\equiv1\bmod3$ as
$A$ is odd. For a word $f_0,\ldots,f_{P-1}$ its offset is
$$
 \sum_{i=0}^{P-1}3^{P-1-i}2^{f_0+\cdots+f_{i-1}} .
$$
Let $b_i$ be the offset of the rotation of $W$ beginning at
gap $i$, and $b=b_0$. These are positive odd units by their
first and last summands. Expanding gives
$3b_i-D=2^{f_i}b_{i+1}$ cyclically. This realizes every
gap exactly. The unique gap $G$ makes the cycle primitive.

For each large $n$ choose $g$ in $[2\cdot3^T,4\cdot3^T)$
satisfying (B). Take the largest integer $k$ giving $L\le1/10$.
Successive factors $3/2$ give $1/15<L\le1/10$. Here $k>T$
eventually since $g$ grows exponentially in $n$. For each such
choice, take $q$ far enough along the progression that the
parentheses in (D) lie between $1/30$ and $1/8$ for all paths.
The $n$ full laps from $b$ have price $C(b)\le12$, so this
arrival of depth $T$ wins for sufficiently large $q$.
Every winning arrival through $T$ has price below $30c_0$.

Use the target labels $a_1,\ldots,a_j$ in (E). They are
distinct positive odds, and $2^{f_i}\ge2$. Therefore
$$
 R_p=\rho^p\prod_{0\le t<Pp}
         \left(1+\frac D{2(1+2t)}\right),
 \qquad B(a,p)\ge\frac{3a}{bR_p(a+D)^{1/4}} .
$$
The logarithm of the product alone is $O_G(\log(p+2))$ by
the harmonic sum, so $R_p\to0$. The ratio $a/(a+D)^{1/4}$
increases on $a\ge1$. Thus a price below $30c_0$ forces
$p\le C_G$ independently of $n$. Every shortest arrival has
depth at most $T$, hence ends in at least $n-C_G$ full copies
of $W$.

In each copy let $u$ be the native source of gap three. The
preceding gap two gives $u\equiv1\bmod3$, and gap three gives
$u\equiv13\bmod16$. At $Su$ the nominal gap one would yield
$(u-1)/4$, a multiple of three. The previous actual gap in
reverse order is one, so this counts as $N$. The adjacent
actual twos give a separate pair, and $G$ occurs once.
Take $n>C_G+d$ sufficiently large. The earlier-date exclusion
and the depth-$T$ arrival give the asserted first radius.
Removing a finite initial segment leaves an infinite arithmetic
progression, proving part (2).
