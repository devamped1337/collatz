---
name: theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/windows
desc: |
  The counts near one quarter can share an image in an
  initial interval. In an octave the possible image intervals
  are disjoint and the largest binomial mass enters the answer.
tags: []
sources: []
created: 2026-12-26T09:56:16Z
updated: 2026-12-26T09:56:16Z
---

# theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/windows

***

This proves the precise excess formulas of
[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_index|L15505]].
Use (1), (6), and (7) of the [main proof](_proof.md) and
assume the
[[../library/bobcik_2026_uniform_exact_depth_limits/histories|signed history estimate of Bobčík, Lemma 3.1]]
at block size $2^{60}$ through L15075. Put $p=1/4$, $q=3/4$,
$B_{n,j}=\binom nj p^j q^{n-j}$, with impossible entries zero.
Throughout, $m\ge bL-C\log L$ for any fixed $C>0$.
An error called rapid is $O_{P,C}(L^{-P})$ for every $P>0$.

## The inverse counts

Write $R_{n,j}(y)$ for $q^n$ times the number of legal inverse
words from $y\in\mathbb Z_3$ at depth $n$ with $j$ odd moves.
The moves are $z\mapsto2z$ and $z\mapsto(2z-1)/3$, the latter
allowed on $z\equiv2\bmod3$. Keep all words including ones
ending at multiples of three. At positive integer roots every
legal word stays positive.

As in the [[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_proof|single-date argument of L15076]],
put $\mu_{0,0}=1$ and for $n\ge1$ put
$$
 \mu_{n,j}=R_{n,j}-qR_{n-1,j}-pR_{n-1,j-1}.
$$
We need only the following consequence of
[[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075]].
At depth $n$ let $R_{n,j}(y;t,u)$ impose terminal residue
$u\bmod 3^t$ on the inverse word. Grouping histories by their
total gives
$$
 \sum_j|3^t R_{n,j}(y;t,u)-R_{n,j}(y)|
             \ll4^t\exp(-c\ln^2(n+2))                           \tag{16}
$$
uniformly. Appending a doubling always works, and an odd move
requires trit two. Hence $\mu_{n,j}$ is $p$ times
$3R_{n-1,j-1}(y;1,2)-R_{n-1,j-1}(y)$. In particular
$\sum_j|\mu_{n,j}|\ll\exp(-c'\ln^2(n+2))$ for some $c'>0$.
Unrolling the recurrence gives
$$
 R_{L,k}(y)=\sum_{n=0}^L\sum_j\mu_{n,j}(y)B_{L-n,k-j},
 \qquad F(y)=\sum_{n\ge0}\sum_j\mu_{n,j}(y).                     \tag{17}
$$
The sum of $R_{L,k}$ over $k$ differs from $F$ by a rapid
error uniformly in $y$. Each summand of $F$ uses at most $n$
trits. Thus $F$ is continuous, and agreement through $t$ trits
gives a difference $O_P((1+t)^{-P})$ for every $P$.

A fixed word with $j$ odd moves is legal on one class of
roots modulo $3^j$. Indeed the affine expression for the
endpoint has denominator $3^j$ and leading coefficient
$2^n/3^j$, and integrality implies each earlier condition
by reduction. Thus the Haar integral of $\sum_k R_{L,k}$ is
$q^L(1+1/3)^L=1$. At nonunits only doublings are possible.
It follows that $F$ is nonnegative of integral one, zero
on $3\mathbb Z_3$, with $F_*=\max F\ge3/2$.

## Size of one count

Put $\mathcal W=\{k:|k-pL|\le\sqrt L\ln L\}$. In (17) terms
with $n>L^{1/4}$ give a rapid error. Outside $\mathcal W$
the other binomial masses are rapidly small by the binomial
tail. Both bounds are uniform even if $y$ varies with $k$.

Inside $\mathcal W$ write $h=k-pL$ and
$G(y)=\sum_{n,j}(j-pn)\mu_{n,j}(y)/(pq)$. Uniformly,
$$
 R_{L,k}(y)=B_{L,k}
 \left(F(y)+G(y)h/L+O(1/L+h^2/L^2)\right)+O_P(L^{-P}).          \tag{18}
$$
Indeed for $n\le L^{1/4}$ the ratio $B_{L-n,k-j}/B_{L,k}$ is
$$
            \frac{(k)_j(L-k)_{n-j}}{(L)_n p^j q^{n-j}}
$$
with falling factorials. In its natural logarithm the linear
terms from $h$ give $(j-pn)h/(pqL)$. The index shifts in the
factors cost $O(n^2/L)$, and the quadratic remainder costs
$O(nh^2/L^2+n^3/L^2)$. The logarithm is uniformly $o(1)$.
Exponentiating gives the ratio
$1+(j-pn)h/(pqL)+O(n^2/L+n^2h^2/L^2)$.
All fixed absolute moments of the defects are summable
uniformly, which proves (18).

By Stirling in this window, for some $c_2>0$,
$$
 B_{L,k}\le\frac{\exp(-c_2h^2/L+O((1+|h|)/L))}
                      {\sqrt{2\pi pq L}}.
$$
Indeed the relative entropy in natural units has positive
second derivative near $p$, and the prefactor changes by
$1+O(|h|/L)$. The bracket in (18) is at most
$F_*\exp(O((1+|h|)/L))$. Completing the square shows
$$
 \sup_{k,y}R_{L,k}(y)\le
             \frac{F_*}{\sqrt{2\pi pq L}}(1+O(1/L)).            \tag{19}
$$
For $h=O(1)$ and $y$ agreeing with a maximizer through a
fixed positive fraction of $L$ trits, (18) and Stirling
give equality to the same relative precision.

## Aligned intervals

Take one class $u\bmod 3^K$ of starts with
$D2^L<x\le(D+3^K)2^L$, for integers $D,K\ge0$, $K=o(L)$.
They form a progression of the required length. Denote by
$N(a)$ the count with $T^Lx\equiv a\bmod 2^m$. At fixed
$k=J_L$ the two cutoffs are exact in the following sense.
$$
 D2^L<x\le(D+3^K)2^L
           \quad\Longleftrightarrow\quad D3^k<Y\le(D+3^K)3^k.  \tag{20}
$$
Translating $x$ by an integer multiple of $2^L$ translates
$Y$ by the same multiple of $3^k$. On signed integers the
shortcut rule preserves both the positive and nonpositive
sets. Apply this observation at both cutoffs.

For $k\le .36L$ the image interval has length below $2^m$
since $.36\theta<b$. Let $Y_k$ be its unique integer in
the prescribed residue when present. Every legal inverse word
with the required count and leaf residue is included by (20).
Equation (6) of the main proof supplies the fair contribution
from $k\ge .41L$ and (7) bounds the intervening counts.
As $q^L=A_L^{-1}$, (16) and (17) now give
$$
 \frac{N(a)-2^{L-m}}{A_L}
   =3^{-K}\sum_{\substack{k\in\mathcal W\\Y_k\ \mathrm{present}}}
                           R_{L,k}(Y_k)+O_{P,C}(L^{-P}).         \tag{21}
$$
To see the uniformity in $K$ use (16) with
$t=\min(K,\lceil\ln^{3/2}(L+2)\rceil)$ on each selected root.
The errors remain rapid after summing $L+1$ times. If $t<K$,
the class at precision $t$ bounds the required mass from
above by a rapid error since $R_{L,k}$ is bounded. The term
with $3^{-K}$ is then rapidly small as well.

When $0\le D\le2^{.1L}$ all the central image intervals lie
below $2^m$, since $.1+\theta/4<b$. Every present $Y_k$
is then the same least positive representative $y$ of $a$.
For $Z\sim\operatorname{Bin}(L,p)$, (18) gives the profile
$$
 \frac{N(a)-2^{L-m}}{A_L}
   =3^{-K}\left(F(y)\Pr(D3^Z<y\le(D+3^K)3^Z)+O(L^{-1/2})\right)
                                  +O_{P,C}(L^{-P}),             \tag{22}
$$
using $\mathbb E|Z-pL|=O(\sqrt L)$.

For the maxima fix $K$. If $D=0$, bound the sum in (21)
by the full row in (17). Conversely, take a positive
$y\le3^{\lfloor L/8\rfloor}$ agreeing with a maximizer through
$\lfloor L/8\rfloor$ trits. Every count in $\mathcal W$ then
admits $y$, proving that the maximum in (21) is
$3^{-K}F_*$ up to a rapid error.

For $D\ge1$ the same $y$ can occur only when
$$
       \log_3(y/(D+3^K))\le k<\log_3(y/D).
$$
This permits at most $d=\lceil\log_3(1+3^K/D)\rceil\le K+1$
counts. Use (19) at each. For the opposite bound choose
$d$ successive counts starting at $k_0$ nearest $pL$.
The common interval
$$
          (D3^{k_0+d-1},(D+3^K)3^{k_0}]
$$
has length at least $3^{k_0}$ by integrality and
$3^{d-1}<1+3^K/D$. Thus some $y$ agrees with a maximizer
through $k_0$ trits. Each selected count attains (19)
up to relative $O_K(1/L)$, as required.

## Arbitrary octaves

Take the $M$ integers of $[X,2X)$ and
$L=\lfloor\log X\rfloor$. For $k\ge .412L$ we claim a
contribution to each residue of
$$
                       M2^{-m}+O_{P,C}(A_LL^{-P}).              \tag{23}
$$
Fix $P$ and set $r=\lceil(P+C+5)\log L\rceil$, $n=L-r$.
Divide the sample into intervals of $2^n$ consecutive starts
and a possible last partial interval. For each complete
interval use the $n$ free letters followed by each of the
$2^r$ words of length $r$ and the prescribed $m$ letters.

At this earlier cut every eligible path has
$J_n\ge .412L-r\ge .41n$. Conversely every typical word at
the earlier cut has $J_n\ge .46n>.412L$, enough to qualify.
Since $m+r\ge bn$ for large $L$, (6) at $n$ gives for
each prescribed string the upper bound
$2^{n-m-r}+O_H(A_n n^{-H})$ for every fixed $H>0$.
The typical words give the matching lower bound by (3)
through $m+r\le bn+\sqrt n$. Beyond this the zero lower
bound suffices to that precision. There are $O(2^{2r})$
interval and string pairs, so $H$ can be chosen to make
the total error $O_{P,C}(A_LL^{-P})$. Bound the partial
interval by zero and one full interval. Its extra main
term $2^{n-m}$ is at most $A_LL^{-P-5}$. This proves (23).

The range $.36L<k<.412L$ is exponentially negligible by (7)
on the three complete blocks $(D2^L,(D+1)2^L]$, $D=1,2,3$,
with at most the extra point $2^L$.
For $k\le .36L$ write $s=X2^{-L}\in[1,2)$. By (1) all
relevant $Y$ belong to
$$
                  [s3^k,2s3^k+(3/2)^k].
$$
For each $k$ this interval contains at most one image per
residue. Outside $\mathcal W$ use the uniform tail in (17).
Inside $\mathcal W$ the intervals lie below $2^m$ and are
pairwise disjoint since $(3/2)^k<s3^k$. Thus each prescribed
word has at most one central count and image, and (19)
applies once. At $k$ nearest $pL$, choose
$$
          Y\in[s3^k+(3/2)^k,2s3^k)
$$
agreeing with a maximizer through $k-1$ trits. There is room
since the length is at least $3^{k-1}$ for large $L$.
Equation (1) forces every such inverse word of count $k$
into $[X,2X)$. This attains (19) to relative $O(1/L)$.
Together with (23) and $1/\sqrt{2\pi pq}=\sqrt{8/(3\pi)}$
this proves both octave bounds.

## The transition

For the initial block $[1,2^L]$ divide (21) by the fair
scale $2^{L-m}/A_L=2^{bL-m}$. For an octave divide the
bounds just proved by $M2^{-m}/A_L$, comparable to
$2^{bL-m}$. The maximum relative excess is thus comparable
to $2^{m-bL}$ in the first case and $2^{m-bL}/\sqrt L$
in the second. Every negative relative error is bounded by
the rapid remainder divided by the same fair scale.
This proves uniform relative convergence when the distance
below the corresponding center tends to infinity within
the range considered. For shorter words sum the estimates
at $\lceil bL-C\log L\rceil$ over all extensions. Conversely,
if this distance does not tend to infinity, a subsequence
in the stated range has maximum relative excess bounded
away from zero.
