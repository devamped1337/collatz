---
name: theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/_proof
desc: |
  Compare count thresholds on common fair bits. Isolate
  a row to give mass to every arc and use two branch
  identities to exclude atoms. Conditional count means
  and family estimates transfer the bounds to differences.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/_proof

***

For [[theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/_index|the spatial estimates]] we use fair
pair and family laws. Only Section 7 uses an integer mark
law. All logarithms are binary. Write $\theta=\log 3=2a$.

## 1. Distances, thresholds, and fixed splits

A fair row starts at $3^j v+c$ with initial count $j\ge0$,
where $c$ is integral and $v$ has fair low bits. Add odd
departures to this count. At any fixed date each site has
slope three to its current count in the common unread
quotient, by induction. The next parity is therefore fair
given the past. On each row the future count increment in
$n$ steps has law $\operatorname{Bin}(n,1/2)$. A record is
a site together with its count. Coincident records stay
together. Lifting a finite prefix to make all rows positive
does not affect count or agreement tests through its end.

For a pair at a restart, write the higher-count site as
$3^g$ times the other plus $I$ where $g\ge0$ is the gap.
The intercept is integral and fixed by the prefix. Put
$G=\sqrt{|I|/(1+3^g)}$. The lower-count site is fair,
so [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, Section 1, (3)]]
and [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
give
$$
 \begin{aligned}
 0\le\psi(g,I)-g&\ll\sqrt{\log(2+G)},\\
 \Pr(\text{records still distinct after }n)
     &\ll (1+g+\sqrt{\log(2+G)})/\sqrt n .                  \tag{6}
 \end{aligned}
$$
Here $\psi$ is the limiting mean absolute gap. The signed
gap is a martingale, so the absolute means increase to
$\psi$, and the mean negative part in the initial orientation
is at most $(\psi-g)/2$. In particular
$L(k)=\psi(0,k)\ll\sqrt{\log(2+|k|)}$ and $L(1)\ge1$ by
the forced first move.

For a Laurent polynomial $P(t)=\sum_j c_j e(jt)$ with
$\sum c_j=0$ put
$$
 A_n(P,v)(r)=\sum_j c_j\mathbf1_{\{J_n(v+j)\ge r\}},
 \qquad r\in\mathbb Z .
$$
The squared distance between two threshold strings is
their absolute count gap. Expanding squared norms, using
the zero coefficient sum to cancel individual terms, gives
$$
 \mathcal E(P)=\lim_n\mathbb E\|A_n(P,v)\|_2^2
 =-\tfrac12\sum_{i,j}c_i\overline{c_j}L(i-j).
$$
This also applies by polarization to cross products.
Substituting $P=(e-1)Q$, where $e$ denotes $e(t)$,
gives the quadratic form of the coefficients $\widehat\nu$
on the card. It equals $\int |Q|^2d\nu$ for a unique
even finite positive measure. Indeed for each $m$ the
function of $t$ given by
$$
 \frac1m\mathcal E\left((e-1)\sum_{j=0}^{m-1}e(j(\cdot-t))\right)
$$
is nonnegative with integral $L(1)$ and Fourier coefficients
$(1-|k|/m)_+\widehat\nu(k)$. Take a weak limit and use
density of trigonometric polynomials for uniqueness.
Since $L(k)=\mathcal E(e(k\cdot)-1)\ge k^2\nu(\{0\})$,
there is no atom at zero. Off zero put
$d\mu=d\nu/|1-e|^2$, so $\mathcal E(P)=\int |P|^2d\mu$.
For $0<r\le1/4$,
$$
 \mu(\|t\|\ge r)\ll\sqrt{\log(2/r)},\qquad
 \nu(\|t\|\le r)\ll r^2\sqrt{\log(2/r)} .                     \tag{7}
$$
Indeed average $L(k)$ over $1\le k\le\lceil2/r\rceil$.
The geometric sum bounds the mean of $|1-e(kt)|^2$
below by one off the radius $r$. Sum the estimates on
successive dyadic shells inward for the second bound.

For later use fix a family of at least two distinct shifts,
translating them to start at zero. Call it alive when there
are at least two records. At date $u$ write $\Delta$ for
the range of its counts. For each proper nonempty subset
$A$ let $c(A)$ be the limiting mean of the excess of the
minimum count on $A$ over the maximum off $A$, with negative
values set to zero. Put $C=\sum_A c(A)$.
By [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410, fair law]],
$C=\lim\mathbb E\Delta>0$ and
$$
 \Pr(\text{alive at }u)\sim 2C/\sqrt{\pi u}.
$$
Given survival, except with probability tending to zero,
there are two distinct counts and two records. The higher
class and $\Delta/\sqrt u$ converge jointly to independent
variables with class weights $c(A)/C$ and gap $D$ having
$\Pr(D>z)=\exp(-z^2)$ for $z\ge0$. This scaling follows
from the Rayleigh endpoint in L15410. Since
$\mathbb E D=\sqrt\pi/2$, conditional first moments also
converge. This gives uniform integrability. For a pair
$C=L(i-j)$, and for a polynomial on the family we obtain
$$
 \sum_A c(A)\left|\sum_{j\in A}c_j\right|^2=\mathcal E(P)    \tag{8}
$$
by evaluating the threshold norm on the two-record event.
Every remaining squared norm is bounded by
$\Delta(\sum|c_j|)^2$.

## 2. Upper bound on an arc

For multiplication by $j$ on the circle write $m_j$. Two
branch comparisons give
$$
 (m_2)_*\mu=\tfrac12(\mu+(m_3)_*\mu)\quad\text{off zero},
                                                               \tag{9}
$$
and, for $|b|=1$ and a polynomial $W$ with $(1-b)W(0)=0$,
$$
 \int |e(t)-b|^2 |W(3t)|^2\,d\mu
 \le4\int |e(t)-b|^2 |W(4t)|^2\,d\mu .                        \tag{10}
$$
For (9) compute $\mathcal E(P(2\cdot))$. All first parities
agree. The new shifts are $j$ on an even input and $3j$
on an odd input around a fresh fair site. Common count
changes translate every threshold. Thus the measures agree
against all $|P|^2$ for $P(0)=0$. Multiply by $|e-1|^2$
and polarize to obtain equality of finite measures.
For (10) keep only $v=4u$ in the nonnegative energy of
$e(t)(e(t)-b)W(4t)$. The two branches at $4u+1,4u+2$
give $3u+1,3u+2$ after two steps, with common count one.
The new shifts in $W$ are multiples of three, and $3u$
is fair. This yields (10).

Let $w=2^{-H}$, $H$ large, $n=\lfloor H/200\rfloor$.
We first show $\mu(E_0)\ll H^{-1/2}$ in two cases.

* $E_0$ has radius $w$ and center $\xi$ with
  $\|q\xi\|>2^{-H/3}$ for every $1\le q\le2^{H/40}$.
* $E_0$ has radius $2^{-H/8}$ and center $\xi=p/q$
  in lowest terms with $q$ even and $q\le4\cdot2^{H/40}$.

Form $E_{j+1}=m_2^{-1}(E_j\cup m_3E_j)$ through $j+1=n$.
The centers at level $j$ solve $2^jt=3^\ell\xi$ on the
circle for $0\le\ell\le j$, with radii at most $(3/2)^j$
times the original. In the first case, distances of centers
from zero and between distinct levels are at least
$2^{-H/3-n}$. After multiplication by the larger power of
two the multiplier of $\xi$ is $3^\ell$ or a nonzero
difference $3^\ell-2^{j-i}3^b$ with $i<j$ and $b\le i$.
Its absolute value is at most $2\cdot6^n\le2^{H/40}$.
In the second case the reduced denominators divide $2^jq$
and have exact two-adic valuation $j+v_2(q)$, so separation
is at least $1/(2^n q)$. In both cases even the enlarged
sets are disjoint across levels and at distance at least
$2^{-H}$ from zero. Applying (9) to $E_j\cup m_3E_j$
gives $\mu(E_{j+1})\ge\mu(E_j)$. Now (7) bounds the sum
by $O(\sqrt H)$ as required.

The remaining centers lie within $2^{-H/3}$ of some reduced
$\xi=p/q$, $q\le2^{H/40}$. The even case is covered,
and $\xi=0$ follows from (7). For odd $q>1$ choose $\beta$
of denominator dividing $q$ with $4\beta=3\xi$ on the
circle. Use (10) with
$$
 b=e(\beta),\qquad W(t)=K^{-1}\sum_{j=0}^{K-1}e(j(t-4\beta)),
 \qquad K=q\lceil2^{H/4}/q\rceil .
$$
Either $4\beta=0$, forcing $\beta=0$ by oddness, or
$W(0)=0$. On $I$ we have $|W(3t)|\gg1$ by the small
phase error, and $|e(t)-b|\gg|1-e(t)|$ since
$4(\xi-\beta)=\xi$ and $\|\xi\|\ge1/q$. Thus the left
side dominates a constant times $\nu(I)$.

On $\|t\|\le K^{-2}$ the polynomial $(e(t)-b)W(4t)$
vanishes at zero and has derivative $O(K)$. This costs
$O(K^{-2}\sqrt H)$ by (7). The remaining $\mu$ mass is
$O(\sqrt H)$. Within distance $r=2^{-H/8}$ of $\beta$
the polynomial is $O(r)$, and outside that distance from
all four points $\beta+j/4$ it is $O(1/(Kr))$ by the
geometric sum. The three other neighborhoods have centers
of even denominator at most $4q$. The second case applies
to them, proving the upper bound in (1). For bounded $H$
use the total mass.

## 3. A family estimate

We give the short argument for the family bound used in
Sections 4 and 8, as in `short_intervals_family` in
`paper/parts/p02_two_starts/short_intervals.tex`.
Write each site at date $l$ as
$3^j2^{-l}v+w$ with $j$ its adjusted count. Keep one
representative per record, with number $M_0$, count range
$R_0$, and sum $S_0$ of $\sqrt{|w|}$. Use primes for
these quantities after $n$ more dates. Conditionally,
$$
 \mathbb E S'\le\kappa^n S_0+O(M_0),\qquad
 \mathbb E M'\le1+O((M_0+S_0+R_0)/\sqrt n),
 \qquad \kappa=\frac{1+\sqrt3}{2\sqrt2}<1.                     \tag{11}
$$
Indeed parity $b$ sends an offset to $(3^b w+b)/2$.
The conditional mean of its square root in absolute value
is at most $\kappa\sqrt{|w|}+1$. Sort representatives by
count and apply (6) to adjacent pairs. Their gaps sum
to $R_0$, and $G\le\sqrt{|w_1|}+\sqrt{|w_2|}$ since the
slope terms cancel. Each change in the ordered list after
$n$ dates costs one surviving adjacent pair.

Choose a small absolute $c>0$ then a large fixed block
length so that (11) contracts $M_0+cS_0$ in expectation
by a factor at most $1/2$, up to $O(1+R_0)$. Since
range grows by at most one per date, after a deterministic
$l_0=O(1+\log(2+M_0+S_0))$ dates we have
$\mathbb E(M+S)\ll1+R_0+l_0$. This bound persists by
monotonicity of $M$ and (11), and after $n$ further
dates $\mathbb E M\le1+O((1+R_0+l_0)/\sqrt n)$.
These arguments also work on restarting with the same
offset convention.

## 4. A row below every other row

We show for $P(0)=0$ on $K+1$ consecutive frequencies,
$K\ge1$, that
$$
                 \mathcal E(P)\gg K^{-1}\sum_j |c_j|^2.       \tag{12}
$$
Use two reference rows $v,v+1$ of initial count zero
with counts $A_n,B_n$. For a large positive integer $D$
add all rows $3^j v+c$ of initial count $D\le j<2D$,
$|c|\le2\cdot3^j$, with adjusted counts denoted $Y_n$.
For $s=\lceil D^{3/2}\rceil$ and $n\ge2s$ we claim
$$
 \mathbb E\min\{(B_n-A_n)_+,\,\max_Y(B_n-Y_n)_+\}
       \ll D^{-1/2}\sqrt{\log D}.                             \tag{13}
$$

At both $s$ and $2s$, except for probability $O(D^{-10})$,
all added counts exceed $B$ by at least $\gamma D/2$.
To see the uniformity over this large family, for each
row consider the first date $l$ with
$l-\theta J_l\ge j\theta+2$, using its own departure
count $J_l$ without the initial $j$. Before this date
$j+J_l-l/2>\gamma j-1$ since $J_l\ge0$.
At the crossing the centered count is at least
$\gamma j-3/2$ by the one-step change.
The initial offset $c$ now contributes at most one in
absolute value. The later affine increments contribute
at most $l$ since $l-\theta J_l$ is a record and every
suffix multiplier ending there is at most one. Thus the
offset from $3^{j+J_l}2^{-l}v$ is at most $l+1$ in
absolute value. At each fixed $j,l,J_l$ the low $l$
bits determine at most $O(l+1)$ such records, since the
site constants in the unread quotient are integers.
The remaining count on each is binomial. For each target
date the chance of a downward deviation by $\gamma D/5$
after the crossing is $O(\exp(-c_0D^2/s))$ with $c_0>0$,
by the fair binomial bound. There are only polynomially
many records to test through $2s$. The reference $B$
obeys the corresponding upper bound. This proves the
separation, also for rows not yet crossing.

Initially $M+S\le2^{O(D)}$ and the range is $O(D)$.
By Section 3, at both $s,2s$ the expected $M+S$ is
$O(D)$. Require $M+S\le D^{14}$ at both dates.
Also require $R_s\ll D$ with a sufficiently large constant.
Indeed after the initial $O(D)$ dates there are $O(D)$
representatives in expectation, with centered counts
bounded by $O(D)$ deterministically. Use the binomial
deviation bound for each through $s$. Thus the combined
bad probability, including failed separation, is
$O(D^{-10})$.

If the reference rows already agree at $s$, (13) costs
zero. Their survival has probability $O(s^{-1/2})$ by
(6). Conditional on good data at $s$, Section 3 with
$l_0=O(\log D)$ gives expected number at $2s$ at most
$O(1+D/\sqrt s)$. Keeping reference survival to $s$
therefore gives
$$
 \mathbb E\big[M_{2s}\mathbf1_{\{\text{alive reference,
 good at }s\}}\big]\ll s^{-1/2}(1+D/\sqrt s)\ll D^{-1/2}.
$$
On good data also at $2s$, each remaining added record
is higher than $B$ with $G\le2D^{14}$ relative to it.
Summing the reversal estimate (6) over representatives
proves the required bound there. The bad events are
decided by $2s$ and cost $O(sD^{-10})$ since the
conditional mean absolute reference gap at $n$ is
$O(s)$ by (6) and the deterministic offset bound
$2^{O(s)}$ at $2s$. This proves (13).

Choose $D_0$ large so the bounds (13) sum to less than
$1/4$ over $D=D_0,2D_0,4D_0,\ldots$. For any finite
nonempty selection of the added rows in these blocks,
$$
             \mathbb E(\min_Y Y_n-A_n)_+\ge1/4               \tag{14}
$$
for all sufficiently large $n$. Indeed
$\mathbb E(B_n-A_n)_+\ge1/2$ by the first move and
martingale convexity. The loss on replacing $B_n$ by
the minimum is at most the sum in (13) over the finitely
many blocks used.

For each coefficient position $j$ impose
$v+j=2^l u$ with $l=\lceil\log(K+1)\rceil+2D_0$.
This event has probability $2^{-l}$ and $u$ is fair.
The center reaches $u$ with count zero. Each other
position at offset $0<|z|\le K$ reaches
$3^b u+T^l z$ with count $b=J_l(z)$. Extend the integer
branches to signed $z$. They preserve nonzero sign and
give $1\le|T^l z|\le4^b2^{-l}|z|$, so $b\ge D_0$.
The affine formula also gives
$|T^l z|\le3^b(2^{-l}|z|+1)\le2\cdot3^b$ by summing
the geometric series of contributions of the $b$ odd
steps. Apply (14). There is expected threshold width
at least $1/4$ with only this center below all the
others, yielding $|c_j|^2$ per threshold. The events
for different positions are disjoint. This proves (12).

Choose $t_0$ in the middle half of $I$ with
$\|t_0\|\gg w+d$ and put
$$
 Q(t)=\left(m^{-1}\sum_{j=0}^{m-1} e(j(t-t_0))\right)^p,
 \qquad m=\lceil C/w\rceil,\quad p=\lceil C'\log(2/w)\rceil .
$$
For sufficiently large $C$ the base has modulus at most
$1/2$ off $I$. On a concentric neighborhood of $t_0$
of radius $c/(mp)$ with small absolute $c$, the base
differs from one by $O(c/p)$, so $|Q|\gg1$ there.
Use (12) on $(e-1)Q$ and Parseval on circle length to
get $\int|Q|^2d\nu\gg(w+d)^2/(mp)^2$. The part off $I$
is at most $4^{-p}L(1)$, absorbed by choosing $C'$ large.
Since $|Q|\le1$ this completes (1).

## 5. Averaging translated threshold strings

First prove (2) with $g=|Q|^2$, $P=(e-1)Q$, and a fixed
nonzero polynomial $Q$. Translate its indices so that
the first nonzero coefficient of $P$ is at zero. At
date $u$ write $v=2^u m+v_0$ with $0\le v_0<2^u$.
For indices $j$ in $P$ and translates $h$ in (2),
the counts and sites from $v+2^u h+j$ are
$$
 j^*=J_u(v_0+j),\qquad 3^{j^*}(m+h)+T^u(v_0+j).
$$
Thus the partition of indices by record is common to
all $h$. If it is a single class, the threshold sums
vanish forever, separately at each translate.

Fix $\epsilon>0$, $s'=s+\epsilon$, and
$n=\lceil s'u\rceil$. We may evaluate the mean squared
norm of $\sum_h p_h A_t(P,v+2^u h)$ at $t=u+n$ in place
of its limit as $t\to\infty$, at cost $o(1)$ uniformly
in the weights. To see this, first discard the dead
families as whole sums. On survival expand in absolute
count gaps by Section 1. For any pair of original
arguments $z,z'$ with counts $p\le q$ at $t=u+n$,
put $U_z=T^t z-3^{J_t(z)}2^{-t}z$ and likewise for $z'$.
The intercept at that date satisfies
$$
 G^2\le 3^p2^{-t}(2^u M+O_Q(1))+U_z+U_{z'} .
$$
Both counts are within $u^{2/3}$ of $t/2$ and both offsets
at most $u^5$ except on probability $O(u^{-4})$ by
binomial concentration and $\mathbb E U_z=t/4$ from
the offset recurrence. The logarithm of the first term
is at most $-\gamma\epsilon u+O_Q(u^{2/3})$. Thus the
additional mean absolute gap is $O(\sqrt{\log u})$
on the good event by (6) and $O_Q(\sqrt u)$ always
by the deterministic bound $G\le2^{O_Q(u)}$.
The former is multiplied by the survival probability
$O_Q(1/\sqrt u)$. This proves the replacement one pair
at a time, since the total absolute weight is bounded by
$(\sum|c_j|)^2$ regardless of $M$.

Given $v_0$, the conditional expectation of the threshold
sum is the same for every $h$ by the binomial marginals.
By Jensen, the conditional mean squared norm of the
average is at least the squared norm of this expectation,
which equals
$$
 -\tfrac12\sum_{i,j}c_i\overline{c_j}
 \big(\mathbb E|i^*-j^*+Z_n|-\mathbb E|Z_n|\big),            \tag{15}
$$
where $Z_n$ is the difference of two independent
$\operatorname{Bin}(n,1/2)$ variables. The independence
here implements a product of conditional means. The
subtraction uses $\sum c_j=0$.

The bracket vanishes on pair agreement and is bounded
by $|i^*-j^*|$. Divided by $\sqrt u$, as a function
of $d=|i^*-j^*|/\sqrt u$, it tends locally uniformly to
$\ell(d)-\ell(0)$, $\ell(d)=\mathbb E|d+\sqrt{s'/2}\,Z|$
with standard normal $Z$. This follows by the binomial
central limit theorem, bounded normalized second moments,
and the Lipschitz bound. Now apply Section 1 for a fixed
pair and use uniform integrability. Since
$\ell'(d)=1-\operatorname{erfc}(d/\sqrt{s'})$, the
unconditional mean of the bracket tends to
$$
 \frac{2L(i-j)}{\sqrt\pi}\int_0^\infty e^{-d^2}
 (1-\operatorname{erfc}(d/\sqrt{s'}))\,dd
 =\frac{2L(i-j)}\pi\arctan(1/\sqrt{s'}).
$$
The integral follows by differentiating in $1/\sqrt{s'}$
and using its value zero at argument zero. The diagonal
case is identically zero. Insert this into (15) and
let $\epsilon\downarrow0$. By the threshold identity
the limiting energy at each $u$ is exactly the integral
in the first part of (2).

## 6. One translation

The second integral in (2) is the real part of the limiting
mean inner product of the two threshold sums for $0,h$.
Again work only on prefixes alive at $u$. Restrict to
exactly two records with distinct counts and to
$|j^*-u/2|\le u^{2/3}$ and $U_{v+j}\le u^5$ at date $u$
for each original index. The omitted alive probability
is $o(1/\sqrt u)$ by Section 1 and the marginal bounds.
Their contribution is $o(1)$, since each conditional
expected absolute gap at later dates, including crossed
pairs, is $O_Q(\Delta+\sqrt u)$ by (6) and the deterministic
exponential intercept bound. Use uniform integrability
for $\Delta$.

Let $A$ be the higher class and $d=\Delta/\sqrt u$.
For each translate the threshold sum is an oriented
interval between the later counts of its two rows times
$\sum_{j\in A}c_j$. The normalized within-translate
intercept $G$ at $u$ is polynomial in $u$, since the
common translation cancels and the original indices
are fixed. By (6) the expected length in reversed
orientation is $O_Q(\sqrt{\log u})$. Thus the expected
signed overlap of the two intervals is bounded below
by $-O_Q(\sqrt{\log u})$.

For a second bound, twice the signed overlap equals
the sum of the two crossed absolute gaps minus the
two aligned absolute gaps. Each crossed gap has mean
at least $\Delta$ by its signed mean. For an aligned
pair the initial gap is zero and the intercept at $u$
is $3^{j^*}h$, of magnitude at most
$2^{(a+\alpha)u+O(u^{2/3})}$.
Use the uniform box estimate of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406, Balls]]
with radius $\sqrt u$ and time $s+\epsilon$.
Indeed the intercept is integral and the real cutoff
is $2^{\gamma(s+\epsilon)u}$. This bounds the upper
limit of the expected aligned absolute gap divided
by $\sqrt u$ by $\mathbb E|\sqrt{(s+\epsilon)/2}Z|$,
uniformly in these prefixes and $h$. Letting
$\epsilon\downarrow0$ gives $\sqrt{s/\pi}$.
Thus the limiting expected overlap at each retained
prefix is at least
$$
        \sqrt u\big((d-\sqrt{s/\pi})_+-o(1)\big).
$$
By Section 1 and (8) its weighted lower bound after
averaging is $\mathcal E(P)\operatorname{erfc}(\sqrt{s/\pi})$
in the lower limit. Indeed
$\mathbb E(D-z)_+/\mathbb E D=\operatorname{erfc}(z)$
for $z\ge0$. All bounds are uniform in $h$.

For both parts of (2) approximate $\sqrt g$ in $L^2(\nu)$
by trigonometric polynomials. Their squared moduli converge
in $L^1(\nu)$, and the other integrands have modulus at
most one. This proves (2). To get the concentration set,
fix $\ell\ge1$ and take for $g$ the indicator of the
complement of the corresponding limsup set. For uniform
weights with $\alpha=\ell+1$, the geometric average tends
to zero there since $M\|2^ut\|\to\infty$. Dominated
convergence and (2) give $\int g\,d\nu=0$. Take the
countable intersection. At level $u$ there are $2^u$
arcs of radius $2^{-(1+\ell)u}$. For every $p>0$ choose
$\ell$ with $p(1+\ell)>1$. Summing the $p$th powers of
their diameters from any large initial $u$ gives a tail
tending to zero. This proves the dimension assertion.

## 7. An actual bit flip

For the product in (3) we may condition bit $u$ to be
zero by symmetry. Thus compare starts
$2^{u+1}m+v_0$ and $2^{u+1}m+v_0+2^u$, with their
respective neighbors. Here $v_0$ is uniform below $2^u$
and $m$ uniform on the integer octave of exponent
$U=B-u-1$. First work with fair remaining bits after
these $u+1$ bits. Apply Section 6 with $Q=1$, $h=1$
and $\alpha=0$. The one extra prescribed step changes
each count by at most one. The within-pair $G$ remains
polynomial on retained prefixes, by the affine update
of the two sites. For the aligned pairs the gap is now
at most one and the ordered intercept has magnitude
$O(3^{j^*+1})$, by applying one step to sites differing
by $3^{j^*}$. The box estimate still applies since
the initial gap divided by $\sqrt u$ tends to zero.
The crossed mean bounds lose at most one. Thus the
averaged limiting signed overlap is at least
$$
       L(1)\operatorname{erfc}(\sqrt{a/(\pi\gamma)})-o(1).     \tag{16}
$$
Here signed overlap uses the same high and low ordering
at date $u$ for both pairs. Exchanging the order in both
does not change their product. For either individual pair
the averaged limiting absolute gap is $L(1)+o(1)$.
Indeed on retained prefixes the gap changes by at most
one in the prescribed step and (6) adds at most
$O(\sqrt{\log u})$, at cost $O(u^{-1/2})$ in probability.
The omitted alive prefixes still cost $o(1)$ by the
argument of Section 6.

Return to integer $m$. The first $u+1$ steps avoid all
defects for large $B$ since a site decreases by a factor
at most two per step. Drop the wrap $v_0=2^u-1$ and
truncate the initial range to $\Delta\le K\sqrt u$ for
fixed $K$. After $u+1$ steps each row is $3^j m+t$,
$0\le t<3^j$. Indeed each low word is in $[0,2^{u+1})$,
and subtracting $2^{u+1}$ from it preserves its word
and gives a strictly negative endpoint. The adjusted
counts satisfy $j\le u+1=o(U)$ and their differences
are at most $K\sqrt u+1=o(\sqrt U)$. Put
$V=p(1-p)$ for the natural mean $p$ of $f$.
By [[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|L15549, Pairs, Section 1]],
each conditional mean squared mark difference equals
$$
       (4V\sqrt{\gamma/\pi}+o(1))\,\psi(g,I)/\sqrt U
$$
for the corresponding fair pair. This adds the two
oriented probabilities. The error is uniform for fixed
$K$ by the sequential formulation, with identical rows
giving exact zero. Polarization now gives the same multiplier
for (16), up to $o(1/\sqrt U)$ on the retained set.
The sum of the averaged fair absolute costs there is
bounded by Section 6.

For clarity, all omitted integer contributions can be
estimated on the required small scale. A dead prefix has
identical marks within both pairs. Given any alive prefix,
expose another $\lfloor B/3\rfloor$ bits, still fair in
$m$ and still before any defects. Within either pair the
gap at $u+1$ is at most $\Delta+1$, and the logarithm
of the intercept size plus two is $O(u+1)$ even at wrap.
By (6), the chance of unequal marks, bounding also the
absolute product, is
$O((1+\Delta+\sqrt u)/\sqrt B)$.
This makes the omissions negligible after multiplication
by $\sqrt B$ and passage first to large $B$ then to
large $K$, by Section 1. The same truncation is negligible
in the fair costs by (6). As $U\sim B$, averaging the
individual squares over the two orientations gives
$\mathbb E Y(x)^2\sim4V\sqrt{\gamma/\pi}\,L(1)/\sqrt B$.
Division proves (3).

## 8. Three records from many shifts

For (4) let $r=\lfloor B/8\rfloor$, $m_0=\lfloor r/2\rfloor$,
$D=\lfloor N^{1/8}\rfloor$. Consider all fair translates
$v+j$, $0\le j\le K$, for any $1\le K\le2^D$. Use the
numbers $M_t,S_t,R_t$ of Section 3 at date $t$. We show
$$
         \Pr(M_{m_0}\ge3)\ll N^{-7/12}(\log N)^5.             \tag{17}
$$

Take $t_0=\lceil C D\rceil$ with $C$ large, and
$t_j=t_0+jD^2$ for $1\le j\le3$. Initially the range
is zero and $M+S\le2^{O(D)}$, so $\mathbb E(M+S)\ll D$
at each date by (11). Call each date good if
$M+S\le N^{14}$ and $R\le C'D\log N$. Failure of any
of the four costs $O(N^{-10})$ by Markov's inequality
and binomial concentration. Indeed at $t_0$ the range
is at most $t_0$. The chance of a later deviation of
size a constant times $D\log N$ for each representative
there is $O(\exp(-c\log^2 N))$. Sum over $O(D)$
representatives in expectation.

After a good date $t_j$ with $j<3$, the conditional
expected number at $t_{j+1}$ is $O(\log N)$ by Section 3
with initial duration $O(\log N)$ followed by the rest of
the $D^2$ steps. On histories good through $t_3$ the
expected cube of $M_{t_3}$, with the good indicator
inserted, is $O((\log N)^3)$. Bound the cube by
$M_{t_1}M_{t_2}M_{t_3}$ and condition backwards, dropping
the last goodness condition at each step. Also on a
good history through $t_3$, the conditional probability
of any $S_t>N^{20}$ between $t_3$ and $m_0$ is
$O(N^{-5})$ by (11) and a union bound.

Here is a bound for three counts avoiding ties. For a
positive initial gap $p$, the chance of avoiding zero for
$l$ more dates is $O(p/\sqrt l)$, uniformly in the sites.
Stop at zero, at $b=\lceil\sqrt l\rceil$, or after $l$
dates, assuming $p<b$. The gap moves by a fair sign or
holds, with the choice determined by the prefix since both
slopes are odd. At each level $j$ the drift of absolute
distance to $j$ counts moves from $j$. The expected
number of these before stopping is at most $2p$ by
nonnegativity and the stopped mean $p$. At an entry to
$j>0$ a run of $h$ holds requires
$(3^j-1)W+I=0\bmod 2^h$ on the fresh lower site $W$,
by equality of the next $h$ parity bits. Since
$v_2(3^j-1)\le2+v_2(j)$ by repeated squaring, the
expected duration through the next move is at most
$4+v_2(j)$. There is at most one more entry than moves
from each level. Summing gives expected stopped duration
$O(pb)$ as $\sum_{j<b}v_2(j)\le b$. Upper exit costs
at most $p/b$, giving the claim.

For three strictly ordered counts with adjacent gaps $p,q$,
their product stopped at a tie is a nonnegative
supermartingale. Both gaps have zero drift, and their
increments have nonpositive product since the three
departures are bits. Let $F(l)$ be the probability of
avoiding any tie for $l$ dates. Restart at $\lfloor l/2\rfloor$
and bound by the smaller current gap divided by $\sqrt l$
times a constant. Cauchy–Schwarz and the product bound give
$$
 F(l)\ll\sqrt{pq F(\lfloor l/2\rfloor)/l},\qquad F(l)\ll pq/l
$$
by induction from $l=1$ with a sufficiently large constant.

Condition on good data through $t_3$ and choose any three
remaining records. Put $b=\lfloor N^{5/12}\rfloor$.
If there is no count tie from $t_3+b$ through
$\lfloor m_0/2\rfloor$, the last bound costs
$O((b+D^2\log^2 N)/N)=O(N^{-7/12})$ by the second
moments of the three binomial increments up to $t_3+b$.
Otherwise stop at the first tie in this range. To have
three records at $m_0$, the tied pair must have survived
to $t_3+b$, of probability $O(D\log N/\sqrt b)$ for
each possible pair by (6). At the tie with $S\le N^{20}$
its conditional further survival costs
$O(\sqrt{\log N/N})$ by (6), since $G\le2S$.
This gives $O(N^{-7/12}(\log N)^{3/2})$ per triple.
The cube estimate and exceptional bounds prove (17).

## 9. Spectra on integer intervals

For a polynomial $Q$ on frequencies $0,\ldots,K-1$ with
absolute coefficient sum at most one, take $P=(e-1)Q$
as in Section 1. For $i\ge r$ Parseval gives
$$
 \int|Q|^2d\lambda_i
 =\sqrt N\,\mathbb E\left|\sum_j c_j b_i(x+j)\right|^2
       +O(K\sqrt N/m).                                       \tag{18}
$$
Use $Q(-t)$ against the even density and telescope. The
sign of the whole sum is immaterial. At most $O(K)$
boundary terms have changed, all bounded absolutely.
The $b_i$ are bits since $3<R(y)/y\le4$.
Induction gives $R^{J_l(y)}y=2^l T^l y$ for $l\ge0$,
so equal records at $l$ force equal bits at every $i\ge l$.

For a fixed polynomial and $i\ge l=\lfloor B-\sqrt B\rfloor$,
bound the square by zero on agreement at $l$ and by
$|\sum_{j\in A}c_j|^2$ on two records with higher class
$A$. In other cases use the squared absolute coefficient
sum. These bounds depend only on the low $l$ bits,
which cost $O(2^l/X)$ to replace by fair bits. By
Section 1 and (8), since $l/N\to\gamma$,
$$
 \limsup_X\int|Q|^2d\lambda_i
       \le\frac2{\sqrt{\pi\gamma}}\int|Q|^2d\nu .
$$
Scale and translate frequencies to allow any polynomial.
The constant polynomial bounds the masses. Approximation
of square roots of continuous nonnegative functions gives
the claimed domination for weak limits. The inequality
$2|\sigma_i|\le\lambda_i+\lambda_{i+2}$ gives the signed
conclusion by taking further subsequences for both positive
measures and testing continuous functions.

For a growing $K\le2^D$ and $i\ge r$ we claim instead
$$
 \int |Q|^2d\lambda_i\ll \int |Q|^2d\nu+
                    N^{-1/12}(\log N)^5 .                     \tag{19}
$$
Use the low $r$ bits for the upper bounds in (18), with
$O(\sqrt N\,2^r/X)$ error. At $m_0$ discard failures
of the good conditions through $t_3$, $S_{m_0}>N^{20}$,
and three or more records, paying the error in (19)
by Section 8. If one record remains the sum vanishes.
For two records let $g$ be the gap and $z$ the sum of
the $c_j$ on one side. The squared sum is at most $|z|^2$
and vanishes if the two merge by $r$. Thus conditional
on these data at $m_0$ the bound after multiplication by
$\sqrt N$ is $O(|z|^2(g+\sqrt{\log N}))$ by (6).
The logarithmic term costs
$O(D(\log N)^{9/2}/\sqrt N)$ in expectation. Indeed
for each pair remaining at $t_3$ the chance of survival
to $m_0$ is $O(D\log N/\sqrt N)$ on good data by (6),
and the expected number of pairs there on good histories
is $O((\log N)^3)$.

The term $|z|^2g$ is exactly the squared threshold norm
at $m_0$ with two records, including zero at a tie.
Its expectation is bounded by the unrestricted expected
squared norm. This differs from $\mathcal E(P)$ by
$O(\sqrt{D\log N/N}+N^{-4})$. For each original pair,
survival to $m_0$ costs $O(\sqrt{D/N})$ by (6).
On $S_{m_0}\le N^{20}$ the remaining mean absolute
gap increment is $O(\sqrt{\log N})$ by (6) and zero
after agreement. On the exceptional set of probability
$O(N^{-5})$ it is $O(\sqrt N)$ by the deterministic
offset bound $2^{O(N)}$. Sum the errors in the distance
formula using $\sum|c_j|\le2$. This proves (19).

Choose $K=\max(1,\lfloor\min(2^D,1/(4w))\rfloor)$
and $Q(t)=K^{-1}\sum_{j=0}^{K-1}e(j(t-\xi))$ at the
center $\xi$ of $I$. It has modulus bounded below on
$I$ and $O(K^{-1/2})$ outside the radius $K^{-1/2}$
about $\xi$. By (1) the first term of (19) is
$O((1+\log K)^{-1/2})$, using total mass for bounded
$K$. Since $D\asymp N^{1/8}$, this gives (4) for
$\lambda_i$ and hence for $|\sigma_i|$.

Finally at $i=N-3$, for fixed $u$ the expression inside
the upper limit of (5) is $\int|Q|^2d\lambda_i+o(1)$
for $Q=M^{-1}\sum_{h=0}^{M-1}e(2^u h t)$, by the same
boundary estimate. Any weak limit $g\nu$ has nonnegative
bounded density and its integral against this test is at
most that upper limit for every $u$. By (2), (5) would
give $\int g\,d\nu=0$. Compactness then forces the masses
of $\lambda_i$ to vanish. Cauchy–Schwarz with the bounded
masses of $\lambda_{i+2}$ gives vanishing signed mass.
