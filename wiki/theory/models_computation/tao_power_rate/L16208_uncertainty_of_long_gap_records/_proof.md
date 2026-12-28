---
name: theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/_proof
desc: |
  Encode distinct endpoints using a short history and fitted gap laws.
  Average overlapping windows and bound the minimum on a lap with
  a rational integral. Edited escapes illustrate the role of the rule.
tags: []
sources: []
created: 2026-12-27T11:47:58Z
updated: 2026-12-27T11:48:42Z
---

# theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/_proof

***

For [[theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/_index|L16208]]
we use distinct integer endpoints to force different gap words.
The shortcut is $T(x)=x/2$ at even $x$ and $(3x+1)/2$ at odd $x$. Use the positive
odd sites $x_i$ in time order, with
$$
 2^{g_i}x_{i+1}=3x_i+1,\qquad g_i\ge1,\qquad
 S=\sum_{0\le i<N}g_i .
$$
One record contains $N$ gaps. It can be a primitive lap or an open path. A
positive integer trajectory with no repetition leaves every finite set, by
finiteness and determinism.

Use $\lg=\log_2$, $\theta=\lg 3$, $\beta=\theta-1$, $p=1/\theta$ and $h=h_2(p)$
with $h_2$ the binary entropy in bits. In all entropy sums set $0\lg 0=0$.
Write $d=k-1$, $m=3^d$, $L=2m$ at precision $k\ge1$.
From
[[theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/_index|L16207]]
use the exact routes
and their bounds in equations (1), (4), (5), (8) and (9) of the
[[theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/_proof|bridge proof]].
A route assigns positive gaps of sum $S$ to indexed departures
modulo $m$, reproducing the arrival histogram modulo $3m$ by
the odd equations in residues. Let $R_k$ count routes. At each
residue $2^{-t}\bmod 3m$, $0\le t<L$, count all shortcut outputs
$c_t$ and odd arrivals $d_t$ in the record. Thus
$$
 G_k=N H(g_i\mid x_i\bmod m)\le A_k=\sum_{c_t>0} c_t h_2(d_t/c_t),
 \qquad
 \lg R_k\ge \max\{A_k/2,A_k-L\lg(S+1)\}-\lg(1+S/N).
$$
The empirical distribution of $i$ is uniform on $0,\ldots,N-1$.
The first inequality uses the fitted predictor in the bridge identity (5).

## 1. Bounds to be proved

Take longer prefixes of any single escape, or any sequence of primitive nontrivial
cycles with $N\to\infty$. The following estimates hold for any $k=k(N)$ with
$\limsup\lg m/\lg N\le\sigma<1/h$.
$$
 \begin{aligned}
 \liminf \frac{N H(g_i\mid x_i\bmod m)}{(\lg N)^2}
 &\ \ge\ \frac{(1-h\sigma)^2}{2\lg\theta},\\
 A_k &\ \ge\ N H(g_i\mid x_i\bmod m),\\
 \liminf \frac{\lg R_k}{(\lg N)^2}
 &\ \ge\ \frac{(1-h\sigma)^2}{4\lg\theta}.
 \end{aligned}\tag{2}
$$
For fixed $k$ the last denominator improves to $2\lg\theta$. In particular, even
with $N\le m<3N$, the cost exceeds $3(\lg N)^2/1600$ eventually. The route count
grows faster than any power of $N$. The logarithmic estimates in Section 3 give
$h<19/20$ and $1/(2\lg\theta)>3/4$.

**Polynomial heights.** If in addition $\max_{0\le i\le N}x_i\le N^{B+o(1)}$ for
fixed $B$, then $B\ge1/h$ and
$$
 \liminf H(g_i\mid x_i\bmod m)
       \ \ge\ \frac{\theta(1-h\sigma)}{B-\sigma}.                  \tag{3}
$$

## 2. The cost of long simple records

Here a simple record means distinct $x_1,\ldots,x_N$ and distinct
$x_0,\ldots,x_{N-1}$. A repeating state forces periodicity thereafter, so each
escape prefix is simple. The definition also includes a primitive lap with
$x_N=x_0$. We can rotate a lap to start at its minimum since all the statistics in
(1) and (2) are unchanged. In this section assume
$$
 \lg x_0=O(\lg(2N)).
$$
This is automatic on prefixes of a fixed escape. Section 3 supplies it on cycles.

### Two estimates and an endpoint code

For every $j\le N$,
$$
 \lg x_j\le\lg(x_0+1)+\beta j,
 \qquad \sum_{i<j}g_i\le\theta j+O(\lg(2N)).                       \tag{10}
$$
The first follows from $x_{i+1}+1\le(3/2)(x_i+1)$. For the second take logarithms
of the odd equations. The correction $\sum_{i<j}\lg(1+1/(3x_i))$ is
$O(1+\lg(j+1))$ by $\ln(1+u)\le u$, distinct positive integers and comparison of
the harmonic sum with an integral. The terminal term $-\lg x_j$ is nonpositive.

The last $l$ gaps determine the ending residue modulo $3^l$. In fact two odd
starts following the same word have differences multiplied by $3^l/2^{\sum g}$ and
the denominator is prime to three. This holds for every word length, including
zero with modulus 1. In particular, words of the same length ending at different
sites below $3^l$ must differ.

Put $d=k-1$. Use two probability assignments to gaps. The first has no state and
uses $P(g)=p(1-p)^{g-1}$, with costs $b_i=-\lg P(g_i)$. From (10)
$$
 \sum_{i<j}b_i\le F j+O(\lg(2N)),\qquad
 F=-\lg p-(\theta-1)\lg(1-p)=\theta h .                          \tag{11}
$$
The second assignment uses the empirical conditional law given the current
$r_i=x_i\bmod 3^d$. Call its costs $\ell_i$, so $\sum_{i<N}\ell_i=G_k$. Define a
probability law arbitrarily on unused classes. Having the residue and a gap
updates the residue deterministically by $(3r+1)2^{-g}\bmod 3^d$, with modular
inversion of 2.

**Window inequality.** Select $W>0$ different indices $i\ge d$ with $i+l\le N$ for
a common integer $l\ge1$. If $x_{i+l}<3^{d+l}$ for all of them, then
$$
 W\lg W\ \le\
 \sum_i\left(\sum_{s=1}^d b_{i-s}+\sum_{j=i}^{i+l-1}\ell_j\right).       \tag{12}
$$
The word begins at $i-d$ and has length $d+l$. Its first $d$ letters use the first
assignment and determine the state for the second. Thus all words have a common
probability law of total mass one by successive summation. The selected words are
distinct by their endpoints. Their mean negative log probability is at least
$\lg W$ by nonnegativity of relative entropy for the uniform law on them. Fitting
the predictor on this same record causes no issue, since all selected words are
scored under a single law. In particular there is no union bound over possible
fitted tables.

### Harmonic averaging for unrestricted peaks

Write $D=\lg N$, assume $\limsup d\theta/D\le\sigma<1/h$ and fix $0<\alpha<1$.
Group predictor starting dates beginning at $I=\lceil N^\alpha\rceil$ into
consecutive intervals $[a,b)$ where $a$ starts at $I$, $b=\lceil ra\rceil$ and the
next $a$ is $b$, with fixed $r>1$. In each interval use
$$
 l=\lceil \lg(x_0+1)+\beta b\rceil+1.
$$
Then $\lg x_{i+l}<\theta l$ by (10) since $\theta-\beta=1$. Keep complete
intervals with $b+l\le N$. Their union is $[I,J)$ where $J$ lies between a fixed
positive multiple of $N$ and $N$ for large $N$. Indeed the next failed endpoint is
at most $rJ+1$ and its length at most $\beta(rJ+1)+O(D+1)$. All starts exceed $d$
eventually.

Multiply (12) on each interval by $1/b$ and sum. The right side can only increase
on replacing $1/b$ by $1/i$ inside each sum of costs. On the left, $W=b-a$,
$\lg W\ge\lg i-O_r(1)$ and $1/b\ge (r+1/I)^{-1}/i$. Consequently the left side is
at least
$$
 \frac{\ln 2}{2r}(1-\alpha^2)D^2+o(D^2).
$$
Here $\sum_{I\le i<J}\lg i/i=(\ln 2)((\lg J)^2-(\lg I)^2)/2+o(1)$ by integration
of an eventually decreasing function.

For each $1\le s\le d$, partial sums of $b_{i-s}$ from $I$ to $j$ are at most
$F(j+1)+O(D+1)$ by (11) and nonnegativity. Summation against $1/i$ gives
$$
 \sum_{I\le i<J}\frac{b_{i-s}}{i}
 \le F\sum_{I\le i<J}\frac1i+O(1+(D+1)/I).
$$
Indeed the partial sum exceeds the comparison sum $F(j-I+1)$ by at most
$FI+O(D+1)$, and the total weight of partial sums after differencing $1/i$,
including the final term, is $1/I$. Summing over $s$ bounds the first part of the
right side by
$$
 (\ln 2)\,h\sigma(1-\alpha)D^2+o(D^2).
$$

A single $\ell_j$ occurs only for $i\le j$ and $j<i+l\le(1+\beta r+o(1))i$
uniformly since $I$ dominates $D$. Its coefficient is therefore at most
$\ln(1+\beta r)+o(1)$ by the harmonic sum on this interval. All costs are
nonnegative. Dividing by the positive upper coefficient $\ln(1+\beta r)+o(1)$
before taking the liminf and then letting $r$ decrease to one gives
$$
 \liminf G_k/D^2\ \ge\
 \frac{(1-\alpha^2)/2-h\sigma(1-\alpha)}{\lg\theta}.
$$
Choose $\alpha=h\sigma$, taking $\alpha$ down to zero if $\sigma=0$. This proves
the first part of (2). The bridge bounds above and (10) prove the rest, since
$S/N\le\theta+o(1)$. For fixed $k$ the last error in the stronger count estimate
is $O_k(\lg N)$ in total. In fact the full leading coefficient holds whenever
$3^k=o(\lg N)$ since then $L\lg(S+1)=o((\lg N)^2)$.

The proof uses the history's actual coding cost in (11). Charging the full $\lg m$
for the initial residue would give a zero bound already at $\sigma=1$. With
$N\le m<3N$, (2) implies recurring ambiguity among labels even though the input
alphabet has room to separate them. Indeed $h<19/20$ and $1/(2\lg\theta)>3/4$ from
Section 3 give $\liminf G_k/D^2>3/1600$ at $\sigma=1$.
For instance, if the gap were a single-valued function of this residue on the
record then $G_k=0$. Even a sequence of such isolated long records is excluded
under the start bound.

### Polynomial and partial height bounds

Suppose a fraction at least $\delta-o(1)$ of the $N$ endpoints is at most
$N^{B+o(1)}$, with $0<\delta\le1$. Distinctness first gives $B\ge1$ by counting
positive integers in the indicated range. Use a common length
$u=\lceil (B+\epsilon)D/\theta\rceil$ for fixed $\epsilon>0$. Drop endpoints
before date $u$, leaving $W\ge(\delta-o(1))N$. Give the whole word the first
assignment. The same distinct-word argument gives $W\lg W\le u\sum b_i$, since
each letter is used at most $u$ times. Equations (10) and (11) yield
$\delta\le Bh$ after $\epsilon$ decreases to zero.

Now assume $\sigma<\delta/h$ so $B>\sigma$. Take $l=u-d$ and apply (12) ending on
those same dates. Each initial cost is used at most $d$ times and each prediction
cost at most $u-d$ times, so
$$
 W\lg W\le d(FN+O(D+1))+(u-d)G_k .
$$
Along a subsequence on which $d\theta/D$ tends to $s\le\sigma$, division gives a
limiting lower bound $\theta(\delta-hs)/(B+\epsilon-s)$ for $G_k/N$. This
expression decreases with $s$ since $\delta\le Bh$. Bounded sequences have
convergent subsequences by repeated interval bisection, so the bound with $\sigma$
holds for the liminf. Letting $\epsilon$ vanish gives (3) with 1 in the numerator
replaced by $\delta$. This also proves (3) under a full polynomial envelope. For
$B=2,\delta=\sigma=1$, $\theta>1.58$ and $1-h>1/20$ give $\liminf G_k/N>0.079$. Thus even
with a separate fitted table on each prefix, more than $0.079$ bits per gap are
required eventually. Since $S=O(N)$, any strictly positive bound for
$\liminf G_k/N$ gives linear lower bounds for both $A_k$ and $\lg R_k$ by the
bridge bounds.

### Slower growth and actual classification errors

For a fixed escape, let $v=\limsup_{j\to\infty}(\lg x_j)/j$, so $0\le v\le\beta$.
The first lower bound in (2) generalizes to
$$
 \liminf G_k/D^2\ \ge\
 \frac{(1-h\sigma)^2}{2\lg(\theta/(\theta-v))}                       \tag{13}
$$
with the right side interpreted as infinity at $v=0$. Indeed fix $v<v'<\theta$ and
use $l=\lceil v'b/(\theta-v')\rceil+1$ in the harmonic proof. For all sufficiently
large dates $\lg x_{i+l}\le v'(i+l)<\theta l$. The only change to the limiting
coefficient is that $\ln(1+\beta r)$ becomes $\ln(1+v'r/(\theta-v'))$. Let $r$
decrease to one and $v'$ to $v$.

More quantitatively suppose $\lg x_j\le (C+o(1))j^\gamma$ with $C>0$ and
$0<\gamma<1$ along a fixed escape. Then
$$
 \liminf \frac{G_k}{N^{1-\gamma}\lg N}
   \ \ge\ c_\gamma:=\frac{\theta(1-h\sigma)}{C(1-\gamma)}.         \tag{14}
$$
To prove it, take $C'>C$, $r>1$ and $0<\tau<1/r$. Form the same consecutive
intervals $[a,b)$ starting at $\lceil\tau N\rceil$, now with
$l=\lceil C'b^\gamma/\theta\rceil$. Since $l/b\to0$ uniformly, the strict
inequality $\lg x_{i+l}<\theta l$ holds on all of them eventually. The union of
the complete intervals with $b+l\le N$ ends at $J\ge N/r-o(N)$ by the next failed
interval. For each $i$ in its interval,
$$
 (C'/\theta)i^\gamma\le l\le (C'/\theta)(r^\gamma+o(1))i^\gamma.
$$
Sum (12) divided by $l$ on these intervals. On the left $\lg W=D+O_{\tau,r}(1)$,
so after division by $N^{1-\gamma}D$ the liminf is at least
$$
 \frac{\theta}{C'r^\gamma}\frac{r^{-(1-\gamma)}-\tau^{1-\gamma}}{1-\gamma}.
$$
This uses the integral comparison for $\sum i^{-\gamma}$. For the first part on
the right, extend the nonnegative sum with weight $(\theta/C')i^{-\gamma}$ to
$1\le i\le N$, setting $b_j=0$ for $j<0$. For each $s\ge1$ the prefix sums of
$b_{i-s}$ from $i=1$ through $t$ are at most $Ft+O(D+1)$ by (11). Differencing the
decreasing weights as before gives
$$
 \sum_{i=1}^N b_{i-s} i^{-\gamma}\le F\sum_{i=1}^N i^{-\gamma}+O(D+1).
$$
Summing over $s\le d$ and normalizing bounds this part by
$\theta h\sigma/(C'(1-\gamma))+o(1)$. Finally $\ell_j$ gets at most
$(C'/\theta)(r^\gamma+o(1))j^\gamma+1$ contributions because $i\le j<i+l$. For
each such contribution $i/j=1-o(1)$ uniformly, so each weight is at most
$(\theta/C')(1+o(1))j^{-\gamma}$. The total coefficient is at most
$r^\gamma+o(1)$. Combining, letting $\tau$ decrease to zero, $r$ to one and $C'$
to $C$ proves (14).

Define $E_k=\sum_t\min(d_t,c_t-d_t)$. This is the fewest errors in predicting
oddness of all $S$ shortcut outputs by a single table on residues modulo $3^k$. A
majority choice in each class attains it. Then
$$
 G_k\le A_k\le S h_2(E_k/S)\le E_k\lg(eS/E_k)                     \tag{15}
$$
with value zero at zero errors and $e=\exp(1)$. The middle inequality follows by
symmetry of binary entropy and concavity, since $h_2''(u)=-1/((\ln2)u(1-u))<0$ in
the interior and the function is continuous at both ends. The last bound follows
from $-(1-u)\ln(1-u)\le u$ by integration or differentiation.

Since $S\le\theta N+O(D+1)$, (2) and (15) give
$\liminf E_k/D\ge(1-h\sigma)^2/(2\lg\theta)$ by bounding $\lg(eS/E_k)\le D+O(1)$
when $E_k\ge1$. Likewise (14) gives $\liminf E_k/N^{1-\gamma}\ge c_\gamma/\gamma$.
Indeed if $E_k\le b N^{1-\gamma}$ for a fixed $0<b<c_\gamma/\gamma$, the
increasing function $x\lg(eS/x)$ on $0<x\le S$ gives an upper bound
$(b\gamma+o(1))N^{1-\gamma}D$, a contradiction. For $B=2,\delta=\sigma=1$, (3) gives
$\liminf A_k/S\ge1-h>1/20$. But $h_2(1/200)<1/20$ by $200^{200}<2^{10}199^{199}$.
Monotonicity on $[0,1/2]$ proves $E_k>S/200$ eventually.

## 3. Why a lap has an admissible starting height

This section establishes $\lg\min x_i=O(\lg N)$ for the cycle application. We give
the details because simply taking an arbitrary first label on a growing sequence
of laps would leave a gap in (10).

Let $M$ be the minimum odd label on a nontrivial primitive lap. Then $M\ge3$ since
1 returns to itself. Multiplication gives
$$
 3N/2<\theta N<S<2N,\qquad
 0<S\ln 2-N\ln3=\sum_i\ln(1+1/(3x_i))\le N/(3M).               \tag{16}
$$
The upper bound on $S$ follows from $3+1/M<4$.

First let $U(t)$ be the least common multiple through integer $t$, with $U(0)=1$.
We need only $\lg U(t)\le(81/50)t$ for sufficiently large $t$. In
$$
 V(t)=\frac{t!\lfloor t/30\rfloor!}
 {\lfloor t/2\rfloor!\lfloor t/3\rfloor!\lfloor t/5\rfloor!}
$$
a prime power $q$ contributes
$j-\lfloor j/2\rfloor-\lfloor j/3\rfloor-\lfloor j/5\rfloor+\lfloor j/30\rfloor$
to its prime's valuation, where $j=\lfloor t/q\rfloor$. This follows by counting
multiples of each power. The expression has period 30, is nonnegative by checking
$0,\ldots,29$, and is positive for $1\le j<6$. Thus $U(t)$ divides
$V(t)U(\lfloor t/6\rfloor)$ by counting the powers in $(t/6,t]$. Comparing
$\sum_{i\le x}\lg i$ with the integral from 1 to $x$ gives an error $O(\lg(2x))$
by monotonicity. The linear terms from the antiderivative cancel, giving
$$
 \lg V(t)\le t(1/2+\theta/3+(\lg5)/5-(\lg30)/30)+O(\lg(2t))
 \le (133/100)t+O(\lg(2t)).
$$
The coefficient comparison follows from $(2^{15}3^{10}5^6)^{10}<2^{399}30^{10}$.
Iteration gives at most $(6/5)(133/100)t+O((\lg(2t))^2)$, proving the needed
bound.

Take $n$ the least even integer at least $(3/5)\lg N+6$. Set
$$
 P(X)=(X-2)^2(X-3)^3(X-4)^2(5X-12),\qquad
 (3-X)P(X)^n=\sum_j a_j X^j,\qquad C=a_{4n}.
$$
Small integer comparisons give both bounds below.
$$
 |P(x)|/x^4<1/288\quad(2\le x\le4),\qquad
 |P(x)|/x^4>2^{-9}\quad(360/100\le x\le361/100).
$$
For the upper bound use intervals $[i/100,(i+1)/100]$, $200\le i<400$. Multiply
the larger absolute endpoint of each linear factor with its multiplicity, then
divide by $(i/100)^4$. The largest of these 200 bounds is $441045/127848448$ at
$i=364$. For the lower bound use the factor magnitudes $160/100,60/100,39/100,6$
and the larger denominator. Also
$$
 |C|\le 6(5^2 6^3 7^2\cdot27/3^4)^n < 6\cdot2^{17n}
$$
by summing absolute monomial contributions with weight $3^j$.

Integrate $(3-x)P(x)^n x^{-4n-1}$ over $[a,b]=[2,3],[3,4]$ to get
$$
 I(a,b)=C\ln(b/a)+
 \sum_{j\ne4n}a_j\frac{b^{j-4n}-a^{j-4n}}{j-4n}.
$$
The rational part has denominator dividing $U(4n+1)$. For the negative powers this
uses $y^{4n-j}\mid a_j$ for each $y=2,3,4$. For the prime dividing $y$ write $e$
for its exponent in $y$. Assign each factor of $P$ its constant term valuation
capped at $e$. The sums are respectively $5,4,8$, each at least $4e$. Choosing a
total of $j$ linear terms loses at most $je$ from the contribution of $P^n$. The
additional factor $3-X$ does not reduce the bound. This proves the divisibility
termwise, and all $|j-4n|$ in the rational sum are between 1 and $4n+1$.

By the signs in (16) and even $n$ the two contributions to
$$
 W=(2N-S)I(2,3)+(N-S)I(3,4)=C(N\ln3-S\ln2)+R
$$
are positive, with $U(4n+1)R$ integral. Using the lower interval where
$(x-3)/x>1/8$ and $S-N>N/2$ gives
$$
 N2^{-9n}/1600<W\le 2N\,288^{-n}.
$$
For large $N$, $U(4n+1) W<1/2$ since $288^{75}>2^{611}$, $611/75-4(81/50)=5/3$ and
$n\ge(3/5)\lg N+6$. If $R\ne0$, then $|W-R|\ge1/U(4n+1)-W>W$. Otherwise $|W-R|=W$.
Thus $C\ne0$ and
$$
 S\ln2-N\ln3>N\,2^{-26n}/9600.
$$
With (16) this gives $M<3200\cdot2^{26n}<N^{16}$ eventually, because $26(3/5)<16$.
No explicit onset is used.

Finally $3^{200}<2^{317}$ and $317^3<4\cdot200^3$ imply $\theta^3<4$, so
$1/(2\lg\theta)>3/4$. The lower bound $\theta>1.58$ follows from $3^{50}>2^{79}$.
Since $3^{6309}<2^{10000}$, $p>6309/10000>1/2$. Binary entropy decreases there by
its derivative $\lg((1-p)/p)$. The comparison
$$
 10000^{10000}<2^{9500}6309^{6309}3691^{3691}
$$
proves $h<19/20$.

## 4. Why the native rule matters

Take $Q=-1$ or $Q=2^s w$ for a positive odd multiple $w$ of three, with integral
$s\ge0$ and $s=0$ in the signed case. Set $R=2^{s+1}$. Start at any odd integer
prime to three, $x\ge5$ with $R\mid x+1$ and on the chain use
$$
 F(x)=T(x)+Q\,1_{\{(x+1)/R\ \mathrm{odd}\}}.
$$
Call $x+1\equiv0\pmod R$ the readiness condition.
Writing $x+1=Rz$ gives $T(x)+1=2^s3z$. The choice to add $Q$
toggles the parity after division by $2^s$, so precisely the
displayed choice preserves readiness. The outputs are odd units, since the signed
rule changes class 2 to 1 when edited and positive increments preserve class 2.
The smallest possible output is $(3x-1)/2\ge4x/3$.
Starting at $9tR-1$ for a sufficiently large integer $t$ puts the
chain above any fixed cutoff. Strict growth permits defining this
edit along the chain alone and retaining $T$ elsewhere. Edits recur infinitely
often because every unedited odd step decreases the two-adic valuation of $x+1$ by
one. The prescribed tails have gap one forever. A positive $Q$ can preserve any
finite list of prescribed moduli by taking a common multiple including three.

For a finite congruence test at an odd unit $x$ take $T(x)+jQ$, $0\le j<R$, with
positive $Q$. Apply $s$ ordinary shortcut steps to these values. The first $s$
parities agree over all these choices since an initial difference divisible by
$2^s$ stays divisible by $2^{s-t}$ through $t\le s$ steps. At step $s$ the
resulting differences from the $j=0$ choice are $3^a wj$ with $a$ the common odd
count. The odd coefficient gives exactly one ready residue modulo $R$. This
conclusion selects only the residue $-1\bmod R$. Joining
a prescribed path to a deterministic edited chain would also
require consistent successors at any repeated sites.
The finite checks use starting sites $5,7,11,13,17,23$, nine values $0\le s\le8$,
$w=3,9,15,75$, and 128-step ready chains from $9R-1$ plus the signed chain.

On any ready tail prefix with $E$ edits, $S=N$. Feasibility of the histogram test
forces all gaps one, hence exact agreement of the two multisets of native first
outputs and edited arrivals modulo $3^k$. Their sums differ by $EQ$. Put
$v=\max\{j\ge0:3^j\mid Q\}$. At every $k\le v$ the tests pass. At $k=v+1$ they
fail whenever $3\nmid E$, on infinitely many prefixes. More generally
$3^k\nmid EQ$ suffices for rejection. These statements concern the ready part,
regardless of earlier links. Even if one observes just the actual gaps and trit
states, the empirical $G_k$ is zero on that tail. This violates the necessary
positive cost (2) at fixed precision for native escapes. The finite tests count
2,367 edits and 3,203 prefixes with $3\nmid E$ across 37 chains. They establish no
density claim.

These examples test the role of the integer equations. The flow and
entropy identities can hold for other feasible data. Here the endpoint
code needs the same affine update throughout, distinct endpoints,
integer heights and the start bound. A large number of routes at
intermediate precision can coexist with a unique route at high
precision. No incompatible upper bound on the cost or on the number
of routes follows, so neither escape nor additional cycles are excluded.
