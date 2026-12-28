---
name: theory/g0_cycles/L16051_occupation_of_disconnected_bands/_proof
desc: |
  Encode choices of integer levels on rotated phases.
  Equal bit sums force equal terminal sums. Count directly
  for long periods and use two scalar moments in the other
  range. Round bands and encode the exceptions by variation.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16051_occupation_of_disconnected_bands/_proof

***

Use the notation of
[[theory/g0_cycles/L16051_occupation_of_disconnected_bands/_index|L16051]],
$\theta=\log_2 3$ and $\eta=2\cdot10^{-6}$.
Only Section 3 uses the two scalar moments.

## 1. A list of possible integer levels

Write $\delta_i=\log(1+1/(3x_i))$. Over a lap,
$$
 \Lambda=(\ln2)\sum_i\delta_i>0,\qquad
 a/q-\theta=\frac1{3U\ln2}.
$$
The sites in a least lap are distinct, so summing the
reciprocals gives $\Lambda=O(\ln(K+1))$. Hence $U\to\infty$
with $K$, and $q\to\infty$ since $\theta$ is irrational.
Conversely $V\to\infty$ forces $K\to\infty$ since only
finitely many ratios $A/K\in(\theta,2]$ have bounded
denominator.

Call a list a sequence of finite nonempty sets $S_t$ of
nonnegative integers, $0\le t<n$, with
$$
                  m=\sum_{t<n}(|S_t|-1)\le0.4901n.
$$
Take any family of at most $V^\eta$ lists, common to the lap.
We prove that $O(KV^{-\eta})$ origins $i$ satisfy
$$
 x_{i+n}\le V^d,\qquad \lfloor\log x_{i+t}\rfloor\in S_t
       \quad(0\le t<n)                                       \tag{2}
$$
for some list in the family. We impose no initial height
restriction in this count.

Suppose at least $KV^{-\eta}$ origins qualify. At origin $i$
let $\sigma_t=\sum_{0\le j<t}\delta_{i+j}$.
Averaging $\sigma_n$ over a lap gives $n/(3U\ln2)$, so only
$O(KnV^{-1/2})$ origins have $\sigma_n>V^{-1/2}$.
For the other origins put
$$
 u=\{\log x_i\},\quad l_t=\lfloor\log x_{i+t}\rfloor,\quad
 p_t=\lfloor u+t\theta+\sigma_t\rfloor,\quad
 f_t=p_{t+1}-p_t=e_{i+t}+l_{t+1}-l_t.
$$
There are only $O(n)$ possible vectors $(p_0,\ldots,p_n)$.
Indeed divide $0\le u<1$ at each wrap of $u+t\theta$
and at the start of the preceding arc of length $V^{-1/2}$,
treating boundary points separately. The uncorrected vector
is constant on each cell. Only the dates in those preceding
arcs can change its entries, each by at most one. Two such
dates separated by $r>0$ require
$\|r\theta\|\le V^{-1/2}$, where the norm is distance to
the nearest integer. But $\|r\theta\|\gg3^{-r}$ since
$3^r$ differs by at least one from the power of two with
nearest exponent and those two numbers are comparable.
Thus $r\gg\log V$ and only a bounded number of entries
can change on each cell.

## 2. Terminal labels and the elementary count

Put $H=\lceil d\log V\rceil$ and, for any row satisfying (2),
$$
 Z_t=2^{H-l_t}x_{i+t},\qquad M_t=2^{H-l_t},\qquad
          2^{f_t}Z_{t+1}=3Z_t+M_t.                           \tag{3}
$$
These numbers may be dyadic rationals, but $Z_n$ is an
integer in $[2^H,2^{H+1})$ and $2^{H+1}\le4V^d$.
For a common list, encode each choice at date $t$ with
$|S_t|-1$ indicator bits, using the zero vector for the
last choice. Then $M_t$ is affine in these bits.

Take rows with the same list and vector $p$. For two
ordered $h$-tuples of such rows with equal sums of the
$m$-bit vectors, subtract the sums of (3). The forcing
cancels. Thus the difference of the terminal label sums
is a multiple of $3^n$ in $\mathbb Z[1/2]$, hence also in
$\mathbb Z$ since the difference is integral. For $h\le10$
its magnitude is less than $3^n$ by the choice of $n$.
It vanishes. For $h=1$ the odd part of the terminal label
recovers $x_{i+n}$, which identifies the origin modulo $K$.

Discard the large corrections from Section 1 and assign
each remaining origin one witnessing list. Counting possible
bits therefore gives
$$
  KV^{-\eta}/2 \le O(n)V^\eta 2^{0.4901n},\qquad
  \frac{\log K}{\log V}
    \le 0.4901d/\theta+2\eta+o(1)<0.31 .
$$
This proves the list estimate in the elementary range.

## 3. Counting on a reduced block with the scalar hypotheses

Assume now $V\le Cq^{98/19}$ and the scalar estimates (1)
of the statement. Under the same excess of origins, write
$s=\log q/\log V$. Then
$$
                    19/98-o(1)\le s<0.31.                    \tag{4}
$$
Partition the lap into $K/q$ blocks of $q$ terminal dates,
extending each by $n$ earlier dates. Since $n=o(q)$, the
sum of $\delta$ over all extended blocks is at most
$2\Lambda/\ln2$. The fraction of blocks with sum above
$qV^{-1+3\eta}$ is $O(V^{-3\eta})$. Hence some remaining
block contains at least $qV^{-\eta}/2$ qualifying terminals.
Its rows have $\sigma_n\le V^{-1/2}$ by (4).

Index its terminal dates by $0\le j<q$ and denote the
first site by $x_*$. The log at date $j$ is
$$
      \log x_*+ja/q-E_j+O(qV^{-1+3\eta}),
$$
where $E_j$ is the integer sum of the first $j$ durations.
This follows from the bound on the block corrections and
$a/q-\theta=1/(3U\ln2)$. Set $r_j=ja\bmod q$ in $[0,q)$.
The $r_j$ are distinct. Taking fractional parts requires
only a bounded number of integer adjustments to
$\{\log x_*\}+r_j/q+O(qV^{-1+3\eta})$. For a common
adjustment this gives
$$
              Z_n(j)=C_0(2^{r_j/q}+O(qV^{-1+3\eta}))
$$
with the same $C_0>0$. Select a common adjustment, list,
and $p$ vector retaining $J\ge q V^{-2\eta-o(1)}$ rows.

For $h=6,10$ let $d_h=\log(4^h/\binom{2h}h)$.
Among these $J$ rows at least
$$
                     J^{2h}2^{-md_h}                          \tag{5}
$$
ordered pairs of $h$-tuples have equal sums of bit vectors.
Indeed put $e(z)=\exp(2\pi i z)$, let $F(t)$ be the mean of
$e((w-\mathbf1/2)\cdot t)$ over their bit vectors $w$, and
let $G(t)=\prod_{a=1}^m\cos(\pi t_a)$. On the unit cube,
$$
            \int FG^{2h-1}=\int G^{2h}=2^{-md_h}.
$$
Expansion gives the same central coefficient for either
bit, since the two middle coefficients of order $2h-1$
are equal. Hölder gives $\int|F|^{2h}\ge2^{-md_h}$.
Orthogonality of integral frequencies proves (5), also
valid with no bits.

By Section 2 the corresponding signed sums $z$ of the
$2^{r_j/q}$ satisfy $|z|\le C_h qV^{-1+3\eta}$.
Take $k=3,4$ for $h=6,10$ respectively, and set
$T=\min(q^k,V^{1-3\eta}/(2C_h q))$. The weight
$$
 \frac1T\int_{-T}^T (1-|t|/T)e(tz)\,dt
       =\left(\frac{\sin(\pi Tz)}{\pi Tz}\right)^2
$$
equals one at zero, is nonnegative everywhere, and is
at least $4/\pi^2$ on these sums. Summing over all ordered
grid tuples and applying (1) bounds (5) by
$O(q^{2h+o(1)}/T)$. Taking logs to base $V$ gives
$$
     \min(ks,1-3\eta-s)
        \le 0.4901d\,d_h/\theta+4h\eta+o(1).
$$
The right sides are eventually below $0.6647$ and $0.7750$.
Indeed $\theta>1.584962$, $d_6<2.148251$, $d_{10}<2.504739$.
For a rational check at $x=2,3,4^h/\binom{2h}h$, sum
$2r^j/j$ over odd $j\le119$ with $r=(x-1)/(x+1)$.
The remaining part of $\ln x$ is between zero and
$2r^{121}/(121(1-r^2))$. Using (4) first gives
$s<0.6647/3$ and then $s<0.7750/4<19/98$ with a fixed
gap, a contradiction. This completes the list estimate.

## 4. From unions to a small family of lists

Count origins with $x_i\le V^{11}$ and $x_{i+n}\le V^d$
where at most $10^{-9}n$ of the first $n$ logs miss their
assigned unions under some allowed partition. Keep the same
piece and interval caps as in the statement. Ignore the
$O(KnV^{-1/2})$ origins with large corrections.
All logs lie in $[0,11\log V+n]$ since $x_{j+1}\le2x_j$.

Record the cuts. Intersect the intervals with the height
range and round endpoints outwards to the mesh $n^{-2}$.
Record $u$ to this same mesh as $u'$. This costs
$n^{O((B+1)\sqrt n)}=V^{o(1)}$ choices in all.
Remove pieces shorter than $n^{1/4}$, losing at most
$n^{3/4}$ dates, and remove the dates with
$\{u'+t\theta\}$ within $3n^{-2}$ of a wrap.
At each remaining date include all integers $l\ge0$
for which $l+\{u'+t\theta\}$ is in the rounded union
enlarged by $3n^{-2}$ on both sides of each interval.
This includes the actual level at every retained hit,
since $|u-u'|+\sigma_t\le 2n^{-2}$ for large $n$.

On every piece of length $P\ge n^{1/4}$, the proportion
of phases in any circular interval differs from its length
by $O(1/\log n)$ uniformly in the initial phase and
endpoints. To see this, the pigeonhole principle on
$\lfloor\sqrt P\rfloor+1$ phases gives a rational $a'/b'$
in lowest terms with $1\le b'\le\sqrt P$ and
$|b'\theta-a'|\ll P^{-1/2}$. Section 1 gives
$b'\gg\log P$. In successive blocks of $b'$ dates the
phases stay within $O(P^{-1/2})$ of a translated regular
$b'$-grid. Counting grid points and allowing for one
incomplete block yields the estimate. In particular the
wrap removal costs $o(n)$ dates. For one real interval
the number of integer lifts of a phase is the floor of
its length plus an arc indicator, up to endpoint choices.
Counting both endpoints for an upper bound also covers a
singleton. The summed list size over retained dates is
at most $(1.49+o(1))n$, since the error per interval
per piece is $O(P/\log n)$ and $B=o(\log n)$.

Encode the removed dates and all misses by their positions
and their exact levels. Eventually their number $r$ is at
most $2\cdot10^{-9}n$. The sum of absolute increments
of the selected levels, starting from zero, is bounded
by that for all levels starting from zero. The latter
is at most $2n+22\log V<40n$ since rises are at most
one and levels are nonnegative. Thus for fixed $r$ the
number of encodings is at most
$$
                    \binom nr 2^r\binom{40n+r}r .
$$
For $r>0$ this is at most $(738(n/r)^2)^r$, using
$\binom ar\le(ea/r)^r$ with $e<3$. This bound increases
with $r\le n$. At the indicated cap its binary log is
less than $70\cdot2\cdot10^{-9}n$ since
$738(5\cdot10^8)^2<2^{70}$. Summing over $r$ costs
less than $2^{0.0000002n}$ choices for large $n$.

Use singleton lists at the encoded dates. For every
realized row the other sets are nonempty, and the excess
over one per date is at most $(0.49+o(1))n+r<0.4901n$.
The total family has at most $V^\eta$ lists. Sections 1–3
therefore bound the number of these origins by $O(KV^{-\eta})$.

## 5. Trimming and limits

For a failure of the second window conclusion, take a terminal
at the designated low date in the last $N-n$ sites.
The preceding $n$ dates start at a site at most $V^{11}$
by growth from the first site. For a failure of the first
conclusion take the first and last dates with site at most
$V^d$. The prefix and suffix beyond them count entirely
as misses. Thus these dates have distance at least
$N-1-10^{-9}n\ge n$. The $n$ dates preceding the last
again start at a site at most $V^{11}$ by growth from the
first low site. Restricting the partition preserves its
caps. Each trimmed origin costs at most $N$ choices of the
original origin, and $NV^{-\eta}=o(V^{-10^{-6}})$.

Finally fix a finite union of bounded open intervals of
total length below $1.49$. For $V=U$ its translate by
$\log U$ lies in $[0,d\log V]$ eventually. Use one
piece throughout each window. Every lap date occurs in
$N$ windows, so averaging gives a fraction of misses at
least $10^{-9}n(1-o(1))/N$, eventually above $10^{-10}$.
By weak convergence the limiting probability of the open
union is at most $1-10^{-10}$, as follows by approximating
its indicator from below by bounded continuous functions.
If a Borel set of length less than $1.49$ had full mass,
cover it by countably many bounded open intervals of total
length below $1.49$. Some finite subunion would have mass
greater than $1-10^{-10}$, a contradiction.
