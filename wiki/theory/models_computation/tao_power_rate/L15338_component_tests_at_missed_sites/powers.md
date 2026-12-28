---
name: theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/powers
desc: |
  The adjacent and last changes have the same sharp
  threshold for summing fractional powers. The upper
  bound uses a larger tilt. The lower bound counts distinct
  targets whose arrows first occur after the test date.
tags: []
sources: []
created: 2026-12-26T09:05:19Z
updated: 2026-12-26T09:05:46Z
---

# theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/powers

***

Keep the notation of the [claim](_index.md) and the
[height comparison](_proof.md). Logarithms are binary.
Use the ordinary selection with its fixed shifts $D$ and
any common deadline, including infinity. Use either of the
two original tests and any fixed graph depth from fourteen
to nineteen. The constants below are uniform in the deadline.

## Statement

Write $u_i(w)$ for the bit at a fixed unit. Let $D_N$ count,
as a probability in the same sample as $A_N$, agreement of
the rows and
$$
       u_N(w)=1,\qquad u_i(w)=0\quad(i>N).
$$
Keep $w$ fixed in this test. Only the graphs through $2^{17}N$
are needed. Indeed $u_{N+1}(w)=0$ already forces clearing
with peak below $2^{17}MN$ by (1) of the proof. At indices
from $2^{17}N$ onward every required arrow is drawn. Thus
$D_N\le A_N$, without a monotonicity assumption.

Let $H_2$ be binary entropy and put
$$
 \theta=\log 3,\qquad \eta=1-H_2(1/\theta),\qquad
 q_0=1-\eta/4=0.98748888\ldots .
$$
For $f_N=A_N$ or $D_N$, use the indicator of positivity at
power zero. For fixed real $q\ge0$ we have
$$
 \sum_{2\le N\le X} f_N^q\asymp
 \begin{cases}
 X^{q_0-q}/\sqrt{\log X}&0\le q<q_0,\\
 \sqrt{\log X}&q=q_0,\\
 1&q>q_0 .
 \end{cases}                                                 \tag{P}
$$
At $q=q_0$ the series with additional factor $(\log N)^{-a}$
converges exactly for $a>1/2$. Also $\sum N^p f_N$ diverges
for every $p\ge\eta/4$. The lower bounds come entirely from
paths reaching one.

## Upper bound from records at a larger tilt

For dyadic $R$ write $L=\log R$, $Y=4MR$. Consider **all**
$R\le j<4R$ and the possible readout dates $t$ on
$R\le N<2R$. There are at most two such dates. Write $y=y_j$.
A strict record of the score $2^{s i}T^i y$, $s=1/32$, at
a unit $v$ gives a strict arrival in the sense of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
since $s>1/128$. Include the initial record. At most $O(Y/v)$
starts through $Y$ have such an arrival by subtracting
the reciprocal sum (2) there at dyadic endpoints and summing
the resulting geometric bound.

Let $F$ consist of the units $v$ for which this score starting
at $v$ stays at least $v$ through date $\lfloor\log v\rfloor$.
For $V=2^m$,
$$
 |F\cap[V,2V)|\ll V^{1-\eta_s},\qquad
 \eta_s=1-H_2((1-s)/\theta).
$$
Indeed
$$
  2^h T^h x\le 3^{J_h(x)}(x+2^h)                             \tag{Q}
$$
by the affine formula. At $h=m$ this forces
$J_m(v)\ge(1-s)m/\theta-O(1)$. Use the parity bijection
on $[V,2V)$ and a fair binomial tail. We will use
$0.0500<\eta<0.0501$ and $0.0359<\eta_s<0.0361$.
These bounds follow by expanding $\ln x$ through power
$63$ in $u=(x-1)/(x+1)$, with remainder in absolute value
at most $2|u|^{65}/(65(1-u^2))$.

Except for $O(R^{q_0}/\sqrt L)$ pairs $(j,t)$, there is a
record at $v\in F$, $v\le\sqrt R$, with the path from the
odd readout $w$ to $v$ drawn in **every** $G_i$, $i\ge R$.
Here are the details.

1. Let $\tau$ be the first global minimum for the score
   from $y$. The minimizing site is odd since halving
   decreases the score. It is prime to three since $y$ is.
   It belongs to $F$ by comparison on the suffix.
   Discard minima above $\sqrt R$. Counting arrivals on
   successive dyadic ranges costs $O(R^{1-\eta_s/2})$.
   Otherwise $\tau>t$ for large $R$ since all earlier
   sites through $t$ are at least $MR2^{-t}$. If the path
   from $t$ through $\tau$ stays below $MR$, take the
   minimum itself. Every odd departure on that path is
   drawn, starting with $w$.
2. Otherwise let $l$ be the first date in $[t,\tau]$ with
   $T^l y\ge MR$. For $l\le L$, (Q) forces
   $J_l(y)\ge l/\theta-O(1)$. Counting **all** inputs
   through $Y$ in full binary periods, rounding up, costs
   $O(R2^{-\eta l}/\sqrt l)$ per date. Stirling's formula
   bounds the first eligible coefficient and the rest fall
   geometrically. Discard these pairs. Summation from
   $t=L/4+O(1)$ gives $O(R^{q_0}/\sqrt L)$.
3. For $l>L$ use the first minimum through $l$, at date
   $i$, with $v=T^i y$ and $k=l-i$. It precedes $l$ since
   $2^{sl}MR>Y$. Thus $v$ is a unit, a strict record,
   and its score does not drop through $k$ steps. If
   $v\le\sqrt R$ then $i>t$ and $k\ge\lfloor\log v\rfloor$
   by $2^k v\ge MR$. This gives the required path by
   minimality of $l$.
4. Discard the remaining pairs with $v>\sqrt R$. If
   $k\ge\lfloor\log v\rfloor$, sum as in the first case.
   Otherwise take $V=2^m\le v<2V$ and $k<m$. The mean
   of $3^{J_k}/2^k$ over this octave is one by uniform
   parities. By (Q) it must reach at least $MR/(4V)$.
   For $V\le R^{63/64}$ this costs a fraction
   $O(R^{-1/64})$ by Markov's inequality. For larger $V$,
   $2^{si}v\le Y$ gives $i\le L/2+O(1)$, hence
   $k\ge L/2-O(1)$. Since $V\le Y$, the same required
   ratio gives $J_k\ge k/\theta-O(1)$, costing a fraction
   $O(R^{-\eta/2})$. Charging $O(R/V)$ arrivals per site
   and summing over $O(L^2)$ choices of $V,k$ still fits
   the bound, since $\min(1/64,\eta/2,\eta_s/2)>\eta/4$.

For $0\le q\le1$ use subadditivity, with a union bound at
zero. Each discarded pair has only boundedly many changes
by the [change bound](changes.md). If $b_N$ such pairs
change at $N$, then $b_N^q\le b_N$ for these integer counts.
Since there are $\gg_D R$ bases, this part costs
$O(R^{q_0-q}/\sqrt L)$ on the shell.

For the other pairs, count only changes at a record $v$
as above. The normalized contribution before taking powers
is $O(1/v)$ at a fixed $N,v$ by the strict arrival count.
For fixed $v$ there are only boundedly many changes across
**all** scales. For $q>1-\eta_s$ the resulting bound is
globally summable since $\sum_{v\in F} v^{-q}<\infty$.
At $q\le1-\eta_s$, summing just through $\sqrt R$ costs
$O((1+L) R^{(1-\eta_s-q)/2})$ on the shell. This is smaller
than $R^{q_0-q}/\sqrt L$ by a power. Dyadic summation
gives the upper bounds, also with logarithmic damping
at equality. For $q>1$ use $f_N^q\le f_N$.

## Lower bound from distinct terminal classes

We show, on a sequence of $R$ with bounded multiplicative gaps,
$$
  \#\{N\in[R,2R):D_N\ge1/N\}\gg R^{q_0}/\sqrt{\log R}.       \tag{R}
$$
Take $R=2^{4t}$, $L=4t$, $n=\lfloor t/\theta\rfloor$,
requiring
$$
      3/5<d=3^n/2^t<4/5 .
$$
Such $t$ have bounded gaps by irrational rotation. Indeed
the eight ratios $2^i/3^{\lfloor i/\theta\rfloor}$ for
$0\le i<8$ have successive ratios at most $32/27<4/3$
in cyclic order modulo powers of three. The readout date
on this shell is $t$.

Fix a binary prefix for $y_j$ on which the shifted rows
already agree at its end, both in site and in count. This
exists by the fixed-shift argument of the [proof](_proof.md)
using [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]. Every extension preserves agreement. Fix
also a suffix by taking nineteen successive odd inverse
parents starting at $223$, in reverse order for the forward
word. Each parent of $a$ can be chosen to be a unit by
taking $(2^h a-1)/3$ with $2^h a\equiv4$ or $7\bmod9$.
For example, choosing the least such $h$ gives initial
site $105361$ and total length $h_0=39$. The suffix has
nineteen ones, so $2^{h_0}v=3^{19}u+B$ forces the terminal
$v\equiv223\bmod 3^{19}$ for every starting site $u$
of this suffix. Thus every sufficiently large **odd**
terminal is a $v=y_N$ with $K_N\ge19$ by [[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]].

Fill the middle of length $l=t-O(1)$ with $b=n-O(1)$
ones so the whole word has $n$. Since $b=l/\theta+O(1)$,
the occupied residue conclusion of [[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|L14106]] gives
$$
   \gg {l\choose b}\gg 2^{(1-\eta)t}/\sqrt t                 \tag{S}
$$
different middle numerators modulo $3^b$. Choose one
word per residue. Two words cannot give the same terminal.
The fixed suffix is injective, so the sites before it would
coincide, forcing congruence of the middle numerators.
Within each word the terminal determines $j$ uniquely.
For every such word
$$
              v=d(y_j+B'),\qquad 0\le B'\le2^t,
$$
by expanding the affine part as in (Q).

### A full progression after the terminal

Fix a large positive integer $g$. A chosen word selects
one class of $j$ modulo $2^{t-1}$ because the first bit
is odd and $M/2=3^6$. One step along it adds $3^{n+6}$
to $v$. Require the exact gap $g$ at $v$, by specifying
the one class modulo $2^{g+1}$ for which
$x=(3v+1)/2^g$ is an odd integer. Then $v$ is odd,
$x=Sv$ and the base lies in one class modulo $2^{t+g}$.

For a second fixed integer $a_0\ge1$ keep every ternary
class of $j$ modulo $3^{a_0}$ in which all $K_{j+h}\ge a_0$
eventually, $h\in D$. This is a class test by (3) of the
[proof](_proof.md). Its passing fraction is at least
$1-|D|(1-\Delta)>0$ by the infinite miss density
$\Delta>3/4$ of [[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_index|L15337]]. In each retained class the possible
$x$ form one progression with step
$$
          Q=2\cdot 3^{n+7+a_0}\asymp_{a_0} R^{1/4}.
$$
Take $X'=5MR/2^g$ and require $3X'/4<x\le X'$. Then
$$
  5MR/4-O(1)<v\le 5MR/3,\qquad R\le N<2R .
$$
The affine formula for $v$, $2^t=o(R)$ and the margins
$3/5<d<4/5$ give $N\le j+h<2N$ for each fixed shift.
These comparisons apply even if the progressions were
first extended to all integer parameters.

### A path to one below the cutoff

Put $Z=R^{149/200}$. There are $\gg Z$ units $z$ in
$[Z,2^{1/32} Z]$ reaching one with peak below $MR$.
Indeed count strict arrivals at one from the class
$1\bmod6$ by [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] (1), subtracting endpoints. The
first minimum at tilt $1/128$ is then the first arrival
at one. Apply [[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]], proof §1 (2), with cutoff
$2^{1/32}Z$ and starting date $\lfloor L/10\rfloor$.
Only $o(Z)$ paths exceed that cutoff between the starting
date and the minimum. At earlier dates use $Tx\le2x$
and after the minimum use the lap through one.

For each such $z$ apply [[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]] to $x$ in the specified
progression on $(3X'/4,X']$. Choose binary exponent one,
imbalance constant one, odd prime set $\{3\}$, loss
$\epsilon=1/100$ and central window $(0,1)$ there. The
first parity has imbalance one. The modulus condition
$Q\le(X'/z)^{1-\epsilon}$ holds for large $R$ since
$(51/200)(99/100)>1/4$. This use of the theorem for
growing progressions uses the finite-place rational
Subspace Theorem. With $\gamma=1-\theta/2$ at least
$c X'/(Qz)$ starts have
$$
 \begin{aligned}
  T^H x&=z,\qquad H=\frac{51}{200\gamma}L+O_g(\sqrt L),\\
  T^i x&>2^{(H-i)/16}z\qquad(0\le i<H).
 \end{aligned}
$$
The starts for distinct $z$ are disjoint. Two different
arrival dates would force a ratio greater than $2^{1/16}$.
The total is $\ge c' X'/Q$ for $c'>0$ independent of $g,a_0$,
though the onset can depend on both.

Suppose $T^r x\ge MR$ for some $r<H$. Since $T$ loses
at most a factor two per step, $H-r\ge\log(MR/z)$. Hence
$$
 r\le \frac{51}{200}(1/\gamma-1)L+O_g(\sqrt L)<L
$$
for large $R$, as the coefficient is below $0.975$.
Let $l_0=\lfloor149L/200\rfloor$. For $r\le l_0$ (Q) gives
$$
    T^r x\le 2X'\,3^{J_r(x)}2^{-r}.
$$
A crossing therefore requires multiplier at least $2^g/10$.
Along a full binary period of the progression modulo $Q$
the first bit is odd and the remaining parities through
$l_0$ are independent fair bits since $Q/2$ is odd. From
date one the multiplier is a nonnegative martingale starting
at $3/2$. Stopping at the first crossing of the threshold
or at the last date bounds the crossing fraction by
$15\cdot2^{-g}$. An incomplete period costs
$O(2^{l_0})=o(X'/Q)$.

For $l_0<r<L$, (Q) would give $J_r(x)\ge r/\theta-O(1)$,
so
$$
  J_{l_0}(x)\ge l_0-(1-1/\theta)L-O(1)>l_0/2+c_1 L
$$
for some $c_1>0$ because $149/400>1-1/\theta$.
The same periods and a binomial tail cost only $o(X'/Q)$
further starts. Choose $g$ sufficiently large in terms of
$c'$. At least a fixed multiple of $X'/Q$ starts remain in
each progression and all reach one below $MR$.

### Marks with no deadline

Sum over retained ternary classes. There are still
$\ge c''R2^{-t-g}$ bases per word with $c''>0$ independent
of $a_0$. Each shifted target $y_{j+h}$ for this word
and gap lies in one class modulo $2^{t+g+1}$, even before
the ternary restriction. If the target is reached from its
band, it has a source $u\le CR$ for a fixed constant $C$
and a date $r\ge a_0$ with $T^r u=y_{j+h}$. For $r\le L$
this forces $J_r(u)\ge r/\theta-O(1)$ by (Q).

Through $r=L-t-g-1$ each length-$r$ word fixes the source
modulo $2^r$, and increasing $u$ by $2^r$ adds an odd integer
to the terminal. The terminal class therefore determines
one initial class modulo $2^{r+t+g+1}$. Counting the eligible
words by the binomial tail, we lose at most
$$
          O_D\left(R2^{-t-g}\sum_{r\ge a_0}2^{-\eta r}\right)
$$
bases per word. Fix $a_0$ sufficiently large after $c''$.
A constant fraction survives in each word. By (S) there
are $\gg R^{q_0}/\sqrt L$ distinct bases and distinct
terminals.

For $L-t-g-1<r\le L$ drop the terminal restriction and count
over all words together. The same tail now costs
$O_{D,g}(R^{1-3\eta/4})$ bases, since one target gives one
base per shift. For $r>L$ use the late distinct-target bound
in the proof of [[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_index|L15337]] with sources $\le CR$ and targets
in a fixed interval of positive multiples of $R$. This
costs $O_D(R^{24/25})$. Both losses are of smaller order.

Thus every remaining base belongs even to the sample with
infinite deadline. Its common odd readout is $v=y_N$. The
outgoing arrow at $v$ is absent in $G_N$ since $K_N\ge19$.
At every $i>N$ it is present since $v<M(N+1)$, and the path
from $x$ to one is also drawn. This gives the last change
at $N$ in either test. Each $v$ gives a different $N$, and
the denominator is at most $N$. This proves (R).

For $q<q_0$ use the last complete selected shell before $X$.
At $q=q_0$ each selected shell gives at least a constant
times $1/\sqrt L$. Summing over the bounded gaps gives
the square root and the asserted logarithmic threshold.
For $q>q_0$ any one positive term suffices for the lower
bound. Weighting the unpowered terms by $N^{\eta/4}$
gives the same divergent lower estimate as at $q_0$.

## Precision of the powered sums

For uniformly computable ordinary samples and a fixed
**computable** exponent $q_0<q<1$, the sum of $A_N^q$ is
a limit of increasing computable rational approximations.
One can recover the clearing density to error $2^{-b}$
from this sum to $\lceil qb\rceil+O(1)$ bits. Indeed
if an uncomputed tail of the powered sum is at most $u$,
the unpowered tail is at most $u^{1/q}$ by subadditivity.
Sum increasing lower estimates until they differ from
an upper approximation by less than twice its error
allowance, then apply the [recovery proof](recovery.md)
to the resulting unpowered sum. One may use a rational
upper approximation to $qb$ within one before rounding.
For all cycles the same argument recovers the basin
vector in total absolute error.

The powered sum is computable exactly when entry is
decidable. One direction follows from unpowered recovery.
For the other choose rational $q_0<r<q$. Then
$$
  \sum_{N\ge I} A_N^q\le
       (\sup_{N\ge I} A_N)^{q-r}\sum_N A_N^r .
$$
An entry decision gives a computable tail bound for
$\sum_N A_N$ by the recovery proof, hence a bound tending
to zero for this supremum. One fixed integer upper bound
on the finite last sum suffices. These are assertions of
existence for fixed data. They supply no numerical rate
of convergence without the extra information.
