---
name: theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_proof
desc: |
  Cover every first contraction by dated comparison
  paths and exhibit strict inverse paths at interior
  dates. Trim the blocks in time to prevent counted
  mergers between their retained classes.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_index|the growing window laws]].
Write $W_t=t-\theta J_t$ for the displacement, distinct
from the label $W$. Put $\kappa=2\sqrt\gamma\,\beta$,
$\sigma_B=\sqrt B/\kappa$. Strict concavity and the
values at $1/2$ and $1/\theta$ give uniqueness of $p_*$.
In fact $H_2(3/5)>\theta(3/5)$ since $5^5>4\cdot3^6$,
and $19/12<\theta<8/5$ by integer powers. Thus $C>20$,
$B>0.92 b$ eventually, and $1/\gamma<5$.

## 1. Covering the window and filling the interior

Fix $C'>C$ so close that $C'L<142b/95$ eventually.
With probability tending to one every first contraction
occurs by $\lfloor C'L\rfloor$ by
[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_index|L16096(c)]].
Always $\tau\ge L$. For every date $d\ge L$ put
$$
 k_d=\lfloor(d-L)/\theta\rfloor,\quad
 U_d=d-\theta k_d,\quad Q_d=2^{-U_d}x,\quad
 a_0=\lceil4\log B/\theta\rceil .
$$
Use these candidate sites and counts at date $d$.
$$
         \lfloor3^i Q_d\rfloor+j,\qquad k_d+i,\qquad
       i\in\{0,a_0\},\quad |j|\le B^6.                         \tag{3}
$$
All indices and shifts are integral. Compare by following
$T$ from this date and adding the actual odd departures
to the initial count.

Indeed writing $e_i$ for the departure parity, iteration
from a start $y$ gives
$$
 T^d y=2^{-W_d(y)}y+\tfrac13
             \sum_{i<d}e_i\,2^{W_i(y)-W_d(y)}.                 \tag{4}
$$
At first contraction $L\le W_d<L+1$ so $J_d=k_d$
since $\theta>1$. All earlier displacements are smaller.
The site lies in $[Q_d,Q_d+1+d/3]$, hence is covered
at $i=0$ for every relevant $d=O(b)$.

Conversely for $d/L$ in a compact subinterval of
$(1,C)$ set $n=k_d+a_0$ and $A_d=2^{U_d}3^{-a_0}
\asymp 2^L/B^4$. Choose a positive odd integer $v_d$
prime to three within four of $(x+2^{L-1})/A_d$.
This is a site in (3), with $i=a_0$. Write
$p_d=(1-L/d)/\theta$, so $n/d=p_d+O(\log B/L)$
stays in a compact subinterval of $(0,p_*)$.
By [[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
at the constant profile $n/d$, at least
$$
  2^{dH_2(n/d)-\theta n-o(L)}
     =2^{L-d(1-H_2(p_d))-o(L)}                                \tag{5}
$$
starts reach $v_d$ with this count and all earlier
sites strictly above $v_d$, uniformly on this range.
Here $\log B=o(L)$ and $L\asymp d$. For each such
path (4) applied to every suffix implies $W_i<W_d$
for $i<d$, since the suffix multiplier must be less
than one. Thus $A_d(v_d-d/3)\le y\le A_d v_d$,
placing every start in the window. Call this comparison
path the witness at $d$. We have $W_d=U_d-\theta a_0<L$.
The witness is used before first contraction.

## 2. Transfer to a block

Use blocks $d=d_0+r$, $0\le r\le m=\lfloor K\sqrt B\rfloor$
for fixed $K>0$. Consecutive blocks start $m$ apart.
Allow the last one to overhang the covered interval.
Set
$$
 V=\lfloor Q_{d_0}\rfloor,\qquad B_0=b-U_{d_0}=B+O(1),
 \qquad c_r=k_{d_0+r}-k_{d_0}=r/\theta+O(1).
$$
Then $c_r\ge0$ and $Q_{d_0+r}=3^{c_r}2^{-r}Q_{d_0}$
with multiplier between $1/3$ and three. After
subtracting the common count $k_{d_0}$ and time $d_0$,
(3) is contained in (1) of
[[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_index|L16149]]
with $A=8$, since replacing $Q_{d_0}$ by $V$ costs
$O(B^4)$ in the site. Use that entire enlarged block.
The distribution of $V$ differs from uniform on the
integer octave of log height $B_0$ by
$O(2^{-L}+2^{-B})$ in total variation. Each full cell
has $2^{U_{d_0}}+O(1)$ preimages and there are at most
two incomplete cells. This error remains negligible
after multiplying by any fixed power of $B$.
L16149 allows the choice of a witness shift to depend
on the original $x$, since its agreement statements
hold simultaneously over all nonempty selections.

Use $O(1+f/K)$ blocks from $L$ through $C'L$.
By (3) of L16149, for every fixed $\delta>0$ the
chance of some minimizing time from its birth differing
from $B/\gamma$ by more than $\delta L$ is at most
$$
        O_{K,\delta}\big(f(f^{-2}+B^{-4})\big)+o(1)=o(1).
$$
Similarly the maximum minimizing site is at most
$f^a$ with probability tending to one, since
$f^{1-a\eta}\to0$. Here $f=O(\sqrt B)$. These
bounds work for arbitrarily slow growth of $f$.

For first contractions and strict witnesses every
earlier site was at least $2^B$ by (4) since the
earlier displacements were below $L$. The log of
the minimizing tilted value from the birth, with
the absolute date used, is at most
$$
      (C'L+B/\gamma+o_{\Pr}(L))/16+a\log f<B
$$
with probability tending to one, by the bounds at
the start of the proof. No earlier site can win.
Nor can any earlier site belong to $F$. Since the
minimizing date is the first visit to $D$, as used
in L16149, the entire record transfers to the actual
start. This proves (2) and the same time and site
comparison for all witnesses. Synchronization between
actual starts represented in any blocks is equivalent
to equality of the adjusted continuations at some
common absolute date, since earlier agreements persist.

## 3. Two bounds used in summing the blocks

First, for each fixed $R$ there is a finite constant
$D_R$ such that two permanently joined starts with
$\Lambda\le R$ in this window satisfy
$$
                         |h_1-h_2|\le D_R.                     \tag{6}
$$
At a minimum with site $z$ each earlier $T^i y$ is
greater than $2^{(h-i)/16}z$. In the product formula
for $T^h y$ the log correction
$\sum_{i<h,\ e_i=1}\log(1+1/(3T^i y))$ is therefore
bounded by a constant. As $\log y=b+O(1)$,
$\theta J_h=h-b+O_R(1)$. If the two residual paths
intersect without a repeat their time lag is unique.
Indeed two different lags would imply a repeat on
the common forward path. There are only finitely many
pairs of sites at most $R$. Otherwise the continuations
ultimately share a cycle, with odd fraction $p<1/\theta$
by the strict positive correction on a full lap.
At a sufficiently late common date $t$ each total
count is $J_h+p(t-h)+O_R(1)$ since the finite list of
eventually cyclic starts has bounded transients and
periods. Equality gives $(1/\theta-p)(h_1-h_2)=O_R(1)$.
The finitely many cycles involved prove (6).

Second, let $N(D_0)$ count Brownian endpoints from
$[0,D_0]$ at time one in L16149. Then
$$
       \mathbb E|N(D_0)-D_0/\sqrt\pi|=o(D_0)
                              \quad(D_0\to\infty).              \tag{7}
$$
We give the argument to avoid any extra variance
hypothesis. For integer $D_0$ add the image counts
minus one over successive unit intervals. This gives
$N(D_0)-1$ exactly by order and the shared endpoint.
Each summand has mean $1/\sqrt\pi$ by L16149, proof
Section 5. Truncate each at a fixed level $J$.
For two intervals with gap $g>0$, couple their systems
to independent ones until a cross contact. The first
possible contact is between the two inner endpoints,
so the cost is at most $1-\operatorname{erf}(g/2)$ by
reflection. This coupling holds first for finite grids
by the rule for coalescence and the Markov property.
Pass to bounded truncations on dense sets by increasing
the grids. Hence the absolute covariance is at most
$2J^2(1-\operatorname{erf}(g/2))$, summable over integer
gaps. The variance of the truncated sum is $O_J(D_0)$.
Remove the truncation by the identical integrable
one-interval laws and let $J$ increase after $D_0$.
The last incomplete interval costs $O(1)$ in expectation.
This proves (7). For a label set of probability $p$,
independent marking gives (7) with center $pD_0/\sqrt\pi$
and the corresponding marked count, by the conditional
binomial variance.

The same estimates hold if only endpoint positions
in $[\sqrt{D_0},D_0-\sqrt{D_0}]$ are retained. Indeed
restricting the starting interval to
$[2\sqrt{D_0},D_0-2\sqrt{D_0}]$ loses $O(\sqrt{D_0})$
images in expectation by the mean formula. Unless
one of the two extreme paths deviates by at least
$\sqrt{D_0}$, all these images are retained by order.
This event has vanishing probability, and (7) gives
$\mathbb E[N(D_0)\mathbf1_{\rm event}]=o(D_0)$.
The same loss bound applies to the marked count.

## 4. Counting entries and identifications

For each block take one entry per permanent class of
the enlarged family, and keep the list across blocks
with repetitions. Set $D_0=\kappa K$. A block is good
when its minimizing dates identify its classes, each
class has a common record, and, on an interior block,
the witnesses from every date together represent
every class. Here interior means a full block in
$$
                     [(1+\delta)L,(C-\delta)L]                 \tag{8}
$$
for fixed small $\delta>0$. By L16149(a) a block is
bad with probability $o(1)$ for fixed $K,\delta$,
uniformly in its origin. By the second moments from
L16149(b) its expected number of classes and records
on the bad event is $o(1)$, counting each separately.
Thus the total of both on bad blocks is $o_{\Pr}(f)$.
We do not require every block to be good.

The expected absolute deviation of the class count of
one block from $D_0/\sqrt\pi$ is $o(K)+o_B(1)$, where
$B$ tends to infinity first. Indeed at fixed $K$
use convergence in distribution and bounded second
moments, then use (7) as $K\to\infty$. The estimate
is uniform in origins since L16149 holds along every
sequence of the permitted parameters. Thus if $S$
is the full list length, for any fixed positive
tolerance
$$
          S/f\ \text{is within that tolerance of}\
             (C'-1)\kappa/\sqrt\pi                              \tag{9}
$$
except with probability tending to zero in these
successive limits. To see this, sum the absolute
errors in expectation over $(C'-1)L/m+O(1)$ blocks
and use Markov's inequality. No joint limit across
actual blocks is used. All actual classes are covered
on the high probability event of Sections 1 and 2.
The same upper bound for distinct records uses one
record per good entry and the bad record estimate.

For a lower count keep good interior entries with
$\Lambda\le R$ and
$$
       (h_{\rm abs}-d_0-B/\gamma)/\sigma_B
                         \in[\sqrt{D_0},D_0-\sqrt{D_0}],        \tag{10}
$$
where $h_{\rm abs}$ is the minimizing date including
the block origin. Take $K$ large. All retained entries
have actual witnesses on the transfer event of Section 2.
The time intervals for different blocks are disjoint
with gaps at least $2\sqrt{D_0}\sigma_B-1$ since
$m=D_0\sigma_B+O(1)$. For fixed $R$ this gap exceeds
$D_R$ for large $B$. Thus (6) and good-block agreement
show that all retained entries represent different
actual classes and have different minimizing dates.

For any fixed restriction $W\in E$ let
$p_R=\mu\{W\in E,\ \Lambda\le R\}$. The expected
absolute deviation of the retained count with this
restriction on one interior block from $p_R D_0/\sqrt\pi$
is $o(K)+o_B(1)$ by (7) with trimming, L16149 and
the bad-block estimate. There are no atoms at the
boundaries in (10), since the endpoints come from
countably many starts with continuous marginals.
The test $\Lambda\le R$ is a function of the discrete
label. Summation as for (9) gives, with arbitrary
fixed tolerance in the same successive limits, the
normalized retained count
$$
                     (C-1-2\delta)p_R\kappa/\sqrt\pi .         \tag{11}
$$
For the full label set send $R\to\infty$, $\delta\to0$
and $C'\downarrow C$ after these limits. The upper and
lower constants for classes, pairs and records agree
at $(C-1)\kappa/\sqrt\pi=cw$. This proves convergence
in probability, since those actual quantities do not
depend on the auxiliary parameters.

## 5. Empirical labels and arbitrary representatives

For clarity fix a desired small error fraction. By (9)
and (11) the number of entries outside the retained list,
divided by $f$, can be made smaller than that fraction
except with arbitrarily small limiting probability.
The same is true of their total number of distinct
records by the bad-block bound. Each retained entry
has an actual class, and these classes are distinct.
An actual member of such a class can be represented
elsewhere only by an omitted entry. Each such entry
can affect at most one retained class, since all starts
represented by an entry permanently agree. Thus except
for at most the number of omitted entries each retained
class has its common record for **all** members.
Since the retained minimizing dates are distinct, an
extra record from an omitted entry can also affect
uniqueness at at most one retained date. The number
of actual classes outside the retained classes is at
most the number of omitted entries. These observations
give the $o_{\Pr}(f)$ assertion in (a) and control
arbitrary choices of representatives for all three
lists, including on records with repeated pairs.

To include a fixed interval of $q$ positions in (11),
use only blocks whose birth dates, under the map
$d\mapsto\beta(d/L-1/\gamma)$, lie in that interval.
By (10) all retained positions are within $O(K/f)$
of the mapped block origin. At most a bounded number
of blocks meet the interval boundaries within this
error, costing $o_{\Pr}(f)$ at fixed $K$. The count
of full blocks now uses the length of the corresponding
subinterval of (8). Sending the parameters to the
same limits as above, the normalized count for interval
$I$ and labels $E$ tends in probability to
$$
                 c\,|I\cap[z_-,z_+]|\,\mu(E).                  \tag{12}
$$
Here $|\cdot|$ denotes length, since the map has slope
$\beta/L$ and $\kappa/(\beta\sqrt\pi)=c$. Dividing
by $cw$, approximating continuous tests on compact
intervals, and truncating the countable labels to a
finite set of arbitrarily large $\mu$ mass prove the
claimed weak convergence in probability. On hits the
signed difference $t_F-h$ is a finite function of $W$
by the first entrance into $D\cup F$. On each finite
label truncation it is bounded, so the change in (1)
vanishes there. This also proves the hit-date version.
