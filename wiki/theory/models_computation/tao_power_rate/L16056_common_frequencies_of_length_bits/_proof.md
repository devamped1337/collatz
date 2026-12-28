---
name: theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/_proof
desc: |
  Cover the cycle slopes using the logarithmic gap and
  rational spacing. Approximate a perturbed rotation on
  the distinct part and expand a periodic correction on a lap.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/_proof

***

For [[theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/_index|the common projection]]
we use the elementary occupancy and cycle estimates of
L14150 and L15441. Only the application to neighbors uses
the fair pair estimate of L15410. All logarithms except
$\ln$ are binary. It suffices to treat large $M$, since
one may keep every bin at bounded lengths.

## 1. Slope and excess

Start at $R^r(y)$, relabeling this value $y$. Write
$u_i$ for the odd part of $R^i(y)$. The next odd part
is that of $3u_i+1$. We have
$$
 \log R^i(y)=\log y+i\theta+F_i,\qquad
 F_{i+1}-F_i=f(u_i)=\log(1+1/(3u_i)),\qquad F_0=0.
$$
In particular $b_i$ is a bit since the growth factor lies
in $(3,4]$. On a segment of distinct odd sites the sum
of $f$ is bounded absolutely. Indeed, expand it under
$T(2z)=z$, $T(2z+1)=3z+2$ through the last odd site.
A repeated even site would repeat the next odd site.
Apply [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
to bound the number up to $Y$ by $10Y^h$. Summing over
dyadic ranges uses $f(u)\ll1/u$ and $h<1$.

A cycle of least odd period $q$ has least shortcut period
$p=\sum v_2(3u+1)$ over the lap. Multiplication around the
lap gives the excess and the slope
$$
 \eta=\sum f(u)=p-q\theta,\qquad \alpha=p/q.
$$
In particular $0<\eta\ll1$, and each $q$ steps on this
part add exactly $p$ to the logarithm. For $0<a\le1$,
[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441(a)]]
at denominator one and cutoff $a\ln 2$ bounds the number
of these cycles with $\eta\ge a$ by $O(a^{-h})$.

For cycles with $q\le M$ there is a list of
$O(M^{h/(2+2h)}H^2)$ centers covering the slopes to
within $1/M$. Use $\theta$ and, when
$\alpha-\theta\ge1/M$, include $\lfloor M\alpha\rfloor/M$.
To count these centers put $a=M^{-1/(2+2h)}$. The cycles
with $\eta\ge a$ use $O(a^{-h})$ centers. For the rest
group $q$ in $[Q,2Q)$ and $\alpha-\theta$ in $[D,2D)$
by doubling from $1$ and $1/M$, respectively.
Here $QD<a$. Distinct fractions have spacing at least
$1/(4Q^2)$, and the interval of slopes meets $O(1+MD)$
bins. Hence the number of centers in the group is
$$
 \ll 1+\min(Q^2D,MD)\le1+\sqrt M QD\le1+\sqrt M a .
$$
There are $O(H^2)$ groups, proving the claimed count.

## 2. The bins and two Fourier estimates

Put $K=H^2$, $J=H^{12}$, and $B=H^{36}$. Keep every
bin $k$ with $\|k/M-t\|\le2B/M$ in circle distance
from any of the following frequencies $t$.

* Take $j/q$ for every integer $1\le q\le M^{1/10}$
  and $0\le j<q$.
* Take $m$ times each center of Section 1 for $|m|\le K$.
* For each cycle with $M^{1/10}<q\le M$ and $\eta>H^{-4}$
  take $m\alpha+j/q$ for $|m|\le K$, $|j|\le J$.

All indices here are integers. The lists use respectively
$O(M^{1/5})$, $O(M^{h/(2+2h)}H^4)$, and $O(H^{18})$
frequencies. Each costs $O(B)$ bins, giving (1) for size
since $h>2/3$ by concavity and $1/2<1/\theta<2/3$.
For the last list the extra fixed power of $H$ is absorbed
by $M^{h/(2+2h)}$. The search is finite since
$$
 \eta\le q/(3\ln 2\cdot\min u).
$$
Thus the relevant minima are at most $M$ for the slope
list and at most $MH^4$ for the last list. Iterate each
possible minimum through $M$ odd steps. Comparisons of
rational multiples of $\theta$ with rationals reduce to
integer powers of two and three.

Use the norm squared $M^{-1}\sum_{i=0}^{M-1}|v_i|^2$,
equal to $\sum_k|\widehat v(k)|^2$. For a row
$a_i e(it)$ on an interval, zero elsewhere, with
$|a_i|\le1$ and variation at most $D$ inside the interval,
the squared norm outside radius $B/M$ about $t$ is
$O((1+D)^2/B)$. Summation by parts bounds a coefficient
by $O((1+D)/(M\|t-k/M\|))$ away from the center. Sum
inverse squares in successive rings one bin wide.

For a $q$-periodic row bounded by one on an interval and
zero elsewhere, with $q\le M^{1/10}$, the squared norm
outside the first list is $O(1/B)$. Indeed its circular
shift by $lq$ changes only $O(lq)$ terms at the ends
and the wrap. Average the squared norms of these differences
over $1\le l\le A=\lceil M/(Bq)\rceil$. The average is
$O(Aq/M)=O(1/B)$. At each excluded bin we have
$\|kq/M\|\ge Bq/M$, so the mean of
$|1-e(lkq/M)|^2$ is at least one by the geometric sum.
Parseval gives the assertion.

## 3. Approximation by a rotation

An observed interval consists of distinct odd sites followed
possibly by a cycle. Use the whole interval as distinct if
it contains no repeated site. Otherwise the cycle suffix
contains at least one lap. The first list handles a short
cycle since the bits have period dividing $q$. On each
remaining interval the total increase of $F$, including
the final step, is $O(1+M^{9/10})$ by Section 1.

Write $w(x)=\mathbf1_{\{\{x\}<2-\theta\}}$, with inner
braces denoting fractional part. Let $P$ be the convolution
of $w$ with the Fejér kernel
$(K+1)^{-1}|\sum_{j=0}^K e(jx)|^2$. Then $0\le P\le1$,
its coefficients at $|m|\le K$ are $O(1/(1+|m|))$ by
integration, and all others vanish. At distance at least
$\delta=1/H$ from both jumps the error is $O(1/(K\delta))$,
by integrating the kernel bound $O(1/(K\|x\|^2))$.
We claim that replacing $b_i$ by
$$
                 P(\log y+i\theta+F_i)                         \tag{3}
$$
on these intervals costs $O(1/H)$ in normalized squared
error.

Take blocks of length $L=\lceil M^{1/20}\rceil$. Discard
the final incomplete block and those on which $F$ increases
by more than $\delta$, including the step out. They contain
$O(L+LH(1+M^{9/10}))=o(M/H)$ dates. Otherwise the floor
difference gives $w$ at the stated argument except within
$\delta$ of a jump. Freeze $F$ at the first date when
counting these exceptions and enlarge the arcs by $\delta$.

To count uniformly in the starting angle, pigeonhole
multiples of $\theta$ to obtain coprime $a,b$ with
$1\le b\le\sqrt L$ and $|b\theta-a|\le2/\sqrt L$.
Since $|3^b-2^a|\ge1$ we have $|b\theta-a|\gg3^{-b}$,
so $b\gg\log L$. Each subblock of $b$ dates lies within
$2/\sqrt L$ of a translated $b$-grid point by point.
The exceptional dates thus number
$O((L/b)(b\delta+1)+b)=O(L/H)$. Together with the error
of $P$ this proves the claim.

## 4. Projecting the approximation

On the distinct interval $e(mF_i)$ has variation $O(K)$.
The second list at $\theta$ suffices by the first estimate
of Section 2, at cost $O(K^2/\sqrt B)$ in norm by summing
over modes.

On a cycle put $E_i=F_i-i(\alpha-\theta)$. This is periodic
on the continued suffix with variation at most $2\eta$
over one lap. When $\eta\le H^{-4}$ freeze $E_i$ at the
first value in (3), after writing $i\theta+F_i=i\alpha+E_i$.
The coefficient bound gives pointwise error $O(KH^{-4})$.
The frequencies $m\alpha$ are within $K/M$ of the second
list, leaving at least $B/M$ of radius to apply Section 2.

When $\eta>H^{-4}$ expand $e(mE_i)$ over the lap in
frequencies $j/q$ with $-q/2<j\le q/2$. For $j\ne0$
the coefficient is $O(K/|j|)$ by applying the circular
first difference and dividing by $|1-e(j/q)|$.
Truncation to $|j|\le J$ costs $O(K^2/J)$ in mean square
on a lap, hence at most twice this on the suffix by
covering it with full laps. Summing over $m$ costs
$O(K^2/\sqrt J)=O(H^{-2})$ in norm. The remaining
$O(KJ)$ terms have bounded coefficients and use the
last list. Their total norm off the list is
$O(KJ/\sqrt B)=O(H^{-4})$. Together with Section 3
this proves (1).

For a single row take the short-period threshold $H^8$,
$L=H^4$, and $\delta=1/\log H$. Discarded dates now have
fraction $O(H^4/M+H^{-4}\log H)$ and the grid has
$b\gg\log H$. The same argument costs $O(1/\log H)$ in
squared error. Use only the short period actually present,
or the exact long slope and its side frequencies, and
$\theta$ for the distinct part. At most $O(B(H^8+KJ))$
bins suffice.

## 5. The integer sum

At shortcut date $r$ let $J_r(y)$ count odd departures.
Induction gives $R^{J_r(y)}y=2^rT^ry$. An even departure
leaves the right side unchanged and an odd one applies $R$.
If both site and count agree for the neighbors, every
$V_i$ vanishes because $J_r\le r$. This agreement is
decided by $x\bmod 2^r$, since both sites then have the
same slope in the unread quotient whenever the counts agree.
On uniform residues the probability of failure is $O(r^{-1/2})$
by [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410, fair pair law]].
Passing to the octave costs $O(2^r/X)$ in probability.

The circular lag-two sum is
$M\sum_k\cos(4\pi k/M)|\widehat V(k)|^2$ by Parseval.
There are at most two wrap terms of absolute value at most
one. On failure the discarded energy is $O(1/H)$ by (1)
applied to the two rows. On agreement it is zero. Taking
the mean absolute error gives (2) since $M,r$ are both
comparable to $N$.
