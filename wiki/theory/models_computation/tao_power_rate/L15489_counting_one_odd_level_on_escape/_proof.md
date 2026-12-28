---
name: theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_proof
desc: |
  Cut inverse paths at successive minima taken from the right.
  At each odd level only logarithmically many future minima
  per octave are possible when the least units grow exponentially.
tags: []
sources: []
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_proof

***

For [[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_index|L15489]]
we first prove (2) using inverse blocks and the uniform
arrival estimate. For (1) we then cut each path at its least
future odd value. The endpoint $s=1$ uses first entries into
a forward orbit.

Use the notation of the [statement](_index.md), including
binary logarithms. Set
$$
 \chi(s)=\log_2 L(s),\qquad p_s=1-2^{-s}.
$$
For $0<s\le1$ we have $\chi'(s)=\theta-1/p_s<0$.
Since $\chi(1)=0$, we have $\chi(s)\ge0$ there.

## 1. Inverse excursions

Starting at a positive integer $y$ read bits $e_i$ in inverse
order. A zero doubles the current value and a one takes $v$
to $(2v-1)/3$, requiring integrality. Write
$$
 k_i=\sum_{t=1}^i e_t,\qquad d_i=i-\theta k_i.
$$
At length $H$ and $k_H=n$ let $N(H,n,y)$ count such
words with $d_i\ge0$ throughout, including $d_0=0$.
The bound we need, uniform in $n,y$ for each fixed
$0<s\le1$, is
$$
 N(H,n,y)\le 2^{s(H-\theta n)+\chi(s)n+o_s(H)}.               \tag{3}
$$

The $d_i$ are all distinct. List the dates $a$ with
$d_a<d_i$ for every $i>a$ through $H$. The list begins
at $0$ and ends at $H$. Call each interval from one listed
date $a$ to the next $b$ an excursion. Then $b$ minimizes
$d$ on $[a+1,H]$, so
$$
 0<d_b-d_a\le1,\qquad d_i\ge d_b\quad(a<i\le b).
$$
If the values at the two dates are $v$ and $w$, expanding
the inverse steps gives
$$
 w=2^{d_b-d_a}v-\frac13\sum_{i=a+1}^b e_i2^{d_b-d_i}.
$$
Thus for given $v$, length $h=b-a$, and count $k_b-k_a$,
the possible integers $w$ lie in an interval of length at
most $h/3$. Each $w$ determines the bits by forward iteration.
Even allowing every count, the number of excursions from $v$
of that length is at most $(1+h)^2$.

## 2. Short blocks

On a string of length $h$ split into full blocks of fixed
length $\ell$, prescribe each block count $\ell p_I$.
Write $H_2$ for binary entropy, with $0\log_2 0=0$,
and let $f(p)=\max(0,H_2(p)-\theta p)$. Uniformly in the
integer target, the log count is at most
$$
 \sum_I\ell f(p_I)+o_\ell(h).                                 \tag{4}
$$
Indeed encode zero by $E$ and one by $EO$, where $E$ doubles
and $O$ takes $v$ to $(v-1)/3$. No two $O$ letters touch,
each block has $\ell$ letters $E$ and at most $\ell$ letters
$O$, and the encoding is injective. For $k$ ones the value
after the string has the form
$$
 2^h 3^{-k}\left(y-\sum_{j=1}^k3^{j-1}2^{-a_j}\right)
$$
where $a_j$ is the position of the $j$th one. Thus integrality
restricts the sum to the single class $y\bmod 3^k$. Apply the
maximum norm bound of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
with all weights one and the whole alphabet of each prescribed
count. Its block factor is at most
$\max(1,3^{-\ell p_I}\binom{\ell}{\ell p_I})$,
which is at most $2^{\ell f(p_I)}$. The encoded total length
is between $h$ and $2h$, giving (4).

For every $0\le p\le1$, the tangent to $H_2$ at $p_s$ gives
$$
 \begin{aligned}
 H_2(p)-\theta p&\le s(1-\theta p)+\chi(s)p,\\
 f(p)&\le s(1-\theta p)+\chi(s)p+s(\theta p-1)_+ .
 \end{aligned}                                                 \tag{5}
$$
The second line follows since its right side is nonnegative.

## 3. Controlling the total drop on blocks

Fix $0<\epsilon<1/10$ and an integer $R>1/\epsilon$.
Choose integers
$$
 m_1<\ell_1<m_2<\ell_2<\dots<\ell_R<m_{R+1}
$$
with each successive ratio of smaller to larger at most
$\epsilon$.
Take $m_1$ large enough that $\log_2(1+m)/m\le\epsilon$
for $m\ge m_1$. After choosing each $\ell_i$, take $m_{i+1}$
so large that (4) at $\ell_i$ costs at most $\epsilon h$ in
error for $h\ge\epsilon m_{i+1}$. These choices precede
the limit in $H$.

For each word, some $i$ has total excursion length at most
$\epsilon H$ among lengths in $(m_i,m_{i+1}]$. This follows
by summing over the disjoint length ranges. Fix such an $i$
and write $m=m_i$, $\ell=\ell_i$, $M=m_{i+1}$.
Specify the endpoints of all excursions longer than $M$.
There are at most $H/M$ such excursions, so two ordered
subsets of the dates suffice. Including the choice of $i$,
the log cost is at most
$$
 \log_2 R+2(H+1)H_2(1/M)
     =O(\epsilon H)+O_\epsilon(1).
$$
Here $H_2(1/M)\ll\log_2(1+M)/M$. Counting the long excursions
themselves by Section 1 costs at most $2\epsilon H$ bits.

The remaining bits form at most $1+H/M$ fragments.
Split each into $\ell$-blocks and a remainder. Discard the
remainders and the full blocks of fragments where their
combined length is below $\epsilon M$ per fragment.
Their total length is $O(\epsilon H)+O_\epsilon(1)$.
Count these discarded bits without restrictions.
Specify the odd count of each retained block at further
log cost at most $H\log_2(1+\ell)/\ell\le\epsilon H$.

For every realizable specification the retained blocks obey
$$
 \sum_I\ell(\theta p_I-1)_+\le2\epsilon H.                    \tag{6}
$$
In a realizing word only the first excursion meeting the
block can contribute a net drop. Each later full excursion
has positive gain, as does a partial excursion starting at
its left endpoint. If the first excursion has length at most
$m$, charge at most $m$ for this drop, since steps have size
at most one. Otherwise charge its intersection length with the
block. The first charges total at most $mH/\ell$, and the others
use disjoint pieces of excursions of lengths in $(m,M]$.
This proves (6) without specifying the shorter excursions.

Apply (4) separately on the retained part of each fragment.
Each estimate holds for every integer target at the start
of that part, so the numbers of choices multiply in inverse
order as upper bounds. Drop all further path requirements
when applying them. By (5) and (6) the log cost on the
retained blocks is bounded by the sum on them of $s$ times
the gain plus $\chi(s)$ times the odd count, with error
$O(\epsilon H)$. Restoring the linear terms on long excursions
only increases the bound because both terms are nonnegative.
Restoring them on the trivially counted bits costs at most
$O_s(\epsilon H)+O_{\epsilon,s}(1)$. Taking $H\to\infty$
and then $\epsilon\to0$ proves (3).

## 4. Summing at a fixed odd depth

An inverse gap of length $g$ consists of $g-1$ doublings
and one inverse odd step. Thus the suffix condition in (2)
gives $d_i>0$ at each nonempty gap boundary and throughout
each gap. Multiply (3) by $(3^n/2^H)^s$ and sum over
$n\le H\le Cn$ to obtain at most $2^{n\chi(s)+o_s(n)}$
for fixed $C=C(s)$. For longer durations, using all words
costs at most
$$
 3^{sn}\sum_{H>Cn}\binom Hn 2^{-sH}
 \le 3^{sn}2^{-sCn/2}
       \frac{2^{-sn/2}}{(1-2^{-s/2})^{n+1}}.
$$
This decays exponentially in $n$ for sufficiently large $C$.

For the lower bound take $H$ nearest $n/p_s$. Use
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
at the constant profile $p=n/H$. For fixed $s$, these fractions
eventually lie in a compact subinterval of $(0,p_*)$ for its
threshold $p_*>1/2$. At every unit $y$ this gives unit starts
$x$ with $T^H x=y$, $n$ odd departures, and $T^i x>y$ for
$i<H$, numbering
$$
             2^{H(H_2(p)-\theta p)+o_s(n)}.
$$
Since $x,y$ are odd this is the $n$th odd return. A suffix
of $i>0$ returns of duration $h$ from $v$ to $y$ has
$y>3^i2^{-h}v$ by the positive offset. Hence $v>y$ enforces
the suffix condition. The first inequality of (5) is an
equality at $p_s$, so after weighting, these starts alone
give $2^{n\chi(s)+o_s(n)}$ uniformly. This proves (2).

## 5. Levels on one escape

Fix $u$ as in (1). Odd paths meeting its orbit never repeat.
The label $j=b-a$ is well-defined, since two meetings with
different labels would force a repetition after advancing
them to the same time on the path from $x$. Two paths on
the same level meet after equally many odd returns. The
successor $Sx$ has level $j+1$.

Forwarding $u$ gives units on all nonnegative levels. To go
back one level from a unit $y$, choose $g=1$ or $2$ with
$2^g y\equiv1\bmod 3$. If $2^g y\equiv1\bmod9$, increase
$g$ by two. Then $(2^g y-1)/3$ is an odd unit predecessor.
Also $Sx+1\le3(x+1)/2$, so $1\le V_j\le(3/2)^j(u+1)$
for $j\ge0$. This proves $0\le\eta\le\theta-1$. Replacing
$u$ by a unit on level $j$ replaces each $V_i$ by $V_{i+j}$,
leaving $\eta$ unchanged. Thus it suffices to prove (1) on
$Z_0$.

We have $\chi(\theta-1)=(\theta-1)^2$, $\chi(1)=0$, and
$\chi$ strictly decreases. This gives the unique root
$\sigma$. For $0<s<\sigma$ choose arbitrarily large $n$
along which $\log_2 V_n=\eta n+o(n)$. All the unit arrivals
counted in (2) into $V_n$ lie on level zero. Each has
$x\le V_n2^{H_n(x)}/3^n$. Their total reciprocal $s$-mass
is at least
$$
          V_n^{-s}2^{n\chi(s)+o_s(n)}
              = 2^{n(\chi(s)-s\eta)+o_s(n)}.
$$
This tends to infinity. No sum across different depths is
needed.

## 6. Upper bound using ordinary minima

For $\sigma<s<1$ choose $0<\eta'<\eta$ with
$\chi(s)<s\eta'$. Then every odd $z$ on level $n\ge0$
satisfies
$$
                   z\ge c2^{\eta' n}                           \tag{7}
$$
for some $c>0$ depending on $u,\eta'$. This follows for
units by the definition of $\eta$. If $3\mid z$, the unit
$4z+1$ has the same successor and therefore the same level.

Each $x\in Z_0$ has a unique least future odd site
$z=S^n x$, including time zero. Let $M_n$ be the set
of these $z$ on level $n$. For $z\in M_n$ put
$$
        A(z)=z\prod_{i\ge0}\left(1+\frac1{3S^i z}\right).
$$
This product exists on all nonnegative levels by (7).
For $z\in M_n$, each $S^i z$ is at least both $z$ and
$c2^{\eta'i}$. Split the sum of reciprocals at the first
$i$ for which $c2^{\eta'i}\ge z$. The earlier terms cost
$O(\log_2(2z)/z)$ and the remaining geometric sum costs
$O(1/z)$. Bounding the log product gives
$$
                  0\le A(z)-z\ll\log_2(2z).
$$
The exact rule $A(Sz)=3A(z)/2^{g(z)}$ implies that the
ratio of any two $A$ values at the same level is an integral
power of two, by forwarding to a common odd site. Thus
each octave $[U,2U)$ on level $n$ contains members of $M_n$
of only $O(1)$ different completed heights. For each height
there are $O(\log_2(2U))$ possible integers $z$. Summing
octaves from (7) upwards gives
$$
             \sum_{z\in M_n}z^{-s}\ll (1+n)2^{-s\eta'n}.       \tag{8}
$$

For each path from $x$ to its minimum $z$ at $n>0$,
the earlier odd sites exceed $z$. As in Section 4, all suffix
multipliers are below one. Moreover $z$ is a unit and
$$
 \frac zx=\frac{3^n}{2^{H_n(x)}}
           \prod_{i<n}\left(1+\frac1{3S^i x}\right)
   \ll\frac{3^n}{2^{H_n(x)}}(1+n)^{1/3}.
$$
Indeed the odd sites are distinct positive integers, so
the sum of their reciprocals is at most the $n$th harmonic
sum.
Combining (2) and (8), the total reciprocal $s$-mass
at this minimum date is at most
$$
       O\left((1+n)^{1+s/3}\right)
       2^{n(\chi(s)-s\eta')+o_s(n)}.
$$
This is summable. Equation (8) handles $n=0$ as well.

## 7. The reciprocal sum and the count

At $s=1$ take $Y=\{S^i u:i\ge0\}$. Each fixed iterate of
$S$ is injective on $Y$. The first visit to $Y$ of any
$x\in Z_0$ occurs at date $i$ if its site is $S^i u$.
Consequently the elementary first-entry bound in
[[theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths/_index|L14430]]
at power one gives
$$
 \sum_{x\in Z_0}\frac1x\le\sum_{y\in Y}L_Y(y)\ll1.
$$
Here $L_Y(y)$ is the supremum over depths of the reciprocal
sum reaching $Y$ for the first time at $y$ at that depth.
Power one lies strictly above $H_2(1/\theta)$, as required.
This includes $\eta=0$.

For $s>1$ convergence follows from the full integer sum.
Any convergent reciprocal $s$-sum bounds the count through
$X$ by $O(X^s)$. Conversely a count $O(X^t)$ with $t<s$
gives convergence by summing over octaves. These comparisons
also apply to the unit subset, proving (1).
