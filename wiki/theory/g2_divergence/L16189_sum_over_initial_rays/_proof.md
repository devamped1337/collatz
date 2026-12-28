---
name: theory/g2_divergence/L16189_sum_over_initial_rays/_proof
desc: |
  Positive parts of differences pay for each shared future once. A
  delayed residue estimate gives positive density for the whole
  component. Four moving sums and a finite descent certificate bound the
  first power, including the entry and terminal terms.
tags: []
sources: []
created: 2026-12-27T11:47:34Z
updated: 2026-12-27T11:49:18Z
---

# theory/g2_divergence/L16189_sum_over_initial_rays/_proof

***

For [[theory/g2_divergence/L16189_sum_over_initial_rays/_index|L16189]]
we use the identities (4) and (5), and the local estimate (6), in
[[theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_proof|the proof of L16188]].
In particular $J_t$ counts odd departures before time $t$,
$\Lambda_t=3^{J_t}2^{-t}$, and in any interval of $2^n$
consecutive positive integers just $O(2^{\alpha n})$ starts have
$\Lambda_t\ge n^{-12}$ for all $0\le t\le4\lfloor n/3\rfloor$.
This estimate applies before any restriction on merging paths.

Use the shortcut map $T$ on positive integers, with $T(x)=x/2$ on evens and
$T(x)=(3x+1)/2$ on odds. Write $x_i=T^i x$, $\lg=\log_2$, $\theta=\lg3$,
$\kappa=1/\theta$, $\beta=\theta-1$ and
$$
 c(x)=\lg(1+1/(3x)),\qquad
 \alpha=0.94045,\qquad \gamma=0.9405=1881/2000.
$$

A repeat makes the future periodic. Without a repeat, every bounded interval is
eventually left forever. Call the second alternative escape and its forward path a
ray. Two starts are in the same component if their futures intersect, allowing
different dates. Determinism makes this an equivalence relation. Write $B$ for an
escaping component, $C$ for a primitive nontrivial cycle counted once up to rotation,
and $\mathcal P$ for the union of the sites of all such cycles, excluding the cycle
through 1. A unit means an integer prime to three. Let $y_j$ be the successive odd
departures from a given start, at shortcut dates $t_j$, beginning with $j=0$. There
are infinitely many since an integer cannot be halved indefinitely.

We will prove for $s>\alpha$ and $Y\ge1$ that
$$
 \sum_B\sup_{x\in B}\sum_{i\ge0,\ x_i\ge Y} x_i^{-s}
       +\sum_{z\in\mathcal P,\ z\ge Y}z^{-s}\ll_s Y^{\alpha-s}.       \tag{1}
$$
We will also prove the first-power estimate, where $S_C,p_C$ count
shortcut dates and odd departures in one lap,
$$
 \sum_B\sup_{x\in B}\sum_{j\ge0}c(y_j)
   +\sum_C (S_C-p_C\theta)<0.275038819861 .                      \tag{2}
$$
The bounds at $s=\gamma$ do not have an explicit constant here.

## 3. Open sums and merging branches

For $a(x)=x^{-s}$, $s\ge1/2$, use the bounded function
$$
 Q_a(x)=\sum_{k\ge0}\frac{a(T^k x)}{(k+1)^2},\qquad
 V_a(x)=a(x)+Q_a(x)-Q_a(Tx).
$$
The coefficients have finite sum by integral comparison. On escape $Q_a$ tends to zero
by finite truncation. On every positive integer
$$
 V_a(x)=2a(x)-\sum_{k\ge1}(k^{-2}-(k+1)^{-2})a(T^k x).
$$
When positive this forces $a(T^k x)<2(k+1)^3 a(x)$ for every $k\ge1$. The same
argument works for
$$
             a(x)=x^{-s}\min(1,(x/Y)^{s-1/2}),\qquad s>\alpha .
$$
For either choice and $y\le x$, $a(y)/a(x)\ge(x/y)^{1/2}$. On the octave
$2^n\le x<2^{n+1}$ positivity therefore implies $T^k x\ge x/[4(k+1)^6]$ up to $4l$ for
$l=\lfloor n/3\rfloor$. On this range the correction product in (4) is at most
$\exp(O(n^7 2^{-n}))<2$ for large $n$. Since $1/(8(4l+1)^6)\ge n^{-12}$ for large $n$,
(6) holds, and there are $O(2^{\alpha n})$ positive sites per octave on the **whole
graph**.

For the second choice, $[V_a]_+\le2a$ and geometric summation give
$$
 \sum_{x\ge1}[V_a(x)]_+
 \ll_s\sum_{n\ge0}2^{(\alpha-s)n}\min(1,(2^n/Y)^{s-1/2})
 \ll_s Y^{\alpha-s}.                                           \tag{15}
$$
Here $[u]_+=\max(u,0)$. Below $Y$ the octave terms grow geometrically
with exponent $\alpha-1/2>0$. Above $Y$ they decay with exponent
$\alpha-s<0$. Telescoping along a simple escaping prefix bounds its total $a$
by this sum plus terminal $Q_a$ minus initial $Q_a$. Passing to infinity proves
convergence. On escaping sites put $U_a(x)=Q_a(x)+\sum_{i\ge0}a(T^i x)$. Then
$U_a(x)-U_a(Tx)=V_a(x)$ and $U_a$ vanishes down the ray. Hence
$$
 \sum_{B}\sum_{x\in B}[U_a(x)-U_a(Tx)]_+
                  +\sum_{z\in\mathcal P}a(z)\ll_s Y^{\alpha-s}.       \tag{16}
$$
Indeed on cycles the signed sums telescope on one lap. Within a component the positive
variation dominates the supremum of $U_a$ by telescoping from each start. This proves
(1). For counts up to $X$, use $Y=X$, $s=1$ in the second choice, for which
$a(x)\ge X^{-1}$ on $x\le X$.

On disjoint rays and cycles the power sums also follow by summing the interval bound
in L16188 over octaves, with the same tails. Since $c(x)<1/x$ and
$(\sum a_j)^\gamma\le\sum a_j^\gamma$ for nonnegative terms (normalize a finite sum to
one and take limits), (1) at $s=\gamma$ gives
$$
 \sum_B\sup_{x\in B}\left(\sum_{j\ge0}c(y_j)\right)^\gamma
     +\sum_C(S_C-p_C\theta)^\gamma<\infty.
$$
It also bounds the sum with each individual correction raised to
$\gamma$ before summing. These arguments charge each positive variation once even if arbitrarily many branches join it.

## 4. Why raw component sums have the opposite behavior

At $s=1$, summing $c$ over all odd units of a single escaping
component would give an infinite sum if such a component exists.
We show that for any positive unit $z$, the set of starts visiting $z$ has
positive lower natural density. Constants in this section need not be effective.

### 4.1. A delayed residue estimate

For any interval of $N$ integers, any event specified by $(T^r x,J_r(x))$ alone and
any residue $a$ modulo three, we have, uniformly in the event and the interval,
$$
 \left|\sum_{x\ {\rm in\ event}}(3{\bf1}_{x\equiv a\bmod3}-1)\right|
                  \ll_A N(1+r)^{-A}+2^r                         \tag{17}
$$
for each fixed $A>0$. Use (5) on complete blocks $[x_*,x_*+2^r)$ with arbitrary
integral left end. The parity bits are independent fair bits there. Put $j=J_r$,
$R=2^r/3^j$ and $U=T^r x-x/R$. The nonnegative offset depends just on the bits,
$2^r U$ is integral and the expectation of $U$ is $r/4$. Indeed a new bit multiplies
the offset by a factor of mean one and adds a term of mean $1/4$ independently of the
past. Interpret trits of dyadic rationals by residues modulo successive powers of
three, numbered from one for the least significant digit.

Predict the endpoint from $j$ and the first $j$ trits of $U$ by taking the unique
integer congruent to $U\bmod 3^j$ in $[x_*/R,x_*/R+3^j)$. Failure has exponentially
small probability. Discard $j<r/3$, $U>2^{r/4}$ and the last fraction $2^{-r/4}$ of
the input block (round up). Outside these, $3^j2^{-r/4}>2^{r/4}$. The offset exception
follows by averaging. For a fixed linear deviation of a fair bit sum from its mean we
use the exponential bound obtained by applying $\Pr(Z\ge b)\le\mathbb E Z/b$ to the
exponential of the signed deviation. The log moment per bit after subtracting the
chosen positive deviation rate has negative derivative at zero, giving exponential
decay at a fixed small positive parameter.

We prove that one more trit, number $j+1$, has mean conditional deviation from uniform
$O_A(r^{-A})$ given $j$ and the lower trits. For a block of $64u$ bits let $I_i$ be
the expectation of the squared modulus of the conditional mean of $\zeta^{d_i}$, where
$\zeta$ is a primitive cube root of unity and $d_i$ is digit $i$ of its own offset
conditioned on the count and lower digits. Then
$$
                        \sum_{i\le40u} I_i\ll\log(2u).
$$
Here is the entropy argument in detail. Use entropy $-\sum p\ln p$, averaging the
corresponding conditional entropies. The count, the first $l=\lceil64u/\theta\rceil$
digits and $\lfloor2^{64u}U/3^l\rfloor$ recover the entire word. Indeed they give
$2^{64u}U$, hence the starting residue by reduction of the affine identity (5) modulo
$2^{64u}$. The count has entropy at most $\ln(64u+1)$ and the quotient, with mean
$O(u)$, has entropy $O(\log(2u))$. For the latter compare its law to a geometric law
of mean $1+16u$ using $\sum p\ln(p/q)\ge0$ from $\ln t\le t-1$. The uniform comparison
gives the first bound. Factoring probabilities gives the chain rule, and conditioning
reduces average entropy by the same nonnegative relative entropy inequality. Thus the
sum of conditional deficits from $\ln3$ across the $l$ digits is $O(\log(2u))$, since
$l\ln3=64u\ln2+O(1)$. For three probabilities the squared modulus is
$(3/2)\sum(p_i-1/3)^2$, at most three times the deficit by the second derivative of
$x\ln x$. Also $l\ge40u$.

Use a fixed number $k$ of consecutive pairs of blocks of lengths $u_i,64u_i$ with
$u_i=128^i\lfloor r/128^k\rfloor$, $0\le i<k$, then the remainder. Their total length
is at most $65r/127$. Take $r$ large for this fixed $k$. Reveal each block count
$j_b$, and the first $p_b+j_b$ digits of each block offset where $p_b$ is the sum of
all earlier counts. For consecutive words $a,b$ one has
$U_{ab}=U_b+3^{j_b}2^{-|b|}U_a$. Thus the revelation determines all first $j$ digits
of the total offset and its next digit is a known translate of a sum of the next block
digits with unit coefficients modulo three. In fact the contribution from block $b$ is
multiplied by $3^{j-p_b-j_b}$ times a dyadic unit. All carries into the next digit are
determined by the revealed digits. Given this revelation, block words are independent
since after fixing counts all conditions are separate. The squared conditional
character moduli multiply. Refining conditioning can only increase their expected
squared modulus for the total character, by the mean-square inequality.

Keep only the factors of the long blocks, bounding others by one. Given the past
before a pair, the number $p_b$ before the long block has point probabilities
$O(u_i^{-1/2})$ by the independent spacer. Indeed the central atom at length $2m$ is
$\prod_{l=1}^m(1-1/(2l))\le(m+1)^{-1/2}$ by logarithms, and adding a bit cannot
increase the maximum. Also $p_b<2u_i$, and $j_b>36u_i$ costs exponentially little. For
each fixed long word, varying $p_b$ selects distinct digits $p_b+j_b+1\le40u_i$ on the
retained event. Averaging first over the spacer and then the word, the digit sum gives
expected factor $O(\log(2u_i)/\sqrt{u_i})$. Integrate from the last pair backwards to
multiply these bounds. Choosing $k$ sufficiently large and applying Cauchy-Schwarz
proves the claimed mean deviation, by the displayed three-probability identity. On
replacing the endpoint by its prediction, $x\bmod3$ is predicted by
$2^r(T^r x-U)/3^j\bmod3$, an invertible affine function of this extra digit. The
prediction error is exponentially small, so (17) follows by summing complete blocks
and bounding a remainder trivially.

### 4.2. Positive supply of preimages

Set $b=1/8$, $W_t=t-\theta J_t$ and $\mu=1-\theta/2>b$. For this inverse count, extend
$T$ to all integers by the same branches, including zero. For any integer endpoint $y$
and cell $(t,j)$ count integer starts ending at $y$ with $J_t=j$ such that **every**
nonempty suffix of length $i$ has $i-\theta J_{\rm suffix}>bi$. Divide this count by
$R=2^{t-\theta j}$ to obtain $L_y(t,j)$. Use one at $(0,0)$ and zero outside the
triangle. A word gives at most one such start. At every retained cell (4) gives
$$
                    R(y-C_b)\le x\le Ry,\qquad
                     C_b=1/[3(2^b-1)] .                         \tag{18}
$$
Indeed each odd offset in the forward endpoint is one third of the multiplier of its
suffix including that step.

The normalized count in any class modulo three differs from $L_y(t,j)/3$ by
$O_A((1+t)^{-A})$, uniformly in $y$. For $W_t\le bt$ and $t>0$ there is nothing to
prove. Otherwise retain (18), the endpoint and count and only the comparisons
$W_t-bt>W_i-bi$ for $r\le i<t$, with $r=\lfloor bt/4\rfloor$. These data inside the
interval depend on $(T^r x,J_r)$, so apply (17). A false inclusion requires
$W_i-bi>W_{2r}-2br$ for some $0\le i<r$ for large $t$. The intervening bits must have
odd fraction above $(1-b)/\theta>1/2$. In complete $2^{2r}$ blocks this costs
exponentially little by the fair estimate and a sum over $i$. The remainders are
negligible since $R>2^{bt}$.

An inverse even step always exists with normalized weight $1/2$. An inverse odd step
from a label $w$ exists exactly for $w\equiv2\bmod3$, giving $(2w-1)/3$ with weight
$3/2$. Only the new full suffix needs checking. Thus the row at time $t$ is obtained
by convolving the previous one with the fair bit law, adding a signed error
$O_A((1+t)^{-A})$ per cell, and killing cells $W_t\le bt$. Write
$p(t,j)=2^{-t}\binom tj$ and let $E_y$ be the actual row minus the fair convolution,
including the initial unit source. Then
$$
         L_y=p*E_y,\qquad \sum_j |E_y(t,j)|\ll_A(1+t)^{-A},       \tag{19}
$$
where convolution sums over both time and count. To check the tail for killed cells,
first dominate $L_y$ by convolution of $p$ with the initial unit and the absolute
pre-killing errors, simply ignoring killing. This source has bounded total mass and
tails of every inverse power after summing over cells. For source dates
$i\le\epsilon t$, $W_i-bi\ge-2i$. Reaching $W_t-bt\le0$ under fair continuation costs
exponentially little for fixed sufficiently small $\epsilon$, since the fair drift is
$\mu-b>0$. Later sources have rapidly decreasing total mass. This proves (19),
including the killed incoming convolution.

Consequently $h_y=\sum_{i,k}E_y(i,k)$ is the uniform limit of row sums and for any
fixed $K$,
$$
                 L_y(t,j)=p(t,j)(h_y+o(1)),\qquad
                         |j-t/2|\le K\sqrt t .                 \tag{20}
$$
For clarity the central atoms are $\gg_K t^{-1/2}$ because at least $3/4$ of the mass
is within $\sqrt t$ by variance $t/4$, and adjacent ratios $(t-j)/(j+1)$ over
$O_K(\sqrt t)$ places near the center have product bounded above and below. Fixed time
and count translates have ratio tending to one by the binomial factorial formula. For
source dates up to $t/2$ the translated atom is $O(t^{-1/2})$ by the upper bound in
Section 4.1. Later sources have negligible mass even after division by the central
atom. First truncate (19) at a fixed source date, then let it grow. This proves (20).

Averaging a row over $y\bmod3^t$ gives in total the fair probability of the suffix
tests. For a given word integrality of $x=R(y-U)$ requires exactly one class of
$y\bmod 3^j$, which also suffices by (5) and reduction modulo $2^t$. The normalized
average per word is $3^{-j}/R=2^{-t}$. The survival probability stays bounded below
independently of $t$. Read backwards, first insist on $k$ zeros. Then future failure
costs at most $\sum_{i\ge1}e^{-\lambda k(1-b)}\rho^i$, with
$\rho=\mathbb E e^{-\lambda(1-b-\theta e)}<1$ for a fair bit $e$ and small fixed
$\lambda>0$, by positive drift. Choose $k$ large. At multiples of three only the
all-even inverse word occurs, giving $2^{-t}$. Uniform convergence of row sums now
yields a fixed unit class modulo some $3^{t_0}$ on which $h_y$ is bounded away from
zero. Indeed choose a large date with small uniform tail and a maximizing residue for
that row, which depends only on the stated residue.

For a given positive unit $z$ choose $y=2^g z>2C_b$ in this class. The powers of two
traverse the units modulo $3^{t_0}$ because $4-1=3$ and cubing $1+3^i u$ with
$3\nmid u$, $i\ge1$, increases the valuation of its difference from one by exactly
one. Reduction modulo three requires even exponents, and raising to powers prime to
three preserves the valuation by the geometric sum. Hence the order is
$2\cdot3^{t_0-1}$.

Put $H=\lg(X/y)$. For each integer $j$ within $\sqrt H$ of $H/(2-\theta)$ take
$t=\lfloor H+\theta j\rfloor$. Then $H-1<W_t\le H$, $t\asymp H$ and
$|j-t/2|=O(\sqrt t)$. By (18),(20) each cell supplies $\gg_y X/\sqrt H$ positive
starts at most $X$ reaching $y$. They are distinct across cells. A second visit would
give a nonempty suffix from $y$ to itself with multiplier below $2^{-bi}$ and offset
bounded by the sum of $2^{-bk}/3$ for $1\le k\le i$, equal to $(1-2^{-bi})C_b$. This
cannot return to $y>C_b$. Thus $\gg_y X$ starts reach $y$ and then $z$.

Every escaping component contains a unit. Its count up to $X$ is therefore at least
$c_B X$ for all large $X$ with $c_B>0$. Remove multiples of $2^k$ with $2^{-k}<c_B/2$
and strip initial powers of two from the others. At most $k$ starts give the same odd
label, still in the component. This proves positive lower density for odd labels. It
holds even for odd units. Indeed membership in $B$ is equivalent to membership of
$T^r x$ for every $r$. Apply (17) with $r=\lfloor(\lg X)/2\rfloor$ on $[1,X]$ and
$[1,\lfloor X/2\rfloor]$. In both counts the multiples of three are one third of the
component count up to $o(X)$. Subtract the smaller interval to remove the even members
by halving, which preserves divisibility by three and component membership. Hence odd
units supply two thirds of the odd count up to $o(X)$. Taking successive
multiplicative intervals with ratio larger than twice the reciprocal of a positive
lower bound on this density gives a positive constant contribution to $\sum 1/x$ on
each. Use $c(x)\ge1/(4x)$ for divergence. For $s>1$ even the sum over all integers
converges by comparison with $x^{-s}$ and a geometric sum over octaves. This
distinction applies even though an individual ray may be very sparse.

## 5. The numerical budget with open ends

Let $M=3\cdot2^{33}=25\,769\,803\,776$. Appendix B proves that all starts through $M$
reach 1. Thus every escaping site and every nontrivial periodic site stays above $M$.
Put $f(x)=1/(3x\ln2)$, $n(x)=\lfloor\lg(x/3)\rfloor$, and split the octave according
to
$$
        b_d2^n\le x<(b_d+D_d)2^n,\qquad
        (b_0,D_0)=(3,1),\quad (b_1,D_1)=(4,2).
$$
Here $n\ge33$. At even steps $n$ drops by one, at odd steps it increases by $d$ by
comparing $3x+1$ with $12\cdot2^n$. In order indexed from zero let
$$
 h_j(n)=20,\ n-9,\ n,\ \max(n,\min(n+9,155)),\qquad
 w=(3000,3000,6100,14500),\qquad q=193599 .
$$
Write $I_j(x)=[h_j(n(x)),1+h_j(n(Tx)))$ for integer offsets. The clock $i+h_j(n(x_i))$
never decreases since $h_j$ has increments zero or one. At an odd site $I_0$ has one
date, the middle two have $1+d$ each and the last has $1+d$ except on
$146\le n\le154$, where it has just offset 155.

Define, on high inputs,
$$
 P(x)=\frac3q\sum_j w_j\left(f(x)+\sum_{0\le t<h_j(n(x))}f(T^t x)\right),
 \qquad V(x)={\bf1}_{x\ {\rm odd}} f(x)+P(x)-P(Tx)
$$
where high means at least $M$, and $V$ is used when $Tx$ is high too. Subtract the moving windows. Each difference
inside parentheses is
$2f(x)-f(Tx)-\sum_{t\in I_j(x)} f(T^t x)$. Hence $V\le0$ at evens, including the fixed
clock's nonempty right end. At odds set $r_t=x/T^t x$ and
$$
            F_x=\left[100000-\sum_j w_j\sum_{t\in I_j(x)}r_t\right]_+ .
$$
Since $q+3(2-2/(3+1/M))\sum w_j<300000$, one has $[V(x)]_+\le 3f(x)F_x/q$.

For the local estimate restrict to units $x\ge M$ which stay at least $M$ through
$\max_j h_j(n)+1$ steps. Call this set $\mathcal U$. Appendix B uses only these local
conditions to give
$$
 \sum_{x\in\mathcal U}[V(x)]_+
 \le\frac{3\cdot10^6}{2079441q}
              \sum_{x\in\mathcal U,\ x\ {\rm odd}}\frac{F_x}{x}
 <0.275038819861.                                               \tag{21}
$$
Here $2079441=3\cdot693147$ uses the certified lower bound on $\ln2$.

The open end is essential. Along any escape $P(x_i)\to0$. Indeed all lengths are at
most $n+9$ and $T^t x\ge x/2^t\ge3\cdot2^{n-t}$. Thus all but the last fixed number of
terms of the longest range have uniformly small geometric tail as this number grows.
Every term among those last dates tends to zero along the ray since even the minimum
over its remaining future goes to infinity.

On an escaping unit path the positive bound (21) pays for any finite odd $f$ sum plus
initial $P$ minus terminal $P$, by telescoping over departure sites. Passing to the
limit gives convergence. On escaping units write
$$
          U(x)=P(x)+\sum_{j\ge0}f(y_j).
$$
Its difference along an edge is $V$ and $U$ vanishes down each ray. Cycle potentials
cancel exactly over one lap, leaving the sum of $f$ over odd departures only.
Disjointness of these labels gives
$$
 \sum_{B}\sum_{x\in B,\ 3\nmid x}[U(x)-U(Tx)]_+
                   +\sum_{z\in\mathcal P,\ z\ {\rm odd}}f(z)
       <0.275038819861 .                                       \tag{22}
$$
On a segment with departures $i,\ldots,j-1$ the signed sum is exactly the odd $f$ sum
plus $P(x_i)-P(x_j)$. The same numerical bound on positive parts of signed finite segment
totals holds whenever the segment departures are all in $\mathcal U$ and their total
usage at each site is at most one, even with nonnegative fractional usage. This
follows by taking positive parts before collecting by site.

Within each escaping component the variation dominates $U(x)$ at every unit $x$. A start may have one odd
nonunit $z$ after initial halvings. Its next odd $y$ satisfies $y/z\le(3+1/M)/2<8/5$,
and is a unit. All window lengths are at least 20 and each step retains at least
$666/1000$ of $f$. Thus
$$
       P(y)/f(y)\ge(3\sum w_j/q)\left(1+\sum_{i=0}^{19}(666/1000)^i\right)>8/5 .
$$
Since $f(z)/f(y)=y/z$, this pays for $f(z)$ as well. In particular $U(y)$ bounds the
whole odd charge even in this case. Take component suprema and use $c<f$ to get (2).
This argument uses the entry credit only once for each chosen path, without adding a
copy of a common future for every start.
In particular $0<S_C-p_C\theta<1$, so $S_C=\lceil p_C\theta\rceil$.

## Appendix B. Arithmetic of the open budget

### B.1. Finite descent and periods

To certify the floor, use strong induction on the initial label. The even case
decreases and 1 is known. For each odd $3\le x<2^{16}$ the program checks a strict
drop by single steps. At larger starts below $M$, first omit those having a smaller
positive odd precursor $(2x-1)/3$ or $(8x-5)/9$ when integral. The latter maps
successively to $(4x-1)/3,2x,x$ with the first image odd. The convergent orbit of a
smaller precursor suffices. The remaining classes modulo 9 are $0,1,3,6,7$.

At $1\le t\le37$ any prefix with $3^{J_t}<2^t$ guarantees a strict drop through time
$t$. Otherwise all labels so far would be at least $2^{16}$, and the product of the
ratios would be at most $(3+2^{-16})^{J_t}2^{-t}<1$. The program tests this last
inequality for every eligible pair. Equal powers are impossible. For surviving words
evaluate the exact endpoint after 37 steps and then 14-step blocks until a strict
drop. A surviving start needs a certified drop, regardless of how many blocks are
used.

To reindex the sieve, proceed as follows. Put $k=22$, $h=15$, $H_0=2^h$, $U=M/2^k$.
Generate the triples $(a,b,v)=(3^{J_k(b)},b,T^k b)$ surviving each prefix comparison
by the two lifts in (5). Write
$$
 f=va^{-1}\bmod H_0,\quad y=(v-af)/H_0,\quad
 l=b-2^k f,\quad x=l+2^k j,\quad f\le j<f+U.
$$
Then $T^k x=H_0y+aj$. For $aj=H_0q+z$, a length-$h$ table at $z$ gives
$r=3^{J_h(z)},s=T^h z$ and the flag $a3^{J_i(z)}>2^{k+i}$ for all $1\le i\le h$. Thus
$T^{37}x=s+r(q+y)$. For each $a$ precompute rows for $0\le j<H_0+U$ with the flag,
indexed by every $l\bmod9$ passing the class condition for $x$. Binary search in the
sorted bucket selects the stated half-open range. It corresponds bijectively to the
high coordinate $0\le j-f<U$. The final block table uses (5) again. The census is
93,222 triples, 100,770,807 selected rows and 100,770,563 at or above the base. This
proves the induction. Since $M$ is even it too reaches 1. A nontrivial lap has minimum
greater than $M$.

For a nontrivial lap of shortcut length $S$ and odd count $p$, (4) and the rational
log checks give
$$
 \frac{176251}{111202}<\theta<\frac Sp
 <\frac{\ln3+1/(3M)}{\ln2}<\frac{125743}{79335}.
$$
The outer cross determinant has absolute value one. Inverting the matrix with these
two numerator-denominator columns expresses $(S,p)$ as a combination with integer
coefficients, both positive by the strict inequalities. Thus $p\ge190537$ and
$S\ge301994$ without assuming coprimality.

The bounds use the logarithm enclosure in the proof of L16188,
with odd cutoff 81 for the endpoint comparisons.

### B.2. A local upper estimate

Use the four clocks and weights from Section 5. Write $x$ for a candidate odd unit in
$\mathcal U$, with $n=n(x)$. The bounds here apply to all such candidates,
independently of their later fate.

For $0\le t\le501$ within the required lookahead, multiplication of the step ratios
gives
$$
 \frac{10^6}{1000001}\frac{2^t}{3^{J_t}}\le r_t\le\frac{x}{M},
 \qquad (1+1/(3M))^{501}<1000001/10^6.                     \tag{B4}
$$
Using the octave upper endpoint, every such prefix must pass
$$
 3\cdot10^6\,2^t\le1000001(b_d+D_d)3^{J_t}2^{n-33}.        \tag{B5}
$$
For one or two dates $t,\ldots,t+d$ use the integer lower debit
$$
 L(t,j,d,v,w)=
 \left\lfloor\frac{10^6 w\,2^t(3^v+2d)}{1000001\cdot3^j}\right\rfloor,
 \qquad j=J_{t+d},\quad v=J_{t+d}-J_t.
 \tag{B6}
$$
At $t=20$ use $d=v=0$ regardless of the interval label. This debit alone kills every
prefix with at most nine ones.

### B.3. The extra nine bits, $33\le n\le145$

Fix $n,d$, abbreviate $b=b_d,D=D_d$, and put $s=n+d-20$, $R=512$. Split the word into
lengths $20,s,9$. For a positive reward the first block has $a\ge10$ ones, $A=3^a$,
and starting residue $u$ odd in $[0,2^{20})$. Write $v=T^{20}u<A$. Keep exactly those
$u$ passing (B5) throughout the first block. The routine computing prefixes records
the maximum $2^t/3^{J_t}$ including time zero. For $n\ge53$ all pass this filter since
the maximum is at most $2^{20}$. Thus one can group by $(n+d,a,\min(0,n-53))$.

Fix the middle word and its residue $z\bmod2^s$, $0\le z<2^s$. Put $b'=b/D$, equal to
3 or 2. A start and its first endpoint must have the form
$$
 x=b2^n+u+2^{20}l,\quad 0\le l<2^s,\qquad
 T^{20}x=v+A(b'2^s+l)=z+2^s(b'A+m'),\quad 0\le m'<A.
$$
The last range follows from $0\le v<A$. Conversely, the congruence
$z+2^s m'\equiv v\bmod A$ on this interval yields $l=(z+2^s m'-v)/A$ in the required
range. The numerator is greater than $-A$ and less than $2^s A$. The unit test modulo
three excludes $b'2^s+l\equiv-u\bmod3$ because $2^{20}\equiv1\bmod3$. Thus the allowed
$m'$ are precisely the representatives in $[0,A)$ of the following two residues modulo
$3A$ per prefix, translated by a common quantity given below.
$$
 \underbrace{2^{-s}(v-A(u\bmod3))+A,\quad
             2^{-s}(v-A(u\bmod3))+2A}_{\text{points modulo }3A},
 \qquad \text{translation }-2^{-s}z-b'A.                     \tag{B7}
$$
Inverses in (B7) are modular. Keep multiplicities. By (5), if the middle block has
$j-a$ ones, the next endpoint is $T^s z+3^{j-a}(b'A+m')$. As $m'$ varies modulo $R$
this is a permutation, and so are the nine subsequent parity bits. This makes a bound
on the distribution of $m'$ useful even without finding the permutation.

For each group of points before translation, extend them periodically to the integer
line with period $3A$. For $W=A,A/9$ examine windows $(t-W,t]$ ending at a point $t$
in $[0,3A)$. Count the points in the window by their residue modulo $R$ in a histogram
$h$, with $H_0=\sum h_r$. Record
$$
 M_W=\max H_0,\qquad E_W=\max(R\sum h_r^2-H_0^2).
$$
The sweep inserts at the right and removes points at or below $t-W$, updating the sum
of squares using $(h\pm1)^2-h^2$. The preceding period supplies any needed points left
of zero. Include partial insertions at a tied right endpoint among the candidates for
the two maxima. The final insertion gives the complete window, so the extra
intermediate candidates are harmless. Any nonempty translated interval of $W$
consecutive integers is contained **on the point set** in such a window by moving its
right edge to the rightmost included point. Translating by whole periods or by an
integer just permutes the residue bins. Containment is used for nonnegative rewards
before centering. We never assume that centered variance increases with inclusion.

Let $f_r\ge0$ be the rewards for the $R$ continuations in any order, $T_0=\sum f_r$,
$V_0=R\sum f_r^2-T_0^2$, $f_*=\max f_r$. We use Cauchy-Schwarz in its finite form,
obtained by expanding $\sum_i(a_i-tb_i)^2\ge0$ and minimizing over real $t$ when
$\sum_i b_i^2>0$ (the zero case is immediate). By subtracting the means and applying
this inequality, the window reward times $R$ is at most
$$
 \min(RM_W f_*,\ M_W T_0+\lceil\sqrt{E_W}\rceil\lceil\sqrt{V_0}\rceil).
$$
For the reciprocal price we have
$$
 x/2^n=b+D m'/A+2^{-n}\big(u+2^{20}(z-v)/A\big).
$$
Since $v<A$ and $n\ge33$, the last error is greater than $-2^{-13}$. On the ninth
$iA/9\le m'<(i+1)A/9$ use
$$
 U=10^8,\qquad P_i=\left\lceil\frac{U}{b+Di/9-2^{-13}}\right\rceil\ge U2^n/x.
$$
Charge $P_8$ on the full window plus $P_i-P_8$ on each of the first eight ninths. With
$P'=\sum_{i=0}^7(P_i-P_8)$ set
$$
 M'=P_8 M_A+P'M_{A/9},\qquad
 E'=P_8\lceil\sqrt{E_A}\rceil+P'\lceil\sqrt{E_{A/9}}\rceil.
$$
Applying the two estimates separately gives the bound
$$
 \min(RM'f_*,\, M'T_0+E'\lceil\sqrt{V_0}\rceil)             \tag{B7a}
$$
on $RU2^n$ times the sum of reward divided by $x$ for this middle word and first-block
group. The error allowance in $P_i$ matters because the exact affine correction need
not have positive sign in the expression for $x$ above.

### B.4. Computing the rewards

Start the middle count with multiplicity one, odd count $a$ and debit
$L(20,a,0,0,w_0)$. Branch on each successive bit, updating the count and applying
(B5). Add (B6) at the completions $n-9+d,n+d$ with weights $w_1,w_2$, using the final
bit when $d=1$. Combine equal count and debit states by addition. Discard debits at
least 100000. At the end, for count $j$ and debit $v$, the last block with $i$ ones
and last bit times $d$ equal to $u'$ has reward
$$
 f=[100000-v-L(n+9,j+i,d,u',w_3)]_+
$$
with multiplicity $\binom{9-d}{i-u'}$, for $0\le u'\le d$ and $0\le i\le9$ (invalid
entries are zero). These $R$ rewards dominate all actual remainders. The middle
multiplicity counts different $z$, and the point lists count the first blocks once for
each $z$.

Sum (B7a) with the middle multiplicities over $a$, states and $d$ to obtain $D_n$. By
(21), the contribution assigned to this octave on the right, rounded up in units of
$10^{-12}$, is
$$
          \left\lceil\frac{3\cdot10^{18}D_n}{2079441qRU2^n}\right\rceil.
$$
Each actual starting label has one first residue, one middle word and one nine-bit
continuation. It is covered by the corresponding upper estimate. All discarded
restrictions on candidates are used only to enlarge an upper bound.

### B.5. Final octaves

For $146\le n\le500$ omit the debit at 20 and test only the word of length $n+d$. Its
first $t=n+d-9$ bits have $j$ ones, first bit one, last bit times $d$ equal to $u$,
hence multiplicity $\binom{t-1-d}{j-1-u}$. Append nine bits with multiplicities as
above and $k=j+i$ total ones. Use debits
$$
 L(n-9,j,d,u,w_1),\quad L(n,k,d,u',w_2),
$$
and $L(n,k,d,u',w_3)$ for $n\ge155$. Earlier, the last debit is
$L(155,k+155-n-d,0,0,w_3)$, allowing every missing bit to be a one. Sum the positive
remainders times multiplicities to give $G_{nd}$. The subinterval for $d$ has length
$2^{n+d}$, hence exactly one representative per word by (5). Use $1/x\le 1/(b_d 2^n)$.
The upper units are
$$
 \left\lceil\frac{3\cdot10^{18}(4G_{n0}+3G_{n1})}{12\cdot2079441q\,2^n}\right\rceil.
$$

For $n\ge501$ positivity requires $r_n<100000/6100<25$. Since
$r_n\ge 2^n/(3+1/M)^{J_n}$, bound the indicator by $5((3+1/M)^{J_n}/2^n)^{1/2}$. The
sum over all words is at most $5\cdot2^n\rho^n$ with $\rho=966/1000$ by the binomial
theorem and $(1+\sqrt{3+1/M})/(2\sqrt2)<\rho$. The program checks
$\sqrt{3+1/M}<1.732052$ and $\sqrt2>1.414213$. There are two unit representatives per
word in the full octave, since the three representatives differ by strides of $2^n$
and run through all classes modulo three. Each has $F_x/x\le100000/(3\cdot2^n)$. The
infinite tail in upper units is therefore
$$
 \left\lceil\frac{10^{18}\cdot10^6\rho^{501}}{2079441q(1-\rho)}\right\rceil .
$$

The computation uses 1,460 pairs of window estimates. For instance at key $(50,12,-3)$
the two pairs $(M_W,E_W)$ in decreasing order of width are $(50608,18444736)$ and
$(5701,2941271)$. Here are the recorded upper units.

| Range of $n$ | Units of $10^{-12}$ |
|---|---:|
| 33 through 52 | 146244425910 |
| 53 through 145 | 119266018684 |
| 146 through 154 | 3474250145 |
| 155 through 500 | 6051951361 |
| 501 and above | 2173761 |
| Total | **275038819861** |

The factor 5 in the tail may uniformly be reduced to $\sqrt{100000/6100}<5$. This
saves a strictly positive amount even in the infinite upper estimate, proving
strictness in (21).
