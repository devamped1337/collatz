---
name: theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/_proof
desc: |
  Separate exact durations from low trits, then bound
  long ties with two choices of parameter. Independent
  copies inside one group transfer the estimate from
  an interval of phases to each depth.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/_index|statement]].
Write $\theta=\log_2 3$. Implicit constants may depend
on the fixed list size. A grid of depth $n$ has modulus
$3^n$. For a uniform base $a$ write
$$
 Z_n(c,b)=(c+C_n(x),W_n(x)),\quad x=2^{-c}(a+b).
$$
Thus $c$ is an absolute time. After a restart leave $b$
unchanged. The fair experiment reads a uniform binary
integer one low bit at a time. Each odd affine slope
gives a fresh fair parity at each step since changing
the next bit changes the next parity. This holds
simultaneously with one shared bit for all rows.

## 1. Pair comparison and the marginal

Use [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
for a pair $x,3^a x+I$, $a\ge0$, integral $I$.
Agreement at date $m$ means equal sites and equal
counts with $a$ added to the second. This event
depends only on $m$ low bits, since the slopes after
lifting a prefix are exactly three to these adjusted
counts. Positive integer lifts suffice even when $x$
is binary. For $I\in\mathbb Z[1/3]$ the failure bound is
$$
 \ll\frac{1+a+\sqrt v+\sqrt{\ln(2+|I|)}}{\sqrt m},
 \qquad v=\min\{r\ge0:3^r I\in\mathbb Z\}.                 \tag{1}
$$
Indeed wait until both marginal counts reach at least
$v$. The mean waiting time is at most $4v$. The change
of their difference has second moment at most $4v$
by martingale orthogonality and stopping. Charge waits
over $m/2$ by Markov, using the trivial bound if $v>m$.
Order the two new sites by adjusted count. The intercept
after eliminating the lower site is integral since the
denominators at three have cleared and dyadic denominators
cancel by binary integrality. By iteration its log size
is $O(1+a+\text{wait}+\ln(2+|I|))$. Apply L14135 on the
remaining fresh bits and use Cauchy-Schwarz.

Write $Q_r f$ for the masses $2 f(y/3^r)/3^r$ on odd
positive numerators $y$, with the density of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
These probabilities propagate from $r+1$ to $r$ under
one odd return, since the inverse numerator at gap $g$
is $2^g y-3^r$ and $Lf=f$. For a uniform unit numerator
at depth $n$, $W_n$ converges in total variation to
$\omega$. Here are details ensuring the even part is kept.

Replace the representative by the odd lift in $(0,2)$.
This adds zero or one. For the shift by one the failure
probability before $n/3$ steps is $O(n^{-1/2})$ by (1),
charging it over the whole grid. Low bits through this
time have exponentially small discrepancy in total
variation by counting. Early integers cost exponentially
little, since reducing a denominator needs one odd
departure per trit. First work on the odd grid without
the unit restriction. After $n-1$ odd returns its law
at denominator three tends to $Q_1 f$. To see this,
compare with a continuous probability density of bounded
variation supported inside $[1,2]$, for which L13786
gives that limit. For starting numerator $2v+1$ the
first step gives
$$
           (v+(3^{n-1}+1)/2)/3^{n-1}.
$$
On each third of $0\le v<3^n$ the index runs over a
whole grid. For any fixed proportional subinterval in
one third use
[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_index|L13859]]
to retain the joint site and count after $\lfloor n/3\rfloor$
further steps with $o(1)$ error against the whole third
(take its $\eta=1/5$). Different thirds differ by bounded
integer translations, absorbed by (1). This observation
determines the odd site with $n-1$ prior departures by
continuation. Approximate the continuous weight by fixed
step functions to obtain the comparison.

The odd site still has exact denominator three precisely
for an initial unit. Its mass in the limit is $2/3$.
Condition on this and take one shortcut, giving $w$
from $(2w-1)/3$ and the stated mass. Every fixed initial
ternary valuation gives the same limit by reduction.
The valuation tail is geometric up to the zero residue.

For later use, on a common base
$$
 \Pr(Z_n(c,b)\ne Z_n(c',b))\ll |c-c'|/\sqrt n.             \tag{2}
$$
For adjacent times the earlier lift is $2Y-r$ with
$Y$ the later lift and $r=0,1$. At the later time
the earlier path has reached $Y$ or $3Y-1$. Apply
(1) on each half as above. On agreement the two
absolute first dates agree. Telescope for larger gaps.

## 2. Separating frequencies

This estimate includes a version for slowly growing
scale ratios. Take even $t$ and a bounded test $F$
of modulus at most one on the counts at $t$ for
$3^{e_i}x+c_i$, $c_i\in\mathbb Z_2$. In case I it may
also read the counts and parities from
$t-5\lceil t^{.66}\rceil$ through step $t-1$.
Use either of the following sets of parameters.
$$
\begin{aligned}
 \mathrm{I}:\quad
 &K=t/2+\lceil t^{.84}\rceil,\quad U=t^{.76},
      \quad 0\le e_i\le t^{.65},\\
 &t^{.78}\le L\le t^{.82},\qquad G=t.\\
 \mathrm{II}:\quad
 &G\to\infty,\quad G\le t^{1/4},\quad
 K=t/2+\lceil t/G^{.2}\rceil,\\
 &U=t/G^{.8},\quad 0\le e_i\le t/G,\qquad
 t/G^{.7}\le L\le t/G^{.3}.
\end{aligned}
$$
For normalized Fourier coefficients on $2^t$, with
$s$ the centered residue of $3^{-K}\xi$ modulo $2^t$,
for every fixed $A>0$ we have
$$
 \sum_{0<|s|/2^t\le3^{-K}2^U}
                  |\widehat F(\xi)|^2\ll_A G^{-A}.          \tag{3}
$$

Write $4^p3^{K-p}s/2^t=a_p+q_p$ with nearest integer
$a_p$. The first nonzero $a_j$ occurs before
$t/2-\Omega(K-t/2)$ by evaluating the absolute value
there using $|s|\ge1$. Later $a_p$ are nonzero and
$\log_2(2+|a_j|)=O(1+U)$, by the band at $j=0$ or
the first crossing. The digits $c'_p=4q_p-3q_{p+1}$
are integers of modulus at most three, and
$$
 4^L a_j+\sum_{i<L}4^{L-1-i}3^i c'_{j+i}=3^L a_{j+L}.
$$
Fix a sufficiently large integer $P\ge10^5$. In decreasing
order of exponent of four, join nonzero summands across
gaps at most $L/P$. There are at most $P+1$ groups. With
extreme exponents $l_i,r_i$ and width $w_i=r_i-l_i$,
the first sum is $4^{l_1}v_1$ with
$0<|v_1|\le(|a_j|+12)4^{w_1}$ by the same identity
for a prefix. Later sums are $4^{l_i}3^{L-1-r_i}v_i$
with $0<|v_i|\le12\cdot4^{w_i}$. The last nonzero
digit gives binary valuation at most one for $v_i$
in every group containing a digit.

If $\sum w_i\le L/1000$ along a sequence, use the
integer group sums as coordinates. Take coordinate
forms at infinity and two, replacing the first
coordinate by the sum at three. The product is at
most $3^{-L}\prod|v_i|\le2^{-\theta L+2L/1000+o(L)}$,
and height is at most $2^{2L+o(L)}$. In dimension one
use the product formula. Otherwise fix the dimension
on a subsequence and apply the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
A fixed nonzero rational relation would persist, impossible
since binary valuations decrease by at least $2L/P-1$
between groups. Thus deleting the first $\lceil L/10^4\rceil$
digits and a possible crossing gap leaves short gaps
of total length at least $L/2000$.

Take the powers of $10^6$ in the scale range, with
smallest $L_1$ and number $m\gg\log G$. Bin $j$ in
intervals of length $\lfloor L_1/10^6\rfloor$ with
left endpoint $b$. At each scale choose a uniform cell
of length $\lceil L/P\rceil$ in the partition of
$[b+\lfloor L/20000\rfloor,b+2L]$, shortening the last.
A fixed positive fraction contain a nonzero digit,
since enlarging occupied cells by one neighbor each
way covers the retained gaps. For a chosen cell $[p,r]$
translate by
$$
         V_L=\sum_{h=p}^{r+1}\epsilon_h(4/3)^h
$$
with independent fair bits and independence across scales.
A nonzero digit forces $|q_h|$ or $|q_{h+1}|$ at least
$1/7$. These are phases modulo one of the translations
at frequency $\xi$. Averaging that bit alone bounds the
expected squared character difference below by an
absolute constant on occupied cells. Parseval bounds
the mass in the bin by $c^{-m}$ times the expected
squared norm of the mixed difference in all translations,
for absolute $c>0$.

At each scale compare on bits beginning at $2p$ and
ending before the next such start, or before the last
tested window (at $t$ in II). At least $8L$ bits are
available. After any preceding translates, the new one
changes no earlier bits. With row count $H$ at $2p$,
its displacement there is
$$
 3^{e_i+H-p}\sum_{h=p}^{r+1}\epsilon_h(4/3)^{h-p}.
$$
When $|H-p|\le t^{.56}$ in I or $\le U$ in II, the
log height including denominator is $O(L/P)$ for fixed
$P$ and large $G$. By (1) and fresh bits, conditional
failure on at least one row costs $O_\ell(P^{-1/2})$.
Success survives later translations because equal counts
give identical added terms at the comparison date.
It cancels all descendants on this branch. Thus a
nonzero mixed difference requires some branch failing
at every scale. Along a fixed branch use successive
conditioning, paying separately for any bad prefix by
the marginal binomial law. The bound per bin is
$$
 (8/c)^m\left((C_\ell/\sqrt P)^m+
                 O_\ell(m\exp(-c' t^{.12}))\right)
$$
by the $2^m$ branches and squared magnitude at most
$4^m$. The number of bins is polynomial in $G$.
Choose $P$ large depending on $A,\ell$ before the limit.
This proves (3).

## 3. Exact durations and one shared base

Use $t,j,m,K$ of (a). Subtract the minimum delay
by rotating all residues including shifts, undoing
the rotation for retained digits. With maximum remaining
delay $M$, write $V=r_d(2^{-M}a)$ and $l_i=M-u_i$.
The lift is $2^{l_i}V+s_i-r_i$ with fixed
$s_i=r_d(2^{-u_i}b_i)$ and an integer carry $r_i$.
Split the numerator of $V$ into $B+3^{d-K}q$,
$1\le B\le3^{d-K}$, $0\le q<3^K$. Use full bins of
$\lfloor3^K2^{-d^{.63}}\rfloor$ consecutive $q$'s.
Drop the remainder and bins containing any carry
change as $B,q$ vary, losing $O_\ell((1+2^M)2^{-d^{.63}})$.
On a kept bin the first $l_i$ parities are fixed,
so after alignment at $M$ each site is $3^{e_i}V+c_i$
with $e_i\le M$.

Read the $j$th departure times using the final
$4\lceil t^{.66}\rceil$ aligned steps of a block of
length $t$, with a dummy value outside. The error
is smaller than every inverse power by the marginal
binomial tail, since the grid is fair through $t+M$
bits up to exponentially small variation. This also
holds on replacing $V$ after alignment by a fresh
fair word at fixed bin, since $M=o(t^{.66})$.

For each vector of modified durations apply (3), I,
to its indicator. Average over $q$ in the bin. Outside
the band and zero the geometric multiplier for
translation by $q/3^K$ is $O(2^{d^{.63}-t^{.76}})$.
Under $B$, $B/3^d$ has uniform low $t$ bits up to
$O(2^t/3^{d-K})$. Parseval therefore gives any inverse
power in averaged absolute error against the fair
probability. Sum over polynomially many vectors and
mix bins, which are independent of $B$. Thus the
duration vector $H$ and $a\bmod 3^{d-K}$ differ
from their product law by less than every inverse
power in total variation.

After $H_i$ steps the site has displayed denominator
$3^m$ and numerator
$$
        A_i\equiv 2^{-u_i-H_i}(a+b_i)\pmod {3^m}.           \tag{4}
$$
An even step halves the numerator. An odd step at
depth $r$ adds $3^{r-1}$ before halving. Reaching an
integer by this cut costs exponentially little by
the starting valuation. Truncate $A_i$ to its positive
representative modulo $3^{d-K}$. We justify this on
the marginal before separating $H$.

Drop initial binary valuation above $5\log_2 d$.
The remaining odd parts have mass dominated by
$O(\log d)Q_d f$ since $f$ is bounded below on $(0,1]$.
After $j-1$ odd returns transport to $Q_{m+1}f$ and
take one shortcut. By injectivity and the quadratic
bound the mass at $A/3^m$ is at most
$$
      C\log d\,3^{-m}(1+A/3^m)^{-2}.
$$
Discard heights above $d^3$ for $O(d^{-3}\log d)$.
On each full interval of $3^{d-K}$ numerators the
displacement to the truncated site is fixed, of
denominator exponent $O(d^{.84})$ and polynomial
magnitude. For a uniform numerator there, the first
$\lfloor m/3\rfloor$ bits are fair up to exponentially
small error. Both sites still have a nonintegral
denominator through those bits except for exponentially
few numerators. Thus (1) changes neither the remaining
time nor the first integer except for $O(d^{-.08})$
of the interval. Weight by the displayed envelope
using each left endpoint and include the last interval
in full. Total dominating mass is $O(\log d)$.

The truncated test now depends only on $H$ and the
retained trits. Use the product comparison and complete
the trits independently to one uniform residue at
depth $m$. For fixed $H$ each new numerator in (4)
is marginally uniform, so the same truncation estimate
restores its full lift. This proves (a). The truncation
also permits a second observation on the same fresh
base at depth $m$, of any $Z_m(c,b)$ with fixed $c,b$.
Apply the marginal bound to it before and after the
replacement. Both truncate to the same function of
the retained trits. This works even for exact dates.

## 4. The clock away from ties

In a fair pair $x,3^a x+I$ order the inputs so $a\ge0$
and lift $I$ to an integer modulo the available bits.
Only the parities are used here. Let $D$ be the second
adjusted count minus the first. A move is a disagreement
of parities. Whether it occurs is known before the
next bit. That bit chooses a fair sign on a move or
a common parity otherwise. In particular one may
read two independent fair streams, choosing predictably.

For $a\le R$ and a horizon $n\le R^2$, let $Q$ count
moves and $B$ count steps other than holds at zero.
Uniformly in $I$, except on probability $O(R^{-10})$,
$$
                 |B-2Q|\ll R^{3/2}\ln^2 R.                  \tag{5}
$$
Here is a proof. Up to $R^2$ moves every level is
visited by the simple sign walk $O(R\ln R)$ times
outside the stated error. Its expected local time
from any start is $O(R)$ by binomial atoms, so restart
at successive multiples of twice this bound and sum
over reachable levels. Its maximum displacement is
$O(R\ln R)$ by the walk tail. At gap $g=|D|>0$,
$l$ holds need the two sites equal modulo $2^l$.
The slope ratio gives conditional probability at most
$\min(1,2^{v_2(3^g-1)-l})$, since one site has fresh
bits. Here $v_2(3^g-1)\le2+v_2(g)$. Thus all waits at
nonzero gaps cost $O(\ln R)$ each with the required
probability.

For every date $t\ge20R$ both counts are within
$t/20$ of half time outside negligible mass, so
both exceed $g$. The two real additive offsets
$U_t(z)=T^t z-3^{J_t(z)}2^{-t}z$ are at most $R^{20}$
simultaneously outside the allowed error, since their
means are $t/4$ by fresh parity. For fixed counts
and ordering let $I_t$ be the upper site minus $3^g$
times the lower. It is integral. The number of possible
quotients $\lfloor I_t/3^g\rfloor$ is $O(R^{20})$
because the initial shift contributes a fixed term.
Each $I_t$ has mass at most $2^{-t}+R^{20}3^{-g}$
on these prefixes. Indeed $2^t U_t$ of the upper
row is congruent to $2^t I_t$ modulo $3^g$, and at
fixed count its integer value fixes the upper word
by reduction modulo $2^t$.

Consider the next $l=\lfloor g/2\rfloor$ bits. Averaged
over all $3^g$ intercepts per quotient, the two words
differ in law from independent fair words by at most
$2^l/3^g$, since the lower site has fresh uniform bits.
The atom and quotient bounds lose only a polynomial
factor against this average since $3^g<2^t$. For
$g\ge C\ln R$ choose $C$ large, then apply the binomial
tail and sum over all deterministic dates and counts.
Every complete such block has $l/2+O(\sqrt{l\ln R})$
moves outside the stated error, increasing $C$ if
needed so this is comparable to $l$.

Skip the first $\lceil20R\rceil$ steps, then use these
blocks at large gaps and individual steps otherwise.
The last incomplete block costs $O(R\ln R)$. Small
gaps contribute $O(R\ln^3 R)$ nonidle steps by local
times and waits. On large blocks charge
$O(\sqrt{\ln R/g})$ per move since the gap stays
comparable to its starting value. Through level $R$
sum by local times, and above it use $Q\le R^2$.
This gives (5). We will also use that an excursion
from gap one to zero has conditional tail $O(v^{-1/2})$
at length $v$. Stop the sign walk at zero or
$\lceil\sqrt v\rceil$. The upper exit has probability
at most $1/\sqrt v$ and each intermediate level has
at most two expected visits by gambler's ruin. The
mean waits through a move are $O(1+v_2(g))$, giving
expected stopped length $O(\sqrt v)$. Apply Markov.

## 5. Rotation averages

Take two rows of shift zero at times $0,h$ with
$0\le h\le d^{.61}$. In the aligned experiment of §3
the earlier row has count $p$ at alignment with
$2p=h+O(d^{.34})$ off negligible mass by its marginal.
Use $2j$ aligned bits. The count gap stays strictly
positive except with probability
$O(\exp(-c h^2/d))$ plus negligible error, by the
binomial tail for $p$ and the martingale maximum
inequality. Use (5) with $R=\lceil d^{.61}\rceil$.
The number of moves is then $j+O(d^{.915}\ln^2 d)$.
The sign sum at that random count differs from the
first $j$ signs $S_j$ by at most $d^{.465}$ except
for negligible additional probability, by bounding
the maximum over the whole deterministic band.

Inverting the marginal counts to durations costs
$O(d^{.36})$ on the centered counts. Indeed both
departures are within $3t^{.66}$ dates of the aligned
end except with negligible probability. On this whole
window the increments over a signed length $v$ differ
from $v/2$ by at most $d^{.36}$ by binomial tails.
Use additional fair bits if needed. Hence
$h+H_2-H_1$ is twice the final adjusted gap to within
$O(d^{.36})$. In particular
$$
 \Pr(|H_2-H_1-2S_j|>d^{.47})
       \ll d^{-.025}+\exp(-c h^2/d).                         \tag{6}
$$
These comparisons use the aligned fair words before
conditioning on any success event.

For $|f_0|\le1$ real let $F_n(a)=f_0(W_n(a))$,
$UF(a)=F(2^{-1}a)$, $K_n(h)=\langle F_n,U^hF_n\rangle$
and $A_R$ the mean of $U^i$ for $0\le i<R$. Lift by
projection of residues. By (2), (a), (6) and the cross
comparison at the end of §3,
$$
\begin{aligned}
 K_d(h)&=\mathbb E K_m(h+2S_j)
       +O(d^{-.025}+\exp(-c h^2/d)),\\
 \langle F_d,U^{h+2j}F_m\rangle
       &=\mathbb E K_m(h+2j-H_1)+O(d^{-.025}).              \tag{7}
\end{aligned}
$$
The first holds through $|h|\le d^{.61}$ by symmetry,
the second for every integer $h$. A marginal $H_i$
agrees up to superpolynomially small error with the
sum of $j$ independent geometric gaps of masses $2^{-g}$
by reading $t$ bits. Average (7) on differences of
two independent uniform indices in $[0,R)$. For
$R\le d^{.61}$ the mean exponential cost is $O(\sqrt d/R)$.
Translating one uniform index by either independent
random shift costs $O(\sqrt d/R)$ by its first absolute
moment about zero (use the geometric coupling first).
Thus
$$
 \|A_R(F_d-U^{2j}F_m)\|_2^2\ll d^{-.025}+\sqrt d/R .
$$
For larger $R$ partition into pieces of lengths between
$d^{.61}/3$ and $d^{.61}$ and use the triangle inequality.
The bound per piece in norm is $O(d^{-.0125})$.
Iterate to a depth $b\in[D,2D]$ with $D$ fixed large.
Summing norms gives
$$
 \|A_RF_d-U^{2(d-b)}A_RF_b\|_2
       \ll D^{-.0125}+d^{1/4}/\sqrt R.
$$
For fixed $D$ as $R\to\infty$ the latter average tends
to the orbit average. Two generates each unit group
by $v_3(4^{3^h}-1)=h+1$, so these are valuation classes.
Use §1 on fixed valuations, then their geometric tail,
and send $D$ to infinity. Finitely many singleton tests
and marginal tightness give (b).

## 6. Short intervals of powers

For each fixed $\delta>0$ and units $b\bmod 3^m$,
as $m\to\infty$ and $N/m\to\infty$, uniformly on
intervals $I$ of $N$ consecutive integers,
$$
 \#\{k\in I:\|b2^k/3^m\|_{\mathbb R/\mathbb Z}
                                <2^{-\delta m}\}=o(N).       \tag{8}
$$
Here and below use modular powers for negative indices.
Split into progressions of step $m$ and subdivide into
lengths $F$ between $\min(m,\lfloor N/m\rfloor)$ and
twice this minimum. Absorb the start in $b$. Suppose
a fixed positive fraction of indices $i\in[0,F)$ have
centered representatives $a_i$ of $b2^{mi}$ modulo
$q=3^m$ of size at most $q2^{-\delta m}$. Write $S$
for those indices. Every square $(a_{x_i+y_j})$ of
size $r$ defined on $S$ has determinant divisible by
$q^{r-1}$ by row subtraction modulo $q$. Hence for
fixed $r>\theta/\delta$ it is singular for large $m$.

Start with one by one matrices. At a fixed size $r$
suppose a positive fraction of anchors $s$ give
invertible $Q_s=(a_{s+x_i+y_j})$ for fixed offsets
within this instance. By Cauchy-Schwarz there are
$\gg F^3$ parallelograms $s,s+d,s+e,s+d+e$ among
them. If at least half fail
$$
                  Q_{s+d+e}=Q_{s+d}Q_s^{-1}Q_{s+e},
$$
fix the two increments and one failing entry $(i,j)$
on $\gg F$ anchors. Appending row $x_i+d$ and column
$y_j+e$ gives a nonzero Schur complement there.
The size bound stops this procedure. Thus for some
bounded size the graph $A$ of $(s,Q_s)$ in
$\mathbb Z\times{\rm GL}_r(\mathbb Q)$ has
$\gg F^3$ equalities $xy^{-1}=zw^{-1}$ in $A^4$.

Here is the counting argument turning this into a
power. Join two copies of $A$ by edges $(x,y)$
where $xy^{-1}$ has at least $cF$ representations.
For sufficiently small fixed $c$ the graph has
$\gg F^2$ edges and the edge values form a set of
size $O(F)$. For a random right vertex let $U_0$
be its neighbors. Then $\mathbb E|U_0|\gg F$.
Pairs with fewer than $\epsilon F$ common neighbors
contribute $O(\epsilon F^2)$ in expectation inside
$U_0$. By taking $\epsilon$ sufficiently small there
is a choice with $|U_0|\gg F$ and at most
$|U_0|^2/100$ such ordered pairs. Delete vertices
in more than $|U_0|/4$ bad pairs each. For the
remaining $U$, each pair has $\gg F^3$ walks of
length four between it, via good pairs to a common
intermediate left vertex. Their alternating products
of edge values give the quotient of the endpoints.
The four values determine the walk from a fixed
start. Counting quadruples therefore gives
$|UU^{-1}|\ll F$.

Cauchy-Schwarz gives $\gg F^3$ equal left quotients
in $U$, hence as many equal right quotients by
rearrangement. Take the symmetric set $H$ of values
$u^{-1}v$ with $\gg F$ representations, choosing
the threshold small enough to retain $\gg F^2$
pairs. Then $|H^j|\ll_j F$ for each fixed $j$.
Indeed in a product of $j$ such representations,
record the first and last endpoints and $j-1$
intermediate products in $UU^{-1}$. This gives
$O_j(F^{j+1})$ records. For a fixed factorization
of a given group element these records distinguish
all $\gg_j F^j$ choices of representatives by
successive reconstruction.

Fix $u$ so $B=U\cap uH$ has size $\gg F$. Projection
onto the indices is injective on $B$. Thus $H^8$
has $O(1)$ elements with index zero, by disjoint
translates into $H^9$ using different indices of $H$.
If $x,y\in B^{-1}B$ fail to commute, fix $b_0\in B$
and retain a largest class of $b$ according to
$$
               (b_0^{-1}b)x(b_0^{-1}b)^{-1}x^{-1}.
$$
It still has size $\gg F$. The new differences
commute with $x$ and so their matrix span drops
strictly since it loses $y$. After at most $r^2$
restrictions, $C=b_*^{-1}B$ with $b_*\in B$ is
commuting, $|C|\gg F$ and $|CC|\ll F$.

Quotient its generated abelian group by torsion,
preserving distinct indices. The affine dimension
$d_0$ of the resulting lattice set is bounded.
Indeed triangulate its convex hull using every
point, by successively coning over visible faces or
subdividing incident simplices when inserting points.
Starting with one simplex traverse adjacent maximal
simplices. Each new vertex gives $d_0$ new edges.
The edge midpoints are distinct and avoid all
vertices, giving at least
$(d_0+1)|C|-d_0(d_0+1)/2$ sums including doubles.
Since the identity belongs to $C$, the free rank is
$d_0$. For $k=\lceil(\ln F)^4\rceil$ we have
$k^{d_0}=o(F)$. Two points agree modulo $k$ in
that quotient. Thus
$$
            (t-s,Q_s^{-1}Q_t)=g^k z,\qquad t>s,
$$
in the abelian group with $z$ torsion. In particular
$t-s\ge k$.

Put $h=m(t-s)$. The entries of $Q_t-2^h Q_s$ are
divisible by $q$. The determinant bound on $Q_s$
gives
$$
 v_3(\det(Q_s^{-1}Q_t-2^hI))
       \ge rm-v_3(\det Q_s)\ge r\delta m/\theta-O_r(1).
$$
Some eigenvalue $\lambda$ in a 3-adic algebraic
closure therefore satisfies
$v_3(\lambda-2^h)\ge\delta m/\theta-O_r(1)$.
Its absolute logarithmic height is $O_r(m)$ by
$\det(Q_t-XQ_s)$, whose coefficient norm bounds
its Mahler measure by Jensen. Thus $\lambda\ne2^h$
for large $F$. Simultaneous triangularization gives
$\lambda=\mu^k\zeta$ with $\mu$ of degree at most
$r$, a 3-adic unit of height $O_r(m/k)$, and $\zeta$
of order $w=O_r(1)$ since its degree is at most $r$.

If $2,\mu$ are multiplicatively independent use
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591 (C.1)]]
with $p=3$, $v_3(3)=1$, exponents $wh,wk$ and
$\ln A_1=2$, $\ln A_2=C_r m/k$. These dominate
the heights and $\ln(3)/D$ with
$D=[\mathbb Q(\mu):\mathbb Q]/f_0\ge1$ for local
residue degree $f_0\le r$. The principal-unit
multiplier divides $3^{f_0}-1$ and
$b'=wh/(D\ln A_2)+wk/(D\ln A_1)\ll_r Fk$.
Consequently
$$
 v_3(2^{wh}-\mu^{wk})\ll_r(1+\ln(Fk))^2m/k=o(m),
$$
contrary to the lower bound after raising to $w$.
Otherwise $\mu^l=\xi 2^a$ with $1\le l\le r$,
integer $a$ and root of unity $\xi$ of bounded
order. Indeed the rational exponent is a valuation
of $\mu$ over two, of denominator bounded by the
ramification index. Clearing it leaves a root of unity
in $\mathbb Q(\mu)$. Raising both $\lambda,2^h$
to a bounded common power gives distinct powers of
two by their unequal heights, with exponents of
size $O_r(mF)$. The valuation of the difference is
$O_r(1+\ln(mF))$ by lifting for powers of four.
As $F\le2m$ this is also impossible. This proves (8).

## 7. A covering estimate with one random parameter

Fix a depth $n$, a nonzero difference $b$ of shifts
modulo $3^n$, and $E=(\ln n)^3$. For nonzero
$X\in\mathbb Z[1/3]$ set
$$
 T=v_2(X),\quad B=\theta\max(0,-v_3(X-b/3^n)),\quad
 C=\log_2|X|,\qquad
 R=T+E,\quad B'=B-E,\quad C'=C+4E .
$$
Use either graph
$$
 B_v(s)=\theta(s-v)/2\quad\text{or}\quad
 B_v(s)=P(s-k')+v,\qquad C_v(s)=s-B_v(s)
$$
where $k'$ is fixed and $P$ is continuous piecewise
linear of slopes in $[.7,.9]$. Both coordinates have
slopes between $.1$ and $.9$. Remove the open intervals
$$
        (L,R),\qquad L=\max(B_v^{-1}(B'),C_v^{-1}(C')).
$$
Closed intervals of positive length are disjoint.
At a common point the product at two, three and
infinity on the difference would be at most
$2^{1-2E}$. Denominators away from three are absent.
Only finitely many records can occur on compact
rectangles by the real and denominator bounds.

Take an uncovered point $x$ at $v_0$, a scale $D$,
$J=[x-D/4,x+D/4]$, and the interval $V$ about $v_0$
of length $\lambda D$ with $\lambda=.001$. For
lengths $l_i$ clipped to $J$ put
$$
 M_v(s)=|J|-\sum_i(l_i-s)_+ .
$$
No length exceeds $7|J|/8$ since each left endpoint
is 10-Lipschitz in $v$ and each right endpoint is fixed.
For $1\le d\le D/4$ and any $\eta>0$ we claim
$$
             \int_V M_v(d)^{-1}\,dv\ll_\eta(D/d)^\eta.       \tag{9}
$$

Here is the arithmetic step. In an ordered list of
at least two records of clipped lengths $\ge s/K$
and $L_r-R_1\le D_0s$ write
$d_{i,Q}=Q_v(L_i)-Q'_i$ for $Q=B,C$. The total
internal gap $G$ satisfies for fixed $K,D_0,\rho>0$
and sufficiently large $s$
$$
 \sum_{Q=B,C}\left(\sum_i d_{i,Q}
       -\max_i\{d_{i,Q}-Q_v(L_i)+Q_v(L_1)\}\right)
       \le G+\rho s .                                      \tag{10}
$$
Indeed form the integer-coordinate problem from the
$r-1$ differences with the first record. At each place
take differences from the record minimizing its
coordinate among $-R_i,B'_i,C'_i$, respectively.
These are rational bases. The log product is at most
the sum of the three columns less their minima plus
$(r-1)(1-2E)$ by the unprimed bounds. Each row sums
to $L_i-R_i-\sum_Q d_{i,Q}$. Substitution gives
$G$ minus the left side of (10), or less. This uses
the original intervals, whose internal gaps survive
clipping. Clearing by $2^{-\min T_i}3^{\max B_i/\theta}$
preserves the product. The coordinates are integral
and have log size at most $L_r-R_1+1-2E$ by the
three maxima. A violation gives a fixed power saving
in bounded dimension. Use the product formula in
dimension one and otherwise the same finite-place
theorem as in §2, taking a subsequence with fixed
bases. A relation of coefficient sum zero on the
records is impossible since successive $T_i$ increase
by at least $s/K$.

For clarity we give the integration. Put $U=M_v(s)/s$,
$f=\#\{l_i>s\}/U\le1$, the log derivative of $M_v$
with respect to $s$. Also $|\partial_v\ln M_v(s)|\le10/s$
almost everywhere. Fix small $\delta>0$, large integer
$H$ and then large $K$. Consider scales below
$\min(\lambda,\delta/16)D$ with
$$
              f>\delta,\qquad M_v(s/K)\le H^{-2}M_v(s).
$$
There must be at least two intervals longer than $s$,
since a single one gives $M_v(s)\ge |J|/8$. Pair
successive long intervals. At most $U/D_0$ such pairs
have intervening distance above $D_0s$, since the
intervening shorter intervals and gaps count fully
in $M_v(s)$. Use $D_0=10/\delta$. Insert all intervals
of length at least $s/K$ between each remaining pair.
If the last record has total slack at least $s/H$,
it costs at least $s/H$ in (10). Indeed the
maximum removed for each coordinate is either at
that last record, losing at least $.1s$ in the
coordinate increase, or elsewhere. With $\rho=1/(2H)$
this charges $s/(2H)$ in gaps. These gaps are disjoint
and together bounded by $M_v(s/K)$. At most $2U/H$
pairs pay this cost. Thus at least $\delta U/4$ long
records have slack below $s/H$ for large $H$.

On any parameter interval of length $s$, $U$ stays
within a constant factor of its minimum. Only
$O(\min U)$ records can be long anywhere there.
Each persists above $s/2$ on a fixed fraction and
at each point there are at most $2U$ that long.
Small slack puts $L$ within $s/H$ of $B'+C'$,
hence $v$ within $O(s/H)$ of a fixed number per
record by either graph formula. Counting incidences,
only $O_\delta(1)$ of $H$ equal parameter children
can meet the displayed event.

Integrate $f$ against $ds/s$ to get
$\ln(|J|/M_v(d))$. Omitted upper scales and scales
below the fixed threshold of (10) cost $O_{\delta,H,K}(1)$.
The part with $f\le\delta$ costs at most
$\delta\ln(D/d)$. In each $[K^i,K^{i+1}]$ where the
second displayed condition fails somewhere, let $s_*$
be the supremum of the failing scales. By monotonicity
and continuity their cost is at most
$$
 \ln\frac{M_v(s_*)}{M_v(K^i)}
 \le\ln\frac{M_v(s_*)}{M_v(s_*/K)}\le 2\ln H .
$$
For the remainder use
scales $s=s_0 H^{-i-z}$ from the upper cutoff $s_0$,
$0\le z<1$ uniform. Tile $V$ by intervals of the first
length with one extra end interval if needed, then
subdivide into $H$ children repeatedly. An exceptional
child costs a factor $H$, others one. The integrated
product increases by at most $1+O_\delta(1)$ per level.
Jensen in $z$ bounds the mean exponential of the
remaining integral by
$O_\delta((1+O_\delta(1))^{1+\log_H(D/d)})$.
Take $\delta$ small, $H$ large and $K$ large in this
order to prove (9).

Fix $\beta=.95$. Reveal a uniform parameter on $V$
by equal subdivisions of large fixed integer ratio $M$.
At each child center take a maximal $8d$-separated
set of uncovered points of $J$, $d=D/M$. It is
nonempty since a new covering interval has an
uncovered left endpoint within $10\lambda D$ of $x$.
Its size $b_*$ satisfies $M_v(d)\ll d b_*$ there.
Indeed the uncovered points are within $8d$ of this
set, and each clipped interval need only contribute
length $d$ next to an uncovered endpoint, allowing
$2d$ for the two boundary pieces. By (9) and the
log derivative in $v$, the mean of $1/b_*$ over
children is $\ll_\eta M^{-1+\eta}\le M^{-(1+\beta)/2}$
for small $\eta$ and large $M$. Choose one such
point uniformly and recurse about it at scale $d$.

Stop at scale $S$ just before crossing a prescribed
bottom scale. For each parameter discard paths
whose mass exceeds $\Lambda M^{-\beta j}$ at any
level $j$. The mean discarded mass is $O(1/\Lambda)$
by Markov and a geometric sum. The mean mass on
a sampled path at level $j$ is at most
$M^{-j(1+\beta)/2}$ since the next parameter child
is still uniform. Descendants stay within one third
of the parent scale, so sibling separation gives
the surviving mass bound on any interval of length $u$
$$
                 O_M\big(\Lambda((u+S)/D)^\beta\big).        \tag{11}
$$
Indeed stop at a scale comparable to $\max(u,S)$
and count the bounded number of possible ancestors.

## 8. Ties averaged over a moving interval

At depth $n$ take an independent common time $k$ uniform
on any $N$ consecutive integers with $N/n\to\infty$.
Give each row time $k+u_i$, with relative delays and
spread bounded by $O(n^{.60})$. The delays may be
chosen after seeing $k$. Suppose distinct shifts
satisfy $v_3(b_i-b_j)=o(n)$. For equal shifts require
$|u_i-u_j|/\sqrt n\to\infty$ uniformly. We first show
that the expected number of ties in the counts of
any pair during $2j(n)$ aligned steps is $o(n)$,
uniformly in those choices.

Translate the interval to start at $3n$, multiplying
shifts and the base by the corresponding power of two.
Set $k'=k+\min u_i$ and use times $u'_i=u_i-\min u_i$
for the aligned experiment, with shifts $2^{-k'}b_i$
on a uniform base. Preserve the original averaging in
$k$. Use the intervals of constant carries from §3 before
binning. Resampling the aligned input as a common
fair word given the cell changes the joint law of the
cell and the block by exponentially little in total
variation.
Indeed the number of cells is $O_\ell(2^{O(n^{.60})})$
and summing their residue-count errors costs at most
that number times $O(2^t/3^n)$. All marginal sites
are at most $n^6$ off vanishing probability. Bound
the affine multiplier and offset on each word using
their fair means one and elapsed time divided by four.
The initial site is at most one. Pairwise initial count
gaps at alignment equal half the signed delay differences
up to $o_{\Pr}(\sqrt n)$ by marginal concentration.
When the normalized delay difference diverges the
martingale maximum bound excludes ties off negligible
mass, irrespective of the shifts.

For distinct shifts take $b$ representing their
difference. At absolute date $t_1$ relative to $k'$,
on a tie of count $J$, let $\Delta$ be the site
difference in the same order. By (4),
$$
 X=2^{k'+t_1}3^{-J}\Delta,\qquad
 v_2(X)\ge k'+t_1,\qquad X-b/3^n\in3^{-J}\mathbb Z .
$$
This uses actual paths. Here $J<n/2$ so $X\ne0$.
It is constant during a run of ties. In the notation
of §7 call a date usable when no record satisfies
$$
 T\ge k'+t_1,\qquad B\le\theta J_i(t_1),\qquad
 C\le k'+t_1-\theta J_i(t_1)-8E,                            \tag{12}
$$
using the count of just one row. A tie persisting
from $\lceil100E\rceil$ steps earlier cannot be usable
outside negligible probability on the interior range
below. The earlier site bound gives the last inequality
since over those steps time minus $\theta$ times count
increases by at least $.1$ per step on average up to
$O(\ln n)$, by the interpolation below. The other
two inequalities follow from the record at the tie.

Fix $\epsilon>0$ small and partition
$[\epsilon n,n/3-\epsilon n]$ into $p$ cells of length
$D\asymp n/p$ up to rounding, with $p$ fixed. In one
cell split the exponent interval into blocks of length
$c_0D$ up to rounding for a small constant $c_0$,
dropping a negligible last piece. At a central integer
$k_0$ use the first graph of §7 with $v=k_0$. If
the middle tenth of the cell translated by $k_0$
is covered, one record covers it throughout. With
$t_c$ the central integer date and $J_c=\lfloor t_c/2\rfloor$,
using the two ends gives
$$
\begin{aligned}
 T&\ge k_0+t_c+.002D,\\
 B&\le\theta J_c-.002D,\qquad
 C\le k_0+t_c-\theta J_c-.002D .
\end{aligned}
$$
Here $E=o(D)$. Hence throughout this block
$2^{-k-t_c}3^{J_c}X$ has modulus at most
$2^{-.001D}$ and denominator dividing $3^{n-J_c}$,
with numerator congruent to $2^{-k-t_c}b$ there.
Indeed $3^{J_c}(X-b/3^n)$ is integral and the power
of two divides $3^{J_c}X$. Cancelling $v_3(b)$
leaves depth comparable to $n$. Apply (8) on the
whole reversed interval. These blocks cost $o(1)$
for each fixed $p$.

At every other center start the construction (11)
from an uncovered point there, at scale $D$ down to
$S\in[n^{.71},M n^{.71})$. Jitter $k$ uniformly in
its unit rounding cell. For $c_0<\lambda/2$ sufficiently
small the density within the parameter interval
relative to uniform is bounded by an absolute constant.
The mean loss remains $O(1/\Lambda)$. At a surviving
terminal point $x$ its parameter center $v_x$ has
$|v_x-k|\le\lambda S/2+1$.

Condition on $k$. The marginal count of row $i$ at
$t_0=\lfloor\epsilon n/2\rfloor$ is binomial on
$t_0-u'_i$ trials with independent subsequent bits,
up to exponentially small error. Pass to this fair
marginal jointly before conditioning on any later
bits. Interpolate
$\theta(J_i(t_1)-J_i(t_0))$ on a mesh of
$\lceil A\ln n\rceil$ from $t_0$, for large fixed
$A$, extending linearly beyond the ends. With
probability tending to one the graph $P$ has
slopes in $[.7,.9]$, error $O(\ln n)$ at integers,
and differs from $\theta(t_1-t_0)/2$ by at most
$O(\sqrt n\ln n)$ on the tested range by binomial tails.
Use the second graph with $v$ uniform within $\theta/2$
of $\theta J_i(t_0)$. Conditionally on later bits
this has density $O_\epsilon(n^{-1/2})$. Outside an
arbitrarily small tail cover the resulting band about
$\theta(t_0-u'_i)/2$ by boundedly many intervals of
length $\lambda W$, $W=\sqrt n$.

At any such center the new graph at $x$ differs from
the old one by at most
$$
   (\theta/2)(\lambda S/2+1)+O(n^{.60}+\sqrt n\ln n)<.002S.
$$
If $x$ becomes covered, that record has $R>x$ and its
old left endpoint was at least $x$. Thus one new
inequality has slack at most $.002S$, and the new
uncovered left endpoint lies within $.02S$. Otherwise
keep $x$. Start (11) again there at scale $W$ down
to threshold $(\ln n)^2$. Use the same $v$ for all
coarse points. By the density bound and linearity
the extra mean loss weighted by their masses is
$O_{\epsilon,\mathrm{tail}}(1/\Lambda)$ on the band.

Round each final point and subtract $k'$ for the date.
All dates stay in the cell by the initial middle tenth,
the displacement bound in (11) and $|k'-k_0|\le c_0D+o(D)$.
They are usable. Otherwise (12), with rounding,
interpolation and terminal parameter errors at most
$O_M((\ln n)^2)=o(E)$, puts the unrounded point strictly
inside a removed interval at its terminal center.

For $S\le u\le D$ the mass on any $u$ consecutive dates
is $O_M(\Lambda(u/D)^\beta)$ by (11) allowing $O(S)$
for transfer. For $1\le u\le S$ only boundedly many
coarse points contribute by sibling separation, giving
$$
 \ll_M\Lambda^2(S/D)^\beta
 \min\{1,((u+(\ln n)^2)/W)^\beta\}
 \ll_M\Lambda^2(u/D)^\alpha,\qquad \alpha=.53 .
$$
Indeed $.29\beta>\alpha/2$, so even logarithmic losses
fit for fixed $p$. Thus except for the chosen tail and
probability $O_{\epsilon,\mathrm{tail}}(1/\Lambda)+o(1)$,
every interval cover of usable dates costs
$\gg_M D^\alpha/\Lambda^2$ in summed $\alpha$ powers
of lengths. Failure would force loss of at least half
the mass at every jitter, by the two bounds.

The absolute count gap has drift one precisely at
departures from zero. The expected number of such
departures is $O(\sqrt n)$ by the second moment of
the martingale change. By §4 the expected summed
$\alpha$ powers of excursion lengths below $D$ are
$O(\sqrt n D^{\alpha-1/2})$, by summing the tail at
each departure. Excursions of length at least $D$
meet at most two cells containing ties apiece, since
only the ends can meet such cells. Their expected
number is $O(\sqrt{n/D})$, allowing also the initial
partial excursion. In every remaining cell with a tie,
cover usable dates by the short excursions and the
first $\lceil100E\rceil$ dates of each tie run.
The latter cost at most $O(E)$ per run. Including
boundary intersections changes the summed cost by
a bounded factor. Thus beyond the cover exceptions
the expected fraction of cells with ties is
$$
 \ll_M p^{-1/2}+
   \frac{\Lambda^2}{pD^\alpha}
       \big(\sqrt n D^{\alpha-1/2}+E\sqrt n\big).
$$
Take $n$, then $p$, then $\Lambda$ to infinity, then
remove the tail and $\epsilon$. This proves the tie
estimate. No conditional joint law of the two count
paths given the random graphs was used.

## 9. Independent rotations on a final interval of phases

Under §8 the centered remaining durations
$(C_i-2n)/\sqrt{2n}$ and marks have independent
standard normal and $\omega$ limits, retaining also
an independent uniform residue $a\bmod 3^r$ for
$r=o(n)$. Use mean absolute test error over $k$,
with the supremum inside the mean over allowed
relative delays and tests. Tests have modulus at most
one and are constant on a bounded number of affine
cells for each mark vector and retained residue.
Cell choices and values may depend on both.
Here is the proof of this precise form.

At one aligned block use (5) with $R=\lceil n^{.63}\rceil$.
Together with §8 this gives $j+o_{\Pr}(n)$ moves for
each pair through $2j$ aligned steps. Conditional on
the past the vector of signs of parities is a predictable
sign vector $v$ times one fresh fair sign. Its cross
products sum to $o_{\Pr}(n)$ off the diagonal, by the
move estimate. For a fixed vector $\xi$ the product
of successive conditional factors
$\cos(\xi\cdot v/\sqrt{2j})$ tends in probability to
$\exp(-\|\xi\|^2/2)$ by Taylor expansion. Dividing
the phase at each time by its accumulated factors
gives a bounded martingale of mean one, also given
the initial configuration. This gives convergence
of conditional characteristic functions in mean
absolute error. Prefix signs before alignment have
centered sums $o_{\Pr}(\sqrt n)$ by marginal tails.
Inverting to durations as in §5 therefore gives
independent normal limits for $(H_i-2j)/\sqrt{2j}$.
With all pair gaps much larger than $\sqrt n$, the
same conclusion holds at a single phase by the
no-tie comparison, without any shift restriction.

Run a fixed number $q$ of restarts to depth $p$,
$p/n\to\eta=(5/6)^q$. At each step subtract the
deterministic common elapsed mean, rotating shifts
by the corresponding fixed power, and undo that
rotation on the fresh address to read the original
trits. The centered duration changes are
$O_{\Pr}(\sqrt n)$ by marginal tails. Thus the
allowed bounds with fixed factors persist outside
vanishing mass, as does the large separation of
equal shifts. At each depth §8 permits worst choices
for each original $k$, hence history-dependent choices
before the fresh base. To see the stated uniformity
choose nearly maximizing initial delays separately
for each $k$. The martingale argument and marginal
tightness allow coupling on fixed rectangular
partitions of normal space, refining after the limit
(by characteristic function convergence, or a
subsequence on a countable dense set and the
uniform marginal tails). At each step take new
independent normals independent of earlier history.
Sum before rounding. Thus the total durations are
within $o_{\Pr}(\sqrt n)$ of independent rounded normals
of mean and variance $2(n-p)$ for fixed $q$, all
drawn before the last fresh address. The change in
final marks costs $o(1)$ by (2) since $p\asymp_q n$.

The remaining duration is $2p+O_{\Pr}(\sqrt p)$.
Iterate (a) on one row down to a large fixed
depth $D$ or a depth in $[D,2D]$. The total error is
$O(D^{-.025})$. The independent geometric sums at
these cuts have summed variance at most $2p$ and
the last bounded grid has tight times. Send $D$
to infinity after $p$. Only the original grid
duration is needed here.

Bin the independent rotations into intervals of
length $\lceil\eta^{1/4}\sqrt n\rceil$. Uniformizing
within bins costs $O_\ell(\eta^{1/4}/\sqrt{1-\eta})+o(1)$
by unimodality and the maximum atom. Given bins and
the common address, these uniform rotations sample
marks independently. By (b) each bin law approaches
$\omega$ in mean as $n$ then $q$ tend to infinity,
since bin length divided by $\sqrt p$ diverges in
those successive limits. This applies uniformly by
a diagonal subsequence, also with bounded weights
on the trits of that same address. Use bin centers
for normalized dates, at cost $O(\eta^{1/4})$ plus
$O_{\Pr}(\sqrt\eta)$ in displacement. First test
fixed rectangles and finitely many mark vectors with
arbitrary weights on the retained trits. The independent
normals are drawn before the address, so boundary
errors are controlled by their continuous marginals.
For general tests restrict to a large cube and subdivide
into finitely many cells of side $\epsilon$. A nonconstant
affine face meets cells of total normal mass
$O_\ell(\epsilon)$ by projection. This works separately
for each trit value by the rectangle comparison with
arbitrary weights. Constant tests need no boundary
estimate. Send $\epsilon$ to zero and use tightness.
This proves the assertion of this section.

## 10. Choosing groups before revealing trits

We prove (c). Use absolute dates, subtracting the
original delays in the tests. Choose $M\ge d^{.496}$
with
$$
  1+k+\max_{i\ne j}v_3(b_i-b_j)+h^2=o(M),\qquad
                           M=o(\sqrt d).
$$
Use deterministic cuts $n\mapsto n-j(n)$ down to the
first depth $m\le M$, so $m\ge .8M$ eventually.
At each ordinary cut draw the actual joint durations
for the current times and shifts on an independent
base, add them to the times, and use a fresh base
for continuation. Retain $A$ on that last base only.
By (a) the summed error for fixed list size is
$O_\ell(m^{-.025})$ on admissible configurations.
Indeed substitute the comparisons backwards, charging
the first inadmissible history by its mass. The low
trits fit the retained precision throughout. No
decision in the simulation uses their realized value.

Clip each duration individually at $t(n)$. Its law
differs from the sum of $j(n)$ geometric gaps by
$O(\exp(-c n^{.32}))$, by marginal fair comparison
and the binomial tail. All rows have the same clipped
marginal independent of history, of variance $O(n)$.
Thus every time difference is a martingale between
the replacements described below, with total remaining
conditional variance $O(n)$ at depth $n$, even if
continued on inadmissible configurations.

For $\beta=.95,.90,\ldots,.55$ in turn take the band
$$
              d^{\beta-.005}\le n\le d^{\beta+.005}.
$$
In each band we will replace a selected group by
a fixed number of copies, with spread at most $p^{.52}$
at the depth $p$ of replacement, outside vanishing
probability. This gives spread at most $n^{.60}$
throughout intervening stretches, including each next
band, off negligible mass. Indeed the change from
starting depth $n_0$ is $O_{\Pr}(\sqrt{n_0})$ uniformly
by the martingale maximum inequality. Use
$.945\cdot .60>.56$, then
$.60(\beta-.055)>.52(\beta+.005)$ for $\beta\ge.60$
in the list, and $.60\cdot .496>.52\cdot .555$.
All list sizes here are fixed before the depth limit.

For fixed $0<\delta<K$ a time difference $X$ has
bounded expected visit count in a stretch to
$$
                        \delta\le |X|/\sqrt n\le K .           \tag{13}
$$
At a visit freeze the sign. Stop the signed change on
a drop by $\delta\sqrt n/2$ or at the end. It has
mean zero and variance at most $Cn$. The one-sided
second moment inequality gives drop probability at
most $C/(C+\delta^2/4)$. On no drop the normalized
gap stays above $K$ from a fixed number of cuts later
by geometric decrease. Retest at the first eligible
visit after that many cuts. The geometric tail for
the number of attempts proves the bound.

For any fixed $q$, average over the growing number
of cut indices in the middle half of a band in log
depth. Choose a deterministic index such that at it
and the next $q$ indices all pair gaps avoid (13)
for $\delta=1/J,K=J$ with probability tending to
one, taking $J$ to infinity sufficiently slowly.
Small gaps define groups by the triangle inequality.
These groups persist through the $q$ cuts off
vanishing probability. A switch would cost a change
much larger than $\sqrt n$ for comparable depths.

Fix a designated row, represent its group by that
row and each other group by one fixed member. At
the chosen depth $n$ the representative gaps are
large compared with $\sqrt n$. Apply the separated
case of §9 for these representatives over the $q$
cuts to depth $p$. The normal coupling is made
before imposing future success events. At each cut
the probability of a bad configuration is charged
unconditionally. Marginalizing the other rows gives
exactly the representative experiment. At $p$ replace
all times in a group by
$$
                     c_{\rm rep}+N_{\rm group},               \tag{14}
$$
using the representative time at $n$ and independent
rounded normals of mean and variance $2(n-p)$. For
fixed $q$ the changes are $o_{\Pr}(\sqrt p)$ by the
coupling and small final gaps within groups. With
the fresh common base (2) leaves all outputs unchanged
except for $o(1)$ mass. Choose $q\to\infty$ sufficiently
slowly so the error still vanishes, both cuts stay in
the band, $p/n\to0$ and $n/p\le p^{.01}$.

Now conditional on the history through $n$ and the
fresh base at $p$, the designated group's outputs
are randomized independently of the others. Replicate
only this group with $B$ independent draws of its
rotation, sharing that base. Within the resulting
list the spread is $O_{\Pr,B}(\sqrt n)$, giving the
claimed bound $p^{.52}$. Initially shifts are distinct.
Repeated shifts between copies have gaps much larger
than $\sqrt p$ in probability by $p/n\to0$ and the
normal density. Such gaps stay large through the
next stretch by the same maximum estimate. Hence
no group being copied contains duplicate shifts
except on negligible mass. All distinct shifts remain
among the original ones.

## 11. Passing back from copies

On any branch recording only the finitely many group,
representative and copy choices, the law of each
absolute time at $m$ is dominated up to $o(1)$ mass by
$$
                        \nu_d * \lambda,                       \tag{15}
$$
where $\nu_d$ is the sum law of $j(d)$ geometric
gaps and $\lambda$ is a positive measure of bounded
mass. Use subprobabilities. The first ordinary cut
gives this domination by its fixed marginal. Each
ordinary cut convolves with another fixed marginal.
Restricting to histories only decreases a measure.
In (14) use the representative's bound, then convolve
with its independent draw. Add bounds when combining
finitely many choices. All cut locations are deterministic
for the distribution entering a branch. This estimate
holds after averaging histories, including histories
retained as arguments in a test. It need not hold
given a prescribed earlier time.

At $m$ take the first time as common phase. Relative
delays satisfy §8 with high probability. For duplicate
shifts choose a diverging lower separation factor
sufficiently slowly. Take the nonnegative supremum
error of §9 as a function of the phase. It tends to
zero on average on every interval of length
$R=\lfloor\sqrt{m\sqrt d}\rfloor$, since $R/m\to\infty$.
Convolution with an independent uniform interval of
that length changes $\nu_d$ by $O(R/\sqrt d)=o(1)$
in total variation by unimodality and its maximum atom.
Smooth the majorant in (15) this way. The supremum
error has vanishing integral on each branch, even
for history-dependent tests. Fixed times only translate
the affine cells. Consequently at the bottom the
specified tests can use independent standard normals
for centered remaining durations divided by $\sqrt{2m}$,
independent uniform retained trits and independent
$\omega$ marks.

Reduce marks to any fixed finite partition, retaining
a remainder class. We propagate two assertions back
one band at a time, each with vanishing error in
expectation over histories.

* A centered function of the designated mark under
  $\omega$ has vanishing expectation against any
  bounded test of the other marks and all dates,
  including the designated date, constant on cells
  of boundedly many affine comparisons once marks
  are fixed. Both factors have modulus at most one.
* A slab of half-width $h$ with coefficient of
  modulus at least one at the designated date has
  vanishing probability. All other coefficients
  are unrestricted.

Choices may depend on history and retained trits.
These assertions hold at $m$ by the preceding limit,
using $O(h/\sqrt m)$ for the normal slab. Fixed
multiples of $h$ are allowed.

At a replacement write $z$ for designated-group
outputs and $y$ for outside outputs. For either test
$F$ above, including the negative of the first,
conditional independence given history and base gives
$$
 \mathbb E F(z,y)\le\mathbb E\sup_y
                   B^{-1}\sum_{r=1}^B F(z^r,y).               \tag{16}
$$
The same $y$ serves every copy, ranging over all real
dates and allowed labels. This supremum is constant on
a finite affine partition for fixed $B$. For a given
choice of labels and signs eliminate outside dates
one by one by comparing all lower bounds with all upper
bounds, keeping strictness if either bound is strict.
Then maximize over feasible sign patterns. This
preserves a complexity bound independent of the depth.

Apply the first assertion on the replicated list
to replace its $B$ designated marks by independent
$\omega$ draws, keeping the actual dates and all other
labels in the expectation. Indeed expand the change
one designated mark at a time in centered indicators
times tests of the remaining data. The finite partition
property survives averaging fixed labels. Once those
other data are fixed, the possible coefficient vectors
of the independent centered factors in (16) number
at most $O((1+B)^L)$ for fixed $L$. The $O(B)$ affine
comparisons cut the fixed-dimensional outside date
space into polynomially many cells including faces.
For a face choose independent defining equations,
then count full-dimensional regions on their intersection
by inserting hyperplanes one at a time. Each insertion
adds at most the number of regions on the inserted
hyperplane, giving the polynomial bound by induction.
Include finitely many outside labels. The coefficients
omit the designated marks. The bounded independent
sum tail and a union bound give an expected maximum
$O(\sqrt{\ln(2+B)/B})$.

For a slab, successes on two copies at the same $y$
give a slab of double width for their difference,
with designated coefficient still of modulus at
least one on the first copy. By the second assertion
and a finite union this costs $o(1)$ at fixed $B$.
Otherwise the supremum in (16) is at most $1/B$.
In both arguments take the depth limit first, then
send $B$ to infinity. The induction has nine bands,
and each step allows every fixed list size and
complexity. Ordinary cuts between replacements
preserve the tests by keeping the absolute output
and reading trits only at the end.

Finally telescope each finite mark pattern against
its product probability, multiplying by the chosen
date indicator and an arbitrary sign depending on
$A$. This gives summed absolute error over trits
for each pattern. Use marginal tightness from §1
to restore all marks. For a unit normal choose a
coordinate of modulus at least $1/\sqrt\ell$ and
rescale the slab by $\sqrt\ell$. Partition trit
values by that choice, bounding by the sum of the
$\ell$ designated estimates. The choices may approach
the supremum separately at each trit value since
there are finitely many at each depth. This proves (c).
