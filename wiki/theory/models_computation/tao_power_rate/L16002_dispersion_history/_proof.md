---
name: theory/models_computation/tao_power_rate/L16002_dispersion_history/_proof
desc: |
  Bound the number of exceptional scales by a polynomial
  multiplicity estimate. Count periodic pieces on disjoint
  intervals and compare arrivals by remaining time to one.
tags: []
sources: []
created: 2026-12-27T06:34:04Z
updated: 2026-12-27T06:52:18Z
---

# theory/models_computation/tao_power_rate/L16002_dispersion_history/_proof

***

We use the notation of the [claim](_index.md). All logarithms
are binary except $\ln$. We prove the required polynomial and
lattice estimates here. The finite comparisons in §8 use the
[exact computations](evidence/_index.md).

For $r_m=2^{-20}\log m\log\log m$ and $\log\log m\ge1300$
the target is
$$
 \sum_{y\in X,\ y\ge (3/2)^m2^{-r_m}} P_m(y)
                  \le 2^{1-r_m}. \tag{1}
$$

## 1. Distinguishing the native rule from edited paths

For a recorded odd departure $(x,y,g)$ set
$$
 c=2^gy-3x,\qquad a(x)=3x/(3x+1).
$$
For comparison on a deterministic edited graph, transport $x^{-2}$ with factor
$a(x)^2$ per departure. For a single source one can use the same rule on
rational states. The native test requires positive odd integer labels, $g\ge1$
integral and **each** $c=1$. This gives both the correct successor and exact
gap. A product of slope ratios can conceal cancelling changes. For example,
replacing the gaps $4,2$ of $5\to1\to1$ by $3,3$ preserves their sum and the
product of $3/2^g$, yet fails both edge tests.

For the affine tests below, divide the indicated odd numerator rule by its
largest power of two dividing it. For rational labels, keep an odd denominator and take the
valuation on the numerator. A lap with $p$ steps has clock multiplier $\prod
a(x)^2<1$, hence mass tends to zero at fixed sites from that lap. Any finite
collection of such trapped starts has vanishing mass. The same holds for any
summable collection of eventually trapped starts by truncation. Each fixed
trapped start gives zero pressure in §4, since its endpoints stay bounded and
its transported mass tends to zero. Statements about a lap apply to that lap
and its feeders, without inferring the behavior of other components of its
map.

| Group | Exact check and consequence |
|---|---|
| $3x-1$ | Starts $1,5,17$ have periods $1,2,7$ with residual $-1$. The self-return at 1 changes the duration. |
| $3x+5$ | Start 19 has period 3 with residual 5. |
| $3x+7$ | Start 5 has period 2 with residual 7. Agreement modulo six fails to enforce the lift. |
| Rational cycles | $1/17,19/5$ have periods 2 and 3. The slope test holds over the rationals. The integer test fails, and on cleared numerators the residuals are 17 and 5. |
| $5x+1$ | Starts $1,13,17$ have periods $2,3,3$. Residual $2x+1$. The 512 departures from 7 are a prefix test only. |
| Alternative moves from 445, listed as (target, gap) | $(167,3),(83,4),(41,5)$ have residuals $1,-7,-23$. To close the first policy edit $167\to125$ at gap 2, residual $-1$. Following native edges otherwise, each policy takes 17 odd steps and 27 shortcut steps to return. They are separate policies. |
| $T_M$ | The gap-one self-loop at $M=10^{12}+3$ has residual $-M$. Its clock contracts even though $9/4>1$. The native first hits of 1 from $27,445,M$ take $41,24,77$ odd steps. A different assigned target must pass the edge test separately. |

**Two gap-one chains.** From an odd unit (prime to three) at least 5, take the
odd one of $T(x),T(x)-1$. For the positive rule write $Q=2^s q>0$, $s\ge0$ integral and $q$ odd
divisible by three, and start ready, meaning $2^{s+1}\mid x+1$. Choose the one
of $T(x),T(x)+Q$ preserving readiness. Exactly one works since
$T(x)+1=3(x+1)/2$. Both rules preserve units, have gap one, and give
$y\ge4x/3$. Each unchanged step decreases $v_2(x+1)$ by one, so changes recur
with residual $-1$ or $1+2Q$. Finite linking paths do not affect the
conclusion. For example one can arrange readiness after $s$ further native
steps by choosing $T(x)+kQ$, $0\le k<2^{s+1}$. Its first $s$ parities are
fixed and the resulting label varies by $kq3^j$ for the fixed odd count $j$,
an odd stride. Adding a sufficiently large multiple of $2^{s+1}$ to the chosen
$k$ keeps the congruence and makes all bridge sites larger than $x$. Stop at
the first ready site. No earlier nonready bridge site can repeat before
readiness or occur on the ready path.

Starting directly on either chain, the lower recursion gives $x_m\ge 1+(x_0-1)(3/2)^m$, and summing the
bounded offsets gives $x_m=O((3/2)^m)$. The edited contribution is at least
$$
 x_0^{-2}(1-8/(3x_0))>0
$$
by $1-a(x)^2\le2/(3x)$, geometric summation and the product bound
$\prod(1-u_i)\ge1-\sum u_i$ for $0\le u_i\le1$. Thus (1) gives vanishing native
mass at those locations, where the edited transport stays positive.

**Slower paths.** Let $f(0)=0$, $0\le f(i+1)-f(i)\le\beta$ and
$\sum_{i\ge0}(i+1)2^{-f(i)}<\infty$. Set
$$
 e_i=\lfloor\beta i-f(i)\rfloor,\quad g_i=1+e_{i+1}-e_i\in\{1,2\},
 \quad S_i=3^i2^{-i-e_i}\in[2^{f(i)},2^{f(i)+1}).
$$
Start at an odd unit $x_0\ge5$. Choose the least unused odd
$x_{i+1}>(3x_i+1)/2^{g_i}$ with $2^{g_i}x_{i+1}\equiv1\bmod3$. This is one
progression of step six, so the residual $c_i$ satisfies
$$
 1<c_i\le 1+24(i+2),\qquad c_i\equiv1\bmod6.
$$
All labels are distinct units. Define the shortcut at each such departure to
be $2^{g_i-1}x_{i+1}$ and leave all other steps native. Thus all changes are
unambiguous, with native even steps and exact recorded durations. Iteration
gives
$$
 x_i/S_i=x_0+\sum_{j<i}c_j/(3S_j).
$$
This stays between positive constants and the clock product stays positive,
since $\sum 1/x_i<\infty$ and $\ln(1+t)\le t$. For $f(i)=vi$, $0<v<\beta$, the
edits are even bounded in size for fixed $v$. Indeed $x_j/x_i\le 2^{1-v(i-j)}$
for $j\le i$ by monotonicity of $x_i/S_i$. Only $i-j\le 2/v$ can obstruct a
candidate larger than $3x_i/4$. Other examples are
$f(i)=c((i+C)^\delta-C^\delta)$, $0<\delta<1$, $c>0$, with $C$ large enough to
bound the derivative by $\beta$, and $f(i)=p\log(1+i/C)$ with $p>2$ and $C$
likewise large. The last two cases allow growing offsets. One may start above
any prescribed finite test range.

These positive contributions have the prescribed speed, including for
$f(i)=\tfrac12\lfloor\sqrt i\rfloor$ in the verifier. For a single such
source, the capped log height in §4 gives its pressure slope directly when it
converges. Every edge fails the native residual test. In particular the
independent-gap weight, empirical excess, unit condition and finite reciprocal sum
alone cannot exclude these examples. The argument makes no claim that an
arbitrary edited map has a periodic inverse row, or that a slower chain's
labels are already in the native dispersion region.

The verifier also uses the borderline $f(i)=2\log(1+i/16)$. Here the
increments are at most $2\log(17/16)<1/2$. The displayed sum for $x_i/S_i$ is
now at most $x_0+O(\log(i+2))$, by summing $O(1/(j+1))$. The same lower bound
$x_i\ge x_0 S_i$ proves positive limiting clock and $\log x_i/\log i\to2$.
This last case needs no bounded-ratio assertion.

**Edited histories can have positive subword entropy at every slower
exponential speed.** In any of the preceding slower examples with increments
bounded by $v<\beta$, choose a fixed integer $d$ with
$d\min(\beta-v,1-\beta)>2$. Each consecutive aligned block of $d$ gaps
contains both 1 and 2, by differencing the two floors defining its total
excess. Reorder each block to put all its ones first or all its twos first,
according to a prescribed bit. Use the same unused-unit rule with these
reordered gaps. The new cumulative excess differs by at most $d$ at all dates.
Consequently the new $S_i$ differs by factors in $[2^{-d},2^d]$, preserving
the speed and clock conclusions. For $f(i)=vi$ with $v>0$ the same collision
argument bounds the edits, now using $x_j/x_i\le 2^{1+2d-v(i-j)}$.

Take the bit stream obtained by concatenating, for $n=1,2,\ldots$, all binary
strings of length $n$ in lexicographic order. Each such string gives a
different parity factor of length $k_n=2dn+1$ from its block boundary. Indeed
a gap $g$ writes a 1 followed by $g-1$ zeros, so this length decodes $dn$
complete gaps by reading up to the next 1. The first gap of each block tells
the bit. All $2^n$ factors occur by shortcut length $M_n=2d\sum_{j=1}^n
j2^j+k_n$. Hence the infinite word has lower subword entropy at least $1/(2d)$
in bits, by monotonicity between consecutive $k_n$. Furthermore a prefix of
length $m$ with $M_n\le m<M_{n+1}$ has at least $2^n$ factors of length $k_n$.
A partition into $q$ pieces of periods at most $P$ allows at most
$qP+(q-1)(k_n-1)$ such factors by counting interior and boundary starts. Since
$M_{n+1}\le 16d(n+1)2^n$, this gives $q\gg_{d,\gamma}m^\gamma/\log m$ for
$P\le m^{1-\gamma}$, $0<\gamma<1$. Thus even a power lower bound on the piece
count can coexist with an edited slow peak. The obstruction concerns arguments
using those statistics alone.

## 2. Native mass and the simple-prefix reduction

Let $A_m(x)=\prod_{i<m}a(F^ix)$ and $D_m(x)=x/A_m(x)$. Substitution and
telescoping give
$$
 D_m(x)=2^{G_m}F^mx/3^m=x+\frac13\sum_{i<m}2^{G_i}3^{-i},
 \qquad P_m(y)=\sum_{F^mx=y}D_m(x)^{-2}. \tag{2}
$$
Each legal inverse step gives a positive odd parent with exactly the recorded
gap. This proves the sum by expansion, with total at most $\sum x^{-2}\le2$.
For a positive odd integer $C$ the entire tail from $x>C$ is bounded by
$1/(2C)$, integrating $u^{-2}/2$ on $[x-2,x]$. For real $H\ge2$ one may
instead use $\sum_{n>H}n^{-2}\le1/\lfloor H\rfloor\le2/H$.

The row $B_m$ depends only on $y\bmod3^m$, by induction through the inverse.
Its mean there is 1 since each gap pulls back all residues once and
$\sum_{g\ge1}9/4^g=3$. Thus maxima of $P_m$ on odd sites occur in $[1,2\cdot3^m)$. A
gap word with sum $G$ determines one odd endpoint $y_w$ in this interval by
composing the forward maps modulo $3^m$ with powers of two inverted.
In detail,
$$
 2^G y=3^m x+\sum_{i<m}2^{G_i}3^{m-1-i}.
$$
The resulting congruence on $y$ ensures compatibility at the
last gap. Inverting it leaves precisely the corresponding
congruence on the parent modulo $3^{m-1}$, so all gaps are legal. Its lifts are
$$
 (x_w+j2^{G+1},y_w+j2\cdot3^m),\qquad j\ge0.
$$
Indeed the inverse at $y_w$ is positive and the preceding negative lift has
negative inverse. Thus $0<x_w<2^{G+1}$. The word law with independent
probabilities $3/4^g$ gives mass $3^{-m}B_m(y)$ to each first representative.

For the small exact rows in the evidence, let $d=3^{m-1}$.
Cubing successively from $4\equiv1\bmod3$ gives
$2^{2d}\equiv1\bmod3d$. In each class of gaps modulo $2d$
the summands thus form a geometric sequence of ratio $4^{-2d}$.
Summing $B_m$ over the three lifts of a residue modulo $d$
gives three times $B_{m-1}$ there. This follows from the mean
at $m=1$, then induction because each compatible gap sends
the three lifts bijectively to the three lifts of the parent.

A segment is simple when all shortcut vertices, including both ends, are
distinct. A first arrival from an odd start at an odd site has simple shortcut
prefix, since any repetition would give an earlier arrival. For all such
prefixes and also infinite simple paths there is a common clock lower bound
$$
 A_m\ge a_*=\exp\left[-\frac13\left(\frac3{1-b/2}+\frac1{1-c/2}\right)\right],
 \quad b=3^{3/5},\quad c=(5/2)(3/2)^{-3/5}. \tag{3}
$$
Here a finite prefix needs a minor endpoint precaution. In the octave
$[2^j,2^{j+1})$, at most $j$ departures lie fewer than $j$ shortcut steps from
the end. For the others, parity words of length $j$ are distinct since the
same word forces equal residues modulo $2^j$ by the affine slope. Thus there
are at most $c^j$ words with more than $3j/5$ ones by weighting each one by
$3/2$. For all other departures the endpoints $j$ steps later are distinct and
at most $3b^j$, using the initial term and the sum of offsets bounded by
$b^j\sum_{i=1}^j2^{-i}$. In fact the initial term is strictly below $2b^j$ and
the offset term at most $b^j/2$ for $j\ge1$, since every nonzero offset has at
most $3j/5-1$ later ones. The slack $b^j/2$ covers $j$ for $j\ge3$ ($b^3>6$
and $b>4/3$). For $j=0,1,2$ one can count the whole octave directly by
$2^j\le3b^j$. Summing reciprocals by octaves proves (3) via $\ln(1+t)\le t$,
since both bases are below two.

Any eventually periodic start has $A_m\to0$. Every other start tends to
infinity by discreteness and has (3). Hence uniform extinction of $P_m$ is
equivalent to [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
by (2) and truncation to finitely many starts. Indeed a single escaping odd
start $x$ contributes at least $a_*^2/x^2$ at every date. An even start
reaches an odd site by halving. More precisely, for an entry of size
$\ge\eta>0$, let $d$ be the least arriving cost $D_m$, attained since $D_m\ge
x$. The integral of $\min(d^{-2},u^{-2})$ from zero gives $P_m(y)\le2/d$. All
minimizing starts are therefore at most $2/\eta$. Eventually only escaping
starts in this finite list can minimize such entries.

## 3. Quantitative dispersion from many scales

For this section $P\ge1$ bounds the integer periods. A piece of period $p$
agrees with itself at separation $p$ wherever defined. A partial final period
is allowed. Denote the least number of nonempty such contiguous pieces with
$1\le p\le P$ by $q_P$. We use the following finite assertion, proved in §§5
through 7.

**Scale theorem.** Let $h\ge2$ be integral and $U=2^{32h}$. Among the scales
$t=8^s$ with $s$ a nonnegative integer and $\log t\ge U^5$, at most $U^9$
admit even one simple segment of length $t$ from $v\le2^{t/2}$ with at most
$h$ pieces of periods at most $t/U^2$.

**Consequence for one history.** Suppose $L=\log(N/(P+1+\log x))$ and $\log
L\ge1280$. Take $h=\lfloor(\log L)/640\rfloor$, so $U^{10}\le\sqrt L$. Use
scales
$$
 (P+1+\log x)2^{U^5}\le t=8^s\le N/2.
$$
There are at least $(L-1-U^5)/3-1\ge L/4$ of them, since
$U^5\le L^{1/4}$. Also $U^9\le L^{9/20}\le L/20$
and $P\le t/U^2$ at each such scale. The intervals of shortcut
dates $[t/4,5t/4)$ are disjoint. Their starting sites have log at most $\log
x+t/4\le t/2$ since $Tz\le2z$. Except at most $U^9$ times, a partition
restricted to the interval has more than $h$ pieces, hence at least $h$
interior cuts. The cuts are disjoint across the intervals. Thus
$$
 q_P\ge (L/5) h\ge L\log L/8192. \tag{4}
$$
In particular for $x\le m^a$ with fixed $a>0$, $N=m$ and $P\le m^{1-\gamma}$,
$L\ge\gamma\log m-1$ eventually. For minimizing histories of peaks above a
fixed positive threshold apply §2 and restrict to the first $m$ shortcut
steps. Their full lengths $G_m$ are at least $m$. The clock bound ensures that
every escaping start has a persistent contribution.

**A second bound for low heights.** If a simple length $N$ shortcut history
has largest vertex $H$, any $p$-periodic piece of length $l>p$ gives two
distinct sites $p$ apart with identical next $l-p$ parities. Their difference
is a nonzero multiple of $2^{l-p}$, so
$$
 q_P\ge N/(P+\log H). \tag{5}
$$
This applies even if only the odd vertices are bounded, with $H$ replaced by
twice their bound for a complete accelerated history. Thus for $\log H\le C
m^\delta$ and $P\le m^{1-\gamma}$ the count is at least
$m^{\min(1-\delta,\gamma)}/(1+C)$ for $N\ge m$. The height condition refers to
the whole history. For a single escaping orbit with shortcut heights through
$N$ bounded by $C N^p$ for all large $N$, $p>0$, the number $p_w(k)$ of
distinct length $k$ binary factors in the infinite parity word has
$$
 \liminf_{k\to\infty} k^{-1}\log p_w(k)\ge1/p .
$$
Take $N=\lfloor(2^{k-1}/C)^{1/p}\rfloor$. All $N-k+1$ factors within this
prefix are distinct by the same congruence. An upper polynomial bound on all
accelerated heights implies one on shortcut heights as well, with an enlarged
constant. These conditional bounds impose no positive entropy conclusion on an
orbit with exponential excursions.

**Proof of (1).** Each odd shortcut multiplies the site plus one by $3/2$. At
even sites this multiplier is at most $2/3$. With $E=G_m-m$ this gives
$$
 F^m x+1\le(x+1)(3/2)^{m-E}. \tag{6}
$$
If $x\le2^{r_m}$ contributes in (1), both $E$ and $m-j$ are at most
$(2r_m+1)/\beta\le6r_m$, where $j$ is the first accelerated visit to the
endpoint. Apply (6) at $m$ and at $j$ separately.
As $12r_m\le12(\log m)^2\le m$, we have $j\ge m/2$.
There are at least $j$ shortcut steps through this first
visit. Thus the first $N=\lfloor
m/2\rfloor$ shortcut steps are simple and have at most $2E+1\le12r_m+1$
constant pieces. For $P=1$, $L\ge(\log m)/2$ because $N\ge m/3$ and
$3(2+r_m)\le\sqrt m$ (use $r_m\le(\log m)^2$ and $\log m\ge64$). Hence $\log
L\ge1280$ and (4) gives at least $(\log m)\log\log m/32768=32r_m$ pieces, a
contradiction. Apply the real tail bound after (2). This proves (1).

Two further versions follow. At dates with $\log\log m\ge1300$ the mass from
simple shortcut prefixes of length $m$ having at most $(\log m)\log\log m/65536$
constant pieces is also at most $2^{1-r_m}$, by the same cutoff on starts. For
any $t>0$, set $Z_m=\sum_{y<2\cdot3^m}P_m(y)$ on odd labels. Then
$$
 3^{-t}\sum_{y<2\cdot3^m} P_m(y)y^{2t/m}
 \le (3/4)^t2^{-2tr_m/m} Z_m+12^t2^{1-r_m}. \tag{7}
$$
Below the cutoff the multiplier is at most
$(3/4)^t2^{-2tr_m/m}$. Throughout the first period it is at
most $3^t2^{2t/m}\le12^t$. Now apply (1). This quantifies the
upper-edge deficit at order $1-t/m$ while retaining the same-depth mass.

## 4. Independent gaps and tail transitions

**The independent rate.** For gaps of law $3/4^g$ the generating function for
$g-1$ is $3/(4-z)$ for $0<z<4$. At total excess $e$ the weight is
$\binom{m+e-1}e3^m4^{-m-e}$. For $u=e/m$ the exact exponential rate is
$$
 I(u)=u\log z-\log(3/(4-z)),\qquad z=4u/(1+u)
$$
with $I(0)=\log(4/3)$. The derivative in $\log z$ of the objective is
$u-z/(4-z)$, giving the optimum. The mass lies between
$2^{-mI(u)}m/((m+e)(m+e+1))$ and $2^{-mI(u)}$. The upper bound uses a single
coefficient. For the lower, a binomial law of length $m+e$ with success
probability $e/(m+e)$ has a mode at $e$ by consecutive ratios, of probability
at least $1/(m+e+1)$. Use $\binom{m+e-1}e=\binom{m+e}e m/(m+e)$. This includes
$e=0$ directly.

The rate vanishes at $u=1/3$. The weight of a word and its
contribution to the row can have different rates. At a lifted first endpoint the word weight is multiplied by
$3^m/y_w^2$, giving exactly $D_m(x_w)^{-2}$. For a fixed escaping start the
log of the weight is $m\log3-2G_m$ and the log of the multiplier is its
negative minus $2\log D_m(x)$, with $\log D_m(x)$ bounded by (3). Each fixed
start is eventually a first lift. Even the single-word exponential decay
therefore gives no decay of its transported contribution. The same formal gap
statistic is available on the edited schedules of §1. The native lift and
clock identity cannot be imposed on those schedules.

**Exact pressure characterization.** Here exponential decay means $O(2^{-c
m})$ for some $c>0$. Faster than every inverse power means $O_A(m^{-A})$ for
every fixed $A>0$. Choose a height scale $f_m=m^\delta$, $0<\delta\le1$, a cap
$K>0$, and set $s_m(y)=\min(K,\log y/f_m)$. Use one of the following costs
$b_m$.

| Test | $b_m$ | Admitted initial sizes |
|---|---|---|
| Exponential decay ($\delta=1$) | $m$ | $\log x=o(m)$ along subsequences |
| Faster than every inverse power | $\log m$ | $x\le m^A$ for some fixed $A$ |
| Vanishing mass | $1$ | $x$ bounded |

Take $m\ge2$. Define
$$
 \Phi(\lambda)=\limsup_m b_m^{-1}\log\left(1+\sum_y P_m(y)2^{\lambda b_m s_m(y)}\right),\qquad \lambda>0 .
$$
We have $0\le\Phi(\lambda)\le\lambda K+(\log 3)\limsup 1/b_m$. Convexity
follows from the weighted arithmetic-geometric mean inequality after
normalizing the two sums, then taking upper limits. Write $V$ for the supremum
of $\limsup s_m(F^m x_m)$ over admitted subsequences. In the last row it
suffices to take fixed escaping starts, with empty supremum zero. Then
$$
 \boxed{ V=\lim_{\lambda\downarrow0}\Phi(\lambda)/\lambda
 \ \text{in the first row},\qquad
 V=\lim_{\lambda\to\infty}\Phi(\lambda)/\lambda
 \ \text{in the other rows}. } \tag{8}
$$
For $0<\alpha<K$, the indicated mass conclusion on $y\ge2^{\alpha f_m}$ holds
for $\alpha>V$ and fails for $\alpha<V$. At equality (8) makes no assertion.
Taking $K>\beta$ suffices for linear height in all rows, since (6) gives
$V\le\beta$. For smaller $\delta$ increase $K$ arbitrarily.

**Proof.** If $\alpha>V$, in the first row some $\epsilon>0$ eventually
excludes every start with $x\le2^{\epsilon m}$, by a diagonal selection with
$\epsilon\downarrow0$. In the second row every fixed polynomial cutoff is
eventually excluded. In the third every fixed list is eventually excluded.
Apply (2). In the reverse direction use a subsequence with speed above
$\alpha$ and replace each arrival by its first visit at $j\le m$. By (6),
$$
 j\ge (\alpha f_m-\log(x+1))/\beta\ge \alpha f_m/(2\beta)
$$
eventually. The speed does not decrease under this replacement. The start is
still admitted in terms of $j$, even for polynomial sizes since $j\gg
m^\delta$. Its mass at $j$ is at least $a_*^2/x^2$ by (3). This disproves the
claimed decay below $V$ and gives the pressure lower bounds
$\Phi(\lambda)\ge\lambda\alpha$ in the first row and
$\Phi(\lambda)\ge\lambda\alpha-O_\alpha(1)$ in the others. For bounded starts
one may pass to a fixed start, which must escape.

For $\alpha>V$ the split into $s_m\le\alpha$ and the rest gives the first-row
upper bound $\max(0,\lambda\alpha,\lambda K-\epsilon)$ for some $\epsilon>0$,
and the second-row upper bound $\lambda\alpha$. In the last row the tail tends
to zero at fixed $\lambda$ even with its bounded multiplier. The upper bound
is $\lambda\alpha+\log3$. If $V=K$, use the trivial bound directly. Let
$\alpha$ approach $V$ to obtain (8). The convexity statement also follows for
infinite sums by positive truncation. This completes the proof.

For linear height the three thresholds are ordered from largest to smallest by
the admitted classes. Their numerical values are unknown. In particular (1) is
compatible with $V=\beta$. The single-source version of (8) on each edited
chain follows directly from its positive limiting clock and prescribed speed,
and every single bounded control has zero threshold. Thus moving the
independent-gap saddle point cannot in itself eliminate the slower
alternatives. Neither subword counting in (5) nor the clock argument
determines the pressure slope.

## 5. A finite polynomial estimate

Sections 5 and 6 bound how many well-separated vectors can
satisfy a small product inequality without a short integer
relation. Section 7 constructs the vectors from parity words.
For the size comparisons below, $h\le U^{1/32}$, $U\ge2^{64}$
and $(12U^3+9)\log U<U^5$.

For an integer polynomial use the sum of absolute coefficients as norm. For
$b$ disjoint groups of $N$ variables let $H_i$ be primitive integer linear
forms in their own groups, of maximum coefficient magnitude $h_i$. In each
group complete $H_i$ to linear coordinates over the rationals by retaining all
variables except one of maximal coefficient magnitude. With group degrees
bounded by positive integers $d_i$, define the index as the minimum of $\sum
k_i/d_i$ among terms in these coordinates, where $k_i$ counts the power of
$H_i$. Changing the completion cannot lower the index by substitution, and the
inverse gives equality.

**Polynomial lemma.** Let $U=2^{32h}$ with integer $h\ge2$, $b=U^3$, $2\le
N\le2^h$. Let $t_1,\ldots,t_b$ be positive integers with $t_1\ge 2^{U^5}$ and
$t_{i+1}/t_i\ge2^{U^5}$. Take $D=\prod t_i$, $d_i=D/t_i$. If $\log h_i\ge
t_i/U$ and $P$ is a nonzero integer polynomial of these degree bounds with
$\log\|P\|\le U^6d_1$, its index is less than $1/U$.

### 5.1. A determinant and its order

We first describe the elementary elimination used below. Work over a field of
characteristic zero. There are $n$ variables, and degree bounds $d_l\ge1$ in
the individual variables. Distinguish $Z=x_j$. Let $f_1,\ldots,f_n$ be
polynomials of those degrees, with a common zero $a$ in an extension field $E$
containing all coefficients. Assume that in $E[x]$ the only prime ideal
contained in the evaluation ideal at $a$ and containing the $f_i$ is the
evaluation ideal itself. Suppose also that all $f_i$ lie in the ideal
generated by $(x_l-a_l)^{r_l}$ over all $l$, where $1\le r_l\le d_l$.

Introduce an indeterminate $w$. Form the coefficient matrix with rows the
monomials in variables other than $Z$ of individual degrees $<nd_l$, and
columns given by
$$
 x^\nu\left(f_i+w\prod_{l\ne j}(x_l-i)^{d_l}\right),
 \qquad 0\le\nu_l<(n-1)d_l\quad(l\ne j),\quad \nu_j=0 .
$$
There are $R=\prod_{l\ne j}nd_l$ rows. Empty products are 1, including for the
single column when $n=1$. Some square maximal minor $M$ is nonzero. For the
coefficient matrix of $w$ alone, use coordinates of Taylor coefficients of
orders $0,\ldots,d_l-1$ at each of $1,\ldots,n$ in variable $l$. These are
invertible by divisibility by the product of the $n$ powers. The multiples of
$(x_l-i)^{d_l}$ span exactly the coordinates omitting $i$, by dimension.
Taking products, each coordinate tuple omits some common $i$ since it has
$n-1$ entries. This proves full rank. Use such a minor.

**Order claim.** The coefficient of the lowest occurring power of $w$ in $M$
is a nonzero polynomial in $Z$ divisible in $E[Z]$ by
$$
                    (Z-a_j)^{\prod_l r_l}. \tag{9}
$$

Here is a proof, including the behavior under the perturbation. Translate by
$a$ and use variables $u_l=x_l-a_l$. In the polynomial ring localized at this
point each $u_l$ has a power in the ideal of the $f_i$. Indeed if a power
sequence is disjoint from an ideal, a maximal ideal among those containing the
given ideal and disjoint from that sequence is prime. To see this, the union
of a chain still qualifies, so maximality follows by the maximal principle. If
two elements outside it have product inside, adjoining each separately gives
two powers whose product belongs to the ideal, impossible. Contract such a
prime to the polynomial ring to contradict the hypothesis. Denominators
nonzero at the point are invertible in $E[\![u]\!]$, so the power inclusions hold
there too.

We need the following elementary syzygy fact in $A=E[\![u]\!]$. If the ideal of
$n$ elements $f_i$ contains powers of all $n$ variables, every relation $\sum
b_i f_i=0$ is a sum of the pair relations $f_i e_j-f_j e_i$. For completeness,
on the exterior powers of the free module with basis $e_i$ use the
differential deleting each basis factor with alternating sign and multiplying
by the corresponding $f_i$. It squares to zero by pair cancellation. Its
homology (kernel modulo image) in degree one measures exactly the assertion.
Every $f_i$ kills homology since wedging on the left by $e_i$ gives a
homotopy, the two orders of applying wedge and differential adding to
multiplication by $f_i$. When one adjoins an element $z$ to the list, the
complex in degree $k$ consists of old degrees $k,k-1$, with differential
$(v,w')\mapsto(\partial v+z w',-\partial w')$ using the new basis vector
first. Projection onto the second component maps homology onto the kernel of
multiplication by $z$ in old homology of degree $k-1$. Its kernel is the old
degree $k$ homology modulo $z$, as is seen by subtracting boundaries to
eliminate an exact second component.

Consequently adjoining each of the $n$ coordinate powers raises the highest
nonzero homology degree by one, since these powers are already in the ideal.
Degree zero is initially nonzero at the given zero. In the reverse order,
start with the coordinate powers alone. The complex then has homology only in
degree zero by successive injection of each new power on the quotient by
earlier powers, clear from the series monomials. Adjoining the $n$ original
elements raises the highest degree to at most $n$. Permutation of the basis
gives the same complex. Hence the initial highest degree was zero. This proves
the fact.

Write $F_i$ for the perturbed polynomials in the matrix and put
$B=E[\![u,w]\!]/(F_1,\ldots,F_n)$. Multiplication by $w$ is injective on $B$. In
fact if $wq=\sum b_i F_i$, reduce modulo $w$, express the relation by the pair
relations just proved and subtract their lifts using $F_i$. The remaining
coefficients are multiples of $w$, allowing cancellation in the series ring.
The quotient $B/wB$ is finite dimensional by the power inclusions. Lifts of a
basis freely generate $B$ over $E[\![w]\!]$. For generation expand an arbitrary
representative modulo $w$ as a combination of the lifts plus a combination of
$F_i$ and iterate on the remainder after removing $w$. The resulting sums
converge coefficientwise in the $w$-series. For independence cancel the least
common power of $w$ and reduce modulo $w$.

Pass to the fraction field $E((w))$ and let $S$ be the subspace generated over
its polynomial ring in $Z$ by the row monomials in $B$ after this scalar
extension. Its dimension over the field is at least $\prod r_l$. Indeed the
translated box monomials with exponents $<r_l$ belong to this span and are
independent modulo $w$ by the assumed containment of the $f_i$ in the box
ideal. The same cancellation proves independence over the field.
Multiplication by $Z$ on the whole free space has characteristic polynomial
reducing modulo $w$ to a power of $Z-a_j$ since $u_j$ is nilpotent there. The
characteristic polynomial on $S$ divides that polynomial before reduction. It
and its monic cofactor have coefficients in $E[\![w]\!]$, since minimum
coefficient orders add on products by reduction after scaling, and a monic
factor has minimum order at most zero.

The columns of the minor are relations among the row generators of $S$. Over
the field's polynomial ring the quotient by these columns thus surjects onto
$S$. Its characteristic polynomial for multiplication by $Z$ is the
determinant up to a field scalar. Indeed row and column Euclidean operations
diagonalize the square matrix by reducing a pivot until it divides all entries
in its row and column, clearing these and iterating. For a single nonconstant
diagonal entry the monomial basis modulo it gives its monic normalization as
characteristic polynomial, and units contribute 1. Thus $M$ is divisible by
the monic characteristic polynomial on $S$. After removing the lowest power of
$w$, monic division preserves integral series coefficients, and reduction
proves (9).

### 5.2. Obtaining an isolated system

In each group write $z_i$ for the removed variable, $W$ for all retained
variables, and work over $K=\mathbb Q(W)$. The equation $H_i=0$ specifies
$z_i=\xi_i\in K$. If the index is at least $1/U$, all divided derivatives in
$z$ of weighted order $<1/U$ vanish at $\xi$. Here a divided derivative of
multi-order $\nu$ divides the ordinary derivative by $\prod\nu_i!$, so integer
coefficient norms increase by at most $2^{\sum d_i}$. Let $I_l$ be the ideal
in $K[z]$ of the derivatives of weights $\le l\tau$ with $\tau=U^{-6}$ and
$0\le l\le b$. They all lie in the evaluation ideal at $\xi$ since
$b\tau<1/U$.

For each $l$ take the largest transcendence degree over $K$ of the fraction
field modulo any prime containing $I_l$ inside that evaluation ideal. These
integers are nonincreasing, between 0 and $b-1$ because $P\ne0$. Thus
consecutive values agree somewhere, say at $l,l+1$. Take a maximizing prime
$\mathfrak p$ for $I_{l+1}$. Choose a maximal algebraically independent subset
of the coordinate images modulo $\mathfrak p$, indexed by $J$, and denote the
remaining indices by $D_0$, $|D_0|=n\ge1$. The other coordinates are algebraic
over $K(z_J)$, so the independent set has the indicated transcendence degree.
Here we use the elementary exchange property of algebraic independence. If a
new transcendental element is algebraic over a finite independent list, a
shortest sublist witnessing this allows one of its entries to be solved
algebraically over the new element and the others, by reading a cleared
polynomial relation in that entry. Repeated exchange bounds the size of any
independent set by that of a generating transcendence basis.

Over $K(z_J)$ the prime gives an algebraic point $a$ in a finite field
extension, taking the coordinate images in its fraction field. Use $n$
independent generic linear combinations $f_i$ of the derivative generators of
$I_l$, with a fresh indeterminate for every coefficient. Work over that finite
extension with all these parameters adjoined as independent variables. The
point satisfies the isolation hypothesis of §5.1. To verify it, suppose a
strictly smaller prime inside its evaluation ideal contains all the
combinations. In the fraction field modulo this prime the dependent
coordinates have positive transcendence degree over the extended coefficient
field. Otherwise the quotient, generated by algebraic elements over a field,
is itself a field and the prime maximal. If any derivative generator is
nonzero there, one coefficient in each of the $n$ rows is determined by the
remaining parameters and the $n$ coordinates. This bounds the transcendence
degree over the finite extension before adding the parameters by their count,
contradicting positive extra degree. If they all vanish, contraction to $K[z]$
gives a prime containing $I_l$ inside $\mathfrak p$ with transcendence degree
greater than $|J|$, again impossible. This proves isolation.

At $a$, the $f_i$ vanish with all divided derivatives in the dependent
coordinates having weights at most $\tau$, because composition gives multiples
of generators of $I_{l+1}$. The Taylor monomials of exponents strictly below
$r_i$ in every dependent variable therefore vanish, since their weights sum to
at most $\tau$. Thus §5.1 applies with
$$
 r_i=\lfloor\tau d_i/n\rfloor+1\le d_i,\qquad
 \prod_{i\in D_0} r_i\ \ge R d_j\,U^{-12b}
$$
for any distinguished $j\in D_0$. The bound follows from $R=n^{n-1}\prod_{i\in
D_0\setminus\{j\}}d_i$ and $n\le U^3$.

### 5.3. Separation and height

Let $M_0$ denote the lowest nonzero coefficient in §5.1 before specializing
any of $W,z_J$ or the combination parameters. These are all independent. For
each $i\in J$ its degree in $z_i$ is at most $R d_i$. If $a_j$ is
transcendental over $K$ and depends algebraically on $z_J$, its minimal
equation over $K(z_J)$, cleared to a primitive polynomial in $K[z_J,Z]$,
involves some $z_i$. By (9) that equation divides $M_0$ to order at least
$\prod r_l$. Indeed a minimal polynomial is separable in characteristic zero
by the derivative test, so divisibility at the root iterates after division.
Independent parameters preserve the minimal equation by comparing
coefficients. Clearing contents preserves divisibility by the primitive
factor. The elementary content rule follows by reducing primitive products
modulo each prime, and applies to polynomial rings over a field by iterating
univariate factorization over fraction fields.

It follows that $d_i/d_j\ge U^{-12b}$. To see that $J$ can exchange $i$ for
$j$, observe that the primitive irreducible equation remains irreducible over
$K(z_{J\setminus\{i\}})$ in $z_i,Z$, and forces $a_j$ transcendental over that
smaller field as it involves $z_i$. More explicitly any equation for $a_j$
over the smaller field would be divisible by the same primitive polynomial,
impossible by its $z_i$-degree. The involved $z_i$ is algebraic over the
exchanged basis. Repeating §5.2 and the determinant for this basis gives
$d_j/d_i\ge U^{-12b}$ as well, since the reverse equation involves $j$ by
independence of $J$. This contradicts $2^{U^5}>U^{12b}$. Thus all dependent
coordinates are algebraic over $K$. Each must equal $\xi_j$, because its
minimal polynomial over $K$ vanishes at the rational evaluation point $\xi$ by
containment of $\mathfrak p$.

Now $H_j^{\prod r_l}$ divides $M_0$ as an integer polynomial by primitivity
and (9), using the retained variables in $W$. We detail the size
contradiction. Each entry of the matrix has norm at most
$$
 2^{U^6 d_1+\sum d_i}\prod_i(1+d_i)+(1+b)^{\sum d_i}.
$$
This counts all possible divided derivatives and the perturbation.
Taking a coefficient in the row variables cannot increase the norm. Thus
$\log\|M_0\|\le R U^7 d_1$ by expansion, since $\log R\le b(\log b+d_1)$,
$\sum d_i\le b d_1$. Its degree in group $j$ is at most $R d_j$. If a
primitive linear form of height $h_j$ divides to order $k$, change the
distinguished variable by subtracting the other linear terms divided by its
leading coefficient. Both substitution and inverse enlarge norms by at most
$N^{R d_j}$. The integral quotient has norm at least one before substitution
and hence at least $N^{-R d_j}$ afterwards. The form becomes
a monomial of coefficient magnitude $h_j$, giving
$h_j^k\le N^{2R d_j}\|M_0\|$. Consequently
$$
 R d_j U^{-12b}t_j/U\le k\log h_j\le R U^8 d_1.
$$
Here $k=\prod r_l$. This is impossible because $t_1\ge2^{U^5}>U^{12b+9}$ and
$d_jt_j=D=d_1t_1$. This proves the polynomial lemma.

## 6. From small products to a bounded number of scales

Fix the same $h,U$. At a date parameter $t\ge2^{U^5}$ suppose we have an
integer vector $z$ of dimension $n\le h$ with
$$
 \begin{aligned}
 &0<\|z\|_\infty\le2^{6t},\qquad
 H\cdot z\ne0\quad(0\ne H\in\mathbb Z^n,\ \|H\|_\infty\le2^{t/U}),\\
 &\prod_i |(Lz)_i|\ |z_i|_2\ |z_i|_3\le2^{-t/3}.
 \end{aligned} \tag{10}
$$
Here $|r|_p=p^{-v_p(r)}$ and $L$ takes the first coordinate and then
consecutive differences. All factors are nonzero. Dimension one is impossible
by the integer product inequality $|r||r|_2|r|_3\ge1$ for nonzero integers. We
will use the slightly stronger no-relation range $2^{2t/U}$ in the
application, although the stated range suffices.

### 6.1. Independent columns

For $p=2,3$ use weights $B_{pi}=v_p(z_i)\log p/t$, and the diagonal integer
lattice where coordinate $i$ is divisible by $2^{v_2(z_i)}3^{v_3(z_i)}$. Its
covolume $V$ has $\log V=t\sum_{p,i} B_{pi}$. Add the same constant to each
$\log |(Lz)_i|/t$ to obtain $A_i$ of sum $\log V/t$. By (10) the added
constant is at least $1/(3n)$. Also $0\le A_i\le13$ since $\log V\le6nt$ and
$\|Lz\|_\infty\le2^{6t+1}$. Transform the lattice by
$\operatorname{diag}(2^{-tA_i})L$, obtaining covolume one and a vector (the
transformed $z$) of length at most $\sqrt n\,2^{-t/(3n)}\le2^{-t/(4n)}$.

Choose $n$ independent vectors with ordered Euclidean lengths $\lambda_i$
including a shortest vector and with
$$
 1\le \prod\lambda_i\le (2/\sqrt3)^{n(n-1)/2}\le 2^{h^2}.
$$
For a general lattice multiply the bounds by its covolume. The lower bound
follows by volume. For the upper, a shortest vector of length $s$ is primitive
and extends to a basis by integer Euclidean operations. Project perpendicular
to it, dividing covolume by $s$. Lift vectors supplied by induction, reducing
their parallel components to at most $s/2$ in magnitude. Each lift has length
at least $s$, so its length is at most $2/\sqrt3$ times its projection. This
proves the bounds. Write $\mu_i=t^{-1}\log\lambda_i$. Integrality before
diagonal scaling gives $\mu_i\ge-13$, so $\mu_i\le14n$ by the product bound.

There is a $k<n$ with
$$
 \mu_{k+1}-\mu_k\ge1/(16n^2),\qquad \mu_{k+1}\ge-1/(4n)+1/(16n^2).
$$
Indeed the ordered values span $[-1/(4n),0]$, and a gap covers at least
$1/(4n^2)$ of it. The transformed $z$ lies in the first $k$ span. Replacing
any later column by it gives a determinant of absolute value at most
$2^{h^2-t/(16n^2)}<1$, hence zero by covolume. Expansion in the independent
basis proves the assertion.

### 6.2. A hyperplane with controlled coordinates

Take exterior products of $l=n-k$ columns in their original integer
coordinates. There are $N=\binom nl$ independent vectors in dimension $N$,
their entries the row minors. Change of coordinates acts by the matrix of
corresponding minors, by determinant expansion. This operation respects
products and inverses. The matrix $M$ induced by $L$ and its inverse are
integral with entries bounded by $h!$ since both original matrices have
entries of magnitude at most one.

At finite places the column entries of row $I$ are divisible to weights
$B'_{pI}=\sum_{i\in I}B_{pi}$, meaning $p$-adic absolute value at most $2^{-t
B'_{pI}}$. At infinity apply $M$ and scale row $I$ by $2^{-t A'_I}$ for
$A'_I=\sum_{i\in I}A_i$. The column indexed by $J$ now has entries bounded by
$\rho_J=\prod_{j\in J}\lambda_j$ by the determinant volume inequality. Order
these columns by increasing $\rho$, writing $\nu_i=t^{-1}\log\rho_i$. The last
is unique, with $\nu_N-\nu_{N-1}\ge1/(16n^2)$, from omitting the first $k$
columns. Also $0\le\bar\nu=N^{-1}\sum\nu_i\le h^2/t$.

In these scaled real coordinates perform ordinary elimination, pivoting on a
largest remaining entry in the current column by row permutations. At each
step the maximum absolute entry of each later column grows by at most a factor two. Thus the
eliminated columns $w_j$ are zero above row $j$ and bounded by $2^N\rho_j$,
each equal to the initial column plus a real combination of earlier ones. To
retain integer vectors, start anew with each initial column $j<N$ and subtract
integer multiples of original earlier columns in descending order
$j-1,\ldots,1$ to round its coefficients in the $w_i$ basis into $[-1/2,1/2]$
for $i<j$. Rounding against the original column works because its coefficient
on its own eliminated column is one and those on all later
ones are zero. The result in row $i$ is bounded by $N2^N\rho_{\min(i,j)}$. These
operations preserve the hyperplane spanned by the first $N-1$ columns and
preserve the finite-place bounds in original coordinates.

In this permuted row order assign
$$
 a_i=A'_I+\nu_i-\bar\nu+2/U\ (i<N),\qquad
 a_N=A'_I+\nu_N-\bar\nu-2(N-1)/U.
$$
Use the permutation also on the real forms, writing their matrix as
$M_\infty$. Use the unpermuted identity forms at finite places, $M_2=M_3=1_N$,
with weights $b_{pi}=B'_{pI}$ in their original row order. Then
$$
 \sum_i a_i=\sum_{p,i} b_{pi},\qquad
 |a_i|,\, b_{pi}\le C=100h^2 .
$$
The equality counts subsets containing each index. The $N-1$ rounded integer
vectors $v_j$ satisfy
$$
 |(M_\infty v_j)_i|\le 2^{(a_i-1/U)t},\qquad
 |(M_p v_j)_i|_p\le 2^{-b_{pi}t}. \tag{11}
$$
Indeed $(N+\log N+h^2)/t<1/U$ and $2N/U<1/(16n^2)$, so the last-row gap
suffices there. In fact the last row uses $\rho_{N-1}$ or
smaller and the gap pays for the $2(N-1)/U$ subtraction,
the required $1/U$ saving and the rounding costs.

The primitive normal $H$ to their rational hyperplane has height $>2^{t/U}$.
For every list of $l-1$ standard basis vectors the functional obtained by
pairing $H$ with the exterior product of a variable vector and that list
vanishes at $z$. This follows by expansion in the original independent columns
since $z$ lies in the first $k$ span and only the all-later product is
missing. At least one of these functionals is nonzero and its coefficients are
signed entries of $H$ or zero. Now use (10).

### 6.3. Excluding a separated tuple

Suppose $b=U^3$ examples of (10) have common $n,k$ and successive ratios of
$t$ at least $2^{U^5}$. Denote them by $t_j$ and take the degrees $d_j$ of §5.
The forms and weights of (11) may vary freely from group to group. Write them
with an extra index $j$ when needed. Seek a nonzero integer polynomial in
these $b$ groups, homogeneous of degree $d_j$ in each, with prescribed
monomial restrictions in each of the three coordinate systems $M_v$.

For a monomial with exponents $e_{ji}$ retain, at infinity, only those with
$$
 \sum_{j,i} a_{ji} e_{ji}/d_j\le\sum_j\bar a_j+b/(8U).
$$
At place $p$ retain only those with
$$
 \sum_{j,i} b_{pji} e_{ji}/d_j\ge\sum_j\bar b_{pj}-b/(8U).
$$
Bars denote means over $i$. In uniform counting of monomials within the
prescribed degrees the groups are independent, with expected weighted averages
equal to the indicated means by symmetry. Each variance is at most $C^2$.
Bounding the second moment of the centered sum, the fraction forbidden at each
place is at most $64C^2 U^2/b$. Since $384C^2<U$, fewer than half the number
$M_0$ of monomials are conditions, summed over places. Indeed $h\le
2^h=U^{1/32}$ and $U\ge 2^{64}$ give $384C^2\le3840000 U^{1/8}<U$.

The conditions are homogeneous integral equations, by the inverse
substitutions, with entries at most $L_0=(Nh!)^{\sum d_j}$. Also $\log M_0\le
N\sum d_j$. Among coefficient vectors with entries from 0 through $R_0=(4M_0
L_0)^2$ there are at most $(2M_0 L_0R_0+1)^{M_0/2}<(R_0+1)^{M_0}$ images.
Subtract two with equal image. The resulting $P$ has $\log\|P\|\le\log(M_0
R_0)\le U^6 d_1$.

In each group substitute the $N-1$ integer columns in (11) and a standard unit
column outside their hyperplane. This is an invertible change over the
rationals. For a monomial in the new variables let $k_j$ count occurrences of
the exceptional column of group $j$. Bound its coefficient simultaneously at
all places. With the ordinary columns the real log bound from the restricted
expansion is
$$
 D\left(\sum_j\bar a_j+b/(8U)-b/U\right)+U^7d_1.
$$
The allowance covers the coefficient norm, inverse substitutions and
multinomial expansions since their log costs are at most $U^6d_1+\sum_j
d_j\log(N^2 h!)$. At $p$ the corresponding log bound is $D(-\sum_j\bar
b_{pj}+b/(8U))$ by integrality and the maximum inequality. An exceptional
factor costs at most $(C+2)t_j$ extra at each place since its real entries in
the forms are bounded by $h!$. Summing and using the weight equality, the log
of the product of the three absolute values is at most
$$
 -5Db/(8U)+U^7 d_1+3(C+2)D\sum_j k_j/d_j.
$$
This is negative if $\sum k_j/d_j<1/U$, since $D/d_1=t_1$ and $b=U^3$. An
integer coefficient must then vanish. The exceptional variable is a nonzero
scalar multiple of the primitive normal form in the original group. This gives
index at least $1/U$, contradicting §5. Thus no such separated tuple exists.

## 7. Proof of the scale theorem

Consider one of the segments specified in §3, put $P_0=t/U^2$, and use
$v_r=T^rv$, $J_r$ for the odd count before $r$ and $R_r=2^r3^{-J_r}$. Remove
any incomplete final period from each piece, leaving the complete-period
intervals and at most $hP_0$ omitted letters. Set $w=t/U$. Sort the nonempty
intervals by increasing length. While the next length is at most $256w$,
discard that interval and add its length to $w$. The total omitted length is
at most the final $w$, and
$$
 t/U\le w\le257^h t/U<t/\sqrt U .
$$
In particular some interval survives and each surviving length exceeds $256w$.
Use chronological order from now on.

Over one period of length $p$ containing $j$ odd steps the affine rule is
$(3^j z+b')/2^p$. The shift $c=b'/(3^j-2^p)$ makes $z+c$ evolve homogeneously.
The denominator is nonzero and numerator and denominator in lowest terms have
magnitude at most $2^{4P_0}$. Indeed the offset numerator is a sum of terms
$2^i3^{j'}$ with $i<p$, $j'\le p$. Thus each interval $[s_i,e_i)$ gives a
rational number
$$
 X_i=R_{s_i}(v_{s_i}+c_i)=R_{e_i}(v_{e_i}+c_i)\ne0 .
$$
Zero would repeat the first vertex after one period, violating simplicity.
Merge consecutive equal $X_i$ until all neighboring differences are nonzero.
Use the first left and last right shifts for the ends of a merged interval.
The gaps between these intervals, including initial and final gaps, still have
total length at most $w$. Write $n$ for the number of retained intervals.

Composing the maps across the gaps gives
$$
 X_1=v+q_0,\qquad X_{i+1}-X_i=R_{e_i}q_i.
$$
For a gap of length $l$ and odd count $j$ with numerator offset $b'$, the
increment after division by its initial $R$ is $b'/3^j+2^l3^{-j}c_{\rm
next}-c_{\rm prev}$, with previous shift zero for the initial gap. Numerator
and denominator in lowest terms have magnitude at most $2^{16w}$. This follows
by using the common denominator $3^j$ times the two shift denominators,
$|b'|\le2^{4l}$ for positive $l$, and $P_0\le w/U$. In particular all nonzero
increments have $|v_2(q_i)|\le16w$.

Use the right endpoint at two and the left at three. With $\theta=\log 3$ this
gives
$$
 \log |X_i|_2\le-e_i+4P_0,\qquad
 \log |X_i|_3\le\theta J_{s_i}+4P_0.
$$
At infinity $\log|X_1|\le t/2+16w+1$ and $\log|X_{i+1}-X_i|\le e_i-\theta
J_{e_i}+16w$. The combined log product of (10) on these rational coordinates
is therefore at most
$$
 t/2-e_n+\theta\Big(J_{s_1}+\sum_{i<n}(J_{s_{i+1}}-J_{e_i})\Big)
                +16nw+1+8nP_0
 \le -t/2+32hw .
$$
Clear by $3^t$ times the product of the original shift denominators, giving an
integer vector $z$. The power of three cancels at the three places and the log
product increases by at most $4h^2P_0$. Thus it is at most $-t/3$, using
$32h/\sqrt U+4h^2/U^2<1/6$. Also $\log\|z\|_\infty\le6t$ directly from
$R_r\le2^t$, $v_r\le2^{3t/2}$ and the clearing factor.

**Exclusion of small linear relations.** For $i<n$ the increment has valuation
at two in $[e_i-16w,e_i+16w]$, whereas $X_{i+1}$ has valuation at least
$e_{i+1}-4P_0>e_i+16w$. The ultrametric equality for unequal valuations gives
$$
 v_2(X_i)=v_2(X_{i+1}-X_i).
$$
Hence successive coordinate valuations increase by more than $200w$, including
the final jump. Common clearing preserves the gaps. In a nonzero integer
linear combination of coefficient height at most $2^{2t/U}$, the first
participating term has uniquely smallest valuation, so the sum cannot vanish.
This also holds in dimension one by nonvanishing. This quantitative step
avoids a second application of an approximation theorem to the increments.

We have proved (10). For each eligible bad scale choose one witness and a pair
$n,k$ from §6. There are at most $h^2$ pairs. Within any pair greedily take
the least remaining $t$ and remove scales with log less than $\log t+U^5$.
Each removal deletes at most $U^5+1$ powers of eight. There can be fewer than
$U^3$ selections by §6.3. Applying this to any finite subset gives at most
$h^2 U^3(U^5+1)\le U^9$ bad scales altogether. This proves the scale theorem
and completes the quantitative argument.

## 8. Unique maxima through depth 105

For positive odd $C$ let $P_m^{[C]}$ retain only odd starts $x\le C$.
Each start contributes at most $x^{-2}$. For $x>C$ this is at
most the integral of $u^{-2}/2$ from $x-2$ to $x$. Hence
$$
 \sum_y(P_m(y)-P_m^{[C]}(y))\le 1/(2C).
$$
It suffices for one partial sum to beat every other partial sum
by more than this amount. A site with no retained arrivals has
partial sum zero, regardless of whether it ever reaches 1.

For $C=8191$, initialize each start at $(x,0)$ and replace
$(z,G)$ by $(Fz,G+g(z))$ once per depth. Sum $9^m4^{-G}/y^2$
over the resulting pairs $(y,G)$ at each $y$. The exact
comparisons in the [evidence](evidence/_index.md) give a margin
above $1/16382$ at every depth from 1 through 46. The largest
sum occurs at 1 for depths 1 through 13 and 41 through 46, and
at $F^m(27)$ for depths 14 through 40. The latter sites include
445, 167, and 5 at depths 17, 18, and 40 respectively.

### First arrivals with a mark at 53

Take $C=2^{26}-1$. For each odd $x\le C$ record the first
date $\tau$ with $F^\tau x=1$, the total gap $G_\tau$, and a
bit marking a visit to 53 up to that date, including at the
start. Give 1 the record $(0,0,0)$. In increasing order of
$x>1$ follow the orbit to its first smaller odd site, then
add the two counts from that site's record and take the
logical union of the marks. This gives the first visit by
induction since the prefix before the smaller site avoids 1.
The full enumeration resolves all $2^{25}$ starts, with
$\max\tau=357$.

Let $H_t$ sum $9^t4^{-G_t}$ over records with $\tau=t$,
and $J_t$ sum the same weights over the marked records in
that class. Empty sums vanish. Since $F1=1$ with gap 2,
$$
 R_{-1}=0,\qquad R_m=P_m^{[C]}(1)=H_m+(9/16)R_{m-1}.
$$
Fix $m\ge1$ and a rival $y\ne1$ with a retained arrival.
Every such arrival has the same positive remaining time $r$
to 1 by determinism. Its start first reaches 1 at $m+r$.
The contribution at $m$ is the contribution at $m+r$ divided
by $A_r(y)^2$. The $r$ departing sites on this suffix are
distinct since a repetition would prevent the first visit.
Each exceeds 1 and is an odd unit modulo 3, including $y$
itself since $m\ge1$. List all such integers increasingly as
$u_1=5,u_2=7,u_3=11,\ldots$. Monotonicity of $a$ gives
$$
 U_r=\prod_{i=1}^r a(u_i)^{-2},\qquad
 P_m^{[C]}(y)\le H_{m+r}U_r .
$$

Since $53\to5\to1$, any visit to 53 occurs exactly at
$m+r-2$. For $r=2,3$ the mark is therefore determined by
$y$, even when different paths reach it. In the marked case
$y=53$ for $r=2$, and for $r=3$ it is a parent of 53, at
least $(2\cdot53-1)/3=35$. At just these two lags replace the
upper bound by
$$
 \max\left\{(H_{m+r}-J_{m+r})U_r,\,
 \frac{J_{m+r}}{(a(53)a(5)a(35)^{r-2})^2}\right\}.
$$
At $r=1$ the visit could precede the arrival at $y$, so
retain the unsplit bound.

Let $W_m$ be the largest resulting bound over
$1\le r\le357-m$. The full rational comparisons give
$$
 \min_{41\le m\le105}(R_m-W_m)=R_{83}-W_{83}
 {}>\frac{1}{108000000}>\frac1{134217726}=\frac1{2C}.
$$
Thus 1 wins uniquely throughout this range. At depth 85 the
smaller cutoff 32767 gives 53 as the unique partial maximizer,
by comparison to the second largest sum. For the larger cutoff the maximum
bound comes from $r=2$, with $\lceil10^{12}W_{85}\rceil=109161$
and $\lfloor10^{12}R_{85}\rfloor=122096$. This comparison
includes the full omitted mass once $1/(2C)$ is added to
the rival bound. The enumeration gives no conclusion beyond
depth 105.
