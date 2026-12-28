---
name: theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/_proof
desc: |
  Bound the overlap of failed mergers under rotations.
  Stop each dyadic resolution near its own scale and charge
  the variance to the energy of even crossings.
tags: []
sources: []
created: 2026-12-27T06:34:53Z
updated: 2026-12-27T06:52:18Z
---

# theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/_proof

***

## 1. How the lower bound works

Use the [statement](_index.md) and its equations (1) and (2). Write
$\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$. The base map $T_c$ halves
evens and takes $(3x+c)/2$ on odds. The map $F$ keeps all even rows. Its
changed odd departures form $Z$, which has bounded count per octave. Keep the
base difference $D(n)=f(3n+c)-f(n)$ even at edits. The set $\mathcal S$ of
units modulo $d=|c|$ is preserved in both directions by the base map, the
edited map and the bridges, since $(6,d)=1$ and the edits respect this
partition.

Both prescribed values occupy positive proportions in octaves of index
$J\le j\le 2J$, even for connections confined to the box. Thus an arbitrary
separating voltage has positive variance. Equality along the dynamical arrows
bounds changes between successive octaves by even bridge costs. To recover a
lower bound from these changes we average over rotations by $\theta$. A
difference between adjacent grid labels requires failure of an early merger up
to small errors. At well separated rotation indices those failures satisfy a
product upper bound. A stopped walk compares each resolution of the voltage to
changes on a short range of octaves. Orthogonality sums these contributions
without a minimum on nonzero differences.

## 2. Examples and restrictions

For an odd return lap with slope $a$, $l$ odd departures and $G$ halvings
including those in the odd shortcuts, the product obstruction for a nonzero
homogeneous displacement is $2^G-a^l$, by multiplication of the transport
equations of Section 10. The following lap examples can be checked by
iterating each odd numerator to the next odd site. The
[evidence](evidence/_index.md) gives exact computations.

**$3x-1$.** Laps at 1, 5, 17 have obstructions $-1,-1,-139$. The pins 1 and 5
give (1) and part (b).

**$3x+5$.** At 19 the obstruction is 5. Odd 1 returns with gap 3. Both pins 1
and 19 are units modulo 5 and 3. Multiples of five never hit 1 and contribute
zero to its cut. Separation by divisibility alone would have zero cost.

**$3x+7$.** At 5 the obstruction is 7. The hitting cut for 1 is transient
since $1\to5$ and 5 cycles without 1. For that cut only, replace the row at 1
by the fixed point $F(1)=1$. The labels are unchanged and the theorems apply
to the edited graph with pins 1, 5. The original map puts the pins in the same
component.

**Rational starts.** Work separately on each reduced odd-denominator lattice,
using the numerator as height and for the reciprocal weights. Odd numerator
evolution at denominator $d=5,17$ is exactly the odd return of $T_d$ on
$\mathcal S$, since $3$ is a unit modulo $d$. Obstructions at $1/17,19/5$ are
119 and 5. At denominator 17 there are disjoint shortcut laps of lengths 7 and
31 at numerators 1 and 25. Use pins 1 and 25 there, 1 and 19 at denominator 5.
No global rational counting measure is assumed.

**$5x+1$.** Obstructions at 1, 13, 17 are 7, 3, 3. The drift $1-(\log 5)/2$ is
negative and Section 5 does not apply. Graph reduction, binary telescoping and
finite probes still apply. The 200 odd steps checked from 7 do not imply
divergence.

**445.** Its native odd return is $(167,3)$. Changing the shortcut output to
664 or 656 respectively gives the returns $(83,4),(41,5)$ with numerator
residuals $-8,-24$. Each separate replacement has $l=17,G=27$, obstruction
5077565, and gives (1) and part (b) for 1 versus 445. The two prescriptions
cannot be combined.

**Single trap.** Set $F(M)=M$ at $M=10^{12}+3$, with obstruction $-1$. Its
native first visit to 1 takes 162 shortcuts. Use pins 1 and $M$ after this
edit. For either $z=445$ in the respective edits or $z=M$, $(z-1)/3$ and $2z$
give opposite crossings, since $(z-1)/3$ and $6z+1$ reach 1 avoiding $z$.

**Escaping paths.** From an odd integer prime to three above 9 take the odd
one of $(3x\pm1)/2$, keeping the native law off the chain. Alternatively for
positive $Q$ divisible by three, $s=v_2(Q)$, start above 9 at an odd integer
prime to three congruent to $-1\bmod 2^{s+1}$ and add zero or $Q$ to $T_1 x$
to preserve that class. Indeed $T_1x+1=3(x+1)/2$. Outputs remain prime to
three and increase by at least $4/3$, proving escape. Finite unions with
consistent choices and finitely many linking edits are covered. Use a retained
1 and an escaping unit.

The cut separating all escaping starts from all bounded starts also qualifies
if 1 returns and a qualifying escape exists. The parity label violates
$f(2n)=f(n)$ on odd $n$ and gives $|D(x)|=1$ at every even departure for
$c=1$.

## 3. The residue estimate and mean values

In Sections 3 to 9 we allow any integer $j\in[J,2J]$. Throughout the proof
constants implicit in $O$ may depend on the law, uniform size and error bounds
for the functions, and fixed exponents. We need a local estimate even on
intervals far from zero. For $T_c$ on all integers, $J_t$ counts odd
departures in $t$ steps, $R_t=2^t/3^{J_t}$ and
$$
 T_c^t x=x/R_t+cV_t,\qquad V_{AB}=V_B+V_A/R_B
$$
for successive parity words $A,B$. Words of length $t$ correspond bijectively
to classes modulo $2^t$ because the next unexposed bit enters with odd
multiplier. For independent fair bits $V_t\ge0$, $\mathbb E V_t=t/4$ by the
one-step recurrence. The integer $2^tV_t$ and the count recover the word by
solving the endpoint integrality congruence for $x\bmod 2^t$.

**Lemma 1.** In any string of $L$ consecutive points of a progression of step
$d$, for $|H|\le1$,
$$
 \left|\sum_x (3\,1_{x\equiv b\bmod3}-1)H(T_c^t x,J_t)\right|
 \ll L\exp(-10^{-4}\ln^2(2+t))+2^t .                         \tag{3}
$$
Here the case $d=1$ is included. We use $d=|c|$.

**Proof.** First take step one. On a full $2^t$ block starting at $x_*$,
predict the endpoint by the unique integer in $x_*/R_t+[0,3^{J_t})$ congruent
to $cV_t$ modulo $3^{J_t}$ (invert powers of two). This fails with
exponentially small probability. Discard $J_t<t/3$, $V_t>2^{t/4}$ and the two
relative block margins $2^{-t/4}$. The displacement then fits since
$3^{1/3}>2^{1/2}$. We use here and below the elementary exponential tail for
any fixed deviation of the fair-bit fraction. Apply Markov to
$\exp(\lambda J_t)$ of mean $((1+e^\lambda)/2)^t$ with sufficiently small
$\lambda$ of the appropriate sign.

Given $J_t$ and the first $J_t$ base-three digits of $V_t$ starting at the
units place, we claim that the next digit is nearly uniform in mean absolute
probability error. Use ternary digits of dyadic rationals via reduction modulo
powers of three. Index the units digit by 1. For a word of length $64u$, let
$I_l$ be the expected squared modulus of the conditional mean of
$\exp(2\pi i d_l/3)$ for digit $l$, given the count and earlier digits. Then
$$
 \sum_{l\le40u} I_l=O(\ln(2u)).
$$
Indeed $\ell=\lceil64u/\theta\rceil$ digits, the count and
$\lfloor 2^{64u}V_{64u}/3^\ell\rfloor$ recover the word. The count costs at
most $\ln(64u+1)$ in entropy, the quotient at most $1+\ln(16u+1)$ by
comparison with a geometric law of mean $16u$. These follow from
$\sum p\ln(q/p)\le0$ for probability vectors by $\ln z\le z-1$. Factoring
joint probabilities in $-\sum p\ln p$ gives the chain rule. Thus the sum of
conditional deficits from $\ln3$ is $O(\ln(2u))$. For three probabilities the
squared character is $(3/2)\sum(p_i-1/3)^2$, at most three times the deficit
by $(x\ln x)''\ge1$.

Use $k=\lfloor\ln t/(2\ln128)\rfloor$ pairs of successive blocks of lengths
$u_i,64u_i$, $u_i=128^i\lfloor t/128^k\rfloor$, $0\le i<k$, then the
remainder. Reveal all counts and for each block with count $h$ and $p$ earlier
ones reveal its first $p+h$ digits. The offset addition formula shows that
these data fix the low $J_t$ digits. The next digit is a known carry plus a
sum of independent next digits with unit multipliers modulo three,
conditionally on the revelations. Indeed a block followed by $h'$ ones in $t'$
steps has multiplier $3^{h'}2^{-t'}$. Its next digit contributes at position
$p+h+1+h'=J_t+1$, and conditioning on the counts leaves the digit revelations
separate across blocks. The conditional squared character factors, and its
expectation bounds the earlier conditional one from above by convexity.

Retain just the long-block factors. Given the history before a pair, $p$ at
the long block has maximal atom $O(u_i^{-1/2})$ by the short block. Indeed
$\binom{2n}n4^{-n}=\prod_{l=1}^n(1-1/(2l))\le(n+1)^{-1/2}$ and odd lengths
follow by averaging. Except at exponential cost $h\le36u_i$, so
$p+h+1\le40u_i$ for large $t$. Here the earlier pairs have total length less
than $65u_i/127$. For a fixed long word the possible $p$ select distinct
indices. Averaging over the short count and the long word therefore bounds the
factor by $O(\ln(2u_i)/\sqrt{u_i})$. Integrate pairs backwards. Since
$u_i\ge\sqrt t/2$ eventually, every bound is at most $t^{-1/5}$ eventually.
Taking the square root of the product proves the claimed error in (3) with
room to spare, using Cauchy-Schwarz and the three-probability identity. Given
the prediction, $x=2^t(T_c^t x-cV_t)/3^{J_t}$ has an invertible affine
coordinate modulo three on that next digit. The incomplete block costs
$O(2^t)$.

For step $d$ use a full block of $2^t$ progression points. The count and word
still have the same law. Predict in an interval of length $d3^{J_t}$ using
also the endpoint modulo $d$, known as $3^{J_t}2^{-t}x\bmod d$ since
$d\mid c$. The same argument applies because $(d,6)=1$. This proves (3).

Call a bounded function admissible if $f(2n)=f(n)$ and
$|f(T_c n)-f(n)|\le K/n$ off $Z$. In finite boxes require these relations only
when the relevant vertices are in the box. We may use the function on all
integers by setting it to zero outside $\mathcal S$ if working on that set.
All local estimates below for finite boxes of size $N$ are uniform at scales
through $2^{2j+O(1)}$ with any $J\le j\le2J$ and $J$ as in (2).

**Lemma 2.** For a full admissible function there are $d_f,b_f$ such that
$$
 P(X)=X^{-1}\sum_{n\le X}f(n)\longrightarrow d_f,\qquad
 \sum_{n\le X}f(n)/n=d_f\ln X+b_f+o(1).                       \tag{4}
$$
Also $\sum_{n\le X}(3\,1_{n\equiv b\bmod3}-1)f(n)\ll_A X(1+\log X)^{-A}$ for
every $A$. For finite uniformly admissible functions converging pointwise to
$f$, the first limit holds along $X=2^{j+O(1)}$ as $N\to\infty$.

**Proof.** Apply (3) at $t=\lfloor(\log X)/4\rfloor$, replacing $f(n)$ by
$f(T_c^t n)$. Intermediate values are $O_c(2^t(X+1))$ and each has
multiplicity at most $2^t$ by the two base inverse branches. The total
replacement error is $O(t2^t(1+\log X))$ by the harmonic sum and the edit
count. This proves the discrepancy. Splitting by parity, the odd outputs fill
one class modulo three up to $3X/2+O_c(1)$ with bounded endpoint adjustments.
Hence for $p(s)=P(2^s)$, $a=\theta-1$,
$$
 h(s)=p(s)-\tfrac12p(s-1)-\tfrac12p(s+a)=O_A((1+s)^{-A}),\quad s\ge0.
$$
Take $p=0$ for $s<0$. Every sequence of translates at the scales in question
tending to infinity has locally uniformly convergent subsequences by the
increment bound $O(|v-w|+2^{-s})$ for bounded shifts $v,w$ and extraction on
rational grids. A bounded continuous limit solves the zero-error equation.
Iteration averages its translates by $-t+\theta J_t$. Translating by $\theta$
changes this average by at most twice the maximal binomial atom times the
supremum norm by unimodality. Thus $\theta$ is a period and the equation gives
period 1. Irrationality and pigeonholing multiples modulo one give a dense
group of periods, hence constancy. In particular bounded shifts cost $o(1)$.

Integrating from $-\infty$ to $s$ gives
$$
 \int_{-\infty}^s h=\tfrac12\int_{s-1}^s p-\tfrac12\int_s^{s+a}p
 =\gamma p(s)+o(1).
$$
The limit on the left is $\int_{\mathbb R}h$ for the limiting full function,
also for the finite sequence by pointwise convergence and the uniform tail
bound. This gives $d_f$. For the full function set $Q(s)=\int_0^s(p-d_f)$. The
same moving-integral operator on $Q$ has derivative $-\int_s^\infty h$,
integrable at infinity. Its value tends to a finite limit and equals
$\gamma Q(s)+o(1)$ by slow variation of $Q$. Partial summation gives
$b_f=d_f+(\ln2)Q(\infty)$.

For a full admissible $f$, the signed series $\sum_{n\le X}D(n)/n$ converges.
Substitute $m=3n+c$, replace $1/n$ by $3/m$ with absolutely summable error,
and use the discrepancy by partial summation and (4) between $X$ and $3X+c$.
The missing initial terms are fixed. The odd part is absolutely summable by
admissibility and the sparse edits. Explicitly the limit for the even signed
sum is
$$
 \begin{aligned}
 L={}&d_f\ln3+\sum_{m\ge1}\frac{(3\,1_{m\equiv c\bmod3}-1)f(m)}m\\
 &+\sum_{n\ge1} f(3n+c)\left(\frac1n-\frac3{3n+c}\right)\\
 &-\sum_{\substack{1\le m<3+c\\m\equiv c\bmod3}}\frac{3 f(m)}m
 -\sum_{n\ \mathrm{odd}}\frac{D(n)}n .
 \end{aligned}
$$
The first series uses natural order. For binary labels the two masses have sum
$E_p$ and difference tending to $L$, giving the stated signs.

## 4. Positive mass of pinned vertices

We give the details because replacing a fixed terminal by a positive
proportion of an octave without proof would weaken part (b).

**Lemma 3.** Every full component containing a vertex $z$ prime to three has
positive density. If $z\in\mathcal S$, this holds inside $\mathcal S$ measured
among all integers. The proportion in $[2^j,2^{j+1})$ connected to the vertex
by paths internal to $[1,N]$ has the same positive limit.

**Proof.** First use $T_c$ without edits on all integers. For $0<b<\gamma$
write $W_i=\log R_i$. A record of length $t$ to $y$ has $W_t-bt$ strictly
above all earlier values. Include the empty word. Each suffix of length $i>0$
has ratio $R_t/R_{t-i}>2^{bi}$. Iterating the affine recursion gives
$$
 R_t y=x+\frac c3\sum_{0\le i<t,\ T_c^i x\ \mathrm{odd}}R_i,\qquad
 |x/R_t-y|\le C_b=\frac{|c|}{3(2^b-1)}.                          \tag{5}
$$
Allow all integral starts for this estimate, including nonpositive ones. Group
these starts at date $t$ by odd count $h$ and give each weight $1/R_t$.
Uniformly in $y,h$ the discrepancy from a third of the total in any class
modulo three within a cell, with these weights, is $O_A((1+t)^{-A})$. Indeed
cells with $W_t\le bt$ are empty for positive dates. Otherwise keep the
interval in (5), count, endpoint and only record comparisons at dates
$\ge r=\lfloor bt/4\rfloor$. Those tests use only $(T_c^r x,J_r)$, so (3)
applies with length at most $2C_b R_t+1$. A spurious inclusion for large $t$
has an $i<r$ with $W_i-bi>W_{2r}-2br$, requiring odd proportion above
$(1-b)/\theta>1/2$ on a segment of length at least $r$. The union over such
segments on full $2^{2r}$ blocks costs exponentially little, as does the
normalized incomplete block.

Prepending a step contributes half the weight for the even inverse and $3/2$
for the odd inverse when $2x\equiv c\bmod3$ at the old start. The new full
suffix must pass $W_t>bt$ when forming row $t$ from row $t-1$. Thus the new
row is fair convolution at increments 0 and 1 followed by this killing, up to
errors of row $\ell^1$ norm $O_A((1+t)^{-A})$ for every $A$. Keeping all
absolute errors as positive sources and omitting killing gives a majorant with
bounded total mass per row. Its mass summed over all dates in any strip
$s\le W<s+1$ is bounded uniformly. From first entrance, a further visit after
$l$ steps requires absolute displacement at most one, exponentially unlikely
for large $l$ by drift $\gamma>0$. Sum over $l$ and all sources. For $y>2C_b$
and starts through $X$, (5) implies $R_t\le2X/y$. Restoring the weights by
geometric strips bounds the number of distinct positive starts by
$K_{b,c}X/y$, also for smaller positive $y$ by the trivial bound.

The mass killed at late dates is uniformly summable. Use the same majorant
just before killing. Sources after $\delta t$ have arbitrarily small
polynomial tails. Earlier ones have $W_s\ge-(\theta-1)s$ at their date $s$, so
choose $\delta>0$ with $\gamma(1-\delta)-(\theta-1)\delta>b$. Reaching the
killing region then costs exponentially little. Hence row totals converge
uniformly in $y$ by summing changes.

Average a row over $y\bmod 3^t$. Each word with $h$ ones imposes one class
modulo $3^h$ for integrality of the initial point, sufficient by parity
bijection. Its mean weight when retained is $2^{-t}$. Word reversal therefore
gives the fair survival probability for $W_i-bi>0$ at all positive dates
through $t$. This is bounded below by $2^{-k-1}$ for some fixed $k$. Start
with $k$ even steps, then bound the chance of ever losing their gain by
$$
 2^{-\lambda k(1-b)}
 \sum_{l\ge1}\big[2^{-\lambda(1-b)}(1+3^\lambda)/2\big]^l .
$$
The bracket has negative derivative at zero, so take small positive $\lambda$
then large $k$. At a sufficiently large fixed date $m$, the remaining tail of
row changes is less than $2^{-k-2}$. A maximizing class modulo $3^m$ is a unit
class because multiples of three admit only the all-even word. All later
totals for that class are at least $2^{-k-2}$.

Set $b=1/16$. Take arbitrarily large $y=2^g z$ in that class. Such $g$ contain
an arithmetic progression because 2 generates the units modulo $3^m$. Indeed
$4-1=3$ and cubing a number congruent to 1 modulo three raises the valuation
of its difference from 1 by one by expansion, while exponents prime to three
preserve it. The resulting order is $2\cdot3^{m-1}$. For large $y$,
$2^b(y-C_b)>y$. By (5) on suffixes all earlier sites are above $y$, so these
are first arrivals, distinct across dates. Their reciprocal mass through date
$t>m$ is at least $(t-m)2^{-k-2}/(y+C_b)$, all below $2^t(y+C_b)$. If
$y\in\mathcal S$ all starts are there by the base law. Finite edits are
avoided by taking $y$ sufficiently large.

For infinitely many edits we justify the deletion cost. Here $c=1$. For a
record to $y$ denote log ratios of suffixes of length $i$ by $W'_i$ and set
$D_i'=W'_i-bi/2$. If the site at inverse date $i$ is an edit $v>Ly$, $L\ge2$,
take the last minimizer $l$ of $D'$ on $[i,t]$. The prefix to the site $w$ at
inverse date $l$ is a $b/2$ record, and
$$
 i\le l\le2i/b,\quad w\ge(y-C_b)2^{bl},\quad W'_l-W'_i\le b(l-i)/2 .
$$
These follow from the suffix test, $W'_i\le i$ and minimality. For fixed
$v,i,l$ and count on the segment from $w$ to $v$, iteration as in (5) places
$w$ in an interval of length $O_b(2^{b(l-i)/2})$. Indeed $D'_h\ge D'_l$ on
$[i,l]$ bounds every forward ratio from $w$ to inverse date $h$ by
$2^{b(l-h)/2}$. Sum the additive errors. The prefix estimate now bounds starts
through $X$ by $O_b((1+l)2^{-bl/2}X/y)$ for fixed $v,i,l$, allowing the
choices of count. Since $v\le2^i(y+C_b)$ there are $O_F(1+i)$ choices of $v$
above $y$ at date $i$ and $i\ge\log L-1$. Summing bounds the loss by
$O_F(L^{-b/4}X/y)$. By partial summation fix $L$ so large that the reciprocal
loss is less than half the stated linear lower bound for all sufficiently
large $t$ at fixed $y$.

Choose $y$ along the good progression so that no edited $v\in(y,Ly]$ can
occur. Such a visit requires $i\le b^{-1}\log(2L)$ and $v/y$ within $O_L(1/y)$
of one of finitely many ratios $2^i/3^h$ by (5). On each covering sequence
$z_n/(3/2)^n$ tends to a positive constant since the successive logarithmic
changes are $O(1/z_n)$, summable. Consequently $\log y$ modulo $\log(3/2)$
would have to approach a finite set. The good progression is dense on this
circle on every tail by irrationality, so a subsequence avoids fixed
neighborhoods of the set. The path from $y$ down to $z$ uses only unchanged
halvings. This proves a positive logarithmic lower mass and thus positive
density by (4). For internal connectivity use the indicator of the component
of the fixed vertex in each finite box. It converges pointwise to the full
indicator since any connection uses a finite path. Lemma 2 at both octave
endpoints finishes the proof.

## 5. The merger bound

**Lemma 4.** For fixed integer $k$, on all but $O_k(2^r/\sqrt{1+r})$ residues
modulo $2^r$ the starts $x,x+ck$ reach the same value with the same odd count
after $r$ base steps, identically on all lifts.

**Proof.** Equal counts give the same slope on every lift, so
the test depends only on the residue. Since $c$ is odd, writing
$x=cu$ permutes residues and $T_c(cu)=cT_1(u)$ on integers.
Take positive lifts for $u,u+k$ and apply
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|the counted merger bound of L14135]]
at initial gap zero and intercept $k\ne0$. Equality of counts makes the
endpoint
difference independent of the common choice of lift, including
when $c<0$. For $k=0$ the conclusion is immediate.

Therefore for admissible $f$ with $|f|\le1$, the sum of $|f(x+c)-f(x)|$
through $X$ is $O(X/\sqrt{1+\log X})$, ignoring invalid arguments. Use
$r=\lfloor(\log X)/4\rfloor$, Lemma 4 on full blocks, and the replacement
error of Lemma 2 on both inputs. For $D$ compare $3x+c$ to $3x+2c=T_c(2x+c)$
and $2x+c$ to $2x$. These are injective substreams, with one-step cost
$O(1+\log X)$ at large $X$. On dyadic octaves this proves the upper bounds,
including powers by boundedness. Indeed in octave $i$ the unweighted
difference sum is $O(2^i/\sqrt i)$, so the energy costs $O_p(1/\sqrt i)$
there. Summing through $\log N$ suffices. This merger estimate alone does not
force true label disagreements.

## 6. A quantitative rotation estimate

**Lemma 5.** For all sufficiently large integers $q$ and every integer $p$,
$$
 |q\theta-p|>q^{-300}.                                           \tag{6}
$$

**Proof.** Since $1<\theta<2$, outside $q<p<2q$ the distance is at least
$q\min(\theta-1,2-\theta)$. In the remaining range put
$$
 P(x)=(x-2)^2(x-3)^3(x-4)^2(5x-12),\quad
 n=8\lceil\log(16q)\rceil,\quad D_n=\operatorname{lcm}(1,\ldots,4n+1).
$$
We will combine two integrals whose logarithmic terms give the desired linear
form and whose signs prevent cancellation.

For $200\le k<400$ let $m_k(a,b)=\max(|ak-100b|,|a(k+1)-100b|)$. On
$[k/100,(k+1)/100]$ each $|ax-b|$ is at most $m_k(a,b)/100$ and $x\ge k/100$.
Thus
$$
 \left|\frac{P(x)}{x^4}\right|\le U_k
 =\frac{m_k(1,2)^2m_k(1,3)^3m_k(1,4)^2m_k(5,12)}{100^4 k^4},
$$
$$
 \max_{200\le k<400}U_k=U_{364}=\frac{441045}{127848448}<\frac1{288}.
$$
The finite comparison uses only integers. For each of the 200 indices multiply
the numerator by $127848448$ and subtract it from $441045(100k)^4$. The
minimum is zero at $k=364$. On $[13/5,27/10]$ the four absolute linear factors
are at least $1/2,1/4,1,1$, respectively, and $x^4\le81$. There
$|P(x)/x^4|\ge1/20736>2^{-15}$.

Write $(3-x)P(x)^n=\sum_{j=0}^{8n+1}c_jx^j$ and $C=c_{4n}$. Multiplying the
sums of absolute coefficients of the factors gives
$|C|\le4(3^2 4^3 5^2\cdot17)^n<4\cdot2^{18n}$. For $(a,b)=(2,3),(3,4)$ we have
$$
 I(a,b)=\int_a^b (3-x)P(x)^n x^{-4n-1}\,dx=C\ln(b/a)+R(a,b),
$$
$$
 R(a,b)=\sum_{j\ne4n}c_j\frac{b^{j-4n}-a^{j-4n}}{j-4n}.
$$
We claim $D_n R(a,b)\in\mathbb Z$. Each $|j-4n|$ in the sum divides $D_n$. For
$j<4n$ we also need $y^{4n-j}\mid c_j$ at $y=2,3,4$. For a prime $\ell\mid y$
write $e=v_\ell(y)$ and give each factor $ax-b$ of $P$ weight
$\min(v_\ell(b),e)$. Counting multiplicities, the weights sum to $5,4,8$ at
$2,3,4$, respectively, hence at least $4e$. In any term contributing to $c_j$,
at most $j$ of the factors of $P^n$ supply their linear term. Each such choice
loses at most $e$ in the valuation bound, and the extra factor $3-x$ can be
ignored. This leaves valuation at least $(4n-j)e$ term by term, proving the
claim.

For $L(m)=\operatorname{lcm}(1,\ldots,m)$ we have $L(m)\le4^m$. Indeed for
$m\ge2$ put $r=\lceil m/2\rceil$. Then $L(m)$ divides $L(r)\binom mr$. For
each maximal prime power $\ell^s\le m$ above $r$, its predecessor $\ell^{s-1}$
is at most $r$. Counting multiples of $\ell^i$ in the factorials gives the
binomial valuation as the sum over $i\ge1$ of
$$
 \lfloor m/\ell^i\rfloor-\lfloor r/\ell^i\rfloor-\lfloor(m-r)/\ell^i\rfloor.
$$
The summands are nonnegative and the one at $i=s$ is one. Also
$\binom mr\le 4^{m-r}$ by the binomial sum $2^m$, using the two equal central
terms for odd $m$. Induction from $L(1)=1$ gives the bound, so
$D_n\le4^{4n+1}$.

Now set
$$
 W=(2q-p)I(2,3)+(q-p)I(3,4)=C(q\ln3-p\ln2)+R,
 \qquad D_n R\in\mathbb Z.
$$
Since $n$ is even the integrals have signs $+,-$, respectively, matching their
multipliers. The first multiplier is at least one. On the lower-bound interval
of length $1/10$ we have $(3-x)/x\ge1/12$, while on $[2,4]$ we have
$|3-x|/x\le1$. Hence
$$
 2^{-15n}/120\le W\le 2q\,288^{-n},\qquad
 D_nW\le8q(8/9)^n<1/2
$$
by $(9/8)^8>2$ and the choice of $n$. If $R\ne0$ then
$|W-R|\ge1/D_n-W>1/(2D_n)\ge2^{-8n-3}$. If $R=0$ then
$|W-R|=W\ge2^{-15n}/120$. In either case $C\ne0$. Dividing by $|C|\ln2$ and
using $\ln2<1$ and $n\le8\log q+40$ gives
$$
 |q\theta-p|\ge\frac{2^{-33n}}{480}
 \ge\frac{2^{-1320}}{480}q^{-264}>q^{-300}
$$
for all sufficiently large $q$. This proves (6).

## 7. Angular coordinates and intersections of merger failures

Let $\Omega=[0,1)\times(\mathbb Z/d)^\times$ with uniform probability, using
one residue 0 when $d=1$. For $s\in[0,1)$ and residue $r$, round $2^{i+s}$ on
the grid $2^i r\bmod d$ down if $c>0$, up if $c<0$. Call the result $n_i$ and
put $G_i(s,r)=f(n_i)$. Only large positive indices will be used. Write
$$
 P(s,r)=(s+\theta-e,3\cdot2^{-e}r\bmod d),\qquad
 e=\lfloor s+\theta\rfloor .                     \tag{7}
$$
It preserves the measure by translation and permutation. Here $P$ denotes the
transformation and $V_i$ below denotes a grid difference, independently of the
notation in Sections 3 and 6. Each point $n$ in the grid costs at most
$2d/(n\ln2)$ in $s$-measure for large $i$. Averaging over residues and using
(4) by partial summation gives the mean on $\mathcal S$ divided by its
density, since the interior cell lengths are $d/(n\ln2)+O_d(n^{-2})$. This
also holds for the finite terminal indicators by Lemma 2 uniformly at bounded
shifts, with only $O_d(1)$ endpoint cells. Indeed for any uniformly bounded
box function the induced distribution of $n_j$ differs in total variation by
$O_d(2^{-j})$ from the normalized reciprocal law on this octave in
$\mathcal S$, by summing cell errors and normalizing. This allows (18) and
(19) below to be read as the variance assertion of part (b). A fixed pin and
any specified qualifying member of its component are connected inside all
sufficiently large boxes by a fixed path. Thus for terminals of positive full
component densities $\delta_0,\delta_1$ in $\mathcal S$ and
$\sigma=|\mathcal S\cap[1,d]|/d$, a separating voltage satisfies
$$
 \operatorname{Var}(G_j)\ \ge\ \delta_0\delta_1/\sigma^2+o(1).  \tag{8}
$$
Use half the expected squared difference of two independent samples. Finite
voltages can be clipped to $[0,1]$ without increasing their cost.

Normalize $|f|\le1$ for Sections 7 to 9. Doubling the rounded grid cell gives
two consecutive cells at the next scale, so the next grid point is $2n_i$ or
$2n_i+c$. Put $B(n)=f(2n+c)-f(n)$, $V_i=G_{i+1}-G_i$. For labels exactly
invariant on the relevant unedited rows we have
$$
 B(2n)=D(n),\qquad B(2n+c)=D(3n+2c)-D(4w),\quad w=4n+3c.       \tag{9}
$$
Indeed remove twos from the odd step at $4n+c$ for the first. For the second
use $f(2n+c)=f(3n+2c)$ and $f(12w+c)=f(9w+c)=f((9w+c)/4)=f(3(3n+2c)+c)$. For
admissible functions these equalities have error $O(1/n)$ except on fixed
affine preimages of $Z$, and the same is true of $D$ at odd arguments. Each
such exceptional set contributes $O(2^{-i})$ per octave in harmonic weight.
The three arguments for $D$ are injective on their branches, have ratio to the
$B$ input between $1/3$ and 12 eventually and preserve membership in
$\mathcal S$ (all multipliers involved are units there). Thus with
$$
 b_{i,p}=\sum_{\substack{x\in\mathcal S,\ 2\mid x\\2^{i-4}\le x<2^{i+6}}}
                 |D(x)|^p/x
$$
we have $\|V_i\|_p^p\ll_p b_{i,p}+2^{-i}$, by
$|\sum_{l=1}^m a_l|^p\le m^{p-1}\sum|a_l|^p$. In particular
$$
 \|V_i\|_1+\|G_i\circ P-G_i\|_1\ll i^{-1/2}.                   \tag{10}
$$
For the second term, $n_{i+e}(P(s,r))$ equals $3n_i+lc$ for $l=0,1,2$. Use the
shift and $D$ estimates after Lemma 4 on injective substreams, then at most
two vertical changes. This argument also proves the first term directly by
comparing $2n_i$ and $2n_i+c$.

The key gain concerns the averaging operator
$$
 \mathcal A_H g=H^{-1}\sum_{h=0}^{H-1} g\circ P^h .
$$
We will apply it to absolute vertical differences.

**Lemma 6 (sparse rotations).** Suppose $i^{1/4}\le H\le i/128$ and $i$ is
sufficiently large. Then
$$
 \|\mathcal A_H |V_i|\|_2^2
 \ \ll\ H^{-1/2}\exp(100\sqrt{\ln i})\,\|V_i\|_2^2+i^{-20}.
 \tag{11}
$$
The assertion is uniform also in the allowed finite boxes for $i\le 2j$.

**Proof.** Write $L_*=\lfloor i/128\rfloor$. For $0\le L\le L_*$ let $M_{i,L}$
indicate failure of equal-count merger of $2n_i,2n_i+c$ by base time $L$. For
$L=0$ this is one. These indicators decrease in $L$. Off $M_{i,L_*}$ the
actual difference $V_i$ is negligible in squared mean. Indeed the two starts
are $\gg 2^i$ and the base steps can shrink by at most a fixed additive
constant beyond halving, so all intermediate values are $\gg 2^{i-L_*}$. The
telescoped error is $O(L_*2^{L_*-i})$ unless an edit is encountered. At most
$O(i L_*2^{L_*})$ grid points meet one by inverse branching and sparse counts,
giving exponentially small measure. On odd-child cells the comparison uses
$f(2n_i)=f(n_i)$, and elsewhere $V_i=0$.

Put $k=\lceil\sqrt{\ln i}\rceil$. We prove
$$
 \int (\mathcal A_H M_{i,L_*})^k\le (C\sqrt k/\sqrt H)^k              \tag{12}
$$
for a fixed $C$. Take sorted shifts $0\le h_1\le\cdots\le h_k<H$. For $l<k$
put $g_l=h_{l+1}-h_l$. Ignore index $l$ if $g_l<1000 k\log i$, otherwise
shorten its test to $L_l=\lfloor g_l/8\rfloor$. Keep the last test at
$L_k=L_*$. This bounds the intersection from above.

For fixed residue $r$, split the $s$ interval at changes of
$e_l=\lfloor s+h_l\theta\rfloor$ into at most $k+1$ pieces. Write $x=2^{i+s}$,
so $ds=dx/(x\ln2)$. At shift $h_l$ the argument to round is $\alpha_l x$,
$\alpha_l=3^{h_l}2^{-e_l}$, on a fixed residue grid. Each retained test is
periodic in $\alpha_l x$ with period $d2^{L_l}$. On the unit circle coordinate
$y_l=\alpha_l x/(d2^{L_l})$ it is a union of at most $2^{L_l}+1$ intervals.
Its mean is at most $C/\sqrt{L_l}$ by Lemma 4, since as $n$ runs through a
grid period $2n\bmod 2^{L_l}$ samples even residues twice.

Here are details ensuring simultaneous averaging even with a growing number of
tests. A union of $m$ intervals can be majorized by a nonnegative
trigonometric polynomial of degree at most $\lceil 2^{L_l}i^{200k}\rceil$ of
mean at most the given mean plus $O(i^{-80k})$ in this application. Enlarge by
distance $\delta=2^{-L_l} i^{-90k}$ and convolve with
$$
 F_n(t)=n^{-1}\left|\sum_{u=0}^{n-1}e^{2\pi iut}\right|^2,
 \qquad n=\lceil 2^{L_l}i^{200k}\rceil.
$$
The kernel integrates to one by expansion. Outside distance $\delta$ its
integral is at most $1/(n\delta)$ by summing the geometric series and
$|\sin\pi t|\ge2\|t\|$ for distance to the nearest integer. Divide the
convolution by $1-1/(n\delta)$. The area increase from enlargement is at most
$2m\delta$. This proves the majorization, with sup norm at most two.

Only the all-zero choice of Fourier indices gives frequency zero in $x$. In a
relation take the first retained index with nonzero Fourier integer $v_l$.
After clearing powers of two and $d$, if a later nonzero occurs, reduction
modulo $3^{g_l}$ after dividing by $3^{h_l}$ forces $3^{g_l}\mid v_l$. But
$|v_l|\le\lceil 2^{L_l}i^{200k}\rceil<3^{g_l}$. A single term cannot vanish.
Thus over the common period $d2^{\max_l(e_l+L_l)}$ only the product of the
means remains. The period is at most $d2^{i/16}$ for large $i$, and the
incomplete periods across all pieces have total normalized error
$O((k+1)2^k 2^{-15i/16})$, using $ds\le dx/(2^i\ln2)$. This estimate used the
majorants only on their own pieces, with a constant bound on the total
rescaled length.

Hence, apart from exponentially small error, the intersection measure is
bounded by
$$
 \frac{C}{\sqrt i}\prod_{l<k}\phi(g_l),\qquad
 \phi(g)=
 \begin{cases}1&g<1000 k\log i,\\ C/\sqrt g&\text{otherwise}.\end{cases}
$$
For sorted tuples the sum of the gaps is $<H$. With $\lambda=k/H$,
$$
 \sum_{g\ge0}\phi(g)e^{-\lambda g}\ll k\log i+\sqrt{H/k}
 \ll\sqrt{H/k}
$$
by comparison with the integral of $t^{-1/2}e^{-\lambda t}$ and
$H\ge i^{1/4}$. To sum over tuples allow $H$ first choices, multiply by $e^k$
to remove the constraint via the exponential weight, and by $k!$ for sorting.
After division by $H^k$ it gives
$$
 \int(\mathcal A_H M_{i,L_*})^k \le
 \frac{C k! e^k}{\sqrt i}\left(\frac{C}{\sqrt{Hk}}\right)^{k-1}
 +O(2^{-i/2})\le (C'\sqrt{k}/\sqrt H)^k .                      \tag{13}
$$
This establishes (12). By Markov the event where the averaged mask exceeds
$\exp(100\sqrt{\ln i})/\sqrt H$ has measure $\le i^{-30}$ eventually. On its
complement apply Cauchy-Schwarz in the form
$|\mathcal A_H(M |V_i|)|^2\le(\mathcal A_H M)\mathcal A_H(|V_i|^2)$, then
integrate. On the exceptional set use boundedness. The discarded part is
exponentially small by contraction. This proves (11).

## 8. Stopping the scale recursion

Let $\Delta_m$ be averaging on dyadic intervals of $s$ of length $2^{-m-1}$
minus averaging on their parents of length $2^{-m}$, separately on each sheet.
These are orthogonal projections by direct integration. Write
$$
 r_m=\lceil\exp(2000\sqrt{\ln m})\rceil,\quad
 H_m=\lfloor\min(m/512,j^\beta)\rfloor,\quad
 1/3<\beta<1 .
$$
All assertions from now on concern sufficiently large $j$ and
$M_0\le m\le 2j$. Thus $r_m=o(m)$ uniformly in the tail. All logarithms in
this expression for $r_m$ are natural.

**Lemma 7 (one resolution).** Uniformly in this range,
$$
 \|\Delta_m\mathcal A_{H_m}G_j\|_2
 \le \sum_{|i-m|\le 2r_m}\|\mathcal A_{H_m}|V_i|\|_2+O(m^{-10}).
 \tag{14}
$$
When $j<m+r_m$ use only indices between $j$ and $m-r_m$ if $j\ge m-r_m$. If
$j<m-r_m$ the sum can be omitted.

**Proof.** Use $W_t=t-\theta J_t$ for a fair walk. Along a word with $J_t$ odd
steps the angular sample at scale $j$ is moved to the grid rounding of
$$
 2^{j+s-W_t},\qquad
 \text{residue } 2^{j-t}3^{J_t}r \bmod d.
$$
This is the continuous multiplicative motion, with no affine offset.
Equivalently the sample is $G_{j+\lfloor s-W_t\rfloor}(P^{J_t}(s,r))$. First
average over the initial rotations $P^h$, $0\le h<H_m$, using the rotated
angle and residue in place of $(s,r)$. For $j\ge m+r_m$ stop at the first $t$
when $j-W_t\le m+r_m$, or after $100j$ steps, or if $j-W_t> 3j/2$. The
stopping rule is independent of the angle and initial rotation. The two
truncation events have probability $O(e^{-c_1 j})$ for some $c_1>0$. For the
time cap use positive drift $\gamma>1/10$ and the fair-bit exponential bound.
For the upward exit use
$\mathbb E 2^{-\lambda W_t}=[2^{-\lambda}(1+3^\lambda)/2]^t$ with bracket
below one and sum over dates. A nontruncated exit has
$j-W_t\in(m+r_m-1,m+r_m]$ except for immediate equality.

We justify comparison to this random average **only after interval
averaging**. On an angular subinterval of length $\le2^{-m}$ on which the
initial rotation has no wrap, write $z=j-W_t$ at a pre-stop state,
$y=2^{z+s'}$ with $s'$ the rotated angle. The discrepancy between the current
function and the half sum of its two children, integrated over that
subinterval, is
$$
 \ll 2^{-m}\exp\big(-10^{-5}\ln^2(2+z-m)\big).                 \tag{15}
$$
Here the grid before rounding is a fixed residue $a_0$ modulo $d$ and the
children round $y/2$ and $3y/2$ on residues $a_0/2$ and $3a_0/2$. To see (15),
first integrate in $dy$ on any prefix. Each full cell has length $d$, with
bounded endpoint error. Split the sum of the parent labels by parity. Even
outputs give exactly the first child's grid sum up to bounded endpoints. The
odd outputs occur on the second child's grid restricted to one class modulo
three, with bounded endpoint errors from $c$. They have to give one third of
its grid sum. The scaling factors are exactly these because the two child
integrals are weighted by $1/2$ and the slopes are $1/2,3/2$. Replacing odd
labels by their actual outputs costs $O(1)$ here, by admissibility and the
bounded number of edits per octave. For the one-third comparison apply (3) to
the second grid at depth $v=\lfloor(z-m)/4\rfloor$, replacing by $f(T_c^v n)$.
Intermediate values are $\gg 2^{z-v}$ and $\ll 2^{z+v+O(1)}$, within the box
for the stated stopping rule. At most $O((v+1)^2 2^v)$ starts encounter edits
by inverse branching (there are $O(v+1)$ relevant octaves). The remaining
error per start is $O((v+1)2^{v-z})$. The grid length is $O(2^{z-m}+1)$.
Partial summation against $1/(y\ln2)$ costs $O(2^{-z})$ times the prefix
bound, giving (15). The estimate is absolute even for subintervals much
shorter than $2^{-m}$. A wrap of the initial rotation requires at most two
pieces.

The expected number of visits to each strip of width one for $j-W_t$ is
uniformly bounded by the first-entrance argument of Lemma 3. Summing (15) by
strips and dividing by the parent or child interval length therefore costs
$$
 O\left(\sum_{a\ge r_m-2}\exp(-10^{-5}\ln^2(2+a))\right)=O(m^{-20})
$$
by integral comparison, since $10^{-5}\cdot2000^2=40$. Telescoping the stopped
conditional averages proves that the dyadic differences of the initial average
and the stopped average differ by this much plus exponentially small error.

At a successful exit the grid index is one of $m+r_m-1,m+r_m$. Replace it by
$m-r_m$ by telescoping vertically. In the average over $h$ all intermediate
vertical terms through index $m+r_m-2$ occur with the same rotated argument
$P^{J_t+h}$. The possible final term at $i=m+r_m-1$ has an indicator depending
on the rotated angle. Taking absolute values before averaging bounds each
term, including the possible final one, by $\mathcal A_{H_m}|V_i|$ composed
with the common rotation. The common random rotation $P^{J_t}$ is an isometry.
Finally $G_{m-r_m}$ is a step function with $O_d(2^{m-r_m})$ jumps. After any
rotation, in each sheet the number of jumps is still $O_d(2^{m-r_m})$, since
each power has at most two pieces there. Its $\Delta_m$ norm is
$O_d(2^{-r_m/2})$ by counting the cells meeting jumps. If $j<m+r_m$ the same
direct vertical replacement suffices, or directly count jumps if $j<m-r_m$.
This proves (14) with absolute values inside the vertical averages, as used
below.

## 9. Variance and capacity

### The coarse average

Let $\Pi_m$ average on dyadic intervals of length $2^{-m}$ separately on each
sheet. Uniformly for $J\le j\le2J$,
$$
 \|\Pi_{M_0}G_j-\mathbb E G_j\|_2=o(1).                          \tag{16}
$$
For $d=1,5,7,17$ respectively use
$$
 (b,l,u)=(1,1,0),(1,4,3),(2,3,1),(2,8,7).
$$
The unit residues have unique representations $3^z 2^v$, $0\le z<b$,
$0\le v<l$, and $2^l=1$, $3^b=2^u$ modulo $d$, directly by enumeration.
Identify $(s,3^z2^v)$ for fixed $z$ with $s-v$ on a circle of length $l$. The
wrap in $s$ cancels the change $-e$ in $v$. Thus $P$ cycles the $b$ circles,
and $P^b$ on each circle is rotation by $b\theta-u$. After scaling the length
to one call this increment $\alpha$.

Put $R=2^{3M_0}$. Pigeonholing $0,\alpha,\ldots,R\alpha$ gives $1\le h\le R$
with $0<\delta=\|h\alpha\|\le1/R$. Since $\alpha=(b\theta-u)/l$ is irrational,
$h$ tends to infinity as $R$ grows. For a nearest integer $k$ to $h\alpha$,
Lemma 5 with $q=bh$ and $p=hu+lk$ gives
$$
 \delta=\frac{|bh\theta-hu-lk|}{l}>\frac{(bh)^{-300}}{l}\ge\frac{(bR)^{-300}}{l}
$$
eventually by (6). Average the powers $P^{bhv+z}$ for
$0\le v<\lfloor1/\delta\rfloor$ and $0\le z<b$. Their exponents are
$O_d(R^{301})=O_d(J^{903/C_0})$ by (2), hence at most $j^{1/4}$ eventually
since $903/C_0<1/4$ and $j\ge J$. Telescoping (10) therefore changes $G_j$ by
$O(j^{-1/4})$ in $L^1$ under this average. On a coarse test bounded by one,
averaging by the inverse powers is uniformly within $O_d(2^{M_0}\delta)$ of
its mean. Indeed on each circle the mesh of spacing $\delta$ has one remaining
gap of length at most $2\delta$ and sampling error at most $4\delta$ per
interval. The test is constant on $O_d(2^{M_0})$ intervals and the circle
average over $z$ gives the full mean. Test against the sign of
$\Pi_{M_0}G_j-\mathbb E G_j$. Moving the powers across the integral gives
convergence in $L^1$, hence (16) by boundedness.

### Choosing an octave

To handle large $p$ we select $j$ in $[J,2J]$. Denote by $\mathcal E_p$ the
total bridge cost in the box or through departures $N$. In deriving (18) and
(19) we can suppose $\mathcal E_p\le\ln J$. Otherwise their right sides
already dominate the bounded variance since $M_0\asymp\ln J$. We show that for
some $j$ in this range
$$
 \|G_j\circ P-G_j\|_1\ll_p
 (1+\ln J)^{2} J^{-(p+1)/(2p)}.                              \tag{16a}
$$
First set
$$
 a_i=\sum_{\substack{n\in\mathcal S\\2^i\le n<2^{i+1}}}|B(n)|/n.
$$
The proof of (9) gives the same $p$th power estimate for $B$ under these
weights as for $V_i$, with $b_{i,p}$ and $O(2^{-i})$. The support estimate of
Lemma 6 before rotation applies on the whole octave for $B$ too. Indeed
$2n,2n+c$ merge outside a set of weight $O(i^{-1/2})$ by Lemma 4 with horizon
$L_*$, and the edit and transport errors have exponentially small weighted
mean. Hölder gives
$a_i\ll_p i^{-(1-1/p)/2}(b_{i,p}+2^{-i})^{1/p}+O(e^{-c_3 i})$ for some
$c_3>0$.

For $r_0=\lceil3\log J\rceil$ we have
$$
 \|G_j\circ P-G_j\|_1\ll
 2^{-r_0}+\sum_{|i-j|\le r_0+10}a_i+O(2^{-j}).
$$
As in (10) the two vertical corrections are covered by the $a_i$. The term
$D(n_j)$ costs at most the corresponding $B(2n_j)$ and the row errors by (9).
It remains to compare adjacent points $3n_j+lc$ and $3n_j+c$, $l=0,2$, on
their common grid modulo $d$. By injectivity and the cell bound we may sum
over all adjacent grid pairs at these heights with weight $O(2^{-j})$.

Give $y$ a parent. It is $y/2$ if even and $(y-c)/2$ otherwise. Along a grid
in steps of $c$ every two consecutive children of the form $2x,2x+c$ share a
parent. After $h$ steps the blocks are $2^h x+vc$ for $0\le v<2^h$, with
unique $x$ since $y$ determines $v$ modulo $2^h$ and $c$ is odd. Thus the
blocks partition each residue grid into consecutive strings, also for negative
$c$. All relevant ancestors stay positive and in $\mathcal S$ through depth
$r_0$. The proportion of pairs still straddling blocks at $r_0$ is
$O_d(2^{-r_0}+2^{-j})$. The child $2x$ costs zero and $2x+c$ costs $|B(x)|$.
At each earlier depth $h$ a given parent can occur at most $2^{h+2}$ times
among the two paths (each of its $2^{h+1}$ descendants lies in at most two
adjacent pairs), and the parents lie at heights comparable to $2^{j-h-1}$.
Telescoping to the common ancestor thus costs the indicated octave sums, with
bounded overlap over depths. The exceptional pairs cost at most two each. This
proves the comparison for either sign of $c$.

Average over $J\le j\le2J$. Each $a_i$ occurs $O(1+\ln J)$ times and
$\sum b_{i,p}\le11\mathcal E_p$ over the relevant range. Hölder in the index
bounds the average, apart from negligible terms, by
$$
 O_p\left((1+\ln J)J^{-(1-1/p)/2}
          ((1+\ln J)/J)^{1/p}\right)
$$
using the assumed cost bound. This proves (16a). The variance lower bounds and
limiting variances hold uniformly in this selection by Lemma 2.

### Summing the resolutions

Round each $H_m$ in (14) down to a power of two. This preserves the proof of
(14). For all $i$ in the sum, $i^{1/4}\le H_m\le i/128$ eventually because
$|i-m|=o(m)$, $\beta>1/3$ and $m\le 2j$. Each value of $H_m$ is used as one
group of resolutions. Within a group the sum of squared errors made in
replacing $\Delta_m G_j$ by $\Delta_m\mathcal A_{H_m}G_j$ is bounded by
$$
 \|G_j-\mathcal A_{H_m}G_j\|_2^2\le 2\|G_j-\mathcal A_{H_m}G_j\|_1
 \ll_p H_m(1+\ln J)^2 J^{-(p+1)/(2p)}
$$
by orthogonality and (16a). For $\beta<(p+1)/(2p)$ summing over distinct
powers of two costs $O_p((1+\ln J)^2 J^{\beta-(p+1)/(2p)})=o(1)$. The tail
beyond resolution $2j$ costs $O(2^{-j})$ in squared norm by the jump count for
$G_j$. Orthogonality here follows by integrating a finer difference on each
constant cell of a coarser one. The telescoping decomposition up to the final
averaging level is exact by $\Delta_m=\Pi_{m+1}-\Pi_m$.

Squaring (14), using Cauchy-Schwarz on its $O(r_m)$ terms and applying (11)
gives the following bound on $I=[M_0/2,2j]\cap\mathbb Z$.
$$
 \operatorname{Var}(G_j)
 \le o(1)+
 \sum_{i\in I}\frac{\exp(10000\sqrt{\ln i})}{\sqrt{\min(i,j^\beta)}}\,
                   \|V_i\|_2^2 .                               \tag{17}
$$
Indeed the range $m>j+r_m$ costs only the small error in (14), and for all
remaining $m$ we have $m+2r_m\le2j$ eventually. For any given $i$, the number
of contributing $m$ and their individual Cauchy factors are each
$O(\exp(2100\sqrt{\ln i}))$, since $m/i\to1$ in this range. The factors in
(11) fit the displayed exponential since $H_m\gg\min(i,j^\beta)$ there. All
squared errors with polynomial decay are summable with vanishing tails since
$M_0\to\infty$. This establishes (17) for the selected $j$ uniformly over
finite voltages in the assumed cost range. Grouping by powers of two charges
the approximation error only once per group.

For $1\le p\le2$ take $\beta=2/5$. Then $\|V_i\|_2^2\ll_p b_{i,p}+2^{-i}$. The
coefficient in (17) for $i\le j^\beta$ is decreasing eventually. For larger
$i$ its maximum is at most $j^{-\beta/2}\exp(10000\sqrt{\ln(2j)})$. The index
intervals for $b_{i,p}$ have multiplicity at most 11, and all their bridges
fit inside the finite box. Consequently we get
$$
 \operatorname{Var}(G_j)
 \le o(1)+\frac{\exp(30000\sqrt{\ln M_0})}{\sqrt{M_0}}\mathcal E_p .
                                                                  \tag{18}
$$
For $2<p<5$ choose $\max(1/3,1-2/p)<\beta<(p+1)/(2p)$. Lemma 4 bounds the
measure of the failure mask by $O(i^{-1/2})$ by the cell bound and complete
periods, including a negligible incomplete period. Off it $V_i$ is
exponentially small in squared mean as in Lemma 6. Hölder on the mask gives
$$
 \|V_i\|_2^2\ll_p i^{-(1-2/p)/2}(b_{i,p}+2^{-i})^{2/p}+O(e^{-c_2 i})
$$
for some $c_2>0$. Apply Hölder in the sum with conjugate exponent $q=p/(p-2)$
on the coefficients. Through $j^\beta$ their $q$th powers, omitting the
exponential, are $i^{-(1-1/p)q}$ with exponent $(p-1)/(p-2)>1$. The resulting
norm is bounded eventually by $M_0^{-1/p}\exp(20000\sqrt{\ln M_0})$. For
instance split into doubling intervals from $M_0/2$ and use
$\sqrt{a+b}\le\sqrt a+\sqrt b$ to sum a geometric decay times a fixed
subexponential factor. Beyond $j^\beta$ the bound is
$O_p(j^{1/(2q)-\beta/2}\exp(10000\sqrt{\ln(2j)}))$ since the remaining power
to sum is $i^{-1/2}$. This is polynomially small. Thus
$$
 \operatorname{Var}(G_j)
 \le o(1)+M_0^{-1/p}\exp(30000\sqrt{\ln M_0})\,\mathcal E_p^{2/p}.
                                                                  \tag{19}
$$
The $o(1)$ absorbs the summable $2^{-i}$ errors. At $p=5$ the two required
endpoints for $\beta$ coincide.

A fixed positive lower bound on the variance in (18) or (19) gives the lower
bound in (1) with (2). The exponential loss in the energy has constant $30000$
or $15000p$, and $10^6$ absorbs that loss and any fixed variance factor
eventually. This proves the lower assertions by (8). A full indicator of the
component of one pin separates and restricts to every smaller box, so Section
5 gives the upper bound. This proves part (b). A binary label as in part (a)
is itself a separating voltage for some such pins and $E_p=E_1$ for it. Apply
the lower bound at $p=1$ to obtain (1) for every power in part (a). For full
admissible functions one can replace the left sides by the limiting
conditional variance on $\mathcal S$ by (4) for
$f1_{\mathcal S},f^2 1_{\mathcal S}$ and grid integration. In particular the
lower mechanism requires no explicit dynamical classifier at high starts.

### Dirichlet forms and exact network interpretation

For a full departure cutoff first contract **all** dynamical components,
retaining parallel auxiliary edges and ignoring loops. For an internal cutoff
contract only the retained dynamical rows. In either graph put $w_e=1/x$ for
the bridge at $x$. The $p$-capacity of two disjoint terminal sets is the
infimum of $\sum w_e|\Delta v|^p$ with values zero and one on the sets. It is
also the infimum of $\sum w_e l_e^p$ over nonnegative lengths having path sum
at least one on every finite connecting path. Voltage differences are feasible
by telescoping. Conversely shortest distance from the zero set, capped at one
with value one if unreachable, has differences bounded by the given lengths by
concatenation. This proof works also for a countable network. If the two sets
exhaust the components there is just one voltage and the capacity is exactly
$E(N)$ on the full departure graph.

For $p=2$ the minimum $C$ on any finite active graph is its conductance.
Indeed clipping gives compactness and differentiating gives zero net current
at each free vertex for currents $w_e\Delta v$ oriented from higher to lower
voltage. Summing voltage times divergence gives total injected current $C$.
When $C>0$, dividing currents by $C$ gives unit flow of energy $1/C$ with edge
resistances $1/w_e$. Any unit flow has pairing one with voltage differences by
summing divergences, so Cauchy-Schwarz gives energy at least $1/C$. Thus
resistance is exactly $1/C$, with infinite resistance at $C=0$ (the terminals
are disconnected). For a finite departure cutoff on the countable quotient
remove isolated free vertices to obtain the same result. Part (b) gives the
eventual lower bound on this minimum, hence connectivity and resistance
tending to zero. A prescribed binary cut alone supplies only a trial upper
bound on the minimum.

At an unpinned vertex of positive degree with incident weights $w_i$ and
neighboring voltages $v_i$, the minimizing value is $\sum w_iv_i/\sum w_i$ and
substitution gives $\sum_{i<k} w_iw_k(v_i-v_k)^2/\sum w_i$. This gives exact
elimination for the quadratic energy. The elementary block estimate for
children $2n,2n+c$ with equal probabilities is
$$
 \mathbb E |f(n_h)-f(n_0)|^2\le
 \frac h2\sum_{i<h}\mathbb E|B(n_i)|^2.
$$
Telescope along a path, use Cauchy-Schwarz, and condition on each parent. It
holds for every tested slope with unchanged even rows.

For the exhausting internal forms there is also a direct convergence
statement. On $\ell^2(\mathbb N,2^{-n})$ set the quadratic form to $+\infty$
if any internal dynamical equality is violated, otherwise use just the
retained bridge energy. The increasing limit enforces all rows and counts all
bridges. For weak convergence of voltages each fixed coordinate converges, so
the liminf along expanding boxes dominates every fixed-box form, hence the
limit form. The constant sequence is a strongly converging recovery sequence
by monotonicity. These are the two Mosco conditions for the extended convex
energies, also with fixed terminal constraints. In the native case every
finite-energy component voltage is constant. Otherwise clip and rescale two
different values to zero and one, contradicting part (b). The same reasoning
applies on $\mathcal S$ when every component there contains a unit prime to
three. No density of the constrained domain in the ambient space is required
for this statement.

## 10. Critical gradient energy and escape

On odd returns $x\to y$ with total halving count $g$ the pinned displacement
satisfies $2^g q_y=3q_x$. Extend by $q_{2x}=2q_x$. With $u_x=q_x/x$ this gives
$$
 u_{Fx}=\beta_x u_x,\qquad
 \beta_x=1\ (2\mid x),\quad \beta_x=3x/(2Fx)\ (2\nmid x).
$$
We require $u$ bounded. Around a cycle the product condition for nonzero
displacement would equate a positive power of two to a power of three,
impossible. The zero propagates to all predecessors.

Here is a uniform bound on escaping paths for the stated laws. On octave
$[2^l,2^{l+1})$ look $l$ steps ahead. Since an escaping path is simple, at
most $O_F(l(l+1))$ of its sites there encounter an edit in those steps, by the
base growth bound $O_c(2^{2l+1})$ before the first edit and the count of
edits. Among the remaining sites, by parity bijection at most $2^l r^l$ starts
have more than $3l/5$ odd departures, where $r=(5/4)(2/3)^{3/5}<1$ by
exponential Markov. All remaining endpoints are distinct on the path and at
most
$$
 2^{l+1}(3^{3/5}/2)^l+|c|(3/2)^l
$$
by the affine iteration. After division by $2^l$ the last two terms have bases
$3^{3/5}/2<1$ and $3/4<1$. Summing all four bounds over $l$ gives a uniform
finite bound $K_F$ on the path reciprocal sum. Since the odd numerator errors
$c_x=2Fx-3x$ are bounded, $|\ln\beta_x|\le C/x$ for large odd $x$. Thus on
escaping components $A_x=\prod_{i\ge0}\beta_{F^i x}$ is bounded above and
below by positive law-dependent constants. Since $A_x=\beta_x A_{Fx}$, the
transport there is equivalent to constancy of $A_xu_x$ per component. In
particular a single escaping component gives a nonzero bounded mode by taking
this constant one there and zero elsewhere. The functions $u$ and $|u|^p$ are
admissible for $p\ge1$ by the row equation, boundedness and Lipschitz
continuity on the bounded range. Thus (4) defines $d_p=d_{|u|^p}$. If an
active escaping component contains a vertex prime to three, Lemma 3 and the
uniform bounds on $A_x$ give $d_p>0$. This applies to every nonzero mode for
the native law and for the escaping chain edits with all odd outputs prime to
three.

Writing $b_p=b_{|u|^p}$ from (4), for any fixed $1\le p<\infty$ we obtain
$$
 \sum_{x\le N} x^{p-1}|u_{Fx}-u_x|^p
 =\frac{|c|^p d_p}{2\cdot3^p}\ln N+K_p+o(1),                    \tag{20}
$$
$$
 K_p=\frac{|c|^p(b_p+d_p\ln2)}{2\cdot3^p}+
 \sum_{x\ \mathrm{odd}} |u_x|^p
 \left[x^{p-1}|1-\beta_x|^p-\frac{|c|^p}{3^p x}\right].
$$
Indeed on unedited odd sites $|1-\beta_x|=|c|/(3x+c)$ so the bracket is
$O_{p,c}(x^{-2})$ by the mean value theorem. Edited sites cost $O_{F,p}(1/x)$
on a summable set. Even terms vanish and the odd harmonic sum of $|u|^p$ is
the full sum less half the sum to $N/2$, since $u_{2x}=u_x$. This proves (20),
including absolute convergence of the correction.

For $c=1$ with a retained cycle at 1 write $\delta$ for its basin density and
$B=\|u\|_\infty>0$. For the normalized function $f=u/B$ the variance tends to
$(d_2-d_u^2)/B^2\ge\delta d_2/B^2$ by Cauchy-Schwarz off the zero component.
Also $d_2/B^2\ge (d_p/B^p)^{2/p}$ for $p\le2$ by the power mean inequality,
and $d_2/B^2\ge d_p/B^p$ for $p\ge2$ by boundedness. Thus for $1\le p<5$,
writing $a_p$ for the coefficient of $\ln N$ in (20), the direct coupling is
$$
 \delta\left(\frac{2\cdot3^p a_p}{B^p}\right)^{\max(1,2/p)}
 \ \le\ o(1)+ e^{30000\sqrt{\ln M_0}}\,
 \left(\frac{E_p(u,N)}{B^p\sqrt{M_0}}\right)^{\min(1,2/p)} .       \tag{21}
$$
This follows from (18) and (19) since $E_p(u/B,N)=E_p(u,N)/B^p$. For $a_p>0$
it gives the lower estimate of (1), since the fixed positive left side absorbs
the same loss as in (18) and (19). The upper estimate follows from
admissibility in Section 5. This proves part (c) and applies even when the
amplitudes accumulate at zero. For a binary separation of cyclic components
the bridge lower bound still holds, but the corresponding homogeneous mode is
zero on both. The two bounds for cuts apply to both types of components. No
equality of their growth rates follows. Both L526 and L529 remain open.
