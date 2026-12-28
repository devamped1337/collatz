---
name: theory/g0_cycles/L15485_all_period_odd_spread_above_three/_proof
desc: |
  Group starts by their logarithms to control the full period.
  Keep every index at each reduced rank. The normalized sites
  have unique sums of three, even with repetitions. A finite
  signed estimate then rules out a small denominator.
tags: []
sources: []
created: 2026-12-26T08:28:08Z
updated: 2026-12-26T08:28:08Z
---

# theory/g0_cycles/L15485_all_period_odd_spread_above_three/_proof

***

Suppose a positive rational cycle of least odd period $K\ge2$
has odd spread $X/M\le R=3.11212$ and common reduced denominator
$q\le K^\beta$ with $\beta=1/65536$. Here $M$ and $X$ are the
least and largest odd sites, so $qM$ and $qX$ are odd integers.
Denominators agree since they can only decrease by divisibility
at each step. Write $\log=\log_2$ and $\theta=\log3$.
The [finite word estimate](finite_sums.md) gives (1)–(3).
The [finite checks](evidence/_index.md) cover the numerical
inequalities below.

In cyclic order from $y_0=M$ the odd sites satisfy
$$
 2^{e_i}y_{i+1}=3y_i+1,\qquad E_i=\sum_{0\le l<i}e_l,
 \qquad E_{i+K}=E_i+A,\qquad A=E_K .
$$
Reduce $A/K=a/u$. The cycle is primitive. In particular a
proper repetition of a shortened gap word is impossible.
The affine map for one copy has positive slope different
from one, so a periodic point under it must be fixed.
Multiplying the step ratios gives
$$
 0<\Delta=A-K\theta
   =\sum_i\log(1+1/(3y_i))<\frac{K}{3M\ln2}.
$$

## The lower range and the height ceiling

If $u=1$ the mean exponent is at least two. Thus
$4\le3+1/M$, so $M\le1$. The $K$ distinct numerators
give $K\le Rq$, impossible for $K\ge4$ since $4^{1-\beta}>R$.
For $K=2,3$ we would have $q=1$ and $M=1$, also impossible.

For $2\le u\le2^{2^{24}}$ the rational clause of
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
applies to the least cycle with $q\le K^\beta$, giving
$X>3.83525M$. Thus $H=\log K\ge B=\log u>2^{24}$.
By [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
at $(a,u)$,
$$
       2^{-53}u^{-79/19}<(a-u\theta)\ln 2
          =\frac{u\Delta\ln2}{K}<\frac{u}{3M},
       \qquad 3M<2^{53}u^{98/19}.                                \tag{4}
$$

## A preliminary count without a period restriction

Set $t=\lceil\log_3(6qX+1)\rceil$. We have
$$
 \theta t < (98/19)B+\log q+59,\qquad t<4H
$$
by (4) and $X\le RM$. The $K$ distinct odd numerators give
$M\ge K/(Rq)\ge K^{1-\beta}/R$. Thus
$t/(3M\ln2)<1/8$ already at the lower cutoff for $H$,
and the bound $4RH2^{-(1-\beta)H}/(3\ln2)$ decreases thereafter.

We show $K\le16\cdot2^t$. Start a path at each of the $K$
odd sites and write its sites as $x_i$ and its cumulative
exponents as $G_i$ from $G_0=0$. Put $z=\log(x_0/M)\in[0,2)$.
Group starts by $\ell=\lfloor8z\rfloor$. In each group set
$$
 m_i=\lfloor(\ell+2)/8+i\theta\rfloor,\quad
 C_i=2^{1+G_i-m_i},\qquad Z_i=qC_i x_i\qquad(0\le i\le t).
$$
Then $3/4\le\log(Z_i/(qM))<2$. Indeed
$z-(\ell+2)/8\in[-1/4,-1/8)$ and the accumulated
logarithmic correction is below $1/8$. Since $R<2^{7/4}$,
the power of two $C_i$ is strictly between $1/2$ and four.
Thus $C_i\in\{1,2\}$ and
$$
          2^{m_{i+1}-m_i}Z_{i+1}=3Z_i+qC_i .
$$
Within the group the word $C_0,\ldots,C_{t-1}$ determines
$Z_t$ modulo $3^t$, hence exactly since $0<Z_t\le2qX<3^t$.
Its parity determines $C_t$ since $qx_t$ is odd. Thus the
word recovers the terminal site and hence the start on a
least lap. This gives the count.

Consequently $H\le t+4$ and
$$
 t<\frac{(98/19)B+60}{\theta-\beta},\qquad
 \log M>(\theta-\beta)H-5\theta-5>\tfrac32 H .
$$
For the second assertion use
$2^{\theta(t-1)}<6qX+1\le(6R+1)qM<2^5qM$.
In particular $\Delta<10^{-10}$.

## Ranks and phases

Use pairs $(i,j)$ of integers with $j\equiv ia\bmod u$.
The ranks $j\bmod u$ need not distinguish the indices
$i\bmod K$. At each rank retain **every** compatible index.
Set
$$
 H_{i,j}=2^{1+E_i-(ia-j)/u},\qquad Y_{i,j}=qH_{i,j}y_i .
$$
Both are periodic in $i$ with period $K$, and double under
$j\mapsto j+u$. We have
$$
 Y_{i+1,j+a}=3Y_{i,j}+qH_{i,j},\qquad
        |\log(Y_{i,j}/(2qM))-j/u|\le\Delta .
$$
The error is the sum of the first $i$ logarithmic corrections
minus $i\Delta/K$ for $0\le i<K$.

Take
$$
 I=-\lceil10^{-6}u\rceil,\quad L=\lfloor10^{-7}u\rfloor,\quad
 D_j=2^{\lfloor(j-I)/u\rfloor},\quad w_j=\{(j-I)/u\},\quad
 v=0.63790 .
$$
For every offset $0\le b\le L$ fix $0\le h_b<u$ with
$h_ba\equiv b\bmod u$. Translation by $(h_b,b)$ takes the
indices at rank $j$ bijectively onto those at $j+b$. We have
$$
 w_j-1.1\cdot10^{-6}
 <\log\left(\frac{Y_{i+h_b,j+b}}{2qMD_j}\right)
 <w_j-0.8\cdot10^{-6}.                                           \tag{5}
$$
Indeed the displacement in addition to $w_j$ is $(I+b)/u$
up to error $\Delta$. Thus $H_{i+h_b,j+b}/D_j$ is a power
of two strictly between $1/2$ and four, hence one or two.
It is always two on the inactive ranks $w_j\ge v$ since
$2^{1+v-1.1\cdot10^{-6}}>R$. At rank $I$ it is always one
since $Y_{i+h_b,I+b}<2qM$.

Write $p=a/u-1$, $r=1-p$, $c=p-r$, $w_*=v-p$. We have
$$
  0.5849625<p<0.584963,\quad 0<w_*<c,\quad c+w_*<r,
  \quad c-w_*>10^{-7}.
$$
The phase advances by $p$ modulo one at a step
$(i,j)\mapsto(i+1,j+a)$. Put $2^{f_j}=D_{j+a}/D_j$.
Then $f_j=1$ for $w_j<r$ and $f_j=2$ otherwise.

## Three-term uniqueness at one rank

At any fixed $(i,j)$, sums of three $Y_{i+h_b,j+b}/D_j$
determine the multiset of offsets, with repetitions allowed.
Otherwise take the differences of offset multiplicities and
divide them by their common divisor. These integers $c_b$
sum to zero, have total positive mass at most three, and at
least one is odd. Set
$$
 U_{i,j}=\sum_b c_b Y_{i+h_b,j+b}/D_j,\qquad
 V_{i,j}=\sum_b c_b H_{i+h_b,j+b}/D_j .
$$
Both are integral and periodic with periods $K,u$ in the
respective indices. The supposed equality gives a zero of $U$.
We have
$$
 2^{f_j}U_{i+1,j+a}=3U_{i,j}+qV_{i,j},\qquad |V_{i,j}|\le3,
$$
with $V_{i,j}=0$ at inactive ranks.

Group consecutive active ranks, followed by the first
inactive rank, in step order. Each inactive rank advances
to an active one of phase in $[v-r,p)=[c+w_*,p)$. The
following table gives all groups by advancing the first
phase in this interval. The last exponent in each row is
at the inactive rank.

| First phase | Active phases | Exponents |
| --- | --- | --- |
| $w\in[c+w_*,r)$ | $w$ | $1,2$ |
| $r+w$, $w_*\le w<c$ | $r+w,w$ | $2,1,2$ |
| $r+w$, $0\le w<w_*$ | $r+w,w,p+w,c+w$ | $2,1,2,1,2$ |

A zero at the start of any group gives zero at the next
start. Write $V_0,V_1,\ldots$ in order within the group.
In the first row $8\mid V_0$, so $V_0=0$. In the second,
$32\mid 3V_0+4V_1$ and the magnitude is at most 21. Thus
$V_0=V_1=0$. In the last row,
$$
        256\mid 27V_0+36V_1+24V_2+32V_3 .                         \tag{6}
$$
These divisibilities follow by iterating and cancelling the
factor three from the inactive step, as well as the odd multiplier
$q$. Reduction modulo four in (6) forces $V_0=0$, then reduction modulo eight forces
$V_1$ even. The magnitude is therefore at most
$72+72+96=240$. The expression vanishes. If also $V_1=0$,
then $3V_2+4V_3=0$ forces both zero.


A zero first seen inside a group also gives zero at the next
start, by padding the earlier steps of this group with zero
values of $U,V$. The step $(1,a)$ visits all compatible pairs
modulo $(K,u)$, since each index modulo $K$ has exactly one
compatible rank modulo $u$. Hence every group starts at zero
for the original sequences.

In particular $V_{i,j}$ is even throughout $0\le w_j<c$.
These are exactly the second positions of the last two
rows, since the preceding phase is $r+w_j$ and the one
before it is $2r+w_j\in[v,1)$. For $I\le j<I+c u$ we
have $D_j=1$. Let $b_*$ be the largest offset with
$c_{b_*}$ odd. If $H_{i+h_b,j+b}=1$ for every $0\le b<b_*$,
then
$$
        0\equiv V_{i,j}\equiv H_{i+h_{b_*},j+b_*}-1\pmod2
$$
since the later coefficients are even and the total is zero.
Thus $H_{i+h_{b_*},j+b_*}=1$. Apply this at all indices
compatible with $j$. The translation bijection gives ones
at every index of rank $j+b_*$. Begin at $I$, where (5)
already gives ones at all ranks through $I+L$. Induct in
ordinary rank, increasing $j$ by one. This gives ones through
every integer rank below $I+cu+b_*$. Thus $V_{i,j}=0$ when
$I\le j<I+w_*u$, since $L<(c-w_*)u$. Periodicity gives
$V_1=0$ in every group of four active positions. Hence all
$V_{i,j}$ and all $U_{i,j}$ vanish.

But choose any representative $j_i$ at each index $i$.
Summing the zero quantities $2^{-j_i/u}D_{j_i}U_{i,j_i}$ gives
$$
 0=\left(\sum_{i=0}^{K-1}2^{-j_i/u}Y_{i,j_i}\right)
                   \sum_b c_b2^{b/u}.
$$
Indeed $2^{-j/u}Y_{i,j}$ is independent of the representative
of the rank and $i\mapsto i+h_b$ permutes the indices modulo
$K$. The first factor is positive. The second cannot vanish
since $L<u$ and $z^u-2$ is Eisenstein at two. This proves
uniqueness.

## Recovering the final value from the word

Among starting ranks choose one minimizing the active count
$N$ over $t$ successive steps. Averaging over the $u$ starting
ranks gives
$$
              N\le(v+1/u)t<0.63790001t .
$$
Fix a compatible starting index. For each of the $J=L+1$
offsets record the $N$ bits $H_{i+h_b,j+b}/D_j-1$ as
$(i,j)$ runs through the active steps of this window.
Elsewhere the bit is forced to be one.

A coordinatewise sum of three words determines the sum of
the three normalized sites at the terminal pair modulo $3^t$.
Indeed iterate the recurrence over these $t$ steps. The initial
sum enters with a factor $3^t$, the additive contributions
include the known multiplier $q$, and powers of two can be
inverted. The final sum is between one and $6qX<3^t$, so is
known exactly. Three-term uniqueness there recovers the
multiset of offsets. The words are also distinct, by adding
two common offsets to a putative equality. Hence
$$
                         N\ge\log J>B-24 .
$$

Mark the consecutive pairs starting at $0\le w_j<w_*$,
provided both positions are in the window. They are disjoint
since the second phase is $p+w_j\in[p,v)$. At the first
position $f_j=1$ and
$$
 e_{i+h_b}=f_j+\log(H_{i+1+h_b,j+a+b}/D_{j+a})
                     -\log(H_{i+h_b,j+b}/D_j)\ge1 .
$$
Thus a pair cannot be $10$. With $d$ marked pairs,
$$
                 p t-1<N-d<p t+2 .                                \tag{7}
$$
In fact $N-d$ counts phases in $[w_*,v)$, possibly plus
one for an unpaired final position. The interval has length
$p$ and its count differs from $pt$ by less than one.
Translate the phase so the interval is $[1-p,1)$, then
telescope the integer increments under addition of $p$.

In particular $n=2(N-d)-N>0.53t-2>13\,000\,000$, using
$t>(B-24)/0.638$ and $B>2^{24}$. Also $n+1\le t+1<4B$.

## The numerical contradiction

Use $F,G,e,\gamma,\delta,Z$ of (1). For $s=-Z$ and
$s=\theta\delta/4$, respectively, the quantities $F,G$
equal
$$
          (e-\gamma-s)N+(\gamma+2s)(N-d).
$$
The first coefficient is positive in both cases. The
second is negative for $F$ and positive for $G$, with
magnitude below one. Put $P_{-Z}=0.5849625$ and
$P_{\theta\delta/4}=0.584963$. By (7) each expression
is at most $C_s t+2$ for
$$
 C_s=(e-\gamma-s)\cdot0.63790001+(\gamma+2s)P_s .
$$
The [interval checks](evidence/_index.md) give
$$
 0<\frac{98 C_{-Z}}{38(\theta-\beta)}<0.999994,\qquad
 0<\frac{98 C_{\theta\delta/4}}{57(\theta-\beta)}<0.999994 .
$$
Using the ceiling for $t$, both $F/2$ and $G/3$ are
at most $0.999994B+24$. Thus (1) gives
$$
        B-24<\log J\le0.999994B+42+\tfrac12\log(4B)< B-24 .
$$
The last inequality holds at $B=2^{24}$ and the difference
between the outside bound and the middle expression is
increasing thereafter. This contradiction proves
[L15485](_index.md).
