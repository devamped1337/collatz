---
name: theory/models_computation/tao_power_rate/L16118_conditional_low_rows/_proof
desc: |
  Thin the affine family while keeping the surviving edge.
  Count the sites at the first downward crossing, then
  enumerate refinements by inverse gaps.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16118_conditional_low_rows/_proof

***

Use the [statement's notation](_index.md). Until explicitly
conditioning on $S_n$, probabilities below are unconditional.
Write $S_t=\{Z_t(x)\ne Z_t(x+1)\}$. For a row starting
at $y=3^a x+c$ put $A_t=a+J_t(y)$.

## 1. Fair rows

At date $t$ the site has form
$$
 3^{A_t}2^{-t}x+w_t,\qquad w_0=c,\qquad
 w_{t+1}=(3^e w_t+e)/2
$$
for departure parity $e$. Given the low $t$ bits of $x$,
$w_t,A_t$ are known. The site is an affine function of
the unread quotient with odd slope $3^{A_t}$. Each row
separately therefore has fresh fair parities, including
after a bounded stopping time, up to date $B$. Equality
of site and count is known from the prefix and persists.

Order a pair by decreasing count. Write its sites as
$3^g v+I,v$ with count gap $g\ge0$ and integral intercept
$I$. Set $Z=\sqrt{|I|/(1+3^g)}$. We use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
and [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406 §1 (3)–(4)]]
in the following form, with $D_j$ the subsequent signed
difference in this initial orientation,
$$
 \begin{aligned}
 \Pr(\text{pair distinct after }j)
    &\ll(1+g+\sqrt{\ln(2+Z)})/\sqrt j,\\
 \mathbb E(-D_j)_+&\ll\sqrt{\ln(2+Z)},\qquad
 \mathbb E Z'\le\rho Z+1,\quad \rho<1 .                         \tag{7}
 \end{aligned}
$$
Here $Z'$ is after one step. The second bound follows
because the signed difference is a martingale and its
mean absolute value increases to the limiting mean in
L15406. The lower site supplies the fresh variable,
taking positive lifts as needed. In particular
$\Pr(S_t)\asymp t^{-1/2}$ for $1\le t\le B$ by L14135.
Given any prefix of length $t\le m$, the probability
of $S_n$ is $O((1+t)/\sqrt B)$ since the parent gap is
at most $t$ and the parent $Z$ is at most $2^{O(1+t)}$
by the offset recursion.

In a family of rows keep one representative per distinct
state. Let $N$ count them, $P$ be their count range,
and $\Sigma$ the sum of $\sqrt{|w|}$ over them. After
$j$ further steps, using conditional expectations,
$$
 \mathbb E\Sigma'\le\alpha^j\Sigma+C N,\qquad
 \mathbb E N'\le1+C(N+\Sigma+P)/\sqrt j,\qquad
 \alpha=(1+\sqrt3)/(2\sqrt2)<1.                                \tag{8}
$$
These are [[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552 §2 (6)–(7)]]
in the present notation. For the first bound iterate
the update for $w$, discarding repetitions. Sort
representatives by count. The sum of adjacent gaps is
$P$ and the sum of adjacent $Z$ is at most $2\Sigma$.
Each future class after the first requires a change in
this list, so (7) proves the second bound.

For $c_0>0$ small and a fixed block length sufficiently
large, (8) contracts $N+c_0\Sigma$ in conditional mean
by a factor at most $1/2$ up to $O(1+P)$. The range
increases by at most one per step. Iterating over
$\lceil\log_2(2+N+\Sigma)\rceil$ blocks, a delay of
$i=O(\ln(2+N+\Sigma))$ steps, gives mean $N+\Sigma$
at most $C(1+P+i)$. After another $j\ge1$ steps the
mean class count is at most
$$
 1+C(1+P+i)/\sqrt j,                                           \tag{9}
$$
and the mean offset sum remains $O(1+P+i)$ by (8).

## 2. A count estimate retaining the original pair

Let $D$ be sufficiently large. The families used here
include the parents, have initial tags at most $2D$,
and have $|c|\le2^{6D}$. Thus the initial delay in (9)
is at most $\ell=\lceil C_0D\rceil$ for an absolute
$C_0$. By (8)–(9), $\mathbb E(N_t+\Sigma_t)\ll D$
at every $\ell\le t\le m$. The condition
$$
 N_t+\Sigma_t\le D^{16}
 \quad\text{from }\ell\text{ through }\min(m,C_1D^2)             \tag{10}
$$
fails with probability $O(D^{-13})$ for any fixed $C_1$.
With $S_n$ retained, failure costs $O(D^{-11}/\sqrt B)$
by the prefix bound at the end of this interval.
A subfamily selected at $\ell$ inherits the bound.
Its states are a subset of the full states with the
same offsets.

Use such a subfamily including the parents, or the
whole family. Write $N_t,P_t,\Sigma_t$ for its statistics.
Let $q\gg\sqrt{D\ln(2D)}$, $q=O(D)$, and
$4\ell\le t\le\min(q^2,m)$. Let $E_t(K)$ impose (10)
and range at most $Kq$ from $\ell$ through $t$, with
$K\ge1$. Take $C_1$ large enough for these dates.
For $j=1,2$,
$$
 \mathbb E[\mathbf1_{S_t\cap E_t(K)}N_t^j]
 \ll t^{-1/2}(Kq/\sqrt t)^j .                                  \tag{11}
$$
For $j=1$ keep only the conditions through the halfway
date. Equation (9) costs $O(Kq/\sqrt t)$ since its
delay is $O(\ln D)$, and parent survival costs
$O(t^{-1/2})$. For $j=2$ use
$N_t^2\le N_{\lfloor2t/3\rfloor}N_t$. Keep conditions
through the second split, apply (9), then repeat from
$\lfloor t/3\rfloor$. Both splits are after $\ell$.
All restrictions imposed at $\ell$ may be kept.

From a terminal date $4\ell\le s\le\min(q^2,m)$ work
back with endpoints $u_i=\lfloor s2^{-i}\rfloor$
starting at $u_0=s$. Stop the list at the last
$u_i\ge4\ell$, denoted $t_0$, so $4\ell\le t_0\le9\ell$.
Process the blocks $[u_i,u_{i-1}]$ chronologically.
At a block start test only the $N_{u_i}$ representatives.
For each the conditional probability of a centered count
increment exceeding $v$ in magnitude anywhere on the
block is at most $2e^{-c v^2/u_i}$. This follows by
stopping the fair-bit exponential martingale on either
side. Centering subtracts half the elapsed block length.

## 3. Excluding a third color

Take $D=q=H$. We may suppose $H$ large, and
$s=H^2\le m/2$, since otherwise the asserted error
$O(1/H+H^2/B)$ after conditioning is trivial. Use all
the rows of the first assertion. On (10) the maximum
range from $\ell$ through $s$ has tail
$$
 \Pr\big(S_s,\ (10)\text{ through }s,\
               \max_{\ell\le t\le s}P_t>KH\big)
       \ll e^{-c'K^2}/H                                        \tag{12}
$$
for sufficiently large $K$. Indeed through $t_0$ the
range is $O(H)$. A larger range requires a centered
deviation above $c_2 KH/i^2$ on some block for fixed
small $c_2$, since the thresholds sum to less than
$KH/4$. Until the first such block the range is
bounded by $KH$. Apply (11) with $j=1$ at its start.
The costs sum to at most
$$
 \sum_{i\ge1}\frac{CK2^i}{H}
          e^{-c K^2 2^i/i^4}\ll e^{-c'K^2}/H .
$$
Group by integer intervals of the maximum divided by
$H$. Cauchy–Schwarz with (11) at $j=2$ and (12) gives
$$
 \mathbb E\big[\mathbf1_{S_s}\mathbf1_{\{(10)\text{ through }s\}}
          N_s(1+P_s+\ln(2+\Sigma_s))^3\big]\ll H^2 .            \tag{13}
$$
Indeed on the interval ending at $K$ the cubed factor
is $O((KH)^3)$ and the weighted mean of $N_s$ costs
$O(K e^{-c K^2}/H)$ for large $K$. For bounded $K$ use
(11) directly.

Restart at $s$ with a site of least count as the fresh
variable. Subtract its count from every row. Each site
now has form $3^a y+c$ with $a\le P_s$ and integral
$|c|\le(1+3^{P_s})\Sigma_s^2$. On $S_n$ a third color
at $m$ must remain distinct from both parents. For
each representative apply [[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552 §1 (3)]]
to that triple on the remaining $m-s\asymp B$ bits.
Its upper bound is $O((1+P_s+\ln(2+\Sigma_s))^3/B^{3/2})$.
Summing by (13) and adding the failure cost of (10)
gives
$$
 \Pr(S_n,\text{a third color})
 \ll H^2/B^{3/2}+H^{-11}/\sqrt B .                             \tag{14}
$$

## 4. Which parent receives a row

The following estimate also works beyond the range of
Section 3. Take $D\le m$ and
$$
 C_3\sqrt{D\ln(2D)}\le Q\le D/16
$$
for sufficiently large fixed $C_3$. Use all rows
$$
 D\le a<2D,\qquad |c|\le 2^{2a-8Q}.                            \tag{15}
$$
We show
$$
 \Pr(S_n,\ \exists\text{ row in (15) with }A_m\le J_m(L))
               \ll 1/(Q\sqrt B).                              \tag{16}
$$
Rows with $a>m$ can simply be omitted.

**Crossing before the initial delay.** Write
$C_t=A_t-t/2$ on an added row. At the first date $t$
when $C_t\le2Q$ we have $t\ge2a-4Q$ and
$2Q-1<C_t\le2Q$. The initial intercept term of $w_t$
has absolute value at most
$$
 2^{(2-\theta)a-8Q+2\theta Q-(1-\theta/2)t}\le2^{-4Q}.
$$
The remaining terms are
$\frac13 e_u 3^{A_t-A_u}2^{-(t-u)}$ for $0\le u<t$.
Since $C_t\le C_u$, their sum is bounded by an absolute
geometric series of ratio $2^{-(1-\theta/2)}$.
Thus at each first crossing date there are only boundedly
many possible states among all rows crossing then.
The count has at most two possibilities, the leading
site term at each count is common, and the sites are
integers within a bounded distance of it. The prefix
decides the representatives.

Through $\min(m,9\ell)$ a further centered fall from this
crossing to below $Q$ costs at most $2e^{-c Q^2/\ell}$
per representative, by restarting at the crossing.
Summing over $O(D)$ possible dates and also testing the
two parents gives failure $O(D^{-13})$ for sufficiently
large $C_3$. Thus all added centered counts are at least
$Q$ and both parent centered counts have absolute value
at most $Q/4$ through that interval. Here and below the
exception together with $S_n$ costs $O(D^{-11}/\sqrt B)$
by the prefix bound. If $m<4\ell$ this proves (16).

**Stopping in groups.** At $\ell$ group the added rows
by centered count in $[q,2q)$ for $q=Q,2Q,4Q,\ldots$
through $O(D)$. Include the parents in each group.
For this $q$ take $s=\lfloor\min(q^2,m)\rfloor$ and
use the blocks of Section 2. In particular $s\ge4\ell$.
Require the centered increments from $\ell$ through $t_0$
of all representatives at $\ell$ to have absolute value
at most $q/16$. Under (10) at $\ell$ this costs failure
at most $2D^{16}e^{-c q^2/\ell}$. Choose $C_3$ large
enough that even the sum over all groups is $O(D^{-13})$.
The early tests need only be kept through $t_0$.

Stop at the first deviation of a representative from
its centered count at a block start exceeding
$c_4q/i^2$ in absolute value, or at $s$ without such a
deviation. Call this date $\sigma$. Take $c_4$ small.
Through the stop the range from $\ell$ is $O(q)$, and
at the stop every added count still exceeds both parents
by at least $q/4$. Indeed the initial separation is at
least $3q/4$ and the sum of the allowed deviations,
including the final unit overshoot, is less than $q/4$
per row. Retain (10) only through the stop.

The expected $N_\sigma$ on the retained event with
$S_\sigma$, for stops by a deviation, is $O(1/q)$.
For block $i$ use $N_\sigma\le N_{u_i}$ and pay
$2N_{u_i}\exp(-c q^2/(u_i i^4))$ conditionally at its
start. The conditions up to that start imply those
of (11) for an absolute $K$. With $j=2$ in (11) and
$w=q^2/s\ge1$ the bound is
$$
 \frac C q\sum_{i\ge1}(w2^i)^{3/2}
                  e^{-c w2^i/i^4}\ll1/q.
$$
The series is uniformly bounded by absorbing the power
into half the exponential, at a cost polynomial in $i$,
and using $w\ge1$ in the rest. Without a deviation the
event in (16) is impossible if $s=m$. Otherwise $s$
is comparable to $q^2$ and (11) with $j=1$ gives the
same $O(1/q)$ bound at $s$.

**Cost of reversal after stopping.** A violation requires
at least $q/4$ remaining dates. Wait $\lfloor q/8\rfloor$
steps. At $\sigma$ all pair offsets $Z$ are at most
$2D^{16}$ by (10). Their conditional means after the
wait are bounded by (7), and the added rows still lead.
Order the two parents now as $P,R$ in decreasing count.
For a representative $z$ at the stop which violates
the count bound at $m$,
$$
 |J_m(x)-J_m(x+1)|
 \le (J_m(R)-J_m(P))_+ + (J_m(P)-A_m(z))_+ .                    \tag{17}
$$
Here $A_m(z)$ uses the tag of its row. Both differences
on the right start nonpositive after the wait. Dropping
the final violation test, (7) bounds their expected
positive parts given the stopping prefix by an absolute
constant, summing over the two possible parent orders.
Hence on a violation the mean parent gap costs at most
$C N_\sigma$ given that prefix. The parent $Z$ at $m$
also has bounded mean given the prefix. Applying (7) to
the parents from $m$ to $n$ costs at most
$C N_\sigma/\sqrt B$ after integrating over this
intervening segment with a violation. A merged parent
pair at $\sigma$ cannot contribute. Use the stopped
count bound and sum $1/q$ over the groups. Adding the
prefix failures proves (16).

## 5. Radius and isolation

Divide (14) and (16) by $\Pr(S_n)\asymp B^{-1/2}$.
Equation (14) proves the first assertion. Sum (16) on
bands $D=d,2d,\ldots$ through $m$. With
$Q=C_3\sqrt{D\ln(2D)}$ the conditional exception is
$O(1/\sqrt{d\ln(2d)})$. Hence simultaneously for
$d\le a\le m$ no low row has
$$
 |c|\le2^{2a-C_5\sqrt{a\ln(2a)}}
$$
for large enough $C_5$. With $Q=\lambda D/16$ instead,
$2^{2a-8Q}\ge2\cdot3^a$ for large $D$. Thus all low
rows with $|c|\le2\cdot3^a$ and $a\ge d$ are excluded
at conditional cost $O(1/d)$. This also proves the tail
of $K$, since $a>m$ is impossible. Bounded starting
parameters in these estimates are absorbed by constants.

For the opposite bound in (1), let $t_i(y)$ be the date
of odd departure number $i+1$ starting with $i=0$.
For $y=x,x+1$ and $D\le a<2D\le2H$, except with
probability $O(D^{-10})$ before conditioning, we have
$$
 t_i(y)\le2i+C_6\sqrt{D\ln(2D)}\quad(0\le i<a).
$$
Indeed test the centered count on each parent through
$6D$ by the fair maximal inequality with sufficiently
large constant. This controls the departure dates for
large $D$. The test is known by $6D<m$ for large $B$.
The prefix bound and summation over doubled $D$ cost
$O(d^{-9})$ conditionally. By the shortcut formula
$$
 R^{J_t(y)}(y)=2^t T^t y,\qquad
 R^a(L)=3^a L+\sum_{i<a}3^{a-1-i}2^{t_i(L)} .
$$
Thus $R^a(L)=3^a x+c$ with $0<c\le
2^{2a+C_7\sqrt{a\ln(2a)}}$, since $4/3>1$.
Its intercept is prime to three. Up to and including
the date of the $a$-th departure from $L$ the new
row only halves, and then agrees with $L$ including
the tag $a$. This gives (1).

For signed offsets extend the shortcut by the same
formulas to all integers. It preserves strict sign.
The identity
$$
 T^h(2^h u+j)=3^{J_h(j)}u+T^h j                                \tag{18}
$$
holds also with signed $u,j$ by parity coding. For
$|j|\le2^h$ we have $|T^h j|\le3^{J_h(j)}$ by shifting
$j$ by $2^h$ toward the opposite sign. Also
$|T^h j|\le4^{J_h(j)}2^{-h}|j|$. Thus for (2) one has
$a=J_h(j)\ge(1-e)h/2$ and $|c|\le2\cdot3^a$ including
the change of center. Combine the second exclusion above
with the two-color assertion to obtain (2).

For the larger grids the same shift, now by $2^{h+r}$,
gives $0\le c=T^h j\le2^r 3^a$, strictly between the
bounds for interior offsets. When $h,r\le H$ these
rows are covered by (14). If the grid point has parent
color $u$, then after $m+h$ shortcuts it agrees with
the parent after $m$, at common odd count at most $m$.
The lift identity and commutation of $R$ with doubling
give the stated transport. Taking differences of
successive binary lengths cancels the extra $h$, and
multiplying two neighboring differences cancels the
orientation. For invariant labels all sites compared
are at least $2^{B-m}$.

## 6. Counting the low points

For $a>0$, $c=T^h j$ is prime to three by the last odd
departure. For $a=0$ the offset is a multiple of $2^h$.
With $0<c<2^r 3^a$, a prescribed row $(a,c)$ of positive
tag occurs exactly once per solution
$$
 1\le i_1<\cdots<i_a\le h,\qquad
 c\equiv\sum_{l=1}^a3^{l-1}2^{-i_l}\pmod {3^a}.                \tag{19}
$$
Here $h-i_l$ are the odd dates in reverse order.
The affine identity gives
$$
 j/2^h=c/3^a-\sum_{l=1}^a3^{l-1-a}2^{-i_l}.
$$
Conversely invert from $c$ with gaps $i_l-i_{l-1}$,
$i_0=0$, at each step replacing $v$ by $(2^g v-1)/3$.
The first step is integral by (19). Multiplying by
$2^{i_1}$, subtracting one, and dividing by three gives
(19) for the remaining gaps at modulus $3^{a-1}$.
The predecessors are odd, and any unused initial dates
are filled with even steps. The sign argument for (18)
forces $0<j<2^{h+r}$. Distinct solutions give distinct
parity words.

The order of two modulo $3^a$ is $P=2\cdot3^{a-1}$
since cubing $1+3^s u$ for $s\ge1$, $3\nmid u$,
raises the valuation of the difference from one by one.
Among the $P^a$ residue tuples, $P^{a-1}$ satisfy (19)
since all but the first index determine its residue.
For fixed residues write the least positive gap residues
with sum $s$. Adding nonnegative multiples of $P$ to
each gap gives exactly
$\binom{a+\lfloor(h-s)/P\rfloor}{a}$ choices. The upper
entry is nonnegative even for $h<s$, since $s\le aP$.
Thus the leading term per residue tuple is
$h^a/(P^a a!)$. On one edge there is one low endpoint
and the remaining points are exactly these contributions
from the listed low rows. This proves (3) for every
depth.

At consecutive depths the even low offsets are precisely
the doubles of all preceding low offsets, by one halving.
Hence $Q_h-Q_{h-1}$ counts odd low offsets. For $h\ge3$
all but $O_K(h^{K-2})$ low offsets have at most one odd
departure among their first three, since there are at
most $K-2$ ones left in the other cases. Endpoints have
no early ones. For $K\le1$ there are no exceptions.
Every remaining odd low offset has prefix $100$, so is
$8v+5$. The left neighbor $8v+4$ agrees after three steps
including count, and the right neighbor $8v+6$ has prefix
$011$, hence can be low only in the exceptional set.
Each low-low edge has one odd endpoint. Their number
therefore equals $Q_h-Q_{h-1}+O_K(h^{K-2})$. Counting
incident edges at low points gives (4), subtracting one
at the single low endpoint and two per low-low edge.

## 7. Growing intervals

Use the first exclusion in Section 5 and the outer
construction there, starting the bands at $d$. For
$h,r$ in (5), a low row of tag $a\ge d$ must satisfy
$$
 2a-C_5\sqrt{a\ln(2a)}\le r+\theta a.
$$
This first gives $a=O(r)$ and then the required upper
bound in (5). Tags below $d$ also obey the upper bound.
For the lower bound take
$a=\lfloor r/\lambda-C_8\sqrt{r\ln(2r)}\rfloor$
with $C_8$ sufficiently large. Then $d\le a\le H$
for large $d$ since $\lambda<1$. The constructed
$R^a(L)$ gives a low row with $0<c<2^r3^a$.

Every such row can be realized at $h\ge4a$ in at least
$\binom{\lfloor h/4\rfloor}{a}$ ways. From a positive
integer $v$ prime to three, in each block of four
consecutive positive gaps there are two choices making
$2^g v\equiv1\bmod3$. These differ by two, so at most
one gives $2^g v\equiv1\bmod9$. Choose the first gap
giving a unit predecessor. Choose the block numbers
$b_1,\ldots,b_a\ge1$ with $\sum b_i\le\lfloor h/4\rfloor$,
using gaps $4b_i-3$ through $4b_i$ at step $i$.
Complete with even steps. The distinct choices give
distinct tuples (19). This proves (5).

For (6) put $p=\lceil r/\lambda+C_9\sqrt{r\ln(2r)}\rceil$
with $C_9$ large enough for the upper bound. Reserve
$2p+2$ initial even steps in the construction. All
resulting offsets are divisible by $2^{2p+2}$, so
their neighbors have the first $2p+2$ parities of
$1$ or $-1$, respectively. Each has more than $p$
odd steps, making each constructed low point isolated.
Thus there are at least
$\binom{\lfloor(h-2p-2)/4\rfloor}{a}$ isolated points.
The total low count is at most
$1+2^r\sum_{i\le p}\binom hi$ by parity coding on
full blocks. Each change touches a low point and every
isolated interior point gives two distinct changes.
The elementary bounds $(v/k)^k\le\binom vk\le(ev/k)^k$
now squeeze all three binary logarithms between
$a\log_2(h/r)-O(r)$ and $p\log_2(h/r)+O(r)$, uniformly
when $h/r\ge q(B)\to\infty$. Here $e$ in the binomial
bound is the exponential base. Since $a,p\sim r/\lambda$
uniformly and all the conditional exceptions above tend
to zero, this proves (6).
