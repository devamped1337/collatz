---
name: theory/models_computation/tao_power_rate/L16176_growth_of_component_crossings/_proof
desc: |
  Positive terminal mass forces variance. Signed sums over cells with a common endpoint control the coarse scales, and a merger bound charges the remaining variance to even bridges.
tags: []
sources: []
created: 2026-12-27T10:47:23Z
updated: 2026-12-27T10:47:23Z
---

# theory/models_computation/tao_power_rate/L16176_growth_of_component_crossings/_proof

***

For [[theory/models_computation/tao_power_rate/L16176_growth_of_component_crossings/_index|L16176]] we first show that each eligible terminal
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
For a binary label, all positive powers of $|D|$ agree. Write $E(N)$ for this common value. The native hitting cut uses the
indicator of the complement of the basin of 1.

For the full binary cut under the separation condition in §2 we will prove, eventually,
$$
 \exp\!\big(10^{-10}(\ln\ln\ln N)^2\big)\le E(N)\ll\sqrt{\log N}. \tag{1}
$$
We will prove the stronger lower bound $\mathcal L_p(N)$ with $p=1$, where
$$
 J=\lfloor(\log N)/10\rfloor,\quad
 M_0=\lfloor\exp(10^{-9}(\ln\ln J)^2)\rfloor,\quad
 \mathcal L_p(N)=\sqrt{M_0}\exp(-10^6(1+p)\sqrt{\ln M_0}).       \tag{2}
$$

For each fixed finite $p$ the natural logarithm of this quantity is
$(5\cdot10^{-10}+o(1))(\ln\ln\ln N)^2$.
Thus the lower bound in (1) beats every fixed power of
$\log\log N$ and is $o((\log N)^a)$ for each $a>0$.
The onset depends on the law, pins, and exponent. The proof
by compactness does not give a numerical threshold.

## 2. Allowed changes and controls

Allow finitely many odd edits with positive integral outputs for every $c$. For $c=1$
also allow bounded changes, still with positive integral outputs, of the odd numerator on a subset $Z$ of a finite union of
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

In §§3 to 9 we allow any integer $j\in[J,2J]$. Throughout the proof constants implicit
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
The estimate holds for step one and for step $d=|c|$ at each allowed $c$.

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
We may use the function on all positive integers by setting it to zero outside $\mathcal S$ if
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
We will combine two integrals whose logarithmic terms give the desired linear form and
whose signs prevent cancellation.

For $200\le k<400$ let $m_k(a,b)=\max(|ak-100b|,|a(k+1)-100b|)$. On $[k/100,(k+1)/100]$
each $|ax-b|$ is at most $m_k(a,b)/100$ and $x\ge k/100$. Thus
$$
 \left|\frac{P(x)}{x^4}\right|\le U_k
 =\frac{m_k(1,2)^2m_k(1,3)^3m_k(1,4)^2m_k(5,12)}{100^4 k^4},
 \qquad \max_{200\le k<400}U_k=U_{364}=\frac{441045}{127848448}<\frac1{288}.
$$
The finite comparison uses only integers. For each of the 200 indices multiply the
numerator by $127848448$ and subtract it from $441045(100k)^4$. The minimum is zero at
$k=364$. On $[13/5,27/10]$ the four absolute linear factors are at least $1/2,1/4,1,1$,
respectively, and $x^4\le81$. There $|P(x)/x^4|\ge1/20736>2^{-15}$.

Write $(3-x)P(x)^n=\sum_{j=0}^{8n+1}c_jx^j$ and $C=c_{4n}$. Multiplying the sums of
absolute coefficients of the factors gives
$|C|\le4(3^2 4^3 5^2\cdot17)^n<4\cdot2^{18n}$. For $(a,b)=(2,3),(3,4)$ we have
$$
 I(a,b)=\int_a^b (3-x)P(x)^n x^{-4n-1}\,dx=C\ln(b/a)+R(a,b),
 \qquad R(a,b)=\sum_{j\ne4n}c_j\frac{b^{j-4n}-a^{j-4n}}{j-4n}.
$$
We claim $D_n R(a,b)\in\mathbb Z$. Each $|j-4n|$ in the sum divides $D_n$. For $j<4n$ we
also need $y^{4n-j}\mid c_j$ at $y=2,3,4$. For a prime $\ell\mid y$ write $e=v_\ell(y)$
and give each factor $ax-b$ of $P$ weight $\min(v_\ell(b),e)$. Counting multiplicities,
the weights sum to $5,4,8$ at $2,3,4$, respectively, hence at least $4e$. In any term
contributing to $c_j$, at most $j$ of the factors of $P^n$ supply their linear term.
Each such choice loses at most $e$ in the valuation bound, and the extra factor $3-x$
can be ignored. This leaves valuation at least $(4n-j)e$ term by term, proving the
claim.

For $L(m)=\operatorname{lcm}(1,\ldots,m)$ we have $L(m)\le4^m$. Indeed for $m\ge2$ put
$r=\lceil m/2\rceil$. Then $L(m)$ divides $L(r)\binom mr$. For each maximal prime power
$\ell^s\le m$ above $r$, its predecessor $\ell^{s-1}$ is at most $r$. Counting multiples
of $\ell^i$ in the factorials gives the binomial valuation as the sum over $i\ge1$ of
$$
 \lfloor m/\ell^i\rfloor-\lfloor r/\ell^i\rfloor-\lfloor(m-r)/\ell^i\rfloor.
$$
The summands are nonnegative and the one at $i=s$ is one. Also $\binom mr\le 4^{m-r}$ by
the binomial sum $2^m$, using the two equal central terms for odd $m$. Induction from
$L(1)=1$ gives the bound, so $D_n\le4^{4n+1}$.

Now set
$$
 W=(2q-p)I(2,3)+(q-p)I(3,4)=C(q\ln3-p\ln2)+R,
 \qquad D_n R\in\mathbb Z.
$$
Since $n$ is even the integrals have signs $+,-$, respectively, matching their
multipliers. The first multiplier is at least one. On the lower-bound interval of length
$1/10$ we have $(3-x)/x\ge1/12$, while on $[2,4]$ we have $|3-x|/x\le1$. Hence
$$
 2^{-15n}/120\le W\le 2q\,288^{-n},\qquad
 D_nW\le8q(8/9)^n<1/2
$$
by $(9/8)^8>2$ and the choice of $n$. If $R\ne0$ then
$|W-R|\ge1/D_n-W>1/(2D_n)\ge2^{-8n-3}$. If $R=0$ then $|W-R|=W\ge2^{-15n}/120$. In
either case $C\ne0$. Dividing by $|C|\ln2$ and using $\ln2<1$ and $n\le8\log q+40$ gives
$$
 |q\theta-p|\ge\frac{2^{-33n}}{480}
 \ge\frac{2^{-1320}}{480}q^{-264}>q^{-300}
$$
for all sufficiently large $q$. This proves (6).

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

## 8. Stopping the scale recursion

Let $\Delta_m$ be averaging on dyadic intervals of $s$ of length $2^{-m-1}$ minus
averaging on their parents of length $2^{-m}$, separately on each sheet. These are
orthogonal projections by direct integration. Write
$$
 r_m=\lceil\exp(2000\sqrt{\ln m})\rceil,\quad
 H_m=\lfloor\min(m/16384,j^\beta)\rfloor,\quad
 1/3<\beta<1 .
$$
In this section take sufficiently large $j$ and $m_*\le m\le 2j$, where
$m_*=\lfloor(\log J)/10000\rfloor$. Thus $r_m=o(m)$ uniformly in the tail. All
logarithms in this expression for $r_m$ are natural.

**Lemma 7 (one resolution).** Uniformly in this range,
$$
 \|\Delta_m\mathcal A_{H_m}G_j\|_2
 \le \sum_{|i-m|\le 2r_m}\|\mathcal A_{H_m}|V_i|\|_2+O(m^{-10}).
 \tag{14}
$$
When $j<m+r_m$ use only indices between $j$ and $m-r_m$ if $j\ge m-r_m$. If $j<m-r_m$
the sum can be omitted.

**Proof.** Use $W_t=t-\theta J_t$ for a fair walk. Along a word with $J_t$ odd steps the
angular sample at scale $j$ is moved to the grid rounding of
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
Here the grid before rounding is a fixed residue $a_0$ modulo $d$ and the children round
$y/2$ and $3y/2$ on residues $a_0/2$ and $3a_0/2$. To see (15), first integrate in $dy$
on any prefix. Each full cell has length $d$, with bounded endpoint error. Split the sum
of the parent labels by parity. Even outputs give exactly the first child's grid sum up
to bounded endpoints. The odd outputs occur on the second child's grid restricted to one
class modulo three, with bounded endpoint errors from $c$. They have to give one third
of its grid sum. The scaling factors are exactly these because the two child integrals
are weighted by $1/2$ and the slopes are $1/2,3/2$. Replacing odd labels by their actual
outputs costs $O(1)$ here, by admissibility and the bounded number of edits per octave.
For the one-third comparison apply (3) to the second grid at depth
$v=\lfloor(z-m)/4\rfloor$, replacing by $f(T_c^v n)$. Intermediate values are
$\gg 2^{z-v}$ and $\ll 2^{z+v+O(1)}$, within the box for the stated stopping rule. At
most $O((v+1)^2 2^v)$ starts encounter edits by inverse branching (there are $O(v+1)$
relevant octaves). The remaining error per start is $O((v+1)2^{v-z})$. The grid length
is $O(2^{z-m}+1)$. Partial summation against $1/(y\ln2)$ costs $O(2^{-z})$ times the
prefix bound, giving (15). The estimate is absolute even for subintervals much shorter
than $2^{-m}$. A wrap of the initial rotation requires at most two pieces.

The expected number of visits to each strip of width one for $j-W_t$ is uniformly
bounded by the first-entrance argument of Lemma 3. Summing (15) by strips and dividing
by the parent or child interval length therefore costs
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

## 8A. Pushing the coarse projection past every power of the double logarithm

The next argument works with signed test functions before taking absolute values. Equal
endpoints give a small number of groups on each block. The square of a test sum on a
group involves pairs separated by an integer distance. After averaging over small
dilations, the periodic test for belonging to the same group can be replaced by its
mean. The remaining signed integral is small by cancellation in the dilation parameter.

In this section put
$$
 m_*=\lfloor(\log J)/10000\rfloor,\quad
 t=\lfloor(\log J)/10^9\rfloor,\quad
 H=\lfloor J^{1/4}\rfloor .
$$
Use $m_*\le m\le M_0$ with the new $M_0$ in (2). Eventually $m\ge 90000t$,
$M_0=J^{o(1)}$, and $r_m\le t/1000$ uniformly. Indeed
$2000\sqrt{\ln M_0}\le 2000\cdot10^{-9/2}\ln\ln J$ and $2000\cdot10^{-9/2}<1$. These
very large separations simplify the error bounds.

Let $\phi$ be any real function bounded by one in absolute value, constant on the
children of resolution $m$, with mean zero on each parent on each sheet. For any integer
$a$ write
$$
 \psi=H^{-1}\sum_{h=0}^{H-1}\phi\circ P^{-a-h}.
$$
On each sheet $\psi$ has supremum at most one, total variation $O(2^m)$ and integral
over every subinterval $O(2^{-m})$. Indeed each summand is a translation with at most
two pieces, and a translated interval meets at most two incomplete parents per piece.
Also
$\|\psi\circ P^l-\psi\|_\infty\le 2|l|/H$
by cancellation of overlapping sums.

**Lemma 8.** For $i=m+r_m$ or $m+r_m-1$, every sheet $r$ and interval $A\subset[0,1)$,
$$
 \left|\int_A G_i(s,r)\psi(s,r)\,ds\right|\ll 2^{-t/1000}.       \tag{15a}
$$
All constants are uniform in $a,A$ and the admissible functions of the fixed bounds.

**Proof.** Let $X=2^i$, $y=X2^s$, and write $\Psi(y)=\psi(\log(y/X),r)$ for $X\le y<2X$.
Split $A$ at $s=1/2$. For one resulting interval let $B$ be the corresponding $y$
interval, and put
$$
 W(y)=1_B(y)X/(y\ln2),\qquad U(y)=W(y)\Psi(y)
$$
extended by zero. Then $W$ has bounded variation $O(1)$, and $\Psi$ on the octave has
variation $O(2^m)$, with integral $O(X2^{-m})$ on every subinterval by partial
summation. The expression to estimate is $X^{-1}\int U(y)f(n(y))\,dy$ with grid rounding
$n(y)$ as in §7.

Partition the whole residue grid into blocks of $2^t$ consecutive grid points, repeating
by translation by $D=d2^t$. Retain parity words of length $t$ with count $h\le3t/5$. The
others have normalized weight $O(e^{-t/50}+D/X)$ by complete blocks and the fair-bit
bound. Replace the retained values by $f(T_c^t n(y))$. This costs $O_F((i+1)^2 2^t/X)$
by the inverse-branch and admissibility estimates of §7, since intermediate heights are
$\gg X2^{-t}$ and $\ll_c X2^t$ and lie in the box. In particular we do not delete any
cells from the grouping on account of edits. All unedited grouping tests are periodic.

Group the retained grid points by block, count, and base endpoint. For each count there
are $O_c(3^h+(3/2)^t+1)$ possible endpoints in a block. Indeed the linear term varies by
at most $d3^h$, and the additive term is bounded by $|c|(3/2)^t$ by iteration.
Consequently the total number of groups meeting $B$ is
$$
 O_c\big((X/2^t)(t+1)(3^{3t/5}+(3/2)^t+1)\big)
 \ll X2^{-t/32}.
$$
Here $\theta<8/5$, so $3\theta/5<24/25$. For each group integrate $U$ over its cells.
Cauchy-Schwarz in the groups, followed by Cauchy-Schwarz in the within-cell displacement
(of length $d$), bounds the squared normalized pairing after replacement by
$$
 O_d(2^{-t/32})\sum_{|k|<2^t}|C_k|,\qquad
 C_k=\frac1X\int M_k(y) U(y)U(y+kd)\,dy.                       \tag{15b}
$$
Indeed let $I_c=[0,d)$ for $c>0$ and $I_c=(-d,0]$ for $c<0$. With $A'$ running over
groups,
$$
 \sum_{A'}\left|\int_{I_c}\sum_{n\in A'}U(n+v)\,dv\right|^2
 \le d\int_{I_c}\sum_{A'}\left|\sum_{n\in A'}U(n+v)\right|^2\,dv
 =dX\sum_k C_k .
$$
The identity uses ordered pairs in a group with the same displacement $v$. Here $M_k(y)$
is the indicator that $n(y)$ and $n(y)+kd$ are retained in the same group. Translation
by $D$ increases both endpoints of a common count by $d3^h$ and preserves all the parity
words. Thus $M_k$ is periodic of period $D$, with at most $2^t+1$ intervals in one
period, also for the upward rounding convention.

We prove
$$
 |C_k|\ll \min(1,2^{i-m}/|k|)+2^{-4t}\quad(k\ne0).             \tag{15c}
$$
The term at zero is bounded directly. The following details justify the averaging in
(15c).

**Choice of dilations.** Use the log interval $L_0=[1/16,1/8]$ if $B$ is in the upper
half in $s$, and $[-1/8,-1/16]$ if it is in the lower half. For $\lambda\in L_0$, put
$q=2^\lambda$. Then $B/q$ is strictly inside $[X,2X)$ with fixed relative margins.
Pigeonhole multiples of $\theta$ up to $R=2^{1000t}$ to get $1\le h_0\le R$ and an
integer $v$ with $0<|h_0\theta-v|\le1/R$. By Lemma 5 the difference is at least
$R^{-300}$ eventually, as $h_0\to\infty$. Use all mesh points $\lambda$ in $L_0$ that
are integer multiples of $48(h_0\theta-v)$. Their spacing $\Delta$ is between
$48R^{-300}$ and $48/R$. For multiplier $b_0$ the power $l=48b_0 h_0$ satisfies
$l\theta=48b_0 v+\lambda$ and $|l|\le 2^{302000t}$. Both 2 and 3 raised to 48 are 1 on
every nontrivial sheet modulus by the enumeration in §9. For every signed integer $l$
the formula for $P^l$ has angular increment $l\theta$ and residue multiplier
$3^l2^{-\lfloor s+l\theta\rfloor}$, since the successive integer carries telescope, also
under inversion. Thus when $y\in B$ the action $P^l$ takes $(\log((y/q)/X),r)$ to
$(\log(y/X),r)$ without any change of sheet. This holds also for negative powers, by the
inverse formula. On $B$ we may replace $\Psi(y)$ by $\Psi(y/q)$ with error at most
$2|l|/H\ll 2^{-10t}$.

Make this replacement for both factors in $C_k$, change $y=qx$, and average uniformly
over the mesh. With $z=kd$ the resulting expression is the mesh average of
$$
 \frac1X\int M_k(qx)\,qW(qx)W(qx+z)\Psi(x)\Psi(x+z/q)\,dx        \tag{15d}
$$
up to $O(2^{-10t})$. The integration can be restricted to $[X,2X]$ and $\Psi$ extended
by zero. In this formula only the periodic indicator can vary rapidly with $q$ in
normalized integral norm. Indeed, for two parameters within $u$ of each other in
$\lambda$, the normalized $L^1(dx)$ distance of the products **omitting** $M_k$ is
$$
 O_d\big(u(1+|k|2^m/X)\big).                                    \tag{15e}
$$
For $W$ this follows by moving its two endpoints and differentiating its smooth factor.
For $\Psi$ the shift changes by $O_d(|k|u)$, and the $L^1$ change under translation is
at most total variation times the translation distance, by summing jumps (or integrating
the variation measure). The product estimate uses uniform boundedness.

**Averaging the periodic indicator.** Partition $L_0$ into bins of length $2^{-12t}$. In
any bin the mean over its mesh points of $M_k(qx)$ differs from the period mean $\mu_k$
by $O_d(2^{-8t})$ in normalized $L^1([X,2X],dx/X)$. To prove this, regard $M_k$ as a
function of $y/D$ modulo one. Convolve with $F_n$ of Lemma 6 at $n=2^{60t}$. The
normalized $L^1$ error on one period is $O(2^t2^{-26t}+1/(n2^{-26t}))$ by the
translation bound on the jumps and the kernel tail. On $[X,2X]$ after each dilation this
costs at most a constant times that error plus $O(D/X)$. The polynomial has unchanged
mean and all coefficients of absolute value at most one.

Expand the normalized squared $L^2$ norm of the bin average of the centered polynomial.
For each pair of nonzero frequencies $v_1,v_2$ of absolute value at most $n$, the
integral of a product with one factor conjugated is bounded by
$$
 \min(1,D/(X|v_1q-v_2q'|))
$$
using 1 at equality, by integrating the exponential. Given $q$, the fraction of $q'$ in
the bin with $|v_1q-v_2q'|<2^{-200t}$ is $O(2^{12t}(2^{-200t}+\Delta))$, since the
derivative of $2^\lambda$ is bounded below on $L_0$. On the rest the integral is
$O(D2^{200t}/X)$. Multiply these bounds by $4n^2$ and use $i\ge90000t$. The near terms
cost $O(2^{-68t}+2^{-868t})$ and the remaining ones $O_d(2^{321t-i})$ in this squared
norm. Taking a square root and adding the convolution errors proves the stated bin
estimate.

Freeze the other factors of (15d) at a representative of each bin. This costs
$O_d(2^{-11t})$ by (15e) since $i\ge m$. The bin estimate allows replacement of $M_k$ by
$\mu_k$. The weights here are the fractions of mesh points in the respective bins and
sum to one. Unfreeze the remaining factors using (15e) again. We can now replace the
mesh average by the uniform integral in $\lambda$ over $L_0$ with error $O_d(2^t\Delta)$
by (15e) and the endpoint mesh gaps. All these errors together are $O_d(2^{-4t})$.

**Cancellation.** For fixed $x$ the factor $qW(qx)W(qx+z)$ has bounded variation and
supremum $O(1)$ in $\lambda$, since both arguments increase monotonically. For $k\ne0$
set $y'=x+z2^{-\lambda}$. This change is monotone with inverse Jacobian of absolute size
and variation $O_d(1/|k|)$. The signed integral of $\Psi(y')$ over every interval is
$O(X2^{-m})$. Partial summation in $y'$ therefore gives $O_d(X2^{-m}/|k|)$ for the inner
$\lambda$ integral, and the trivial bound is $O(1)$. Integration against $\Psi(x)/X$
over the octave gives (15c).

Summing (15c) costs $O_d(1+t2^{i-m})$. Since $i-m\le t/1000$, (15b) and the initial
replacement errors prove (15a).

### From the endpoint estimate to a coarse projection

For $j=J$ consider $\Delta_m\mathcal A_H G_j$. Pair it with its sign. Moving $\Delta_m$
onto the sign gives a test of the form $\phi$ above, since the sign has opposite values
on the two children of any nonzero difference and may be set to zero elsewhere. Apply
the stopped comparison of §8, **before** the vertical telescope, with this fixed $H$.
The proof of (15) is uniform in the initial rotation, with no bound on $H$ needed for
this step. Hence the integrated error is $O(m^{-10})$. At a successful exit, writing
$z=j-W_\tau$ and $s'$ for the angle after the initial rotation, the output angle is
$\{z+s'\}$ and the grid index is $\lfloor z+s'\rfloor$. For fixed walk the index is
either $m+r_m-1$ or $m+r_m$, chosen by membership of the **output angle** in an interval
for each alternative (endpoints are immaterial). Indeed $z+s'$ ranges over $[z,z+1)$.
For $z=u+\alpha$ with $u$ integral and $0\le\alpha<1$, the output intervals for indices
$u,u+1$ are $[\alpha,1)$ and $[0,\alpha)$, respectively. Change variables by the full
rotation $P^{J_\tau+h}$ before averaging over $h$. The index intervals are independent
of $h$, and the test becomes $\psi$ with $a=J_\tau$. Thus (15a) gives
$$
 \|\Delta_m\mathcal A_H G_j\|_1\ll 2^{-t/1000}+m^{-10}.
$$
Boundedness gives the same estimate for its squared $L^2$ norm. The sum over
$m_*\le m<M_0$ is $o(1)$ since $\ln M_0=o(t)$. By (10),
$\|G_j-\mathcal A_H G_j\|_2^2\ll H j^{-1/2}=o(1)$.
Consequently the entire projection onto differences from $m_*$ through $M_0-1$ is
negligible in $L^2$, by orthogonality. Only the part through $m_*$ still requires the
elementary irrational rotation argument.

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
 \delta=\frac{|bh\theta-hu-lk|}{l}>\frac{(bh)^{-300}}{l}\ge\frac{(bR)^{-300}}{l}
$$
eventually by (6). Average the powers $P^{bhv+z}$ for $0\le v<\lfloor1/\delta\rfloor$
and $0\le z<b$. Their exponents are $O_d(R^{301})=O_d(J^{903/10000})$ by the choice of
$m_*$, hence at most $j^{1/4}$ eventually since $903/10000<1/4$ and $j\ge J$. By (10)
this costs $o(1)$ in $L^1$ on $G_j$. On a coarse test bounded by one, averaging by the
inverse powers is uniformly within $O_d(2^{m_*}\delta)$ of its mean. Indeed on each
circle the mesh of spacing $\delta$ has one remaining gap of length at most $2\delta$
and sampling error at most $4\delta$ per interval. The test is constant on
$O_d(2^{m_*})$ intervals and the circle average over $z$ gives the full mean. Pair with
the sign of the centered coarse projection. This gives convergence in $L^1$, hence (16)
by boundedness.

Combining (16) with §8A gives $\|\Pi_{M_0}G_J-\mathbb E G_J\|_2=o(1)$. From here on we
use only resolutions $m\ge M_0$.

Write $\mathcal E_p$ for the total energy $\sum |D(x)|^p/x$ over even departures through
$N$, requiring also $3x+c\le N$ in the internal convention. We can use $j=J$ throughout.
Choose $\beta=2/5$ if $1\le p\le2$. Otherwise choose
$$
 \max\left(\frac13,\frac{p-2}{2(p-1)}\right)<\beta<\frac12 .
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
are in $I_0$ eventually. The squared errors $O(m^{-20})$ and the corresponding errors in
the mask bounds cost $o(1)$ in total, including these multiplicities. On all
contributing indices $H_m\asymp H(i)$. By (11) the variance is thus bounded by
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
slack between $30000$ and $2\cdot10^6$. This proves (1) with
the upper estimate after Lemma 4. Adding and subtracting the
signed limit in §3 gives $E(N)/2+L/2+o(1)$ for $D=1$ and
$E(N)/2-L/2+o(1)$ for $D=-1$. For a full admissible $f$ on
all integers with $d=1$, the limiting variance is
$d_{f^2}-d_f^2$ by (4) for $f,f^2$ and the grid integration
in §7. On a unit lattice one instead takes conditional means.

## 10. Finite crossing data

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

The bounds proved here leave a gap. In (15d) the available
mesh resolves blocks with $t$ a small multiple of $\log J$.
We used $r_m\ll t$ to retain cancellation at the exit. Neither
the data nor this argument determine a sharp order or distinguish
binary crossing rates of escaping and cyclic components.
