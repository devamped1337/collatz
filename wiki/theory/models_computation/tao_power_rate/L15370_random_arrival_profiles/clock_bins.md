---
name: theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/clock_bins
desc: |
  Center an interval test for the first visit time at one.
  Its Fourier sums are small on each odd progression of
  subpower modulus. This permits averaging against an arbitrary
  translated array in mean square.
tags: []
sources: []
created: 2026-12-26T09:40:41Z
updated: 2026-12-26T09:40:41Z
---

# theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/clock_bins

***

The proof of
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_index|L15370]]
needs to remove the first visit time of the index from a sum.
We stop short parity words at comparable changes of scale.
Different times and odd counts give distinct frequencies on
the resulting intervals.

## Two estimates

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Write
$H_1(v)$ for the first visit time at one, infinite on a miss,
and $J_m(v)$ for the number of odd departures before time $m$.
Let $\rho$ be the natural density of visitors to one. Put
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 \sigma=\frac{\theta}{2\sqrt\gamma}.
$$
As integers $n\to\infty$, set $V=2^n$, $D=16n$ and
$\mathcal I=[V/2,2V]\cap\mathbb Z$. For a fixed interval
$I\subseteq\mathbb R$, possibly unbounded, write
$p_I=\rho\int_I d\Phi$ with $\Phi$ the standard normal
distribution function. For positive integers $v$ set
$$
 h_n(v)=\frac{\gamma H_1(v)-n}{\sigma\sqrt n},
 \qquad
 w(v)=\mathbf1_{\{H_1(v)<\infty,\ h_n(v)\in I\}}-p_I .
$$
In particular $I=\mathbb R$ tests eventual visits.

Take any odd integers $M\ge1$ with $\log_2 M=o(n)$.
Write $e(x)=\exp(2\pi i x)$. Uniformly in the class and
the frequency we have
$$
 \sup_{a\bmod M,\ \xi\in\mathbb R}
 \left|\sum_{r:\ a+Mr\in\mathcal I}
          w(a+Mr)e(\xi r)\right|=o(V/M).                   \tag{F1}
$$
Take $t$ uniform in any one class modulo $M$ among integers
in $[0,V/8)$. Uniformly in that class and in complex arrays
$|A(u)|\le1$ fixed before drawing $t$,
$$
 \mathbb E_t\left|
 \frac1V\sum_{V\le u<2V}w(u-t)A(u)\right|^2=o(1).          \tag{F2}
$$
Both statements also hold if we replace the indicator by
$$
 \mathbf1_{\{H_1(v)\le D,\ X_v\in I\}},
 \qquad X_v=2\sqrt{\gamma/n}\,(J_D(v)-D/2).
$$

## Visits and small translations

By the joint time and label law in
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]],
on any fixed $0<c<d$ the sum of $w$ over $[cV,dV]$ is
$o(V)$. Indeed, at each endpoint the log size is $n+O(1)$.
Subtract the cumulative laws there and use continuity of
$\Phi$. The same argument gives $o(V)$ visitors with $h_n$
in a shrinking neighborhood of any fixed real number. It also
gives $o(V)$ visitors with $H_1>D$, by tightness on hits.

On one class $v=a+Mr$ in $[cV,dV]$, for every integer
$0\le h\le M$,
$$
 \sum_{r:\ cV\le a+Mr\le dV}
       |w(v+h)-w(v)|=o(V/M)                                \tag{1}
$$
uniformly in $a,h$. Put $m=\lfloor n/4\rfloor$. There are
no visits to one through time $m$ on either path, by the
lower bound from repeated halving. For $h>0$ use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with count gap zero and intercept $h$. The joint test for
equal sites and counts at $m$ depends only on $v\bmod 2^m$.
Indeed, adding $2^m l$ to both inputs preserves both words.
If the counts are equal to $j$, both final sites increase
by $3^j l$. If the counts differ, joint agreement fails
regardless of $l$.

Since $M$ is odd, each complete block of $2^m$ consecutive
$r$ gives all the residues once. On it failure has probability
$$
 O\left(\frac{1+\sqrt{\ln(2+M)}}{\sqrt m}\right)=o(1).
$$
On agreement the first visit times coincide, including a
possible miss. The incomplete block costs $O(2^m)=o(V/M)$.
This proves (1), with $h=0$ immediate.

The same proof works for any bounded function of $H_1$
including the miss symbol. Averaging the shifts $0\le h<M$
fills a consecutive interval with at most $2M$ endpoint
changes. Thus the two negligible counts above remain
$o(V/M)$ on each class, uniformly in the class.

If $h=H_1(v)\le D$ and $v\in\mathcal I$, the sites before
$h$ are distinct. Multiplying the step ratios gives
$$
 h-\theta J_h(v)=\log_2 v+
 \sum_{\substack{i<h\\T^i v\ {\rm odd}}}
       \log_2\left(1+\frac1{3T^i v}\right)=n+O(\log n).
$$
The product in the correction is at most
$\prod_{j=1}^h(1+1/j)=h+1$. Alternation after $h$ gives
$\theta(J_D(v)-D/2)=\gamma h-n+O(\log n)$. Hence
$X_v=h_n(v)+O(\log(n)/\sqrt n)$. A change of indicator
requires a late visit or a hit near a finite endpoint of
$I$. This costs $o(V/M)$ in (F1) on every class. It suffices
to prove (F1) for the original $w$ and deduce (F2) for either
choice from (F1).

## Removing the class

Suppose along a sequence the sum in (F1) has modulus at
least $\delta V/M$ for some $\delta>0$. Take
$-1/2\le\xi\le1/2$ and $0\le a<M$. Shifting $r$ by one
and using (1) with $h=M$ shows $|1-e(\xi)|=o(1)$, so
$\xi=o(1)$. Put $\alpha=\xi/M$. For $0\le h<M$ the phase
$e(\alpha(a+Mr+h))$ differs from $e(\xi r)$ by $O(|\xi|)$.
Average (1) over these $h$ and fill the interval as before.
After division by $V/M$, the original sum equals
$$
              \frac1V\sum_{v\in\mathcal I}w(v)e(\alpha v)
              +o(1).                                         \tag{2}
$$
If $V|\alpha|$ stays bounded on a subsequence, subdivide
$\mathcal I$ into a fixed fine grid in $v/V$. The phase
varies by at most a constant times the mesh in each cell.
The interval estimate from L14131 on each cell, followed
by shrinking the mesh, gives zero in the limit. It remains
to treat $\alpha\to0$ and $V|\alpha|\to\infty$.

## Stopping at a common change of scale

Fix a large positive integer $H$. On each word stop at the
first $m$ with
$$
 W_m=m-\theta J_m\ge H,
 \qquad m\le m_*=\lceil 2H/\gamma\rceil.
$$
For fixed $H$ the words of length $m_*$ have the fair law
up to $o(1)$ in total variation on $\mathcal I$ as $n$ grows.
Indeed each word of length $m$ specifies one class modulo
$2^m$. After fixing the first $i$ bits, adding $2^i$ changes
the site at time $i$ by $3^{J_i}$, an odd integer. This
toggles the next parity, proving the assertion by induction.
The discarded mass is $O(1/H)+o(1)$ by Chebyshev's inequality
since the fair mean of $W_{m_*}$ is at least $2H$ and the
variance is $O(H)$.

Fix a stopped word with $j$ odd departures and put
$r=2^m/3^j$. Since $W$ rises by at most one at a step,
$$
          2^H\le r<2^{H+1},\qquad
          y=T^m v=v/r+u
$$
with $u$ a fixed offset for the word. The image of its input
class in $\mathcal I$ is one class modulo $3^j$ in
$[V/(2r)+u,2V/r+u]$, since a step $2^m$ gives a step $3^j$.
All terms before time $m$ exceed one for large $n$. Thus
$H_1(v)=m+H_1(y)$ also on misses.

Replacing $w(v)$ by $w(y)$ costs $o_H(V)$ in the sum, since
$m$ is bounded at fixed $H$ and only visits near the bin
endpoints can change the test. Here $o_H$ refers to the
limit in $n$ at fixed $H$. Dropping the fixed offset from
the endpoints and phase costs $o_H(V)$ since $\alpha\to0$.
Fill the image class by (1) with modulus $3^j$ and shifts
less than $3^j$. Their effect on the phase is $o_H(1)$ too.
The contribution of this word to (2) is therefore
$$
 2^{-m} B_r+o_H(1),\qquad
 B_r=\frac rV\sum_{V/(2r)\le y\le2V/r}
                        w(y)e(\alpha r y).
$$
Indeed $2^{-m}r=3^{-j}$.

Group the stopped words by $r$. Each $r$ determines $(m,j)$
by unique factorization. Its total fair weight $p_r$ satisfies
$$
 \sum_r p_r\le1,\qquad
 p_r\le 2^{-m}\binom mj\ll H^{-1/2}
$$
by $m\ge H$ and the central binomial bound.

To bound $\sum_r |B_r|^2$, put $Y=V/2^H$. On the integers
$1\le y\le2Y$ use the inner product with weight $1/Y$.
Then $B_r$ is the inner product of $w$ with
$$
  \frac{r}{2^H}\,\mathbf1_{[V/(2r),2V/r]}(y)e(-\alpha r y).
$$
Both norms are bounded by an absolute constant. Distinct
test vectors have inner product $o_H(1)$ by the geometric
sum on their overlap. In fact their frequency gap
$|\alpha(r-r')|$ tends to zero while $Y|\alpha(r-r')|$
tends to infinity. There are finitely many tests for fixed
$H$, so the maximum absolute row sum of their Gram matrix
is bounded by an absolute constant for all sufficiently
large $n$ depending on $H$. The same bound holds for its
operator norm. It follows that $\sum_r|B_r|^2\ll1$ with
an absolute constant.

Cauchy-Schwarz now gives
$$
 \left|\sum_r p_r B_r\right|
 \le\left(\sum_r p_r^2\right)^{1/2}
    \left(\sum_r|B_r|^2\right)^{1/2}\ll H^{-1/4}.
$$
Together with the discarded mass this makes the limsup
of the modulus in (2) tend to zero as $H\to\infty$.
This contradicts the choice of sequence and proves (F1).

## Averaging over the shift

Write $t=b+Mk$ with $0\le b<M$. Put $N=\lceil V/M\rceil$.
For each $0\le a<M$ use the arrays
$$
 \begin{aligned}
  W_a(r)&=w(a+Mr) &&(a+Mr\in\mathcal I),\\
  A_a(r)&=A(a+b+Mr) &&(V\le a+b+Mr<2V),
 \end{aligned}
$$
zero elsewhere. For large $n$ both supports lie in $[0,2N]$.
View the arrays on the cyclic group of order $P=8N$.
Every allowed $k$ lies in $[0,N]$, so no wrap occurs in
$C_a(k)=\sum_r W_a(r)A_a(r+k)$ for such $k$.

Use unnormalized Fourier sums with phase $e(-hr/P)$.
By Parseval and (F1), uniformly in $a,b,A$,
$$
 \begin{aligned}
 \sum_{k\bmod P}|C_a(k)|^2
   &=\frac1P\sum_{h\bmod P}
          |\widehat W_a(-h)\widehat A_a(h)|^2\\
   &\le \max_h|\widehat W_a(h)|^2
                         \sum_r|A_a(r)|^2=o(N^3).
 \end{aligned}
$$
There are $\asymp N$ allowed $k$. Thus the mean square of
$C_a(k)$ on them is $o(N^2)$. Every $u-t$ in (F2) belongs
to $\mathcal I$, so the sum before division by $V$ is
$\sum_a C_a(k)$. Cauchy-Schwarz bounds its mean square by
$o(M^2N^2)=o(V^2)$, proving (F2).
