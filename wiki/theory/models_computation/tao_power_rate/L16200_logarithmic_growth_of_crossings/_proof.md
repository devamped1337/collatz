---
name: theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_proof
desc: |
  Positive terminal mass forces variance. Signed sums over cells with a common endpoint control the coarse scales, and a merger bound charges the remaining variance to even bridges.
tags: []
sources: []
created: 2026-12-27T11:49:54Z
updated: 2026-12-27T11:49:54Z
---

# theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_proof

***

For [[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_index|L16200]] we first show that each eligible terminal
controls a positive proportion of the sample. A merger estimate then bounds
the upper crossing mass. To obtain the lower bound we compare variance
across scales with the bridge cost. The key cancellation takes place in
signed sums over pairs having a common endpoint. The estimates through
(18) apply to bounded real admissible functions, including voltages on finite boxes.

## 1. The two scales

Write $\log=\log_2$, $\ln$ for natural logarithms, $\theta=\log 3$, $\gamma=1-\theta/2$.
Put $T_c(2n)=n$, $T_c(x)=(3x+c)/2$ for odd $x$, with $c\in\{-1,1,5,7,17\}$. The native
map has $c=1$. The actual law $F$ can include the edits in §2. Two starts are in the
same component when their forward paths meet, possibly at different times. This is an
equivalence since the tails after a meeting agree. A component has a unique cycle or all
its paths are simple and leave every finite set. Put
$$
 D(x)=f(3x+c)-f(x),\qquad E_p(f,N)=\sum_{2\mid x,\ 1\le x\le N}|D(x)|^p/x .
$$
For a binary label, all positive powers of $|D|$ agree. Write $E(N)$ for this common
value. The native hitting cut uses the
indicator of the complement of the basin of 1.

For the full binary cut under the separation condition in §2 we will prove, eventually,
$$
(\log N)^{1/500}\le E(N)\ll\sqrt{\log N}.                    \tag{1}
$$

We will prove the stronger lower bound $\mathcal L_p(N)$ with $p=1$, where
$$
 J=\lfloor(\log N)/10\rfloor,\quad T=\lfloor(\log J)/100\rfloor,\quad
 M_0=\lfloor 2^{201T/500}\rfloor,\quad
 \mathcal L_p(N)=\sqrt{M_0}\exp(-10^6(1+p)\sqrt{\ln M_0}).          \tag{2}
$$

Here $M_0$ denotes the $M$ in the statement, to distinguish it from masks. For each
fixed finite $p$ we have $\ln M_0=(201/50000)\ln\log N+O(1)$ and
$\ln\mathcal L_p(N)=(201/100000+o(1))\ln\log N$. This implies (1) since $201/100000>1/500$. The onset depends on the law, pins, and exponent. The proof by compactness does not give a numerical threshold.

## 2. Allowed changes and controls

Allow finitely many odd edits with positive integral outputs for every $c$. For $c=1$
also allow bounded changes, still with positive integral outputs, of the odd numerator
on a subset $Z$ of a finite union of
chains and finite sets, with chains satisfying
$$
 z_{i+1}=(3z_i+b_i)/2,\quad |b_i|\le C,\quad z_{i+1}\ge4z_i/3.
$$
Use $Z$ for all changed departures. Thus there are $O(1)$ per octave and
$\sum_{z>L,\ z\in Z}1/z=O(1/L)$. Denote the actual map by $F$ and keep the **base**
bridges. Write $d=|c|$ and work on $\mathcal S=\{n\ge1:(n,d)=1\}$, all integers if
$d=1$. For $d>1$ we require the edits to preserve this set and its complement. The lower
bound uses only bridges in $\mathcal S$. For the upper bound on free capacity one can
take voltage zero off $\mathcal S$. For the free voltage estimate the two pinned
components must each contain a member of $\mathcal S$ prime to three. The same condition
on a zero and a one suffices for any full binary component label. The directional
formula for the full cut always uses the mean on all positive integers. For a
numerator-only cut extend the label by zero to other integers. The unit condition always
holds for the native law since every odd output is prime to three. When 1 returns, its
hitting set is a component.

For an internal box $[1,N]$ impose equality at the ends of each row
$x,Fx$ retained with both endpoints in the box. For the full convention
impose all dynamical equalities. In both conventions the selected
zero and one components refer to the full dynamics.

For an odd lap with multiplier $a$, number of odd departures $l$,
and total halving count $G$, multiplication of the homogeneous
transport equations $2^g q_y=a q_x$ gives obstruction $2^G-a^l$.
Use the slope of the transport even on the trap. The following
controls specify when separation and the analytic hypotheses hold.

| Control | Scope and checks |
|---|---|
| $3x-1$ | Laps at 1, 5, and 17 have obstructions $-1,-1,-139$. The pins 1 and 5 qualify for (1). |
| $3x+5$ | At 19 the obstruction is 5. Odd 1 returns with gap 3. Both pins are units modulo 5 and 3. Multiples of five never hit 1 and contribute zero to its cut. Separation by divisibility alone would have zero cost. |
| $3x+7$ | At 5 the obstruction is 7. The hitting cut for 1 is transient since $1\to5$ and 5 cycles without 1. For that cut only, replace the row at 1 by a trap. The labels are unchanged and the estimates apply to the edited graph with pins 1, 5. No assertion that these pins are distinct components of the original law. |
| Rational $Q_{>1}$ | Work separately on each reduced odd-denominator lattice, using the numerator as height and for the reciprocal weights. Odd numerator evolution at denominator $d=5,17$ is exactly the odd return of $T_d$ on $\mathcal S$, since $3$ is a unit modulo $d$. Obstructions at $1/17,19/5$ are 119 and 5. At denominator 17 there are disjoint shortcut laps of lengths 7 and 31 at numerators 1 and 25. Use pins 1 and 25 there, 1 and 19 at denominator 5. No global rational counting measure is assumed. |
| $5x+1$ | Obstructions at 1, 13, and 17 are 7, 3, 3. The drift $1-(\log 5)/2$ is negative and the square-root contraction in §5 fails. Graph reduction, binary telescoping and finite probes still apply. No inference of divergence at 7 from 200 odd steps. |
| 445 | Native odd return $(167,3)$. The relaxed returns $(83,4),(41,5)$ have numerator residuals $-8,-24$. Each separate replacement has $l=17,G=27$, obstruction 5077565, and gives (1) for 1 versus 445. The union of the arrows is not a function. |
| $T_M$ | At $M=10^{12}+3$ the trap obstruction is $-1$. Its native first visit to 1 takes 162 shortcuts. Use pins 1 and $M$ after this edit. For either $z=445$ in the respective edits or $z=M$, $(z-1)/3$ and $2z$ give opposite crossings, since $(z-1)/3$ and $6z+1$ reach 1 avoiding $z$. |
| Edited chains | From an odd integer prime to three above 9 take the odd one of $(3x\pm1)/2$, keeping the native law off the chain. Alternatively for positive $Q$ divisible by three, $s=v_2(Q)$, start at an odd integer prime to three above 9, $-1\bmod 2^{s+1}$ and add zero or $Q$ to $T_1 x$ to preserve that class. Indeed $T_1x+1=3(x+1)/2$. Outputs remain units prime to three and increase by at least $4/3$, proving escape. Finite unions with consistent choices and finitely many linking edits preserving the chosen ray are covered. Use a retained 1 and an escaping unit. |

The cut for these chains separating **all** escaping from all bounded starts also
qualifies if 1 returns. In all applicable cases the upper bound for bounded admissible
functions (as defined in §3) holds even without separation. This excludes the parity
function $f(n)=n\bmod 2$, which violates $f(2n)=f(n)$ for odd $n$ and gives $|D(x)|=1$
at every even departure on the native map.

The controls use the actual row at each changed site. The merger lemmas concern the
unedited slope-three law, including negative or zero integer inputs for residue
calculations. Edits enter through separately counted exceptions. The escape claims
concern actual escaping components with slope-three transport, and give no escape
assertion for the cyclic examples. For 445 the shortcut replacements are
$445\mapsto664,656$ respectively. For the large trap we use the fixed-point choice. For
the edited chains the signed construction takes the odd output, and in the congruence
construction $Q$ is positive. The signed choice grows because $3x-1\ge 8x/3$ for
$x\ge3$. A change by $Q$ toggles the two possible lifts of the required class modulo
$2^s$.

## 3. The residue estimate and mean values

Unless specified otherwise we allow any integer $j\in[J,2J]$. Throughout the proof
constants implicit
in $O$ may depend on the law, uniform size and error bounds for the functions, and fixed
exponents. We need a local estimate even on intervals far from zero. For $T_c$ on all
integers, $J_t$ counts odd departures in $t$ steps, $R_t=2^t/3^{J_t}$ and
$$
 T_c^t x=x/R_t+cV_t,\qquad V_{AB}=V_B+V_A/R_B
$$
for successive parity words $A,B$. Words of length $t$ correspond bijectively to classes
modulo $2^t$ because the next unexposed bit enters with odd multiplier. For independent
fair bits $V_t\ge0$, $\mathbb E V_t=t/4$ by the one-step recurrence. Indeed a parity $e$
sends $V$ to $(3^eV+e)/2$, with mean increment $1/4$. The integer $2^tV_t$ and the count
recover the word by solving the endpoint integrality congruence for $x\bmod 2^t$.

We use elementary estimates in the following forms. For $v>0$ the fair-bit tail on
either side of $t/2$ at distance $v$ is at most $\exp(-2v^2/t)$ per side. Indeed
$\mathbb E e^{\lambda(J_t-t/2)}=(\cosh(\lambda/2))^t\le e^{t\lambda^2/8}$ by comparing
series, and bounding the probability by the exponential moment times $e^{-|\lambda|v}$
with $|\lambda|=4v/t$ gives the result. For a pair of conjugate exponents $r,s>1$,
Hölder follows by normalizing the two norms to one and integrating $xy\le x^r/r+y^s/s$
for nonnegative inputs, obtained by minimizing the difference in $x$. In particular the
$r=s=2$ case gives Cauchy-Schwarz. The corresponding convexity inequalities for averages
follow by integrating a supporting tangent line. We use partial summation in either sums
or integrals. A bound on every interval sum or integral multiplied by the supremum plus
total variation of a weight bounds the weighted expression, by telescoping step weights
and passing to limits for piecewise smooth weights.

**Lemma 1.** In any string of $L$ consecutive points of a progression of step $d$, for
$|H|\le1$,
$$
 \left|\sum_x (3\,1_{x\equiv b\bmod3}-1)H(T_c^t x,J_t)\right|
 \ll L\exp(-10^{-4}\ln^2(2+t))+2^t .                         \tag{3}
$$
If $L$ is a multiple of $2^t$ the additive remainder can be omitted, since every block
is complete. The estimate holds for step one and for step $d=|c|$ at each allowed $c$.

**Proof.** First take step one. On a full $2^t$ block starting at $x_*$, predict the
endpoint by the unique integer in $x_*/R_t+[0,3^{J_t})$ congruent to $cV_t$ modulo
$3^{J_t}$ (invert powers of two). This fails with exponentially small probability.
Discard $J_t<t/3$, $V_t>2^{t/4}$ and the two relative block margins $2^{-t/4}$. The
displacement then fits since $3^{1/3}>2^{1/2}$. We use here and below the elementary
exponential tail for any fixed deviation of the fair-bit fraction. Apply Markov to
$\exp(\lambda J_t)$ of mean $((1+e^\lambda)/2)^t$ with sufficiently small $\lambda$ of
the appropriate sign.

Given $J_t$ and the first $J_t$ base-three digits of $V_t$ starting at the units place,
we claim that the next digit is nearly uniform in mean absolute probability error.
Number the ternary digits from one at the units place, using inversion of the binary
denominator at each precision. For a word of length $64u$, let $I_l$ be the expected
squared modulus of the conditional mean of $\exp(2\pi i d_l/3)$ for digit $l$, given the
count and earlier digits. Then
$$
 \sum_{l\le40u} I_l=O(\ln(2u)).
$$
Indeed $\ell=\lceil64u/\theta\rceil$ digits, the count and
$\lfloor 2^{64u}V_{64u}/3^\ell\rfloor$ recover the word. The count costs at most
$\ln(64u+1)$ in entropy, the quotient at most $1+\ln(16u+1)$ by comparison with a
geometric law of mean $16u$. These follow from $\sum p\ln(q/p)\le0$ for probability
vectors by $\ln z\le z-1$. Factoring joint probabilities in $-\sum p\ln p$ gives the
chain rule. Thus the sum of conditional deficits from $\ln3$ is $O(\ln(2u))$. For three
probabilities the squared character is $(3/2)\sum(p_i-1/3)^2$, at most three times the
deficit by $(x\ln x)''\ge1$.

Use $k=\lfloor\ln t/(2\ln128)\rfloor$ pairs of successive blocks of lengths $u_i,64u_i$,
$u_i=128^i\lfloor t/128^k\rfloor$, $0\le i<k$, then the remainder. Reveal all counts and
for each block with count $h$ and $p$ earlier ones reveal its first $p+h$ digits. The
block contributes with ternary shift $J_t-p-h$ and a known power of two by the offset
addition formula. These data fix the low $J_t$ digits. After fixing the counts,
restrictions on the digits are separate block events. The next digit is a known carry
plus a sum of independent next digits with unit multipliers modulo three, conditionally
on the revelations. The conditional squared character factors, and its expectation
bounds the earlier conditional one from above by convexity.

Retain just the long-block factors. Given the history before a pair, $p$ at the long
block has maximal atom $O(u_i^{-1/2})$ by the short block. Indeed
$\binom{2n}n4^{-n}=\prod_{l=1}^n(1-1/(2l))\le(n+1)^{-1/2}$ and odd lengths follow by
averaging. Except at exponential cost $h\le36u_i$, so $p+h+1\le40u_i$ for large $t$. For
a fixed long word the possible $p$ select distinct indices. Averaging over the short
count and the long word therefore bounds the factor by $O(\ln(2u_i)/\sqrt{u_i})$.
Integrate pairs backwards. Since $u_i\ge\sqrt t/2$ eventually, every bound is at most
$t^{-1/5}$ eventually. Taking the square root of the product proves the claimed error in
(3) with room to spare, using Cauchy-Schwarz and the three-probability identity. Given
the prediction, $x=2^t(T_c^t x-cV_t)/3^{J_t}$ has an invertible affine coordinate modulo
three on that next digit. The incomplete block costs $O(2^t)$.

For step $d$ use a full block of $2^t$ progression points. The count and word still have
the same law. Predict in an interval of length $d3^{J_t}$ using also the endpoint modulo
$d$, known as $3^{J_t}2^{-t}x\bmod d$ since $d\mid c$. The same argument applies because
$(d,6)=1$. This proves (3).

Call a bounded function admissible if $f(2n)=f(n)$ and $|f(T_c n)-f(n)|\le K/n$ off $Z$.
In finite boxes require these relations only when the relevant vertices are in the box.
We may use the function on all positive integers by setting it to zero outside
$\mathcal S$ if
working on that set. All bounds below for finite boxes of size $N$ are uniform at scales
through $2^{2j+O(1)}$ with any $J\le j\le2J$ and $J$ as in (2).

**Lemma 2.** For a full admissible function there are $d_f,b_f$ such that
$$
 P(X)=X^{-1}\sum_{n\le X}f(n)\longrightarrow d_f,\qquad
 \sum_{n\le X}f(n)/n=d_f\ln X+b_f+o(1).                       \tag{4}
$$
Also $\sum_{n\le X}(3\,1_{n\equiv b\bmod3}-1)f(n)\ll_A X(1+\log X)^{-A}$ for every $A$.
For finite uniformly admissible functions converging pointwise to $f$, the first limit
holds along $X=2^{j+O(1)}$ as $N\to\infty$.

**Proof.** Apply (3) at $t=\lfloor(\log X)/4\rfloor$, replacing $f(n)$ by $f(T_c^t n)$.
Intermediate values are $O_c(2^t(X+1))$ and each has multiplicity at most $2^t$ by the
two inverse branches. The total replacement error is $O(t2^t(1+\log X))$ by the harmonic
sum and the edit count. This proves the discrepancy. Splitting by parity, the odd
outputs fill one class modulo three up to $3X/2+O_c(1)$ with bounded endpoint
adjustments. Hence for $p(s)=P(2^s)$, $a=\theta-1$,
$$
 h(s)=p(s)-\tfrac12p(s-1)-\tfrac12p(s+a)=O_A((1+s)^{-A}),\quad s\ge0.
$$
Take $p=0$ for $s<0$ and define $h$ by the same difference there. Include the possible
contribution on $[-a,0)$ when integrating. Every sequence of translates at the scales in
question tending to infinity has locally uniformly convergent subsequences by the
increment bound $O(|v-w|+2^{-s})$ for bounded shifts $v,w$ and extraction on rational
grids. A bounded continuous limit solves the zero-error equation. Iteration averages its
translates by $-t+\theta J_t$. Translating by $\theta$ changes this average by at most
twice the maximal binomial atom times the supremum norm by unimodality. Thus $\theta$ is
a period and the equation gives period 1. Irrationality and pigeonholing multiples
modulo one give a dense group of periods, hence constancy. In particular bounded shifts
cost $o(1)$.

Integrating from $-\infty$ to $s$ gives
$$
 \int_{-\infty}^s h=\tfrac12\int_{s-1}^s p-\tfrac12\int_s^{s+a}p
 =\gamma p(s)+o(1).
$$
The limit on the left is $\int_{\mathbb R}h$ for the limiting full function, also for
the finite sequence by pointwise convergence and the uniform tail bound. This gives
$d_f$. For the full function set $Q(s)=\int_0^s(p-d_f)$. The same moving-integral
operator on $Q$ has derivative $-\int_s^\infty h$, integrable at infinity. Its value
tends to a finite limit and equals $\gamma Q(s)+o(1)$ by slow variation of $Q$. Partial
summation gives $b_f=d_f+(\ln2)Q(\infty)$.

For a full admissible $f$, the signed series $\sum_{n\le X}D(n)/n$ converges. Substitute
$m=3n+c$, replace $1/n$ by $3/m$ with absolutely summable error, and use the discrepancy
by partial summation and (4) between $X$ and $3X+c$. The missing initial terms are
fixed. The odd part is absolutely summable by admissibility and the sparse edits.
Explicitly the limit for the even signed sum is
$$
 L=d_f\ln3+\sum_{m\ge1}\frac{(3\,1_{m\equiv c\bmod3}-1)f(m)}m
 +\sum_{n\ge1} f(3n+c)\left(\frac1n-\frac3{3n+c}\right)
 -\sum_{\substack{1\le m<3+c\\m\equiv c\bmod3}}\frac{3 f(m)}m
 -\sum_{n\ \mathrm{odd}}\frac{D(n)}n .
$$
The first series uses natural order. The signed limit does not require separation.

## 4. Positive mass of pinned vertices

We give the details because replacing a fixed terminal by a positive proportion of an
octave without proof would leave the lower bound for internal voltages unproved.

**Lemma 3.** Every component containing a vertex $z$ prime to three has positive
density. If $z\in\mathcal S$, this holds inside $\mathcal S$ measured among all
integers. The proportion in $[2^j,2^{j+1})$ connected to the vertex by paths internal to
$[1,N]$ has the same positive limit.

**Proof.** First use $T_c$ without edits on all integers. Include nonpositive starts
when counting inverse words. We will choose a large positive target before using these
words to obtain a density bound. For $0<b<\gamma$ write $W_i=\log R_i$. A record of
length $t$ to $y$ has $W_t-bt$ strictly above all earlier values. Include the empty
word. Each suffix of length $i>0$ has ratio $R_t/R_{t-i}>2^{bi}$. Iterating the affine
recursion gives
$$
 R_t y=x+\frac c3\sum_{0\le i<t,\ T_c^i x\ \mathrm{odd}}R_i,\qquad
 |x/R_t-y|\le C_b=\frac{|c|}{3(2^b-1)}.                          \tag{5}
$$
Group these starts at date $t$ by odd count $h$ and give each weight $1/R_t$. Uniformly
in $y,h$ the discrepancy in any class modulo three within a cell, with these weights, is
$O_A((1+t)^{-A})$. Indeed cells with $W_t\le bt$ are empty for positive dates. Otherwise
keep the interval in (5), count, endpoint and only record comparisons at dates
$\ge r=\lfloor bt/4\rfloor$. Those tests use only $(T_c^r x,J_r)$, so (3) applies with
length at most $2C_b R_t+1$. A spurious inclusion for large $t$ has an $i<r$ with
$W_i-bi>W_{2r}-2br$, requiring odd proportion above $(1-b)/\theta>1/2$ on a segment of
length at least $r$. The union over such segments on full $2^{2r}$ blocks costs
exponentially little, as does the normalized incomplete block.

Prepending a step contributes half the weight for the even inverse and $3/2$ for the odd
inverse when $2x\equiv c\bmod3$ at the old start. The new full suffix must pass
$W_t>bt$. Thus the new row is fair convolution at increments 0 and 1 followed by this
killing, up to errors of row $\ell^1$ norm $O_A((1+t)^{-A})$ for every $A$. Keeping all
absolute errors as positive sources and omitting killing gives a majorant with bounded
total mass per row. Its mass summed over all dates in any strip $s\le W<s+1$ is bounded
uniformly. From first entrance, a further visit after $l$ steps requires absolute
displacement at most one, exponentially unlikely for large $l$ by drift $\gamma>0$. Sum
over $l$ and all sources. For $y>2C_b$ and starts through $X$, (5) implies $R_t\le2X/y$.
Restoring the weights by geometric strips bounds the number of distinct positive starts
by $K_{b,c}X/y$, also for smaller positive $y$ by the trivial bound.

The mass killed at late dates is uniformly summable. Use the same majorant just before
killing. Sources after $\delta t$ have arbitrarily small polynomial tails. Earlier ones
have $W_s\ge-(\theta-1)s$ at their date $s$, so choose $\delta>0$ with
$\gamma(1-\delta)-(\theta-1)\delta>b$. Reaching the killing region then costs
exponentially little. Hence row totals converge uniformly in $y$ by summing changes.

Average a row over $y\bmod 3^t$. Each word with $h$ ones imposes one class modulo $3^h$
for integrality of the initial point, sufficient by parity bijection. Its mean weight
when retained is $2^{-t}$. Word reversal therefore gives the fair survival probability
for $W_i-bi>0$ at all positive dates through $t$. This is bounded below by $2^{-k-1}$
for some fixed $k$. Start with $k$ even steps, then bound the chance of ever losing
their gain by
$$
 2^{-\lambda k(1-b)}
 \sum_{l\ge1}\big[2^{-\lambda(1-b)}(1+3^\lambda)/2\big]^l .
$$
The bracket has negative derivative at zero, so take small positive $\lambda$ then large
$k$. At a sufficiently large fixed date $m$, the remaining tail of row changes is less
than $2^{-k-2}$. A maximizing class modulo $3^m$ is a unit class because multiples of
three admit only the all-even word. All later totals for that class are at least
$2^{-k-2}$.

Set $b=1/16$. Take arbitrarily large $y=2^g z$ in that class. Such $g$ contain an
arithmetic progression because 2 generates the units modulo $3^m$. Indeed $4-1=3$ and
cubing a number congruent to 1 modulo three raises the valuation of its difference from
1 by one by expansion, while exponents prime to three preserve it. The resulting order
is $2\cdot3^{m-1}$. For large $y$, $2^b(y-C_b)>y$. By (5) on suffixes all earlier sites
are above $y$, so these are first arrivals, distinct across dates. Their reciprocal mass
through date $t>m$ is at least $(t-m)2^{-k-2}/(y+C_b)$, all below $2^t(y+C_b)$. If
$y\in\mathcal S$ all starts are there by the base law. Finite edits are avoided by
taking $y$ sufficiently large.

For infinitely many edits we justify the deletion cost. Here $c=1$. For a record to $y$
denote log ratios of suffixes of length $i$ by $W'_i$ and set $D_i'=W'_i-bi/2$. If the
site at inverse date $i$ is an edit $v>Ly$, $L\ge2$, take the last minimizer $l$ of $D'$
on $[i,t]$. The prefix to the site $w$ at inverse date $l$ is a $b/2$ record, and
$$
 i\le l\le2i/b,\quad w\ge(y-C_b)2^{bl},\quad W'_l-W'_i\le b(l-i)/2 .
$$
These follow from the suffix test, $W'_i\le i$ and minimality. For fixed $v,i,l$ and
count on the segment from $w$ to $v$, iteration as in (5) places $w$ in an interval of
length $O_b(2^{b(l-i)/2})$. Indeed $D'_h\ge D'_l$ on $[i,l]$ bounds every forward ratio
from $w$ to inverse date $h$ by $2^{b(l-h)/2}$. Sum the additive errors. The prefix
estimate now bounds starts through $X$ by $O_b((1+l)2^{-bl/2}X/y)$ for fixed $v,i,l$,
allowing the choices of count. Since $v\le2^i(y+C_b)$ there are $O_F(1+i)$ choices of
$v$ above $y$ at date $i$ and $i\ge\log L-1$. Summing bounds the loss by
$O_F(L^{-b/4}X/y)$. By partial summation fix $L$ so large that the reciprocal loss is
less than half the stated linear lower bound for all sufficiently large $t$ at fixed
$y$.

Choose $y$ along the good progression so that no edited $v\in(y,Ly]$ can occur. Such a
visit requires $i\le b^{-1}\log(2L)$ and $v/y$ within $O_L(1/y)$ of one of finitely many
ratios $2^i/3^h$ by (5). On each covering sequence $z_n/(3/2)^n$ tends to a positive
constant since the successive logarithmic changes are $O(1/z_n)$, summable. Consequently
$\log y$ modulo $\log(3/2)$ would have to approach a finite set. The good progression is
dense on this circle on every tail by irrationality, so a subsequence avoids fixed
neighborhoods of the set. The path from $y$ down to $z$ uses only unchanged halvings.
This proves a positive logarithmic lower mass and thus positive density by (4). For
internal connectivity use the indicator of the component of the fixed vertex in each
finite box. It converges pointwise to the full indicator since any connection uses a
finite path. Lemma 2 at both octave endpoints finishes the proof.

## 5. The merger bound

**Lemma 4.** For fixed integer $k$, on all but $O_k(2^r/\sqrt{1+r})$ residues modulo
$2^r$ the starts $x,x+ck$ reach the same value with the same odd count after $r$ base
steps, identically on all lifts.

**Proof.** Reveal successive independent fair bits of the first input. Order the current
states $u,v$ by increasing odd count, so $v=3^h u+ck'$ with $h\ge0$. Both parities are
individually fair conditionally on the past since the unexposed input has odd
multiplier. A mismatch is decided before the fresh bit by $k'$ odd. With parities $i,l$,
$h'=h+l-i$, the offset updates to $(3^l k'+l-3^{h'}i)/2$ if $h'\ge0$. For a reflected
step $h=0,i=1,l=0$, reorder after the step, obtaining gap one and offset $(1-3k')/2$.
For $Q=\sqrt{|k'|/3^h}$ this gives
$$
 \mathbb E(Q_{\rm next}\mid\mathrm{past})\le\rho Q+1,\qquad
 \rho=(1+\sqrt3)/(2\sqrt2)<\tau=99/100 .
$$
Indeed the new square is at most $3^i Q^2/2+1$, with factor $1/2$ sufficient on a
reflected mismatch. At positive $h$ each mismatch is a fair unit step. At zero with
nonzero offset the wait before mismatch is $v_2(k')$ because matches halve the offset up
to an odd multiplier.

At $h>0$ the probability of at least $s$ matches is at most $\min(1,2^{v_2(3^h-1)-s})$
since equal parity strings require $u\equiv v\bmod 2^s$. The valuation is 1 for odd $h$,
and $2+v_2(h)$ for even $h$ by repeated squaring from $9-1$. Thus the mean time through
the next mismatch is at most $H_h=4+v_2(h)$, with $\sum_{h\le m}H_h\le5m$ by counting
multiples of powers of two.

From 1 the embedded fair walk reaches $m$ before zero with probability $1/m$, by the
linear solution of the averaging equation on a finite interval (absorption follows by
blocks of down steps). Letting $m$ increase gives almost sure return. The expected
visits to each $h>0$ before return are two since the hitting probability is $1/h$ and
each visit has probability $1/(2h)$ of absorption before the next. Expected physical
occupation is thus at most $2H_h$. Stopping also at $m$ costs at most $10m$ expected
steps after departure.

At positive $h$ the conditional next mean of $\tau^h Q$ is at most its current value
plus $\tau^{h-1}$ by the contraction. Sum to a truncated return, then use nonnegativity
to pass to the limit. Including the known wait and departure from zero using the
contraction for $Q$, the successive return values $Q_l$ satisfy, with merger absorbing,
$$
 \mathbb E(Q_{l+1}\mid\mathrm{past})\le\rho Q_l+B,\qquad
 B=(1-\rho)^{-1}+2\sum_{h\ge1}H_h\tau^{h-1}.
$$
Above $R=2B/(1-\rho)$ the expected decrease is at least $(1-\rho)Q_l/2$. Summation up to
entrance to $[0,R]$ with finite truncation bounds the expected sum outside by
$2Q_{\rm initial}/(1-\rho)$.

For $0<Q\le R$ merger has a common positive probability. For even offset prescribe
simultaneous even steps. For odd absolute offset above one prescribe the pair of words
$01,10$ or the reverse making $(3k'\pm1)/4$ integral. Their numerators over four are
$3u+2c,3v+c$ or $3u+c,3v+2c$ and their congruences agree for that sign. The absolute
offset decreases. For $k'=1$ prescribe $001,100$ on $u,v$, giving equal numerator
$3u+4c$ over eight, reversing for $-1$. Parity bijection makes each prescription
feasible. Thus within $D_0=3(\lceil R^2\rceil+1)$ bits, hence within that many return
transitions, success probability is at least $2^{-D_0}$. Run blocks of $D_0$ returns
from this bounded set, allowing reentry after each. Within a block the expected sum of
$Q_l$ is bounded by $D_0 T$, $T=R+B/(1-\rho)$, and the expected terminal value by $T$.
Thus an upper bound for the expected sum over all nonabsorbed zero states is
$$
 A_k=2\sqrt{|k|}/(1-\rho)+2^{D_0}(D_0+2/(1-\rho))T .
$$
Here expected blocks are bounded by the geometric sum by successive conditioning. Each
nonmerged $Q_l\ge1$, and $1+v_2(k')\le 1+2\log Q_l\le4Q_l$. The chance any excursion
hits $m$ is at most $A_k/m$, and the expected time until merger or such a hit is at most
$(4+10m)A_k$. Use $m=1+\lceil\sqrt r\rceil$ and Markov to get a failure bound
$40 A_k/\sqrt r$ for $r\ge1$. Equal counts imply equal affine slopes on all lifts.

Therefore for admissible $f$ with $|f|\le1$, the sum of $|f(x+c)-f(x)|$ through $X$ is
$O(X/\sqrt{1+\log X})$, ignoring invalid arguments. Use $r=\lfloor(\log X)/4\rfloor$,
Lemma 4 on full blocks, and the replacement error of Lemma 2 on both inputs. For $D$
compare $3x+c$ to $3x+2c=T_c(2x+c)$ and $2x+c$ to $2x$. These are injective substreams,
with one-step cost $O(1+\log X)$ at large $X$. On dyadic octaves this proves the upper
bounds, including powers by boundedness. For example for $[0,1]$ labels the shift sum
through $X$ is at most $200 A_1 X/\sqrt{\log X}$ eventually, the $D$ sum at most
$2000 A_1 X/\sqrt{\log X}$ eventually, and $10^5 A_1\sqrt{\log N}$ suffices for $E_p$
eventually. This merger exponent by itself cannot imply a lower bound on label
disagreements.

## 5A. Merger after conditioning on low bits

We need a uniform extension of Lemma 4. Suppose $m$ is large, $X\ge 2^{m-3}$,
$1\le a\le 2\sqrt m$, $v$ a nonnegative integer at most $2a$, and two simultaneous
arguments are $n,n+kd$ with $|k|\le C2^{2a}$. Take $n$ in any fixed class modulo $d2^v$
or $3d2^v$ on an interval of length $\asymp X$, with both arguments $\asymp X$. Assume
$2^{m/16}X$ is within the finite box when one is used. The average satisfies
$$
 \operatorname{avg}|f(n+kd)-f(n)|\ll_C (1+a)m^{-1/2}.           \tag{5a}
$$
The estimate also holds as an upper bound for a subsum divided by the full progression
size. All comparison constants for the interval and heights are fixed. In applications
with a shorter interval of length $\asymp 2^m$ at heights $X\ge 2^m$, the same
conclusion holds provided $X\le 2^{m+2\sqrt m+4}$. In either case membership in a fixed
sheet of the grid can be imposed.

To prove this, run the base test for $r=\lfloor m/128\rfloor$ steps. The conditioned
$v$ bits are fixed, the following bits are fair on complete periods, and at most
$O(2^{r-m})$ relative mass is lost to an incomplete period. The initial reduced offset
is $\pm k$. The case $k=0$ has zero difference and is omitted. The update of Lemma 4
even for prescribed bits gives $Q_{\rm next}\le 2Q+1$. Thus after $v$ steps
$Q\le 2^{O_C(1+a)}$ and $h\le v$. After a further $\lceil C_1(1+a)\rceil$ fair steps
the expected $Q$ is bounded by the contraction, taking $C_1$ sufficiently large, and
$h=O_C(1+a)$ deterministically. There are still at least $r/2$ steps left.

From a positive gap $h$ run to zero or to $D=\lceil\sqrt r\rceil$. The upper hit
probability is $h/D$ for $h<D$, and use the trivial bound if $h\ge D$. Expected
duration for $h<D$ is at most $10Dh$, since at height $l$ the expected visits before
zero are at most $2l\min(1,h/l)$ by the same hitting calculation as in Lemma 4. At a
lower exit the expectation of $Q$ times its exit indicator is at most
$$
 \tau^h Q+2\sum_{l\ge1}lH_l\tau^{l-1},
$$
by summing the stopped drift. This also bounds immediate return at zero. Markov for
spending more than $r/4$ steps and Lemma 4 for the remaining time at a lower exit give
failure probability $O_C((1+a)/\sqrt m)$, since $A_{k'}$ there is linear in $1+Q$ up to
a fixed constant. At return, each new state as a function of the remaining bits has odd
multiplier and is uniform to the remaining depth, so that lemma applies after
conditioning. The required decisions up to depth $r$ use only those $r$ input bits. The
stopped estimates can be proved with independent fair bits appended beyond that depth.
Integer offsets persist by the update, including for negative $c$.

On successful base mergers telescope admissibility on both paths. All heights are
$\gg X2^{-r}$ and $\ll X2^r$. Each initial interval has at most $O((1+r)^2 2^r)$ starts
seeing an edit by the inverse branches. Even after dividing by a progression size
$\gg 2^{m-v}$ these errors and the admissibility errors are exponentially small. This
proves (5a). With the same right side we can allow $a>2\sqrt m$ by boundedness whenever
the values are defined. Throughout, an interval upper estimate with fixed shifts can be
obtained by enlargement within comparable heights.

## 6. A rotation estimate below exponent ten

**Lemma 5.** For all sufficiently large integers $q$ and every integer $p$,
$$
 |q\theta-p|> q^{-199/20}.                                    \tag{6}
$$

**A factorial bound.** Use these integers $A_d$ in the order of the indicated divisors
of 1260.

```
d  1  2  3  5  6  7 10 12 18 20 21 28 30 35 36 42 60 63 70 84 90 105 126 180 210 252 315 420 630 1260
A  6 -6 -6 -6  6 -6  6 -6 -6 -4  4  6 -6  2 10 -6 10 -4 -2  2 10  -6   2 -12   8  -5  -3  -3  -2   -8
```

Here and below unlisted coefficients are zero. Put $G(k)=\sum A_d\lfloor k/d\rfloor$.
The finite identities used are
$$
 \sum A_d/d=0,\quad G(k)\ge0\ (0\le k<1260),\quad G(k)\ge6\ (1\le k<15),
 \qquad -\frac{15}{84}\sum (A_d/d)\log d<153/100.
$$
For reproducible integer checks add $A_d$ to an array at the positive multiples of $d$
through 1260. Its running sums through 14 are all 6 or larger, its minimum including 0
is zero and its final value is zero. For the logarithmic comparison put
$B_d=-1260 A_d/d$ and compare
$\prod_{B_d>0} d^{25 B_d}$ with $2^{269892}\prod_{B_d<0} d^{-25 B_d}$, the former smaller. This is the displayed inequality since $153\cdot84\cdot1260/(100\cdot15)=269892/25$. The finite checks cover both the factorial and polynomial certificates.

The function $G$ is periodic by the first identity. For
$\Lambda(m)=\log\operatorname{lcm}(1,\ldots,m)$ with $\Lambda(0)=0$, counting multiples
of each prime power in factorials gives
$$
 6(\Lambda(m)-\Lambda(\lfloor m/15\rfloor))
 \le \sum A_d \log(\lfloor m/d\rfloor!)
 =-m\sum (A_d/d)\log d+O(\log(2m)).
$$
Indeed every prime power above $m/15$ through $m$ receives weight at least six and all
others nonnegative weight. The last equality follows by bounding sums of logarithms by
their adjacent integrals and using cancellation of $\sum A_d/d$. Iterating at the
successive floors gives $\Lambda(m)\le \kappa m+O(\log^2(2m))$ for some
$\kappa<153/100$. Thus $D_n=\operatorname{lcm}(1,\ldots,100n+1)\le 2^{153n}$
eventually.

**Integral certificate.** Put
$$
 P(x)=(x-2)^{48}(x-3)^{76}(x-4)^{52}(5x-12)^{21}(11x-24)^3,
 \qquad U(x)=P(x)/x^{100}.
$$
Use the list of triples $(a,b,h)$ for the five factors $(ax-b)^h$ in this order. Then
$$
 \max_{2\le x\le4}|U(x)|<2^{-210},\qquad |U(3632/1000)|>2^{-211},
 \quad \prod (14a+5b)^h<2^{413}70^{100}.
$$
For the first comparison on $[k/1000,(k+1)/1000]$, multiply
$\prod\max(|ak-1000b|,|a(k+1)-1000b|)^h$ by $2^{210}$ and compare with $(1000k)^{100}$. The ratio is maximal at $k=3632$ over $2000\le k<4000$ and is less than one. The second comparison uses the same formula without the maximum at that left endpoint and multiplier $2^{211}$.

Write $(3-x)P(x)^n=\sum c_jx^j$, $C=c_{100n}$. Evaluating the absolute coefficient sum
weighted by $(14/5)^j$ gives $|C|\le 6\cdot2^{413n}$ by the third comparison. For
$[u,v]=[2,3],[3,4]$ put
$$
 I(u,v)=\int_u^v (3-x)U(x)^n\,dx/x
 = C\ln(v/u)+\sum_{j\ne100n} c_j\frac{v^{j-100n}-u^{j-100n}}{j-100n}.
$$
The rational sum has denominator dividing $D_n$. Indeed for $y=2,3,4$, a power of prime
$\ell$ with exponent $e$, the sum of the weights $h\min(e,v_\ell(b))$ over factors is
respectively $124,100,200$. Each is at least $100e$. Choosing $j$ linear terms loses at
most $je$ in valuation, ignoring the extra factor $3-x$, so $y^{100n-j}\mid c_j$ for
$j<100n$. The remaining denominators divide $D_n$.

It suffices to treat $3q/2<p<2q$ since $3^2>2^3$ and $3<4$. Take the least even
$n\ge(\log q+4)/57$. The combination
$$
 W=(2q-p)I(2,3)+(q-p)I(3,4)=C(q\ln3-p\ln2)+R,\qquad D_n R\in\mathbb Z
$$
has summands of the same positive sign. By continuity near $3632/1000$ on a fixed
subinterval of $(3,4)$ and $p-q>q/2$,
$$
 c_0 q\,2^{-211n}\le W\le 2q\,2^{-210n},\qquad D_nW<1/2
$$
for some $c_0>0$ and large $q$. If $R\ne0$, $|W-R|\ge1/(2D_n)$, otherwise use the lower
bound on $W$. Either case forces $C\ne0$ and gives
$$
 |q\theta-p|\gg \min(2^{-566n},q\,2^{-624n})\gg q^{-567/57}.
$$
As $567/57<199/20$, this proves (6).

## 7. Angular coordinates and intersections of merger failures

Let $\Omega=[0,1)\times(\mathbb Z/d)^\times$ with uniform probability, using one residue
0 when $d=1$. For $s\in[0,1)$ and residue $r$, round $2^{i+s}$ on the grid
$2^i r\bmod d$ down if $c>0$, up if $c<0$. Call the result $n_i$ and put
$G_i(s,r)=f(n_i)$. Only large positive indices will be used. Write
$$
 P(s,r)=(s+\theta-e,3\cdot2^{-e}r\bmod d),\qquad
 e=\lfloor s+\theta\rfloor .
$$
It preserves the measure by translation and permutation. We use $P$ here for the
transformation, independently of the notation in §§3 and 6. Each point $n$ in the grid
costs at most $2d/(n\ln2)$ in $s$-measure for large $i$. Averaging over residues and
using (4) by partial summation gives the mean on $\mathcal S$ divided by its density,
since the interior cell lengths are $d/(n\ln2)+O_d(n^{-2})$. This also holds for the
finite terminal indicators by Lemma 2 uniformly at bounded shifts, with only $O_d(1)$
endpoint cells. Thus for terminals of positive full densities $\delta_0,\delta_1$ in
$\mathcal S$ and $\sigma=|\mathcal S\cap[1,d]|/d$, a separating voltage satisfies
$$
 \operatorname{Var}(G_j)\ \ge\ \delta_0\delta_1/\sigma^2+o(1).  \tag{8}
$$
If a pin differs from its representative prime to three, a fixed finite path connects
them and is internal for all sufficiently large $N$. Use half the expected squared
difference of two independent samples, counting both orders of the two internal terminal
classes. Finite voltages can be clipped to $[0,1]$ without increasing their cost.

Normalize $|f|\le1$ for §§7 to 9. The next grid point is $2n_i$ or $2n_i+c$. Put
$B(n)=f(2n+c)-f(n)$, $V_i=G_{i+1}-G_i$. For an invariant function at the unedited rows
involved, the identities are
$$
 B(2n)=D(n),\qquad B(2n+c)=D(3n+2c)-D(4w),\quad w=4n+3c.       \tag{9}
$$
Indeed remove twos from the odd step at $4n+c$ for the first. For the second use
$f(2n+c)=f(3n+2c)$ and $f(12w+c)=f(9w+c)=f((9w+c)/4)=f(3(3n+2c)+c)$. For admissible
functions these equalities have error $O(1/n)$ except on fixed affine preimages of $Z$,
and the same is true of $D$ at odd arguments. Each such exceptional set contributes
$O(2^{-i})$ per octave in harmonic weight. The three arguments for $D$ are injective on
their branches, have ratio to the $B$ input between $1/3$ and 12 eventually and preserve
membership in $\mathcal S$ (all multipliers involved are units there). Thus with
$$
 b_{i,p}=\sum_{\substack{x\in\mathcal S,\ 2\mid x\\2^{i-4}\le x<2^{i+6}}}
                 |D(x)|^p/x
$$
we have $\|V_i\|_p^p\ll_p b_{i,p}+2^{-i}$, by
$|\sum_{l=1}^m a_l|^p\le m^{p-1}\sum|a_l|^p$. In particular
$$
 \|V_i\|_1+\|G_i\circ P-G_i\|_1\ll i^{-1/2}.                   \tag{10}
$$
For the second term, $n_{i+e}(P(s,r))$ equals $3n_i+lc$ for $l=0,1,2$. Use the shift and
$D$ estimates after Lemma 4 on injective substreams, then at most two vertical changes.
This argument also proves the first term directly by comparing $2n_i$ and $2n_i+c$.

The key gain concerns the averaging operator
$$
 \mathcal A_H g=H^{-1}\sum_{h=0}^{H-1} g\circ P^h .
$$
We will apply it to absolute vertical differences.

**Lemma 6 (sparse rotations).** Suppose $i^{1/4}\le H\le i/128$ and $i$ is sufficiently
large. Then
$$
 \|\mathcal A_H |V_i|\|_2^2
 \ \ll\ H^{-1/2}\exp(100\sqrt{\ln i})\,\|V_i\|_2^2+i^{-20}.
 \tag{11}
$$
The assertion is uniform also in the allowed finite boxes for $i\le 2j$.

**Proof.** Write $L_*=\lfloor i/128\rfloor$. For $0\le L\le L_*$ let $M_{i,L}$ indicate
failure of equal-count merger of $2n_i,2n_i+c$ by base time $L$. For $L=0$ this is one.
These indicators decrease in $L$. Off $M_{i,L_*}$ the actual difference $V_i$ is
negligible in squared mean. Indeed the two starts are $\gg 2^i$ and the base steps can
shrink by at most a fixed additive constant beyond halving, so all intermediate values
are $\gg 2^{i-L_*}$. The telescoped error is $O(L_*2^{L_*-i})$ unless an edit is
encountered. At most $O(i L_*2^{L_*})$ grid points meet one by inverse branching and
sparse counts, giving exponentially small measure. On odd-child cells the comparison
uses $f(2n_i)=f(n_i)$, and elsewhere $V_i=0$.

Put $k=\lceil\sqrt{\ln i}\rceil$. We prove
$$
 \int (\mathcal A_H M_{i,L_*})^k\le (C\sqrt k/\sqrt H)^k              \tag{12}
$$
for a fixed $C$. Take sorted shifts $0\le h_1\le\cdots\le h_k<H$. For $l<k$ put
$g_l=h_{l+1}-h_l$. Ignore index $l$ if $g_l<1000 k\log i$, otherwise shorten its test to
$L_l=\lfloor g_l/8\rfloor$. Keep the last test at $L_k=L_*$. This bounds the
intersection from above.

For fixed residue $r$, split the $s$ interval at changes of
$e_l=\lfloor s+h_l\theta\rfloor$ into at most $k+1$ pieces. Write $x=2^{i+s}$, so
$ds=dx/(x\ln2)$. At shift $h_l$ the argument to round is $\alpha_l x$,
$\alpha_l=3^{h_l}2^{-e_l}$, on a fixed residue grid. Each retained test is periodic in
$\alpha_l x$ with period $d2^{L_l}$. On the unit circle coordinate
$y_l=\alpha_l x/(d2^{L_l})$ it is a union of at most $2^{L_l}+1$ intervals. Its mean is
at most $80 A_1/\sqrt{L_l}$ by Lemma 4, since as $n$ runs through a grid period
$2n\bmod 2^{L_l}$ samples even residues twice.

Here are details ensuring simultaneous averaging even with a growing number of tests. A
union of $m$ intervals can be majorized by a nonnegative trigonometric polynomial of
degree at most $\lceil 2^{L_l}i^{200k}\rceil$ of mean at most the given mean plus
$O(i^{-80k})$ in this application. Enlarge by distance $\delta=2^{-L_l} i^{-90k}$ and
convolve with
$$
 F_n(t)=n^{-1}\left|\sum_{u=0}^{n-1}e^{2\pi iut}\right|^2,
 \qquad n=\lceil 2^{L_l}i^{200k}\rceil.
$$
The kernel integrates to one by expansion. Outside distance $\delta$ its integral is at
most $1/(n\delta)$ by summing the geometric series and $|\sin\pi t|\ge2\|t\|$ for
distance to the nearest integer. Divide the convolution by $1-1/(n\delta)$. The area
increase from enlargement is at most $2m\delta$. This proves the majorization, with sup
norm at most two.

All nonconstant product frequencies in $x$ are nonzero. In a relation take the first
retained index with nonzero Fourier integer $v_l$. After clearing powers of two and $d$,
if a later nonzero occurs, reduction modulo $3^{g_l}$ after dividing by $3^{h_l}$ forces
$3^{g_l}\mid v_l$. But $|v_l|\le\lceil 2^{L_l}i^{200k}\rceil<3^{g_l}$. A single term
cannot vanish. Thus over the common period $d2^{\max_l(e_l+L_l)}$ only the product of
the means remains. The period is at most $d2^{i/16}$ for large $i$, and the incomplete
periods across all pieces have total normalized error $O((k+1)2^k 2^{-15i/16})$, using
$ds\le dx/(2^i\ln2)$. This estimate used the majorants only on their own pieces, with a
constant bound on the total rescaled length.

Hence, apart from exponentially small error, the intersection measure is bounded by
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
by comparison with the integral of $t^{-1/2}e^{-\lambda t}$ and $H\ge i^{1/4}$. To sum
over tuples allow $H$ first choices, multiply by $e^k$ to remove the constraint via the
exponential weight, and by $k!$ for sorting. After division by $H^k$ it gives
$$
 \int(\mathcal A_H M_{i,L_*})^k \le
 \frac{C k! e^k}{\sqrt i}\left(\frac{C}{\sqrt{Hk}}\right)^{k-1}
 +O(2^{-i/2})\le (C'\sqrt{k}/\sqrt H)^k .                      \tag{13}
$$
This establishes (12). By Markov the event where the averaged mask exceeds
$\exp(100\sqrt{\ln i})/\sqrt H$ has measure $\le i^{-30}$ eventually. On its complement
apply Cauchy-Schwarz in the form
$|\mathcal A_H(M |V_i|)|^2\le(\mathcal A_H M)\mathcal A_H(|V_i|^2)$, then integrate. On
the exceptional set use boundedness. The discarded part is exponentially small by
contraction. This proves (11).

### Fourth moments for other local differences

A consequence used below is the following uniform form. Let $L$ be a large integer and
for each real $z\in[L,L+1)$ use the grid at $2^{z+s}$ on any fixed sheet per input
sheet. For $n$ the rounded integer, take differences of $f$ at $An+b$ and $An+b+kc$
with $A=1,2,3$ and bounded integer $b,k$. We use only arguments in the domain, at
comparable heights with enough box room for $\lfloor L/128\rfloor$ iterates as in §7. A
sum of a fixed number of the absolute differences, denoted by $U$, satisfies
$$
 \|\mathcal A_H U\|_4\ll L^{-1/2}\qquad (H\ge L/64).             \tag{13h}
$$
For $H$ between $L/256$ and $L/128$ the proof of (12) with $k$ there replaced by 4
works verbatim with the following details. A base failure test at depth $l$ is periodic
with period $d2^l$ in the unrounded coordinate, with $O(2^l)$ intervals and mean
$O((1+l)^{-1/2})$ by Lemma 4, since the multiplicity in the sampled residues is at most
two. Rounding formulas and sheets are constant in type on each rotation piece. The
period comparison now uses $x=2^{z+s}$, still of order $2^L$. The same frequency
argument gives (13) with $i=L$ and fourth moment $O(L^{-2})$. The discarded merger and
edit errors are exponentially small in fourth mean by the same inverse count. For a
longer average split into consecutive groups of comparable integer sizes between
$L/256$ and $L/128$, allowing rounding to the nearest integers (one can divide into
$\lceil128H/L\rceil$ almost equal groups). Invariance and convexity give the result. In
particular this holds for $|V_L|$, and for terms bounded by these sums even when
restricted to subintervals. All uses of norm triangle inequalities follow by Hölder
applied to $|u+v|^{p-1}(|u|+|v|)$ for $p>1$ and directly at $p=1$.

## 8. Stopping the scale recursion

Fix a common translation $\omega$ modulo one of all dyadic grids on each sheet. Cells
wrap on their own sheet. Let $\Delta_m$ be averaging on dyadic intervals of $s$ of
length $2^{-m-1}$ minus averaging on their parents of length $2^{-m}$, separately on
each sheet. These are orthogonal projections by direct integration. Write
$$
 r_m=\lceil\exp(2000\sqrt{\ln m})\rceil,\quad
 H_m=\lfloor\min(m/16384,j^\beta)\rfloor,\quad
 1/3<\beta<1 .
$$
In this section take sufficiently large $j$ and $m_*\le m\le 2j$, where $m_*=T$. Thus
$r_m=o(m)$ uniformly in the tail. All logarithms in this expression for $r_m$ are
natural.

**Lemma 7 (one resolution).** Uniformly in this range,
$$
 \|\Delta_m\mathcal A_{H_m}G_j\|_2
 \le \sum_{|i-m|\le 2r_m}\|\mathcal A_{H_m}|V_i|\|_2+O(m^{-10}).
 \tag{14}
$$
When $j<m+r_m$ use only indices between $j$ and $m-r_m$ if $j\ge m-r_m$. If $j<m-r_m$
the sum can be omitted.

**Proof.** Use $W_t=t-\theta J_t$ for a fair walk. The count symbol $J_t$ always has a
subscript, while $J$ in (2) is a deterministic scale. Along a word with $J_t$ odd steps
the angular sample at scale $j$ is moved to the grid rounding of
$$
 2^{j+s-W_t},\qquad
 \text{residue } 2^{j-t}3^{J_t}r \bmod d.
$$
This is the continuous multiplicative motion, with no affine offset. Equivalently the
sample is $G_{j+\lfloor s-W_t\rfloor}(P^{J_t}(s,r))$. First average over the initial
rotations $P^h$, $0\le h<H_m$, using the rotated angle and residue in place of $(s,r)$.
For $j\ge m+r_m$ stop at the first $t$ when $j-W_t\le m+r_m$, or after $100j$ steps, or
if $j-W_t> 3j/2$. The stopping rule is independent of the angle and initial rotation.
The two truncation events have probability $O(e^{-c_1 j})$ for some $c_1>0$. For the
time cap use positive drift $\gamma>1/10$ and the fair-bit exponential bound. For the
upward exit use $\mathbb E 2^{-\lambda W_t}=[2^{-\lambda}(1+3^\lambda)/2]^t$ with
bracket below one and sum over dates. A nontruncated exit has $j-W_t\in(m+r_m-1,m+r_m]$
except for immediate equality.

We justify comparison to this random average **only after interval averaging**. On an
angular subinterval of length $\le2^{-m}$ on which the initial rotation has no wrap,
write $z=j-W_t$ at a pre-stop state, $y=2^{z+s'}$ with $s'$ the rotated angle. The
discrepancy between the current function and the half sum of its two children,
integrated over that subinterval, is
$$
 \ll 2^{-m}\exp\big(-10^{-5}\ln^2(2+z-m)\big).                 \tag{15}
$$
Here the grid before rounding is a fixed residue $a_0$ modulo $d$ and the children
round $y/2$ and $3y/2$ on residues $a_0/2$ and $3a_0/2$. To see (15), first integrate
in $dy$ on any prefix. Each full cell has length $d$, with bounded endpoint error.
Split the sum of the parent labels by parity. Even outputs give exactly the first
child's grid sum up to bounded endpoints. The odd outputs occur on the second child's
grid restricted to one class modulo three, with bounded endpoint errors from $c$. They
have to give one third of its grid sum. The scaling factors are exactly these because
the two child integrals are weighted by $1/2$ and the slopes are $1/2,3/2$. Replacing
odd labels by their actual outputs costs $O(1)$ here, by admissibility and the bounded
number of edits per octave. For the one-third comparison apply (3) to the second grid
at depth $v=\lfloor(z-m)/4\rfloor$, replacing by $f(T_c^v n)$. Intermediate values are
$\gg 2^{z-v}$ and $\ll 2^{z+v+O(1)}$, within the box for the stated stopping rule. At
most $O((v+1)^2 2^v)$ starts encounter edits by inverse branching (there are $O(v+1)$
relevant octaves). The remaining error per start is $O((v+1)2^{v-z})$. The grid length
is $O(2^{z-m}+1)$. Partial summation against $1/(y\ln2)$ costs $O(2^{-z})$ times the
prefix bound, giving (15). The estimate is absolute even for subintervals much shorter
than $2^{-m}$. A wrap of the initial rotation requires at most a fixed number of
pieces, allowing the translated cell itself to wrap.

In detail, if $R_l$ denotes current grid value minus the fair average of the next two
grid values, then for a capped stopping time $\tau$ the initial value minus the
expected stopped value is $\sum_l\mathbb E[1_{l<\tau}R_l]$. This follows by conditional
expectation and telescoping, and the event in the summand is fixed by the first $l$
bits. The same formula holds after initial rotation and cell averaging. The expected
number of visits to each strip of width one for $j-W_t$ is uniformly bounded by the
first-entrance argument of Lemma 3. Summing (15) by strips and dividing by the parent
or child interval length therefore costs
$$
 O\left(\sum_{a\ge r_m-2}\exp(-10^{-5}\ln^2(2+a))\right)=O(m^{-20})
$$
by integral comparison, since $10^{-5}\cdot2000^2=40$. Telescoping the stopped
conditional averages proves that the dyadic differences of the initial average and the
stopped average differ by this much plus exponentially small error.

At a successful exit the grid index is one of $m+r_m-1,m+r_m$. Replace it by $m-r_m$ by
telescoping vertically. In the average over $h$ all intermediate vertical terms through
index $m+r_m-2$ occur with the same rotated argument $P^{J_t+h}$. The possible final
term at $i=m+r_m-1$ has an indicator depending on the rotated angle. Taking absolute
values before averaging bounds each term, including the possible final one, by
$\mathcal A_{H_m}|V_i|$ composed with the common rotation. The common random rotation
$P^{J_t}$ is an isometry. Finally $G_{m-r_m}$ is a step function with $O_d(2^{m-r_m})$
jumps. After any rotation, in each sheet the number of jumps is still $O_d(2^{m-r_m})$,
since each power has at most two pieces there. Its $\Delta_m$ norm is $O_d(2^{-r_m/2})$
by counting the cells meeting jumps. If $j<m+r_m$ the same direct vertical replacement
suffices, or directly count jumps if $j<m-r_m$. This proves (14) with absolute values
inside the vertical averages, as used below.

### A shorter stop in mean square

Set $j=J$, $m_*=T$ and now take $m_*\le m<M_0$. Use
$$
 t=\min(T,\lfloor m/5\rfloor),\quad r=\lfloor t/1000\rfloor,\quad
 H=\lfloor J^{49/100}\rfloor .
$$
Then $t\ge T/6$ eventually, $m\ge5t$, and $m\le 2^{201t/500}$ eventually (if $t<T$ use
$m<5(t+1)$). Use the same stopping rule with $r$ in place of $r_m$. For the rest of the
proof, norms of projected functions can include the independent uniform grid
translation $\omega\in[0,1)$ introduced above. A norm including it is denoted by a
subscript $\omega$ in addition to the exponent. The translation is the same at every
resolution, so all orthogonality identities hold after integration.

At a pre-stop node let $z=j-W_l$ for walk time $l$, $a=z-m>r$, $s$ the input angle
before averaging in $h$, and $y=2^{z+s}$. The residue for rounding at this node is
$a_0=2^{j-l}3^{J_l}r_0$ for input sheet $r_0$. Write
$$
 R(s,r_0)=f(n(y))-\tfrac12 f(n_1(y/2))-\tfrac12 f(n_2(3y/2)),
$$
where the grids have residues $a_0,a_0/2,3a_0/2$ modulo $d$. The node error including
initial rotations is $\mathcal A_H R$. For $a>\sqrt m$, (15) suffices and sums over all
such strips to $O_A(m^{-A})$ for every fixed $A$. We prove, for $r<a\le\sqrt m$,
$$
 \|\Delta_m\mathcal A_H R\|_{2,\omega}
 \ll_A m^{-1/2}(1+a)^{-A}.                                   \tag{15f}
$$

First, $\|\mathcal A_H |R|\|_4\ll m^{-1/2}$ by (13h). In fact $2n_1$ and $n=n(y)$
differ by a bounded multiple of $c$, as do $2n_2$ and $3n+c$. To compare $n$ with
$3n+c$ use $2n,2n+c$ and $3n+2c,3n+c$ as in §5, plus the one odd update with summable
error. Thus there is a pointwise majorant by a fixed sum as in (13h), apart from an
exponentially small fourth-mean error. Averaging on either partition contracts this
norm by convexity.

Second, we claim
$$
 \|\Delta_m\mathcal A_H R\|_{1,\omega}
 \ll_A m^{-1/2}(1+a)^{-A}.                                   \tag{15g}
$$
By the triangle inequality it suffices to bound each of the two partition averages of
each rotated term separately. Averaging absolute cell means over angle and $\omega$
amounts to taking the left endpoint uniform on the circle. For each rotation, omit
cells crossing a sheet or coordinate break at cost $O(2^{-m})$, as there are at most a
fixed number of breaks. On remaining pieces the rotated left angle is a translate, and
we can bound by the full sliding mean on each possible sheet. Write $Y$ for the left
physical coordinate and $L=Y(2^w-1)$, $w=2^{-m}$ or $2^{-m-1}$. We have $Y\asymp 2^z$,
$L\asymp 2^a$, and the averaging density of $Y$ is $O(2^{-z})$. Replace the angular
mean by the ordinary mean on $[Y,Y+L]$ at cost $O(2^{-m})$, by the relative variation
of $1/y$.

Here are details of the centered residue calculation. Take $N_0$ the point on the
second grid obtained by rounding $3Y/2$ on grid $n_2$, $K=\lfloor3L/(2d)\rfloor$, and
subtract $f(N_0)$ from all three labels of $R$. The constant cancels. Abbreviate
$f_0(v)=f(v)-f(N_0)$. Up to boundary terms and row errors, the integral in $dy$ is
$$
 \frac d3 \sum_{k=0}^{K-1}
 \big(3\,1_{2(N_0+kd)\equiv c\bmod3}-1\big) f_0(N_0+kd).       \tag{15h}
$$
Indeed integrate full parent cells with weight $d$. Their even outputs run over the
first grid, canceling the first child whose change of variable gives weight $d$. Odd
outputs run over the second grid in the indicated class at stride $3d$, while the
second child contributes weight $-d/3$ everywhere. The affine offset and rounding move
endpoints by bounded distances only. Boundary terms are bounded linear combinations of
$O_d(1)$ centered values on the first or second grids within $O_d(1)$ of their
endpoints, allowing parent values converted to their actual base outputs. This follows
also by retaining fractional parent cells with their own lengths before making the
substitutions.

In these estimates the following averaging observation handles moving endpoints. Split
$Y$ by $K$. Each bin, extended to its full length if cut by the octave, has length
$\asymp_d 2^m$ since $L$ is linear in $Y$ with slope $\asymp 2^{-m}$. The extensions
are at comparable positive heights since $a$ tends to infinity. There are $O_d(2^a)$
bins. Within a bin $N_0$ ranges over a progression of step $d$, with bounded lengths of
its preimages. For an upper bound, sum over the full range and divide by $2^m$, then
take the maximum over bins, since $2^a2^m=2^z$. Each fixed shift $N_0+kd$,
$|k|\ll_d 2^a$, thus costs $O((1+a)/\sqrt m)$ in mean absolute centered value by (5a).
This estimate holds also in a fixed class of $N_0$ modulo $3d2^v$,
$v=\lfloor a/4\rfloor$, with the normalized class average, or after deleting any subset
while keeping that denominator. The first-grid boundary values at $u$ may be compared
first to $3u+c$ using §5. Here $3u+c$ is on the second grid within a bounded number of
steps of $N_0$ or $N_0+Kd$. For the §5 comparison each endpoint $u$ runs with bounded
multiplicity in the integral over $Y$ (its unrounded argument has slope bounded away
from zero). After adding all bins, use the two fixed shifts at $2u,3u+c$ in that proof
on the entire comparable octave. This bounds the combined boundary contribution after
division by $L$ by $O(2^{-a}(1+a)/\sqrt m)$ in mean. The initial odd substitutions have
negligible normalized error. Explicitly, the integral of the absolute substitution
errors averaged over $Y$ and divided by $L$ is $O((1+z)2^{-z})$, by reversing
integration, since each parent cell is seen over $O(2^a)$ left positions and only
$O(1)$ cells per octave are edited.

In (15h) take successive blocks of $2^v$ terms, then a remainder. The remainder costs
$O(2^{v-a}(1+a)/\sqrt m)$ in normalized mean by the fixed-shift observation. On whole
blocks replace $f(N_0+kd)$ by $f(T_c^v(N_0+kd))$. Even summed over all shifts the
normalized error is exponentially small in $m$ by inverse branching as in (5a), since
$v\le\sqrt m/4$. For a fixed class of $N_0\bmod 3d2^v$ group a block by count and
endpoint. The index sets and signed weights of the groups are fixed in that class,
since equal counts give the same endpoint translation. The grouping is within this
particular block, with no combining of distinct blocks. For any one representative
value of $N_0$ in the class the pair (endpoint, count) determines the group. By (3),
choosing the test $H$ there equal to the sign of each group sum, the sum of absolute
weights on a **complete block** is
$$
 \ll_A 2^v(1+v)^{-A}.
$$
Here the incomplete-block error in the statement of (3) is absent, by its full-block
proof, which works at every starting point. For each group choose a fixed
representative shift. The mean absolute difference between its endpoint label and
$f(N_0)$ in this class is $O((1+a)/\sqrt m)$ by (5a) and the exponentially small
replacement error even in one class. Multiplying these estimates and summing blocks
gives (15g), increasing the initial $A$ as needed. Centering before the grouping is
essential because the signed weights were bounded in absolute sum only after forming
the groups.

Now $\|V\|_2^2\le\|V\|_1^{2/3}\|V\|_4^{4/3}$ by Hölder. This proves (15f) with
arbitrary power. Summing strip occupations as for Lemma 7 shows that the projected
average differs from its stopped version by
$$
 O_A\big(m^{-1/2}(1+t)^{-A}+m^{-10}\big)
 \quad\text{in } L^2\text{ including }\omega .                 \tag{15i}
$$
The exponential truncation probability is absorbed. The sum of the squares of (15i)
over the coarse range is $o(1)$ since $\sum_{m\le M_0}m^{-1}=O(T)$ and $t\ge T/6$.

## 8A. Centered groups on a short dilation mesh

Continue with the shorter stop, $r=\lfloor t/1000\rfloor$. In formulas involving both
sheets and this margin write $\rho$ for the sheet. The initial rotation length $H$
satisfies $H\gg 2^{49t}$.

Let $\phi$ be any real function bounded by one in absolute value, constant on the
translated children of resolution $m$, with mean zero on each parent on each sheet. For
any integer $a$ write
$$
 \psi=H^{-1}\sum_{h=0}^{H-1}\phi\circ P^{-a-h}.
$$
On each sheet $\psi$ has supremum at most one, total variation $O(2^m)$ and integral
over every subinterval $O(2^{-m})$. Indeed each summand is a translation with at most
two pieces, and a translated interval meets at most two incomplete parents per piece.
Also
$\|\psi\circ P^l-\psi\|_\infty\le 2|l|/H$
by cancellation of overlapping sums.

**Lemma 8.** For $i=m+r$ or $m+r-1$, every sheet $\rho$ and interval $A\subset[0,1)$,
$$
 \left|\int_A G_i(s,\rho)\psi(s,\rho)\,ds\right|
 \ll_{A'} m^{-1/2}(1+t)^{-A'}                                  \tag{15a}
$$
for every fixed $A'>0$, uniformly in the interval, translation and integer rotation
shift $a$.

**Proof.** Let $X=2^i$, $y=X2^s$, and write $\Psi(y)=\psi(\log(y/X),\rho)$ for
$X\le y<2X$. Split $A$ at $s=1/2$. For one resulting interval let $B$ be the
corresponding $y$ interval, and put
$$
 W(y)=1_B(y)X/(y\ln2),\qquad U(y)=W(y)\Psi(y)
$$
extended by zero. Then $W$ has bounded variation $O(1)$, and $\Psi$ on the octave has
variation $O(2^m)$, with integral $O(X2^{-m})$ on every subinterval by partial
summation. The expression to estimate is $X^{-1}\int U(y)f(n(y))\,dy$ with grid
rounding $n(y)$ as in §7.

Partition the full residue grid into blocks of $2^t$ points repeating at distance
$D=d2^t$. Subtract the value of $f$ at the first point of each block, called its
anchor. The absolute value of the integral of the removed function against $U$, divided
by $X$, is $O_d(2^{i-m-t})$ by partial summation on each block. Retain parity words of
length $t$ with count $h\le501t/1000$. For higher counts the discarded centered
integral in absolute value is
$$
 \ll (1+t)m^{-1/2}\exp(-2t/10^6).
$$
Indeed block positions repeat exactly, the fair-bit bound controls the fraction of
discarded positions and (5a) bounds the mean difference from the anchor for each
position over all blocks in a comparable octave. One can enlarge to include the two
partial blocks and use a full progression of anchors of length in height $\asymp X$.
Here and in the next paragraph (5a) uses the conditioning length $v=t$ and shift
parameter $a=t$ there. If $t>2\sqrt m$ the asserted comparison is trivial. All base
trajectories up to $t$ steps are within the box since $i=m+O(t)$, $t\le m/5$,
$m\le M_0$. Replace retained labels by $f(T_c^t n(y))$ leaving the anchors unchanged.
This costs $O_F((1+i)^2 2^t/X)$ by inverse branching and admissibility. For any single
block position the mean replacement error is still $O_F((1+i)^2 2^{2t}/X)$ even after
conditioning, which is exponentially small in $m$.

Group retained grid points by block, count and base endpoint. For each count the number
of groups per block is $O_c(3^h+(3/2)^t+1)$, since the linear part has range at most
$d3^h$ and the additive part is bounded by $|c|(3/2)^t$. As $\theta<793/500$ by
$3^{500}<2^{793}$, the total number of groups meeting the octave is
$$
 \ll_c (X/2^t)(1+t)(3^{501t/1000}+(3/2)^t+1)
 \ll X 2^{-51t/250}.
$$
For each group type fix a representative block position, the same in every block by
periodicity. The mean square of its endpoint label less the anchor over the blocks is
$O((1+t)/\sqrt m)$ by boundedness, (5a) and the single-position replacement estimate.
Consequently the sum of the squared centered coefficients over groups is
$\ll X 2^{-51t/250}(1+t)/\sqrt m$. Cauchy-Schwarz first over groups and then in the
cell displacement bounds the squared normalized retained pairing by
$$
 O_d\big(2^{-51t/250}(1+t)m^{-1/2}\big)\sum_{|k|<2^t}|C_k|,\qquad
C_k=\frac1X\int M_k(y) U(y)U(y+kd)\,dy.                       \tag{15b}
$$
Indeed let $I_c=[0,d)$ for $c>0$ and $I_c=(-d,0]$ for $c<0$. With $A'$ running over groups,
$$
 \sum_{A'}\left|\int_{I_c}\sum_{n\in A'}U(n+v)\,dv\right|^2
 \le d\int_{I_c}\sum_{A'}\left|\sum_{n\in A'}U(n+v)\right|^2\,dv
 =dX\sum_k C_k .
$$
The identity uses ordered pairs in a group with the same displacement $v$. Here
$M_k(y)$ is the indicator that $n(y)$ and $n(y)+kd$ are retained in the same group.
Translation by $D$ increases both endpoints of a common count by $d3^h$ and preserves
all the parity words. Thus $M_k$ is periodic of period $D$, with at most $2^t+1$
intervals in one period, also for the upward rounding convention.

We prove
$$
 |C_k|\ll \min(1,2^{i-m}/|k|)+(1+t)2^{-t}\quad(k\ne0).             \tag{15c}
$$
The term at zero is bounded directly. The following details justify the averaging in (15c).

**Choice of dilations.** Use the log interval $L_0=[1/16,1/8]$ if $B$ is in the upper
half in $s$, and $[-1/8,-1/16]$ if it is in the lower half. For $\lambda\in L_0$, put
$q=2^\lambda$. Then $B/q$ is strictly inside $[X,2X)$ with fixed relative margins.
Pigeonhole multiples of $\theta$ up to $R=2^{4t}$ to get $1\le h_0\le R$ and an integer
$v$ with $0<|h_0\theta-v|\le1/R$. By Lemma 5 the difference is at least $R^{-10}$
eventually, as $h_0\to\infty$. Use all mesh points $\lambda$ in $L_0$ that are integer
multiples of $48(h_0\theta-v)$. Their spacing $\Delta$ is between $48R^{-10}$ and
$48/R$. For multiplier $b_0$ the power $l=48b_0 h_0$ satisfies
$l\theta=48b_0 v+\lambda$ and $|l|\le 48R^{11}$. Both 2 and 3 raised to 48 are 1 on
every nontrivial sheet modulus by the enumeration in §9. For every signed integer $l$
the formula for $P^l$ has angular increment $l\theta$ and residue multiplier
$3^l2^{-\lfloor s+l\theta\rfloor}$, since the successive integer carries telescope,
also under inversion. Thus when $y\in B$ the action $P^l$ takes $(\log((y/q)/X),\rho)$
to $(\log(y/X),\rho)$ without any change of sheet. This holds also for negative powers,
by the inverse formula. On $B$ we may replace $\Psi(y)$ by $\Psi(y/q)$ with error at
most $2|l|/H\ll 2^{-4t}$.

Make this replacement for both factors in $C_k$, change $y=qx$, and average uniformly
over the mesh. With $z=kd$ the resulting expression is the mesh average of
$$
 \frac1X\int M_k(qx)\,qW(qx)W(qx+z)\Psi(x)\Psi(x+z/q)\,dx        \tag{15d}
$$
up to $O(2^{-4t})$. The integration can be restricted to $[X,2X]$ and $\Psi$ extended
by zero. In this formula only the periodic indicator can vary rapidly with $q$ in
normalized integral norm. Indeed, for two parameters within $u$ of each other in
$\lambda$, the normalized $L^1(dx)$ distance of the products **omitting** $M_k$ is
$$
 O_d\big(u(1+|k|2^m/X)\big).                                    \tag{15e}
$$
For $W$ this follows by moving its two endpoints and differentiating its smooth factor.
For $\Psi$ the shift changes by $O_d(|k|u)$, and the $L^1$ change under translation is
at most total variation times the translation distance, by summing jumps (or
integrating the variation measure). The product estimate uses uniform boundedness.

**Averaging the periodic indicator.** Partition $L_0$ into bins of length
$b=2^{-2t-5}$. Within any bin the mesh average of $M_k(qx)$ differs from its period
mean $\mu_k$ by $O_d((1+t)2^{-t})$ in normalized $L^1([X,2X],dx/X)$. Here is a proof
which keeps the mesh cost small.

Regard $M_k$ as a function of $y/D$ modulo one and convolve with the kernel $F_n$ of
Lemma 6 at $n=2^{2t}$. Its period $L^1$ error is $O((1+t)2^{-t})$. Indeed the change at
translation $u$ is $O(2^t\|u\|)$ by the intervals, and integrating against
$\min(n,1/(4n\|u\|^2))$ gives the claim. On the octave after each dilation the same
estimate holds up to a constant by covering with whole periods. The centered polynomial
has Fourier coefficients $a_v$ at $0<|v|<n$, with $\sum|a_v|^2\le1$ by integrating its
square, so $(\sum|a_v|)^2\le2n$.

Expand the normalized squared $L^2$ norm of the bin average of the centered polynomial.
Integrating each exponential gives an absolute bound
$$
 \min(1,D/(X|v q-v' q'|))
$$
using 1 at equality. For $v\ne v'$ the denominator difference is at least $1/2$ since
$q\ge2^{-1/8}$ and $n|q-q'|\le 2nb$. This part costs $O(nD/X)=O_d(2^{-2t})$ by
$i\ge5t$. For $v=v'$ the exact diagonal $q=q'$ costs $O(\Delta/b)$, where $\Delta$ is
the mesh spacing. At mesh index separation $l\ge1$ the frequency difference is
$\gg l\Delta$, and for each fixed first mesh point there are at most two partners at
that separation. Thus the same-frequency terms together cost
$$
 O\big(\Delta/b+(1+\ln(b/\Delta))D/(Xb)\big)
 \ll_d (1+t)2^{-2t}
$$
by $48\cdot2^{-40t}\le\Delta\le48\cdot2^{-4t}$. This uses $\sum |a_v|^2\le1$. Taking
square roots and including the convolution error proves the bin estimate.

Freeze the other factors in (15d) at a representative per bin, at cost $O_d(2^{-t})$ by
(15e). Replace $M_k$ by $\mu_k$ by the bin estimate, then unfreeze. The mesh average
without this indicator differs from the uniform integral in $\lambda$ over $L_0$ by
$O_d(2^t\Delta)$, by (15e) and the endpoint gaps. These costs give the additive error
in (15c).

**Cancellation.** For fixed $x$ the factor $qW(qx)W(qx+z)$ has bounded variation and
supremum $O(1)$ in $\lambda$, since both arguments increase monotonically. For $k\ne0$
set $y'=x+z2^{-\lambda}$. This change is monotone with inverse Jacobian of absolute
size and variation $O_d(1/|k|)$. The signed integral of $\Psi(y')$ over every interval
is $O(X2^{-m})$. Partial summation in $y'$ therefore gives $O_d(X2^{-m}/|k|)$ for the
inner $\lambda$ integral, and the trivial bound is $O(1)$. Integration against
$\Psi(x)/X$ over the octave gives (15c).

Summing (15c) costs $O_d((1+t)2^{i-m})$. The bound (15b) on the squared retained
pairing is then
$$
 \ll (1+t)^2 m^{-1/2}2^{-203t/1000}
 \le (1+t)^2 m^{-1}2^{-2t/1000},
$$
since $\sqrt m\le 2^{201t/1000}$. Together with the anchor, discarded words and
replacement estimates this proves (15a).

### From the endpoint estimate to the coarse projection

Fix a successful stopped walk, before any vertical telescope. With $z=j-W_\tau$, the
output angle after initial rotation to $s'$ is $\{z+s'\}$ and the output index is
$\lfloor z+s'\rfloor$. Thus each of the two index choices $i=m+r-1,m+r$ is selected by
an interval $A_i$ of **output** angles independent of the initial power $h$, since
$z+s'$ ranges over $[z,z+1)$. The output sheet is that of $P^{J_\tau+h}$. Let $V$
denote this stopped function averaged over $h$. To estimate $\|\Delta_m V\|_1$, pair it
with its sign on each translated dyadic grid. This sign already has mean zero on each
parent because the two children have opposite differences, with sign zero allowed.
Moving the projection and changing variables by $P^{J_\tau+h}$ turns the test into
$\psi$ with $a=J_\tau$ on each $A_i$. Lemma 8 gives $O_{A'}(m^{-1/2}(1+t)^{-A'})$
uniformly.

For a fourth norm estimate, telescope each $G_i$ down to $G_{m-t}$ before projection.
For the common base function use the jump count from Lemma 7 in fourth power, giving
norm $O_d(2^{-t/4})$ after projection, uniformly in each rotation. The index indicators
sum to one on the base function. For every vertical term drop its interval restriction
after taking absolute values and use (13h), since $H\gg m$ and all vertical indices are
comparable to $m$. Partition averaging is contractive, so
$$
 \|\Delta_m V\|_4\ll_d 2^{-t/4}+(1+t)m^{-1/2}\ll_d (1+t)m^{-1/2}.
$$
These estimates hold on translated grids including the wrapping cells. Interpolating as
in (15f), then averaging over successful walks and adding (15i), gives
$$
 \|\Delta_m\mathcal A_H G_J\|_{2,\omega}
 \ll_{A'} m^{-1/2}(1+t)^{-A'}+m^{-10}.
$$
Again the sum of squares for $T\le m<M_0$ is $o(1)$. By (10),
$\|G_J-\mathcal A_H G_J\|_2^2\ll H J^{-1/2}=o(1)$.
Orthogonality on each translated grid now removes this average simultaneously at all
those resolutions. Only the initial projection through $T$ remains to be controlled.

## 9. Variance budget and capacities

By §8A at $j=J$ it remains to dispose of the initial projection, denoted by $\Pi_{m_*}$
(conditional average on intervals of length $2^{-{m_*}}$ in each sheet). We claim
$$
 \|\Pi_{m_*}G_j-\mathbb E G_j\|_2=o(1).                          \tag{16}
$$
For $d=1,5,7,17$ respectively use
$$
 (b,l,u)=(1,1,0),(1,4,3),(2,3,1),(2,8,7).
$$
The residues have unique representations $3^z 2^v$, $0\le z<b$, $0\le v<l$, and
$3^b=2^u$ modulo $d$, directly by enumeration. Identify $(s,3^z2^v)$ for fixed $z$ with
$s-v$ on a circle of length $l$. The transformation $P$ cycles the $b$ circles, and
$P^b$ on each circle is rotation by $b\theta-u$. After scaling the length to one call
this increment $\alpha$.

Put $R=2^{3m_*}$. Pigeonholing $0,\alpha,\ldots,R\alpha$ gives $1\le h\le R$ with
$0<\delta=\|h\alpha\|\le1/R$. Since $\alpha=(b\theta-u)/l$ is irrational, $h$ tends to
infinity as $R$ grows. For a nearest integer $k$ to $h\alpha$, Lemma 5 with $q=bh$ and
$p=hu+lk$ gives
$$
 \delta=\frac{|bh\theta-hu-lk|}{l}>\frac{(bh)^{-10}}{l}\ge\frac{(bR)^{-10}}{l}
$$
eventually by (6). Average the powers $P^{bhv+z}$ for $0\le v<\lfloor1/\delta\rfloor$
and $0\le z<b$. Their exponents are $O_d(R^{11})=O_d(J^{33/100})$ by the choice of
$m_*$, hence at most $j^{2/5}$ eventually since $33/100<2/5$ and $j\ge J$. By (10) this
costs $o(1)$ in $L^1$ on $G_j$. On a coarse test bounded by one, averaging by the
inverse powers is uniformly within $O_d(2^{m_*}\delta)$ of its mean. Indeed on each
circle the mesh of spacing $\delta$ has one remaining gap of length at most $2\delta$
and sampling error at most $4\delta$ per interval. The test is constant on
$O_d(2^{m_*})$ intervals and the circle average over $z$ gives the full mean. Pair with
the sign of the centered coarse projection. This gives convergence in $L^1$, hence (16)
by boundedness.

The convergence in (16) is uniform in the translation. Combining it with §8A gives
$\|\Pi_{M_0}G_J-\mathbb E G_J\|_{2,\omega}=o(1)$. From here on all projected squared
norms are integrated also over $\omega$ and we use only resolutions $m\ge M_0$.

Write $\mathcal E_p$ for the total bridge energy for the full departure cutoff or for
the internal cutoff, which requires both bridge endpoints through $N$. We can use $j=J$
throughout. Choose $\beta=2/5$ if $1\le p\le2$. Otherwise choose
$$
 \beta=\frac12-\frac1{100p}.
$$
Round $H_m$ of §8 down to a power of two. The proof of (14) is unchanged. For
$|i-m|\le2r_m$ we have $i^{1/4}\le H_m\le i/4096$ eventually. Group resolutions by the
value of $H_m$. For each group the sum of the squared norms of the errors
$\Delta_m(G_j-\mathcal A_{H_m}G_j)$ is at most
$$
 \|G_j-\mathcal A_{H_m}G_j\|_2^2\le 2\|G_j-\mathcal A_{H_m}G_j\|_1
 \ll H_m j^{-1/2}
$$
by (10) and telescoping powers. Orthogonality follows by integrating a finer dyadic
difference over each coarser cell. Summing over the powers of two gives $o(1)$ since
$\beta<1/2$. Beyond resolution $2j$ the unprojected squared error is $O_d(2^{-j})$ by
the jump count. The coarse projection was handled by (16) and §8A.

Put $I_0=[M_0/2,2j]\cap\mathbb Z$ and $H(i)=\min(i,j^\beta)$. Squaring (14) by
Cauchy-Schwarz costs $O(r_m)$ per term. Each $i$ occurs for at most
$O(\exp(2100\sqrt{\ln i}))$ different $m$, with $r_m$ at most this order, since
$m/i\to1$. Terms with $j<m-r_m$ have only the summable error, and the remaining indices
are in $I_0$ eventually. The squared errors $O(m^{-20})$ and the corresponding errors
in the mask bounds cost $o(1)$ in total, including these multiplicities. On all
contributing indices $H_m\asymp H(i)$. To be explicit about the variance accounting,
for each translation use the orthogonal sum of the centered $\Pi_{M_0}$ term, the
differences up to $2j$, and the remainder. Insert the averages at those differences
using $(x+y)^2\le2x^2+2y^2$, then integrate the identity and bounds over translations.
This costs no factor for the number of translated grids. The projection errors here are
uniform over admissible functions of the stipulated bounds, independently of whether a
sequence of voltages converges pointwise. By (11) the variance is thus bounded by
$$
 \operatorname{Var}(G_j)\le o(1)+
 \sum_{i\in I_0}\frac{e^{10000\sqrt{\ln i}}}{\sqrt{H(i)}}\|V_i\|_2^2.     \tag{17}
$$

In applying (17) we may divide the indices into ranges before (11).
On any chosen range, the estimate prior to (11) charges each
$\|\mathcal A_{H_m}|V_i|\|_2^2$ with the multiplicities just bounded.
In particular a different uniform upper bound on these terms can
be used on that range.

For $1\le p\le2$ boundedness and (9) give $\|V_i\|_2^2\ll_p b_{i,p}+2^{-i}$. The
coefficient in (17) through $j^\beta$ decreases eventually and the supremum beyond is at
most $j^{-\beta/2} e^{10000\sqrt{\ln(2j)}}$. Each bridge occurs at most eleven times and
all required endpoints are in the box. Consequently
$$
 \operatorname{Var}(G_j)\le o(1)+
 e^{30000\sqrt{\ln M_0}}M_0^{-1/2}\mathcal E_p .                \tag{18}
$$

In (18) we need only the even departures in $\mathcal S$ with
$2^{M_0/2-4}\le x<2^{2J+6}$, since these contain every term
in (9) with $i\in I_0$. All dynamical conditions are still imposed.
For a binary label with separated terminals, (8) bounds the
variance away from zero. With $p=1$, (18) then gives at least
$\mathcal L_1(N)$, absorbing the fixed positive factor by the
slack between $30000$ and $2\cdot10^6$. This proves the lower bound in (1). The upper
bound follows from
the estimate after Lemma 4. Adding and subtracting the
signed limit in §3 gives $E(N)/2+L/2+o(1)$ for $D=1$ and
$E(N)/2-L/2+o(1)$ for $D=-1$. For a full admissible $f$ on
all integers with $d=1$, the limiting variance is
$d_{f^2}-d_f^2$ by (4) for $f,f^2$ and the grid integration
in §7. On a unit lattice one instead takes conditional means.

## Finite crossing data

Here $N=2^k-1$, the cut is the complement of the hitting set of 1, and Signed uses the
signed chain from 11. The last octave is $[2^{k-1},2^k)$. Mass columns are floors after
multiplication by $10^6$.

| Law | $k$ | Last crossings | Last mass | Total mass |
|---|---:|---:|---:|---:|
| $-1$ | 6 | 7 | 156924 | 1371775 |
| | 12 | 419 | 140568 | 2271934 |
| | 18 | 24087 | 127332 | 3073355 |
| | 22 | 367209 | 121374 | 3567578 |
| | 24 | 1438122 | 118849 | 3806507 |
| $+5$ | 6 | 4 | 110178 | 1124067 |
| | 12 | 229 | 77230 | 1637285 |
| | 18 | 13052 | 69244 | 2074461 |
| | 22 | 196645 | 65015 | 2341257 |
| | 24 | 765691 | 63327 | 2468722 |
| Signed | 6 | 10 | 223256 | 1276598 |
| | 12 | 451 | 152824 | 2276892 |
| | 18 | 26307 | 139228 | 3151346 |
| | 22 | 397464 | 131524 | 3687917 |
| | 24 | 1555161 | 128632 | 3946431 |

For all three laws the ratio of last masses at 24 and 12 lies strictly between
$1/\sqrt2$ and 1. The ratio of total masses lies strictly between $\sqrt2$ and 2. Thus
even the comparison over a doubling of $k$ shows appreciable finite-scale variation
relative to a pure square-root model. This supplies no asymptotic lower exponent. Each
label used here is certified by descent to a previous label, a closed lap or a covered
point of the infinite signed chain. The bound on chain coverage is checked before
accepting orbit segments. Each unit reciprocal is rounded down in steps of $2^{-64}$ and
the number of summands times that step bounds the error. Both endpoints give the same
displayed floors.

For (15b), a finite calculation can expand the square at fixed cell
displacements over all ordered pairs, including the diagonal, in either
rounding convention. The finite check at $N=256$ orients bridges by
departure relative to the complement of the hitting set. Wiring each
side gives resistance equal to the reciprocal of the total crossing mass
when that mass is positive.

### A sharp obstruction to improving the upper estimate by single-pair survival

The failure probability in Lemma 4 for displacement $c$ has order exactly $r^{-1/2}$,
also for an initially even first input. Indeed the first step always mismatches, giving
gap one. Up to its return to zero, pad the sequence of mismatch signs with independent
fair signs after the horizon or after absorption. Conditional on the past at each
mismatch the direction is fair, since the mismatch is predictable. Equivalently one may
use a separate fresh sequence for the successive mismatches, and another for matches.
If the simple walk from one stays positive for $r-1$ moves there cannot have been an
equal-count merger by physical date $r$.

For $n=r-1$ that walk survival probability is $2^{-n}\binom n{\lfloor n/2\rfloor}$.
Subtract paths ending at each nonnegative height from zero that visited $-1$ from all
paths ending there. Reflection through the first visit to $-1$ gives the bad count as
the number from $-2$ to the same endpoint. The resulting consecutive binomial
differences telescope. For the lower bound, the binomial count has variance $n/4$ by
independent bits. At least three quarters of its mass lies within $\sqrt n$ of its mean
for $n\ge1$, by bounding the tail with its squared deviation. The maximum atom is
central and hence $\gg(1+n)^{-1/2}$. Lemma 4 gives the reverse inequality, at cost at
most a factor two for the even condition.

This establishes sharpness for that merger test alone. Equal labels can occur even on
failures, and the constant voltage witnesses complete cancellation. The lower arguments
have no uniform positive conditional disagreement probability on these pairs. In the
opposite direction, the mesh argument used $H=o(\sqrt J)$ for the initial projection,
and required $2^{44t}$ powers to be affordable in its worst-case guarantee. The
centered group argument here takes $\sqrt m\le 2^{201t/1000}$ to fit inside the
$2^{-203t/1000}$ estimate for the summed pair terms. These are restrictions of this
proof.
