---
name: theory/g0_cycles/L15500_odd_spread_near_four/_proof
desc: |
  Corrected floors bound the cumulative logarithmic error.
  The span of the halving discrepancy gives a set of shifts
  with distinct sums of two. A signed bound on differences
  controls its size. A logarithm estimate then gives the
  conditional power of the period.
tags: []
sources: []
created: 2026-12-26T08:55:49Z
updated: 2026-12-26T08:55:49Z
---

# theory/g0_cycles/L15500_odd_spread_near_four/_proof

***

For [L15500](_index.md) use the notation of the statement.
We prove (1) using only the two-word estimate (9) in
[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_proof|the proof of L15439]].
The final step uses (2). All logs except $\ln$ and $\log_3$
are binary. Write $\theta=\log 3$.

It suffices to work under $R<4$. Also $K\le4M$ by counting
distinct sites, so bounded $M$ costs only an absolute
constant in (1). Start anywhere on the cycle and write
$$
 \begin{aligned}
 2^{e_i}x_{i+1}&=3x_i+1,\qquad G_i=\sum_{h<i}e_h,\qquad
 \epsilon_i=\sum_{h<i}\log(1+1/(3x_h)),\\
 \log(x_i/M)&=z+i\theta+\epsilon_i-G_i,\qquad
 z=\log(x_0/M)\in[0,2).
 \end{aligned}
$$
Here the sums begin at zero and the sites repeat with
period $K$. Put $A=G_K$ and $\Delta=\epsilon_K$. Then
$$
          0<A-K\theta=\Delta\le K/(3M\ln 2).                       \tag{4}
$$

## Counting all starts

Take $t=\lceil\log_3(16M)\rceil$. For $0\le i\le t$ put
$$
 m_i=\lfloor z+i\theta+\epsilon_i\rfloor,\quad
 C_i=2^{1+G_i-m_i},\quad Y_i=C_i x_i .
$$
Since $\log(Y_i/M)=1+\{z+i\theta+\epsilon_i\}$, we have
$2M\le Y_i<4M$. Thus $1/2<C_i<4$ and this power of two
is one or two. The recurrence is
$$
             2^{m_{i+1}-m_i}Y_{i+1}=3Y_i+C_i.                     \tag{5}
$$
The list of floors and the first $t$ marks $C_i$ determine
$Y_t$ modulo $3^t$ by iteration, since two is invertible
and the initial contribution vanishes. They give $Y_t$
exactly since $0<Y_t<3^t$. Its odd part $x_t$ determines
the start since $S$ permutes this cycle.

There are $O(t)$ lists of the floors of $z+i\theta$ as
$0\le z<2$, by counting their jumps. For large $M$ each
correction is at most $t/(3M\ln 2)<1$, so it raises
a floor by at most one. At any start at most two floors
can change. Otherwise some two of the three indices have
difference $1\le h\le t/2$ and the distance of $h\theta$
to the nearest integer $a$ is $O(t/M)$. But $3^h$ and
$2^a$ differ by at least one, and $2^a\le\sqrt{2}\,3^h$.
The mean value theorem gives
$$
                |h\theta-a|\gg 3^{-h}\gg M^{-1/2},
$$
a contradiction. Allowing any two changes gives $O(t^3)$
lists. Hence
$$
 K\ll t^3 2^t,\qquad
 K\Delta\ll K^2/M\ll (1+\log M)^6 M^{2/\theta-1}
                   \ll M^{0.262},                               \tag{6}
$$
using $2/\theta-1<0.262$.

## Lifts at common ranks

Put $\omega=A/K$. Rotate the start to a minimum of the
periodic sequence $i\omega-G_i$. With $G_i$ now measured
from this start,
$$
 d_i=i\omega-G_i,\qquad d_0=0,\qquad 0\le d_i\le L=\max_i d_i .
$$
On the first lap $d_i=\log(x_i/x_0)-\epsilon_i+i\Delta/K$,
so $L\le\log R+\Delta$. Therefore
$$
       K(4-R)\le4\ln 2\bigl(K(2-L)_+ + K\Delta\bigr).              \tag{7}
$$
Indeed $4-R\le4\ln(4/R)$. By (6) the case $L\ge2$ is done.

Take $L<2$ and define
$$
 j_i=[iA]_K,\qquad a_i=2^{1-\lfloor d_i\rfloor},\qquad Z_i=a_i x_i ,
$$
where brackets denote least nonnegative residue. Thus
$a_i$ is one or two, and $\{d_i\}=j_i/K$. With
$f(j)=\lfloor(j+A)/K\rfloor$, subtracting the successive
integer parts gives
$$
             2^{f(j_i)} Z_{i+1}=3Z_i+a_i .                       \tag{8}
$$
The $Z_i$ on one lap are distinct integers by their odd
parts. At a fixed rank $j_i$ their order is strictly
preserved by (8), since two marks differ by at most one.
With $g=\gcd(A,K)$, after $K/g$ steps each rank is mapped
increasingly onto itself. This fixes every lift at that
rank, so $g=1$ by least period.

Write $Z(j_i)=Z_i$ and $a(j_i)=a_i$. Extend to integer
indices by $Z(j+K)=2Z(j)$ and $a(j+K)=2a(j)$. By (8),
$Z(j+A)=3Z(j)+a(j)$ for every integer $j$. Put
$$
 w=\min(1/4,(2-L)/2),\qquad
 \mathcal B=\{-\lfloor wK\rfloor,\ldots,0\},\qquad N=|\mathcal B|.
$$
For $0\le j<K$ and $b\in\mathcal B$, the lift $Z(j+b)$
is a positive integer below $8M$, with mark $a(j+b)$
one or two. In fact if $j+b<0$, the fraction $(j+b+K)/K$
is at least $1-w>L-1$. The discrepancy with this fractional
part has integer part zero, so $a(j+b+K)=2$ and $a(j+b)=1$.
Also $a(0)=2$. At $j'=j+A-Kf(j)$ every offset satisfies
$$
             2^{f(j)}Z(j'+b)=3Z(j+b)+a(j+b).                     \tag{9}
$$

## Sums of two

At every rank $j$, a sum of two $Z(j+b)$ determines the
unordered offsets, even with repetitions. To see this,
take the difference $D(j)$ of two such sums and the
corresponding mark difference $B(j)$. Then
$$
               2^{f(j)}D(j')=3D(j)+B(j),\qquad |B(j)|\le2.
$$
If $D(j')=0$, integrality forces $D(j)=B(j)=0$.
The ranks form one cycle, so equality at any rank forces
equal mark sums at every rank. Cancel common offsets.
If any remain, let $b_*$ be the largest. At rank $-b_*$
its mark is two and all smaller remaining offsets have
mark one. The mark difference equals the nonzero signed
multiplicity of $b_*$, a contradiction.

From one base rank, take $t$ consecutive dates under
$j\mapsto j'$. Encode each offset $b$ by the $t$ bits
$a(j+b)-1$. Equal coordinatewise sums of two words give
$B(j)=0$ on all these dates. Iteration gives $3^t$ dividing
the terminal difference. Each terminal pair sum lies
strictly between zero and $16M\le3^t$. Thus the difference
vanishes, recovering the unordered offsets. In particular
the words are distinct, and any nonzero word difference
identifies its ordered pair by rearranging as a sum equality.

## Counting the words

For large $M$, (4) gives $3/2<\omega<2$. Each $f(j)$ is
one or two. Two successive ones are impossible since
$2A>3K$. Pair each date having $f(j)=1$ with its successor
if that successor is in the word. The two bits can be
$00,01,11$ only. Indeed taking the valuation at two in
(9) gives
$$
 f(j)+\log a(j'+b)=\log a(j+b)+e(x),
$$
where $x$ is the odd part of $Z(j+b)$ and $e(x)\ge1$.
The sum of the $t$ exponents $f(j)$ is $t\omega+O(1)$
by telescoping. The number of pairs is therefore
$(2-\omega)t+O(1)$. The numbers of single and paired
positions divided by $\log M$ tend respectively to
$$
            s_2=(2\theta-3)/\theta,\qquad s_3=(2-\theta)/\theta .
$$

Pass to any subsequence with $\log N/\log M\to\sigma$,
which is bounded by (6). Each single position has two
symbols and each pair has three. With distinct labels
modulo the alphabet size $j$, a zero label difference
forces zero actual difference and a nonzero label
difference leaves at most $j$ actual differences.
Use just the combinatorial estimate
[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_proof|L15439, (9)]]
with these $s_2,s_3$ and $\tau_2=0.033588$,
$\tau_3=0.266667$. For this application only the
diagonal needs to be discarded in the signed estimate.
For clarity, with $H_2$ binary entropy in bits, set
$$
 \begin{aligned}
 Z_j^*&=\log j-H_2(\tau_j)-\tau_j\log(j-1),\\
 W_j^*&=\frac{\log j}{j}\bigl(j-1-(j-2)\tau_j
                 -2\sqrt{(j-1)\tau_j(1-\tau_j)}\bigr).
 \end{aligned}
$$
That estimate and the [interval checks](evidence/_index.md)
give
$$
 \sigma\le\max\left\{
       \sum_{j=2}^3 s_j(\log j-Z_j^*),
       \frac12\sum_{j=2}^3 s_j(\log j+W_j^*)
       \right\}<0.311649 .
$$
Thus $N\ll M^{0.311649}$. Since $2-L\le8w$ and $wK<N$,
(6) and (7) prove (1).

## The logarithm hypothesis

For (3), use (2) with $a=A$, $b=-K$. Each return ratio
before division by a power of two is $3+1/x_i\le4$,
so $A\le2K$. By (4),
$$
         c(2K)^{-2.0001}\le A\ln 2-K\ln 3\le K/(3M).
$$
It follows that $M\ll K^{3.0001}$. Since
$3.0001\cdot0.311649<1-0.065$, (1) now gives
$(4-R)_+=o(K^{-0.065})$, proving (3).
