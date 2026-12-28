---
name: theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/_proof
desc: |
  Reverse the finite word and use the least positive lift.
  Repeated trit residues recover a bounded rational path.
  At a cycle's odd frequency, a shrinking interval isolates
  the phases with integral exponents.
tags: []
sources: []
created: 2026-12-26T23:18:03Z
updated: 2026-12-26T23:18:03Z
---

# theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/_proof

***

For [[theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/_index|L15667]]
we use the reciprocal bound for an unbounded orbit from
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]].
We need only its elementary estimate. Write $e(t)=\exp(2\pi i t)$.

## 1. The least lift selects the first period of starts

For a positive integer $x$ put $z_i=T^i x$, $d_i=z_i\bmod2$,
$K_N=\sum_{i=0}^{N-1}d_i$, and
$$
 t_N=3^{K_N}2^{-N},\qquad
 q_N(x)=\frac{x t_N}{z_N}
       =\prod_{\substack{0\le i<N\\d_i=1}}\frac{3z_i}{3z_i+1}.
$$
Reverse the departure bits by taking $b_i=d_{N-i}$ for $1\le i\le N$.
Then $J_N=K_N$, and iterating the affine steps gives
$$
       z_N=t_N x+Y_N,\qquad
       Y_N=\sum_{1\le i\le N,\ b_i=1}3^{J_i-1}2^{-i}.           \tag{1}
$$
Each binary word of length $N$ occurs once as $1\le x\le2^N$.
Indeed two starts with that word differ by a multiple of $2^N$
by (1), and the counts of starts and words agree.

For such an $x$, the integer $x-2^N$ has the same word. At
step $i<N$ the two values still differ by a multiple of
$2^{N-i}$, by induction. The shortcut preserves the nonpositive
integers and the final difference is $3^{K_N}$. Thus
$1\le z_N\le3^{K_N}$. By (1) it is the representative
$A_N$ of $Y_N$ modulo $3^{J_N}$, including $A_N=1$
when $J_N=0$.

The tilted mass of this word is $(5/2)^N9^{K_N}/10^N=t_N^2$.
Consequently for each residue class $C$ the two finite sums are
$$
 \begin{aligned}
 R_N(C)&=\sum_{x=1}^{2^N}\frac{q_N(x)^2}{x^2}[z_N\in C],\\
 R_N^{r,I}(C)&=\sum_{x=1}^{2^N}
     \frac{3^{2(K_N-rN)}}{z_N^2}
                 [x3^{K_N-rN}\in I][z_N\in C].
 \end{aligned}                                                \tag{2}
$$
The second identity uses $a=3^r/2$ and
$(A_N-Y_N)/a^N=x3^{K_N-rN}$. The respective summands
are bounded by $x^{-2}$ and $(\sup I)^2 x^{-2}$, even
if we drop the cylinder restriction. Use zero summands for
$x>2^N$ when taking limits.

The product $q_N$ decreases to a limit $q(x)$. A positive
orbit either repeats and enters a cycle or has distinct
states and tends to infinity. In the first case $q(x)=0$
since every cycle has an odd departure. In the second case
L14150 gives $\sum_{i\ge0}1/z_i<200$, so
$-\ln q_N\le\sum_i1/(3z_i)$ and $q(x)>0$. In particular
the unrestricted mass of $R_N$ tends to
$\sum_{x\text{ escaping}} q(x)^2/x^2$. Without escape,
$R_N(C)\to0$ for every $C$.

## 2. A long stretch with few residues forces repeated parities

Fix an escaping $x$. At all sufficiently late times $3\nmid z_i$.
Indeed the first odd step produces a unit modulo three and
both branches preserve units. Let $D$ be any positive integer,
$k=3D+5$, and $L=\operatorname{lcm}(1,\ldots,D)$.
Consider the integer interval
$$
                   [m-D,m+L+D+1].                             \tag{3}
$$
If all sites there are units and at most $D$ residues modulo
$3^k$ occur, then $d_m=d_{m+L}$.

To prove this, for each $m-D\le i\le m+L+1$ choose
$i\le r<s\le i+D$ with $z_r\equiv z_s\bmod 3^k$.
For this paragraph $r$ denotes a date. Put $l=s-r$,
and write the two affine identities as
$$
    2^l z_s=3^h z_r+B,\qquad
    2^{r-i} z_r=3^u z_i+B'.
$$
The counts $h,u$ are the respective numbers of ones.
For any segment of length $j$ its integer offset lies
between zero and $3^j-2^j$ by replacing every bit by one
in the offset formula. If $h=0$ we would have
$3^k\mid 2^l-1$ by the unit condition, impossible for
$l\le D$. Thus $A=2^l-3^h$ is nonzero and prime to six.
It follows that $z_r\equiv B/A\bmod 3^k$, and
$$
 v_i=\frac{2^{r-i}B-B'A}{3^u A}
                \equiv z_i\pmod {3^{k-D}}.                   \tag{4}
$$
Indeed division by $3^u$ costs at most $D$ trits,
and the numerator is divisible by $3^u$. The reduced
denominator is prime to six. Both the absolute numerator
and the denominator are at most $H=2\cdot3^D$, since
$r-i+l\le D$.

Any two of these rationals attached to the same residue
are equal. Their cross difference is divisible by $3^{k-D}$
and bounded by $2H^2$. Likewise
$$
                   2v_{i+1}=3^{d_i}v_i+d_i
$$
whenever both indices are present, since after clearing
denominators the discrepancy is bounded by $6H^2<3^{k-D}$.
Reducing modulo two forces $d_i$ to be the parity of the
numerator of $v_i$ in lowest terms. Hence at most $D$
rational states follow a deterministic rule. Some state
repeats from $m-D$ through $m$, so the states from $m$
on are periodic within the available interval with period
at most $D$. This proves the parity assertion.

## 3. A change detectable on the prescribed arc

Fix $0<\delta<1/2$. Write $W=\sum_{x\ge1}x^{-2}$ and,
for our escaping start, $w=q(x)^2/x^2>0$. The first sum
in (2) has total mass at most $W$ at every time and
puts at least $w$ on the residue of $z_i$ at time $i$
once $x\le2^i$. Use
$$
 D=2+\left\lceil\frac{2W}{\delta w}\right\rceil,\qquad
 k=3D+5,\qquad L=\operatorname{lcm}(1,\ldots,D),\qquad
 \eta=\frac{\delta w}{2(L+2D+1)}.
$$
The trit precision is now fixed. For $t\in[-1/2,1/2]$
let $K(t)=(1-|t|/\delta)_+$. Its Fourier coefficients are
$$
 \kappa_0=\delta,\qquad
 \kappa_j=\delta\left(\frac{\sin(\pi\delta j)}{\pi\delta j}\right)^2
                 \quad(j\ne0).
$$
Indeed $K$ is the periodic convolution of the indicator
of $[-\delta/2,\delta/2]$ with itself divided by $\delta$.
The coefficients are nonnegative and sum to $K(0)=1$
by absolute convergence. Extend $R_i$ by zero for $i<0$
and let $\widetilde R_i=\sum_j\kappa_jR_{i+j}$.

Suppose throughout (3) each adjacent change of
$\widetilde R_i(C)$ for every tested $C$ is less than
$\eta$ in absolute value. At each late date the smoothed
mass at the observed residue is at least $\delta w$.
Moving all these observations to the left endpoint costs
at most $(L+2D+1)\eta$ for each tested residue. Thus every
tested residue seen there has mass at least $\delta w/2$
at that endpoint. The total bound $W$ allows at most
$D$ residues, counting also the two omitted ones.
Section 2 then gives $d_m=d_{m+L}$.

There is a mismatch at some $m$ between $11n/10$ and
$19n/10$ for every sufficiently large $n$. Otherwise
for $i=\lceil11n/10\rceil$ the two starts $z_i,z_{i+L}$
would agree in their first $B\ge4n/5-O(1)$ parities.
Their nonzero difference is divisible by $2^B$ by (1),
while $z_j+1\le(3/2)^j(x+1)$ gives
$$
 B\le(i+L)\log_2(3/2)+\log_2(x+1).
$$
This is impossible since $11\log_2(3/2)<8$.

Consequently at some $t$ at distance at least $n/20$
from the ends of $[n,2n)$ and some tested $C$,
$$
 \left|\sum_{j\in\mathbb Z}\kappa_j\Delta R_{t+j}(C)\right|
       \ge\eta,\qquad \Delta R_i=R_{i+1}-R_i .
$$
For every finite integer interval $J$ containing that
block, restriction to $t+j\in J$ costs at most
$2W\sum_{|j|\ge n/20}\kappa_j=o(1)$. The restricted
sum is the Fourier coefficient at $t$ of
$K(u)\sum_{i\in J}\Delta R_i(C)e(iu)$, since $\kappa$
is even. By Parseval the sum of the squared coefficients
over all $t$ and tested $C$ is at most $E_{k,\delta}(R,J)$.
This gives a lower bound $\eta^2/4$ on the block. On
$[0,n)$ take all sufficiently late disjoint dyadic blocks
contained in it. Their selected dates are distinct, giving
the lower bound of order $\ln n$.

In addition, the restricted sum on each late block forces
some $|\Delta R_i(C)|\ge\eta/2$ there by positivity and
unit sum of the kernel. There are only finitely many
tested residues at this $k$. Thus escape contradicts
decay of the differences on every fixed tested residue.

## 4. The interval test at a cycle frequency

If a positive cycle of period $p$ has $h$ odd departures,
the product of the $p$ factors in Section 1 is $3^h/2^p<1$.
Write $r=h/p$. On an extra cycle of minimum $m\ge3$ every
factor is at least $3m/(3m+1)$, giving
$$
        \frac{\sqrt3}{2}<\frac9{10}\le\frac{3m}{3m+1}
                   \le a=\frac{3^r}{2}<1 .
$$
Thus $1/2<r<\log_3 2$. At fixed $r$ this bounds the
minimum, so only finitely many such cycles exist. The
denominator $Q$ of $r$ in lowest terms is at least five,
since $\log_3 2<2/3$.

Now fix any rational $r$ in that range. For an escaping
$x$, the interval argument $x3^{K_N-rN}=q_N(x)z_N/a^N$
tends to infinity. For a start entering a cycle of odd
frequency different from $r$, the argument tends to zero
or infinity since $K_N$ differs by a bounded amount from
$N$ times that frequency. In each case the contribution
to the second sum in (2) eventually vanishes.
If no cycle has frequency $r$, summability in (2)
gives $R_N^{r,I}(C)\to0$. For each fixed $k,I$, Parseval
on the whole circle then bounds the block energy on any
arc by $o(n)$.

Otherwise take a common period $P$ of the cycles of
frequency $r$, so $Q\mid P$. For each start entering
one of these cycles both $z_N$ and $K_N-rN$ are eventually
constant on each progression $N\equiv j\bmod P$. By (2),
for each fixed $C,I$,
$$
                  R_N^{r,I}(C)=G_{N\bmod P}(I)+o(1),           \tag{5}
$$
where the nonnegative phase values sum the limiting terms
from those starts alone.

Choose a site $y$ on one such cycle and a fixed depth $k$
at which its class $C$ avoids 1 and 2. Take
$I_\epsilon=(y-\epsilon,y+\epsilon)$ with rational
$0<\epsilon<1$. At phase zero $x=y$ contributes $1/y^2$
for every such interval. In a phase $j$ with $Q\nmid j$,
the exponent $K_N-rN$ is a nonintegral rational. A power
of three with such an exponent is irrational by unique
factorization. Thus $x3^{K_N-rN}\ne y$ and this term
vanishes as $\epsilon\downarrow0$. The common majorant
$(y+1)^2/x^2$ justifies passing to the limit for all phases.
On every phase divisible by $Q$ the factor $e(j/Q)$ is one.
It follows that for some fixed rational $\epsilon$,
$$
          \frac1P\sum_{j=0}^{P-1}G_j(I_\epsilon)e(j/Q)\ne0 .
$$
The same average of the periodic first differences
has the additional nonzero factor $e(-1/Q)-1$.

By (5), the polynomial of first differences over $[n,2n)$
at $1/Q$ therefore has modulus $\gg n$ for all large $n$.
Its derivative on the circle is $O(n^2)$ by the uniform
bound from (2). Since $1/Q\le1/5$, the modulus remains
$\gg n$ on an interval of length $\gg1/n$ within
$[-1/4,1/4]$. This proves the linear energy lower bound
using even this one class. The upper bound $O(n)$ follows
from Parseval and (2). The same nonzero average precludes
vanishing adjacent differences for this class.

Finally the absence of escape and of extra cycles is
equivalent to every positive start reaching one, by the
orbit dichotomy in Section 1. This proves the two tests
together.
