---
name: theory/g0_cycles/L16006_cycle_ceiling/_proof
desc: |
  Partition a lap by adding a variable lookahead to the
  date. Count positive remainders by parity prefixes and
  sorted suffix weights. Two barriers on tilted words give
  the summable factor at the entropy exponent.
tags: []
sources: []
created: 2026-12-27T06:34:23Z
updated: 2026-12-27T06:34:23Z
---

# theory/g0_cycles/L16006_cycle_ceiling/_proof

***

We prove the [statement](_index.md) by elementary counting
and the [integer checks](evidence/_index.md). Part (a) is
independent of the larger calculation. Work on any finite
family of the indicated cycles, then take suprema. A
deterministic map has disjoint cycles, so each starting
integer contributes at most once.

## Lap identities

Every cycle has an odd site since halving alone decreases.
All its sites are units modulo three since an odd departure
produces a unit and halving preserves units. Multiplying
successive ratios around a lap gives
$$
 2^S=3^p\prod_{x\in C,\ x\ {\rm odd}}(1+1/(3x)),
 \qquad \eta_C=\sum_{x\in C,\ x\ {\rm odd}}c(x)>0.
$$
For $0<s\le1$ the $s$-power of this sum is at most the
sum of the $s$-powers, by normalizing to total one.

Write $J_t(x)$ for the number of odd departures through
$t$ steps. Each parity word of length $t$ specifies exactly
one class modulo $2^t$, and
$$
 T^t(b+2^t u)=T^t(b)+3^{J_t(b)}u
 \quad(0\le b<2^t,\ u\ge0\text{ integral}).
 \tag{1}
$$
Allow zero for this identity. Starting at $t=0$, the two
lifts have opposite next bits because the slope is odd.
Writing $u$ as twice an integer plus the lift bit and
taking one more step proves (1) inductively.

Let $x_i$ be the periodically extended sites, and call a
date odd when $x_i$ is odd. Suppose the floor is $F=N=9\cdot2^{15}$
or $F=M=9\cdot2^{30}$, so all $x_i\ge F$. Put $n_i=\lfloor\lg(x_i/9)\rfloor$,
and choose $d_i=d$ by
$$
 b_d2^{n_i}\le x_i<(b_d+u_d)2^{n_i},\qquad
 (b_0,u_0)=(9,3),\quad (b_1,u_1)=(12,6).
$$
The date $i+n_i$ stays fixed on an even step and advances
by $1+d_i$ on an odd step. Indeed the odd image reaches
$18\cdot2^{n_i}$ precisely when $x_i\ge12\cdot2^{n_i}$,
and stays below $36\cdot2^{n_i}$. Over one lap the total
advance is $S$. The half-open intervals between successive
dates therefore partition the lap modulo $S$. For any
periodic weights $a_i$ and integer shift $k$,
$$
 \sum_{i\ {\rm odd}}
 (a_{i+n_i-k}+d_i a_{i+n_i+1-k})=\sum_i a_i .
 \tag{2}
$$

With $a_i=x_i^{-s}$ and $Z=\sum_{i\ {\rm odd}}a_i$,
telescoping $a_{i+1}-a_i$ gives
$$
 \sum_i a_i\le K_s Z,\qquad
 K_s=1+\frac{1-(2/(3+1/F))^s}{2^s-1}.
$$
Indeed an even step multiplies the weight by $2^s$ and
an odd one retains at least the fraction $(2/(3+1/F))^s$.
At each odd date write $n=n_i$, $d=d_i$,
$r_t=x_i/x_{i+t}$, and $R_t=2^t/3^{J_t(x_i)}$. Then
$$
 \frac{2^t}{(3+1/F)^{J_t(x_i)}}\le r_t\le\min(R_t,x_i/F),
 \qquad r_t\ge R_t(1+1/(3F))^{-t}.
 \tag{3}
$$

Choose $A>0$, positive coefficients $W_k$ on finitely
many shifts $0\le k\le\min_i n_i$, and numbers
$\lambda_k\ge(A/W_k)^{1-s}$. Suppose
$A-K_s\sum_kW_k\lambda_k\ge q>0$. With $[z]_+=\max(z,0)$,
$$
 qZ\le\sum_{i\ {\rm odd}}a_i U_i,\qquad
 U_i=\left[A-\sum_k W_k(r_{n-k}+d r_{n+1-k})\right]_+ .
 \tag{4}
$$
Indeed subtract (2) weighted by $W_k\lambda_k$ from
$AZ$, then take positive parts at each start. For each
ratio $r$ the amount subtracted in units of $a_i$ is
$W_k\lambda_k r^s\ge\min(A,W_k r)$, by splitting at
$r=A/W_k$. Any term reaching $A$ kills the positive
part. This proves (4) over whole laps.

As $c(x)\le1/(3x\ln2)$, for $\beta\ge2^{1-s}$ this gives
$$
 \sum_{i\ {\rm odd}}c(x_i)^s\le
 \frac{10^6}{2079441q}\sum_n\beta^{n+6}
 \sum_{i\ {\rm odd},\ n_i=n}\frac{U_i}{x_i}.
 \tag{5}
$$
Apply (4) first, then use
$(3x_i\ln2)^{1-s}\le\beta^{n+6}$ since
$3\cdot18\ln2<64$, and $\ln2>0.693147$.

For both certificates $A/W_0<9$. If $U_i>0$, (3)
requires $2^n<9(3+1/F)^{J_n}$. Bounding the indicator
by the $t$-power of the right side divided by $2^{nt}$
and summing over all words gives, for any $t>0$,
$$
 \sum_{i\ {\rm odd},\ n_i=n}U_i/x_i
 \le \frac{6A}{9}\,9^t
 \left(\frac{1+(3+1/F)^t}{2^{1+t}}\right)^n .
 \tag{6}
$$
Each word has nine representatives in the octave by (1),
exactly six of them units, each at least $9\cdot2^n$.

## Short certificate for (a)

Use $F=N$, $s=\beta=1$, $A=45$, and only $W_0=12$
with $\lambda_0=1$. We may take $q=28.99$ since
$K_1<4/3+1/N$. For $15\le n\le400$ and $J_n=j$ put
$z_{nj}=1000\cdot2^n/(1001\cdot3^j)$.
Since $(1+1/(3N))^{401}<1001/1000$, (3) gives
$r_n\ge z_{nj}$. An extra even or odd departure gives
$r_{n+1}\ge2z_{nj}$ or $r_{n+1}\ge2z_{nj}/3$, respectively.

For $d=0$, in the three successive blocks of length $2^n$
only two representatives of a word are units. Their
reciprocal sum is at most $2^{-n}(1/9+1/10)$. For $d=1$
use the extended word and blocks of length $2^{n+1}$,
giving $2^{-n}(1/12+1/14)$. The first parity bit is one.
Thus the inner sum in (5) is bounded by
$$
 \frac{2^{-n}}{1260}\sum_{j=1}^n\binom{n-1}{j-1}
 \left(266[45-12z_{nj}]_+
 +195[45-36z_{nj}]_++195[45-20z_{nj}]_+\right).
$$
For $n\ge401$ use (6) with $t=1/2$, giving
$90(0.966)^n$ since $\sqrt{3+1/N}<1.732052$
and $\sqrt2>1.414213$. Include the factor in (5),
round each finite octave and the geometric tail upward
in units of $10^{-12}$, and sum. The program gives
$961919560568+41533303=961961093871$ units.

Every odd start from 3 through $N-1$ drops strictly
below itself within 1000 steps by direct iteration.
Evens decrease immediately, so strong induction proves
the stated descent to one. All extra cycles therefore
qualify for the bound, and $0<S-p\theta<1$ forces the
ceiling.

## Larger descent range and periods

For (b) prove convergence below $M$ by strong induction.
The program checks a strict drop directly for odd starts
from 3 to $2^{16}-1$. For an odd $x\ge2^{16}$ use either
smaller positive odd predecessor when integral,
$$
 (2x-1)/3\longmapsto x,\qquad
 (8x-5)/9\longmapsto(4x-1)/3\longmapsto2x\longmapsto x .
$$
The remaining classes modulo nine are $0,1,3,6,7$.
For $1\le t\le36$, $0\le j\le t$, the program checks
$$
 3^j<2^t\ \Longrightarrow\
 (3\cdot2^{16}+1)^j<2^t(2^{16})^j.
$$
Thus if $j=J_t(x)$ satisfies the left inequality, there
must be a drop by $t$. Otherwise all sites have stayed
at least $2^{16}$ and multiplying step ratios gives a
strict drop at $t$. Equality of $3^j$ and $2^t$ is
impossible for positive $t$.

To verify coverage of the remaining starts, take
$k=21$, $B=2^{15}$, and $U=M/2^k=4608$.
Lift one bit at a time as in (1), retaining just prefixes
with $3^{J_t}>2^t$ at every positive date through $k$.
This gives 46611 triples $(a,b,v)=(3^{J_k(b)},b,T^k b)$.
For $x=b+2^k u$, $0\le u<U$, put
$$
 f=va^{-1}\bmod B,\quad y=(v-af)/B,\quad
 m=u+f,\quad l=b-2^k f.
$$
Then $x=l+2^k m$ and $T^k x=By+am$. Write $am=Bq+z$
with $0\le z<B$. Tabulate $r=3^{J_{15}(z)}$ and
$w=T^{15}z$ with the flag that $a3^{J_t(z)}>2^{k+t}$
for every $1\le t\le15$. Formula (1) gives
$T^{36}x=w+r(q+y)$ and proves the flag tests exactly
the remaining prefixes.

For fixed $a$ tabulate flagged $0\le m<B+U$ in each
bucket $l\bmod9$ where $l+2^km$ has an allowed residue.
For each triple select exactly $f\le m<f+U$ in its
bucket by binary search. This is the original interval
in $u$ translated bijectively, even for negative $l$ or
$y$. Of 41224502 selected rows, 41224231 have
$x\ge2^{16}$. For each of these the program verifies a
value below $x$ at date 36 or after further blocks of
14 steps evaluated by (1). Exhausting 128 further blocks
would fail verification. This completes the induction.
The minimum of a cycle is odd, so an extra cycle has
minimum strictly above the even endpoint $M$.

The lap identity gives
$$
 \frac{176251}{111202}<\theta<\frac Sp
 <\frac{\ln3+1/(3M)}{\ln2}<\frac{125743}{79335}.
$$
The outer inequalities use the rational logarithm
enclosures below. Since $125743\cdot111202-176251\cdot79335=1$,
the columns $(176251,111202)$ and $(125743,79335)$
express $(S,p)$ with integral coefficients. Both are
positive by the strict inequalities. Adding the columns
gives the claimed lower bounds even if $S,p$ share a divisor.

## One count for the two powers in (b)

Take $F=M$, $A=4760$, and the following shifts.

| $k$ | 0 | 8 | 16 | 24 | 30 |
|---|---:|---:|---:|---:|---:|
| $W_k$ | 780 | 108 | 108 | 132 | 192 |
| $10^5\lambda_k$ at $51/52$ | 103540 | 107553 | 107553 | 107138 | 106369 |

For $s=1$ take $\lambda_k=1$, $\beta=1$, $q=2999$.
For $s=51/52$ take $\beta=1013419/10^6$, $q=2907$.
In the first case $K_s<4/3+1/M$. In the second,
$2^s>1.97351$ and $(2/(3+1/M))^s>0.67188$ give
$K_s<1.3371$. Raising to power 52 and comparing integers
verifies these estimates, $\beta\ge2^{1-s}$ and
$\lambda_k\ge(A/W_k)^{1-s}$. Substituting gives
$A-K_s\sum W_k\lambda_k>q$ in each case. Thus (5) uses
the same $U_i$ for both exponents.

For $30\le n\le600$ we construct an integer $D_n$ with
$$
 \sum_{i\ {\rm odd},\ n_i=n}U_i/x_i
 \le D_n/(10^{10}2^n).
 \tag{7}
$$
Use $L=40000000$. Since $(1+1/(3M))^{601}<1+1/L$,
every $r_t$ used in this range is at least $LR_t/(L+1)$
by (3). Rounding each subtracted amount down can only
increase the positive remainder.

### Prefix counts

Fix $d$, put $H=7$, $e=n-H$, and first take $n\le124$.
For an upper bound $B2^n$ on the initial site, count
length-$e$ prefixes by their running number $j$ of ones
and accumulated integer cost $v$. Begin with a single
$(0,0)$. At dates $t=0,\ldots,e$, require
$$
 9L\,2^t\le B(L+1)3^j2^{n-30}
$$
by $LR_t/(L+1)\le x_i/M$. Add to $v$ the amount
$$
 \left\lfloor
 \frac{(W_{n-t}+dW_{n-t+1})L\,2^t}{(L+1)3^j}
 \right\rfloor,
$$
setting missing coefficients to zero. Drop costs at least
$A$. If $t<e$, append each possible next bit, forcing
the first bit to be one, increment $j$ by that bit, and
add multiplicities. This counts all terms at positive
shifts, including the last possible one at $n-7$.

For $30\le n<39$ use $B=b_d+u_d i/8$ successively
for $i=1,\ldots,8$. Take differences of final counts
from the preceding table, starting with an empty table.
The sets of passing prefixes are nested and costs do
not depend on the threshold. A prefix first counted
at $i$ needs $x\ge(b_d+u_d a/8)2^n$ with $a=i-1$,
by failure at the preceding threshold or the interval
itself. For $39\le n\le124$ use only $B=b_d+u_d$,
$a=0$. For $125\le n\le600$ omit the prefix test and
all positive-shift costs, using $a=v=0$ and multiplicity
$\binom{e-1}{j-1}$ for $1\le j\le e$.

### Suffix weights

One prefix fixes a residue $z$ in $[0,2^e)$ by (1).
Put $m=2^{H+d}$. Its possible positions are
$$
 x=b_d2^n+z+l2^e,\qquad 0\le l<3m.
$$
Exclude one class $l=b\bmod3$ by the unit condition.
Also exclude $8l<3ma$ since $3ma/8$ is integral and
$z<2^e$. The suffix of length $H+d$ corresponds
bijectively to $l\bmod m$ by the odd slope in (1).
For $0\le r<m$ put
$$
 P_b(r)=\sum_{\substack{l=r,r+m,r+2m\\l\not\equiv b\bmod3,\ 8l\ge3ma}}
 \left\lceil\frac{10^{10}2^H}{b_d2^H+l}\right\rceil .
$$
Dropping $z$ and rounding up bounds the sum of
$10^{10}2^n/x$ for these positions. Let $G(k)$ be the
maximum over the three choices of $b$ of the sum of the
$k$ largest $P_b(r)$, with $G(0)=0$.

If the first $H$ suffix bits have $j'$ ones and the last
extra bit is $w$ (use only $w=0$ when $d=0$), the two
ratios at shift zero give the combined lower cost
$$
 f=3^{H-j'}(3^d+2d\,3^{1-w}),\qquad
 v'=\left\lfloor\frac{fW_0 L\,2^n}{(L+1)3^{j+H+d}}\right\rfloor .
$$
Order types $(j',w)$ by increasing $f$, each occupying
$\binom H{j'}$ ranks. For ranks $k+1,\ldots,k'$ in a
type, add $(G(k')-G(k))[A-v-v']_+$ times the prefix
multiplicity to $D_n$. Sum over types, prefix groups,
and both $d$. The rewards are nonnegative and decreasing
weakly. Writing each as the sum of its successive drops
to zero shows that only cumulative weights matter. Each
cumulative weight through rank $k$ is at most $G(k)$,
even if its maximizing class depends on $k$. This proves
(7) without assuming a random suffix order.

### Arithmetic and tail

Through $n=124$ the program encodes the counts by cost
as digits in radix $X=2^{178}$. Adding cost $u$ shifts
by $u$ digits. Reduction modulo $X^A$ keeps costs below
$A$. There are at most $2^{n-H-1}$ prefixes per $d$,
each with total suffix weight below $2^{40}$ by direct
check. Thus no addition or weight multiplication causes
a carry, and the nested differences need no borrow.
Since $A2^{40}<2^{54}$, both the mass and first moment
after truncation are below $X-1$. For final weighted
digits $c_v$ the binomial theorem gives
$$
 \left(\sum_v c_v X^v\right)\bmod (X-1)^2
 =\sum_v c_v+(X-1)\sum_v v c_v .
$$
Division by $X-1$ recovers the moment and mass as
quotient and remainder. The contribution equals $A$
times the mass minus the moment. The program also
extracts the digits directly at $n=30,39,124$.
Larger octaves use the binomial multiplicities directly.

For $n\ge601$ use (6) with $t=61/125$. Raising to
power 125 verifies $2^t>1.40249925$ and
$(3+1/M)^t<1.70936644$. Thus the geometric rate in
(6) is below $\rho=965907/10^6$. With $R=\beta\rho<1$
and $9^t<3$, the inner sum in (5) is at most $2A\rho^n$.
Round up each finite octave of (5) using (7), then the
tail, in units of $10^{-15}$. The expressions in these
units before rounding are
$$
 \frac{10^{21}\beta^{n+6}D_n}{2079441q\,10^{10}2^n},
 \qquad
 \frac{2A\,10^{21}\beta^6 R^{601}}{2079441q(1-R)} .
$$

| $s$ | $30\le n\le124$ | $125\le n\le600$ | $n\ge601$ | Total |
|---|---:|---:|---:|---:|
| $1$ | 371904474957408 | 14061862514897 | 39552328 | 385966377024633 |
| $51/52$ | 866400885245436 | 128737262768963 | 214974628097 | 995353122642496 |

These bounds are strict even for the supremum over all
finite families. Keeping $9^t/3<1$ as a factor on the
unrounded tail saves the same positive quantity for
every family at a given exponent. This proves (b).

## The entropy endpoint

Put $\kappa=1/\theta$, $h=-\kappa\lg\kappa-(1-\kappa)\lg(1-\kappa)$
and $3^\tau=\kappa/(1-\kappa)$. We use
$$
 0.63092975<\kappa<0.63092976,\qquad
 0.94995552<h<0.94995553,\qquad 2/5<\tau<1/2.
$$
For the first interval divide bounds for $\ln 2$ by those for $\ln 3$.
For the second evaluate the entropy at the two rational endpoints
in reverse order, since its derivative $\lg((1-u)/u)$ is negative
there. The rational checks use $z=(a-1)/(a+1)$ for $a>1$ and
$$
 0<\ln a-2\sum_{j=0}^{39}\frac{z^{2j+1}}{2j+1}
 \le\frac{2z^{81}}{81(1-z^2)}
$$
by integration of the geometric series. The fifth power of the lower
odds exceeds nine and the square of the upper odds is below three.

Here are two additional bounds, with a tunable height $Y\ge1$. For $h\le s\le1$ put
$$
 D(n,Y,s)=2^{(h-s)n}\min\{1,(2^{n+1}/Y)^{1/4}\}.
$$
Then
$$
 B_s(Y)\le 4\sum_{n\ge33}D(n,Y,s),\qquad
 B_s(Y)\le 2\cdot10^{18}\sum_{n\ge33}n^{-3/2}D(n,Y,s).
$$
Use the second estimate at $s=h$. The first is useful for its small
coefficient when $s>h$. In this section the octave is $[2^n,2^{n+1})$
and the floor $M$ permits $n\ge33$.

### Testing both ends of a word

Work on a finite family of extra cycles. Write $x_i$ for the site at
date $i$ on a periodically extended lap. Sum over one lap per cycle
and let an odd date mean one with odd $x_i$.

Take $g(x)=x^{-s}\min\{1,(x/Y)^{1/4}\}$, $a_i=g(x_i)$, $Z=\sum_{\rm odd}a_i$. For $z\ge1$,
$$
 z^{-1}\le g(zx)/g(x)\le z^{-2/3},
$$
since both exponents of decay lie in $[2/3,1]$, including when the
interval is split at $Y$. On even steps $a_{i+1}/a_i\ge2^{2/3}>3/2$, and
on odd steps the ratio is at least $1/2$.
Telescoping gives $\sum_i a_i\le2Z$. Also $c(x)<1/x$, so $Z$ dominates the desired truncated
sum on the family.

For this octave use $n_i=\lfloor\lg x_i\rfloor$. Again $i+n_i$ has
increment zero on even steps and at least one at odd steps, with total
increment $S$ around the lap. Thus $i\mapsto i+n_i-k$ on odd sites is
injective modulo the lap for every fixed $k$.
The translation $i\mapsto i+k$ is injective too.
For $0\le t\le n=n_i$ let $J_t$ count odd
departures before time $t$ from $x_i$, $R_t=2^t/3^{J_t}$ and $r_t=x_i/x_{i+t}$.
Multiplying the step ratios yields
$$
 R_t/r_t\le\exp\left(\sum_{u<t}\frac{2^u}{3x_i}\right)<2,
$$
because $x_{i+u}\ge x_i/2^u$. This eliminates any change to the limiting
drift.

First, $\sum_{\rm odd}[a_i-a_{i+n_i}/4]_+\ge Z/2$. Put $R=R_n$. The
positive part divided by $a_i$ is at most $2R^{-\tau}$. For $R\le2$ this
follows from $\tau<1/2$. For $R>2$, multiply by $R^\tau$ and bound by
$\sqrt{2}\,v^{3/4}[1-v/4]_+$ with $v=(R/2)^{2/3}$ since the distortion
bound gives $a_{i+n}/a_i\ge v$.
The expression's maximum at $v=12/7$ is below 2 by taking fourth powers. Each
length-$n$ word occurs once in the octave by parity coding. The sum over
words of $R_n^{-\tau}$ is $((1+3^\tau)/2^\tau)^n=2^{hn}$. Bounding $a_i$
by $2^{-sn}\min\{1,(2^{n+1}/Y)^{1/4}\}$ proves the first series bound.

For the second estimate form
$$
 E_i=\left[a_i-\frac1{32}\sum_{k=0}^{n_i}
        \frac{a_{i+k}+a_{i+n_i-k}}{(1+k)^2}\right]_+.
$$
By the two injections and $\sum_{k\ge0}(1+k)^{-2}\le2$ (integral
comparison), $\sum_{\rm odd}E_i\ge Z/2$. If $E_i>0$, every $0\le t\le n$
satisfies, with $m_t=\min(t,n-t)$,
$$
 a_{i+t}/a_i<32(1+m_t)^2,\qquad
 W_t:=-\lg R_t=\theta J_t-t\ \ge -11-4\lg(1+m_t).
$$
Indeed for $r_t\ge1$ the ratio of weights is at least $r_t^{1/2}$, and
for $r_t<1$ no estimate is needed. The distortion estimate then bounds $R_t$
by $2\cdot32^2(1+m_t)^4$. Here $W_t$ denotes the centered walk.

### A walk with a logarithmic lower boundary

For counting words only, give the bits independent probability $\kappa$
of one. The increments of $W$ have mean zero, absolute value at most one
and variance $\theta-1>1/2$. For either $W$ or $-W$, call the walk $V$.
For $m\ge1$, $b\ge0$,
$$
 \Pr\{V_j\ge-b-4\lg(1+j)\ \text{for }1\le j\le m\}
 \le 10^5(b+1)/\sqrt m.
$$

For a constant lower boundary $-b$,
stop at the first strict lower crossing, at reaching $\sqrt m$ or above,
or at $m$, whichever comes first. Call this time $T_*$. For this or any
such bounded stopping rule,
$\mathbb E V_{T_*}=0$ and $\mathbb E V_{T_*}^2=(\theta-1)\mathbb E T_*$. To
verify, expand the stopped sum of increments with indicators of reaching
each step. Each indicator depends only on earlier increments, so every
cross term has zero mean and the diagonal terms give the formula. For
$b\le\sqrt m$ both positive and negative parts have equal expectation at
most $b+1$. Their respective upper bounds are $\sqrt m+1,b+1$.
Hence $\mathbb E T_*\le8\sqrt m(b+1)$. Survival requires an upper exit or $T_*=m$.
Markov's inequality applied
to the positive part and the stopping time gives probability at most
$9(b+1)/\sqrt m$, also valid trivially for $b>\sqrt m$.

Repeat with lower boundary $-b-4\lg(1+j)$. For $l\ge1$, reaching time
$2^l$ requires surviving at least $2^l-1$ steps above the constant
boundary $-b-4l$. Thus
$$
 \Pr(T_*\ge2^l)\le14(b+1+4l)(3/4)^l.
$$
Since $\lg(1+T_*)\le\sum_{l\ge0}1_{T_*\ge2^l}$, the expectation of the
negative part of $V_{T_*}$ is at most
$$
 b+1+4\left(1+14\sum_{l\ge1}(b+1+4l)(3/4)^l\right)
 \le3000(b+1).
$$
Again the positive part has the same expectation. For $b\le\sqrt m$ the
negative part is at most $10\sqrt m$ using $\lg(1+m)\le2\sqrt m$
(differentiate, or use $\ln(1+m)\le\sqrt m$). The positive part is at
most $2\sqrt m$. Consequently $\mathbb E T_*\le72000\sqrt m(b+1)$.
Bounding the upper exit and $T_*=m$ as before proves the survival bound.

The mass of any one value of a sum of $m$ tilted bits is at most
$2/\sqrt m$. To see this, independently choose a fair bit with
probability $p_0=2(1-\kappa)>2/3$, otherwise force a one. Given the
number $N$ of fair bits, the largest mass is at most $\sqrt{2/(N+1)}$.
For $N=2l$ use
$\binom{2l}l4^{-l}=\prod_{j=1}^l(1-1/(2j))\le(l+1)^{-1/2}$
by logarithms and the harmonic sum. For $N=2l+1$ an extra bit cannot
increase the largest mass. Apply Cauchy-Schwarz and
$\mathbb E(1/(N+1))\le1/((m+1)p_0)$, obtained by integrating the
binomial generating polynomial on $[0,1]$.

### Counting the surviving words

Place $W_n$ in bins $[-11+l,-10+l)$ for integers $l\ge0$. Take
$m=\lfloor n/3\rfloor\ge n/4$. The two-sided barrier forces the first
$m$ steps to pass the survival test with $b=11$. In the last $m$ steps
read backwards with sign reversed, $W_{n-j}-W_n$ must pass the survival
test with $b=l+1$. These two necessary events involve disjoint bits.
Given both pieces, the middle $n-2m$ bits must bring the endpoint to the
bin. The spacing of their possible contributions is $\theta>1$, so the
conditional probability is at most $4/\sqrt n$. The total probability
for the bin and the barrier is therefore at most
$$
 (2\cdot10^5)^2\,12(l+2)\cdot4\,n^{-3/2}.
$$
A particular word has tilted probability $2^{-hn}2^{\tau W_n}$ by the
definition of $\tau$. To count words multiply by its reciprocal. Within
the bin this costs at most $2^{hn}2^{11}(4/5)^l$, since $\tau>2/5$.
Summing with $\sum_{l\ge0}(l+2)(4/5)^l=30$ bounds the count by
$10^{18}2^{hn}n^{-3/2}$. Combining this with $E_i\le a_i$, parity coding
and $Z\le2\sum_{\rm odd}E_i$ proves the second bound after taking
suprema over finite families.

For $Y=2^r$, sum the second bound above $r$ by geometric decay
if $s>h$ and by integral comparison if $s=h$. Below $r$, after
factoring out $2^{-(s-h)r}$, the exponent $1/4-(s-h)>0$ gives
geometric decay backwards from $r$. Use $n^{-3/2}\le(2/r)^{3/2}$
above $r/2$ and exponential decay below it. Thus
$$
 B_s(2^r)=
 \begin{cases}
 O_s(2^{-(s-h)r}r^{-3/2}) & s>h,\\
 O(r^{-1/2}) & s=h .
 \end{cases}
$$
In particular $B_h(1)$ is finite. Subadditivity gives
$\sum_C\eta_C^h\le B_h(1)$ over extra cycles and $\eta_C<1$
gives summability at every larger power. This gives no lower
bound on the true convergence exponent.

## Scope checks

The following controls explain the use of the integer
successor equation. For an edited odd step $x\mapsto y$,
measure its error by $2y-3x-1$.

* The offsets $-1,5,7$ give errors $-2,4,6$. The first
  reverses the sign of the correction. With offset five
  the lap $1,4,2$ violates the ceiling. Even offset seven,
  congruent to one modulo six, sends $12\cdot2^n-1$
  across the octave boundary at $18\cdot2^n$.
* The odd-denominator laps from $1/17$ and $19/5$ have
  zero error. Their odd gaps are $(2,5)$ and $(1,1,3)$.
  With denominator $q$ the odd numerator update uses
  offset $q$. Counting integer positions in a real
  interval does not cover different grids.
* Multiplier five with offset one gives error $2x$ and
  sends one to a multiple of three. The 513 distinct
  sites checked from seven give only a finite trace.
* At 445 take the first image to be 668, 664, or 656.
  In the first case also change the image of 167 to
  250. Use ordinary steps elsewhere. The next odd
  sites are 167, 83, and 41. The three laps have 27
  steps, 17 odd sites, and one error each, respectively
  $-2,-8,-24$. Allowing all choices loses determinism.
* Making $10^{12}+3$ fixed changes only one successor.
  Its ordinary trajectory first hits one in 162 steps.
  Agreement below a cutoff cannot justify a lap identity
  above it.

For an unbounded edited example take $Q=-1$, $m=2$,
or $Q=2^s w$ for $s\ge0$ integral and $w$ positive odd
divisible by three, $m=2^{s+1}$. On odd units $x\ge5$
with $x+1=mu$ change the image to $T(x)+Q$ if $u$
is odd. As $T(x)+1=3mu/2$, both cases return to
the required congruence and preserve units. Each image
is at least $4x/3$. Edits recur infinitely, since
otherwise $x+1$ would multiply forever by $3/2$ while
remaining integral. Each edit has error $2Q$. For positive
$Q$, exactly one of $T(x)+kQ$, $0\le k<m$, reaches
$-1\bmod m$ after $s$ ordinary steps. The initial
parities agree through these steps and (1) gives odd
slope $3^{J_s}w$ in $k$. These examples have no returning
lap and imply no escape for the unedited map.
