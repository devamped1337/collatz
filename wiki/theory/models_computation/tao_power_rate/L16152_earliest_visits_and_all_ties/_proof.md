---
name: theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/_proof
desc: |
  Bound prefix counts at first contraction and supply
  prefixes by inverse odd steps. Match their exact
  first visits on bounded date intervals and sum a
  uniform tail over the later intervals.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/_proof

***

This proves [[theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/_index|L16152]].
Use the notation there. In particular $B=b-L$.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives existence of the visiting density. For $F=\{1\}$
it is positive because one is a tilted head of positive
limiting mass, and every start minimizing there visits
one. Throughout, first visits include time zero. All
constants may depend on the fixed target.

## 1. Upper count by first contraction

Write $J_i$ for the number of odd departures before
date $i$ and $W_i=i-\theta J_i$. Iterating the affine
steps gives
$$
 T^d y=2^{-W_d}y+
       \frac13\sum_{\substack{0\le i<d\\T^i y\ {\rm odd}}}
                              2^{W_i-W_d}.                       \tag{5}
$$
Indeed an odd departure adds $1/2$ and the remaining
multiplier is $2^{W_{i+1}-W_d}$, with
$W_{i+1}=W_i+1-\theta$. In particular
$T^i y\ge 2^{b-W_i}$ on our window.

A hit for large $B$ requires a first date $d$ with
$W_d\ge L$. It precedes or equals the hit, since before
then the site exceeds $2^B$. We call this date the
first contraction. It satisfies
$$
 d=L+q,\quad q\ge0,\qquad L\le W_d<L+1,\qquad
 k=J_d=\lfloor q/\theta\rfloor.
$$
The overshoot uses the upper step bound one. Put
$Q_d=3^k2^{-d}x$. By (5) every first contraction at $d$
has site in $[Q_d,Q_d+1+k/3]$. There are only $k$
additive terms, even when $L/B$ is large. A parity
word of length $d$ and an output site specify the input
uniquely by (5). For $0\le q\le C B$ with $C$ fixed,
the number of starts with this first contraction date
is at most
$$
                    (2+k/3)\binom{d}{k}.                        \tag{6}
$$
Uniformly on $0\le q/\sigma_B\le H$ for fixed $H$, the
base-two logarithm of (6) is at most
$$
                      (q/\sigma_B+o(1)) A_B .                   \tag{7}
$$
For $k>0$ use $\binom dk\le(ed/k)^k$. The main term
$k\log_2(L/\sqrt B)$ is at most $(q/\sigma_B)A_B$.
The remainder is $O_H(\sqrt B+\log_2(2+B))$ since
$d/L\to1$ uniformly and
$k|\log_2(\sqrt B/k)|=O_H(\sqrt B)$.
For $k=0$ use (6) directly. The logarithmic cost of
summing over all these dates is also $o(A_B)$.

## 2. Many prefixes reaching one site

Fix $q/\sigma_B\to r>0$ finite, with deterministic
integer $q$. With $d,k$ as above put
$$
 a=\lceil 4\log_2 B/\theta\rceil,\qquad k'=k+a,\qquad
 D=2^d/3^{k'}\asymp 2^L/B^4 .
$$
Choose an odd positive integer $v$ prime to three,
within four of $(x+2^{L-1})/D$. Such a choice exists
by reduction modulo six and $v\to\infty$. We construct
starts with site $v$ at date $d$, count $k'$, and
all sites before $d$ greater than $v$.

From an odd unit $u$ prime to three use a reverse step
$$
 u\longmapsto (2^g u-1)/3,\quad
 2\le g\le\lfloor d/k'\rfloor,\qquad 2^g u\equiv4,7\pmod9 .
$$
The result is odd and prime to three. For $u>1$ it
exceeds $u$. Forward, the first departure is odd and
the next $g-1$ are even, at sites at least $2u$.
Powers of two modulo nine have order six and run
through all units, so each complete group of six
successive exponents gives two choices. Since
$d/k'\to\infty$, there are at least $c d/k'$ choices
at each step for an absolute $c>0$ and all large $B$.

Take $k'$ such reverse steps starting at $v$. Multiply
the final predecessor by $2^{d-\sum g}$ to prepend
even steps. The resulting words are distinct, since
reading from the first odd input identifies each forward
gap including the final one. Thus the starts are
distinct. Since $T^i y>v=T^d y$ for $i<d$, (5)
applied from date $i$ gives $W_i<W_d$. Applying it
from zero now gives
$$
                      D(v-k'/3)\le y\le Dv.
$$
These bounds lie inside the window for large $B$,
since $D(4+k'/3)=o(2^L)$. No site through date $d$
can be in $F$. All the constructed starts share any
later first visit from $v$, including its total odd
count. Their number has base-two logarithm at least
$$
       k'\log_2(d/k')-O(k')=(r+o(1))A_B.                        \tag{8}
$$
Indeed $k'/\sqrt B\to r/(2\gamma^{3/2})$ and
$\log_2(d/k')=\log_2(L/\sqrt B)+O_r(1)$.
There is no need for $d$ to be the first contraction
of these starts. The argument works jointly for any
fixed finite set of positive $r$.

## 3. Comparison at bounded scaled dates

Use [[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_index|L16149]]
with $K=H\sigma_B/\sqrt B$ fixed, $A=6$, $B_0=B$,
$V=\lfloor 2^{-L}x\rfloor$ and $c_q=\lfloor q/\theta\rfloor$.
The integer $V$ is exactly uniform on the required
octave. Relative date $q$ means absolute date $L+q$.
Include the whole list
$$
 \left(\left\lfloor3^{c_q+i}2^{-q}V\right\rfloor+j,\ c_q+i\right),
 \quad 0\le i\le6\log_2 B,\quad |j|\le B^6                     \tag{9}
$$
of sites and counts with integer offsets. The comparison
contains the following paths.

- For every actual first contraction in Section 1 use
  $i=0$. Replacing $2^{-L}x$ by $V$ in $Q_d$ changes
  it by less than one. The required shift is $O_H(1+B)$.
- For the supply of Section 2 use $i=a$. Its unrounded
  central value is $3^aQ_d+2^{L-1}/D$. Replacing
  $2^{-L}x$ by $V$ in $3^aQ_d$ costs at most
  $3^a\le3B^4$. Both the centering shift and the total
  shift in (9) are $O(B^4)$, and $a\le6\log_2 B$ for
  large $B$.
- The multiple $y_0$ has only even departures in its
  first $L$ steps and site $\lceil 2^{-L}x\rceil$ at
  date $L$. It has no earlier hit and occurs in (9)
  with $q=i=0$.

The scaled position in L16149(a) is $q/\sigma_B$.
There the label is the first site in $F$ or at a
site minimizing its own tilted path at zero, whichever
comes first. It determines visiting $F$ by following
the orbit from that site, including the site itself.
Its natural law therefore gives the hit mark with
probability $p$. This use of the natural law is valid
for any set of the discrete labels.

Consequently the finite list of distinct classes,
their hit indicators and their normalized hit times
on hits converge jointly to the time-one image of
$[0,H]$ with independent marks and with each marked
time equal to the image position. The normalization
subtracts $L+B/\gamma$ and divides by $\sigma_B$.
We may retain the incidences of each class with
any fixed finite subdivision into intervals of
positive length, and with any fixed finite list of
deterministic dates with limiting scaled positions.
In particular at each of those dates the incidence
consists of one class with probability tending to
one. Thus the choice of the actual shift or even of
$i$ there may depend on the entire $x$. At other
dates we use the full upper list. This argument
requires no claim that every date has just one
class simultaneously.

With probability tending to one the records agree
exactly within each class, including absolute first
visit date, site and total odd count when present.
In the limit the hit times of distinct hitting
classes are distinct. For each fixed $H$ it follows
that the probability of two distinct hitting classes
within $o(\sqrt B)$ steps tends to zero. Indeed one
can first bound the finite list length in probability
and then let a fixed scaled separation go to zero.

## 4. A summable bound on late first contractions

For every fixed real $s$ we claim
$$
 \lim_{H\to\infty}\limsup_{B\to\infty}
 \Pr\left(
 \begin{array}{c}
 \exists\,y\in\mathcal W:\tau(y)\le L+B/\gamma+s\sigma_B,\\
 \text{first contraction of }y\text{ later than }L+H\sigma_B
 \end{array}
 \right)=0 .                                                     \tag{10}
$$
The inner limit superior is along any sequence of
the stated kind. Only $q\le C B$ is relevant for a
fixed $C>1/\gamma+1$. Take $D_0=\lfloor\sqrt B\rfloor$
and divide those $q$ into blocks $q=q_0+r$, $q_0=jD_0$,
$0\le r<D_0$. To apply L16149 to one block write
$$
 k_0=\lfloor q_0/\theta\rfloor,\quad
 B_0=B-q_0+\theta k_0,\quad
 V_j=\lfloor x\,3^{k_0}2^{-L-q_0}\rfloor,\quad
 c_r=\lfloor(q_0+r)/\theta\rfloor-k_0 .
$$
Here $B-\theta<B_0\le B$ and $c_r=r/\theta+O(1)$ is
nonnegative. The law of $V_j$ differs in total
variation from the uniform integer octave of height
$B_0$ by $O(2^{-L}+2^{-B})$. In fact, with slope
$\lambda=3^{k_0}2^{-L-q_0}$ the image before flooring
has real range $[2^{B_0},2^{B_0+1})$. Each full unit
cell has $\lambda^{-1}+O(1)$ preimages, and at most
two boundary cells cost $O(\lambda^{-1})$ each.
Divide by $2^b$, using $\lambda\le2^{-L}$ and
$2^b\lambda=2^{B_0}$.

Use L16149(b) with $K=1$, $A=6$ on this octave.
Subtract $k_0$ from all counts and $L+q_0$ from
all dates. Each actual first contraction in the block
occurs among the births with $i=0$. Indeed
$3^{c_r}2^{-r}<3$, so rounding $V_j$ costs at most
three at that birth, and (6) used only an $O_C(B)$
site allowance. We may extend the last block to
its full length.

Write $h(u)$ for the earliest minimizing date of
$2^{t/16}T^t u$ and $h_*=\max_{z\in F}h(z)$. A
visit from $u$ at relative time $t$ implies
$h(u)\le t+h_*$ by minimizing on the suffix.
Thus an event in (10) from block $j$ requires
$$
 h(u)\le B/\gamma+s\sigma_B+h_*-jD_0-r
$$
for some birth site. For all sufficiently large
$j$ depending on $s$, and $B$ large, this forces
$|h(u)-B/\gamma|>j\sqrt B/4$. The probability per
block by L16149(b) is therefore
$$
             O(j^{-2}+B^{-4}+2^{-L}+2^{-B}).
$$
There are $O_C(\sqrt B)$ blocks and the first
relevant index is at least $H\sigma_B/D_0-1$.
Summation proves (10) because $L/\sqrt B\to\infty$.
Dependence among blocks plays no role.

## 5. Recovering all minimizers

For two Brownian starts at distance $z$, the chance
of different positions at time one is
$\operatorname{erf}(z/2)$ by reflection of the
difference, of variance two per unit time. For a
finite ordered mesh in $[0,H]$ with spacings $d_j$,
the mean number of positions is
$1+\sum_j\operatorname{erf}(d_j/2)$ by order.
Refine through a dense sequence including both ends.
Since $\operatorname{erf}'(0)=2/\sqrt\pi$, the mean
tends to $1+H/\sqrt\pi$. Hence
the entire image there is almost surely finite.

A fixed positive starting point shares its image
with nearby starts on both sides almost surely,
by taking points approaching from each side in
the reflection formula. The same holds on the
right at zero. Thus adding countably many specified
points leaves the full image unchanged almost surely,
and each image comes from an interval of positive
width in the dense set. The images of the positive
integer starts tend to infinity almost surely by
summable Gaussian tails. By order, the complete
image is infinite but finite below any given level.
It has a first marked point almost surely since
$p>0$. The starting interval of this point has
positive width and finite right boundary. This also
shows that the construction is independent in law
of the chosen countable dense set.

Fix a small probability tolerance. Choose $s$ large
so that $V_p<s$ except within this tolerance. Next
take $H$ large so that $R_p<H$ with the same guarantee
and the probability in (10) is small. Partition
$[0,H]$ by a fixed mesh of maximum spacing $\delta$.
Include its nodes as probes in Section 3, rounding
the associated dates down. Take $\delta$ small
enough that the starting interval of $V_p$ has
width greater than $2\delta$ except with small
probability. No deterministic node is a boundary
almost surely.

For this fixed mesh couple the list of Section 3
with the limiting list. With probability tending
to one the discrete lengths, marks and incidences
match, and the errors in the scaled hit times
tend to zero in probability. For instance truncate
to a bounded list length and bounded finite clocks,
then match the masses in a finite partition by
discrete data and small clock boxes. Choose box
boundaries of zero limiting mass and let the
truncations grow and the box size decrease slowly.
The Brownian list can be retained as part of its
full half-line experiment. Each of its positions
comes from one of countably many Gaussian marginals.
Hence there is no atom at $s$, and no ties between
distinct positions. The first marked entry on the
good event therefore has the smallest actual hit
date in the comparison and is below the cutoff
in (10), with vanishing error probability.

There is a positive mesh node inside this first
marked interval within $2\delta$ of its right
boundary. At that node use the entire supply of
Section 2. By the fixed-date incidence and exact
agreement in Section 3, all these starts hit at
the same first date as that entry. Thus its date
is attained in the window. Conversely every earlier
or tied hit in the window has a first contraction,
which by (10) can be taken inside the tested range
up to the prescribed error. Its record occurs in
the comparison by Section 1. No earlier hit is
possible there. Every tied hit belongs to the
same entry.

The subinterval incidences put every such first
contraction at $q/\sigma_B\le R_p+\delta$. Sum (6)
using (7) for the upper bound. For the lower bound
use (8) at the selected node, valid simultaneously
at all positive nodes. We obtain
$$
 R_p-2\delta-o(1)\le \frac{\log_2 M}{A_B}
                       \le R_p+\delta+o(1)
$$
on the good events. The normalized first date
approximates $V_p$ on those same events. Sending
the tolerance and mesh size to zero proves (1)
and the assertion that the window contains a hit
with probability tending to one.

This proves joint convergence also with the hit
indicator of $y_0$, retained at zero. Its limit
is the independent mark on the leftmost position.
When marked, that position is the first marked
one, so $y_0$ attains the exact first date except
with vanishing error. The mark has probability
$p>0$, and conditioning on it leaves the Brownian
paths unchanged. The endpoint and right boundary
are then precisely the pair for $p=1$. This proves
(2) and the conditional assertion.

## 6. Ordinary first visits

For an odd target set the shortcut skips only even
intermediate sites. Hence a first hit at shortcut date
$t$ is a first hit at ordinary date $t+J_t$. For any
such hit by $L+CB$ with $C$ fixed, multiplication
along the path gives
$$
 \log_2 T^t y=\log_2 y-t+\theta J_t+
   \sum_{\substack{i<t\\T^i y\ {\rm odd}}}
       \log_2\left(1+\frac1{3T^i y}\right).
$$
The correction is nonnegative, $\log_2 y=b+O(1)$
and $\log_2 T^t y=O_F(1)$. Thus $J_t=O_C(B)$.
All the sites before the first hit are distinct,
since an earlier repetition would rule out a
first visit at $t$. Bounding the sum over the odd
sites by a constant times the harmonic sum through
$J_t$ gives, uniformly even for arbitrarily large $L$,
$$
       t+J_t=(1+1/\theta)t-b/\theta+O_C(\log(2+B)).             \tag{11}
$$

By (1) a shortcut winner gives an ordinary visit
by $L+O(B)$ with high probability. Any start tying
or improving its ordinary time has shortcut time
no larger than that ordinary time. Apply (11) to
both starts. Their shortcut times must differ by
$O(\log(2+B))=o(\sqrt B)$. With arbitrarily high
probability all such dates are under the cutoff
in (10), by tightness in (1) and a fixed increase
of $s$. Thus we can use a fixed large $H$ as before.
Distinct hitting classes have a larger separation
except with vanishing probability, by Section 3.
Within the same class the hit dates and the odd
counts agree exactly. This applies also to every
shortcut tie. Consequently the two minimizing sets
are identical with probability tending to one.

At $t=L+B/\gamma$ the main term of (11) equals
$L+3B/(2\gamma)$ since $1-\gamma=\theta/2$.
The fluctuation scale is multiplied by $1+1/\theta$.
The error in (11) is negligible on that scale.
The conditioning event in (2) is the same for both
maps and has limiting probability $p>0$, giving
the claimed conditional law too.

## 7. The Brownian marginals

There is almost surely no boundary at a specified
$r>0$. Exactly $N(r)-1$ distinct positions have
their entire starting intervals strictly before
$r$. The event $R_p\ge r$ means none of those
positions is marked. The event $V_p>u$ means none
of the $D(u)$ positions at or below $u$ is marked.
Conditional independence gives (3), also at $r=0$.
For $r>0$, translation invariance identifies $N(r)$
with the image count for an interval of length $r$
in [[theory/models_computation/tao_power_rate/L16147_critical_window_marks/_index|L16147 (3)]].
Substituting $1-p$ for its generating function
argument gives the stated Pfaffian. At length zero
both sides are one.

For $p=1$, $R_1\ge r$ means the starts at $0,r$
coalesce by time one. Its probability is
$\operatorname{erfc}(r/2)$. For $r>0$ the reflection
principle gives the density of surviving pairs at
$u<v$ as
$$
               \phi(u)\phi(v-r)-\phi(u-r)\phi(v).
$$
Indeed swapping the two paths after their first
contact pairs the removed paths with reversed
endpoint order. Integrating this expression over
$v>u$ and subtracting it from $\phi(u)$ gives (4).
At $r=0$ the formula reduces to $\phi(u)$.

Finally let $0<p<1$. Jensen's inequality and the
mesh calculation in Section 5 give
$\Pr(R_p\ge u)\ge (1-p)^{u/\sqrt\pi}$ for $u>0$.
For fixed $0<\epsilon<1$, order and the one-point
Gaussian law at $(1\pm\epsilon)u$ give
$$
 \begin{aligned}
 \Pr(R_p>(1+\epsilon)u)-e^{-\epsilon^2u^2/2}
    &\le \Pr(V_p>u)\\
    &\le\Pr(R_p>(1-\epsilon)u)+e^{-\epsilon^2u^2/2}.
 \end{aligned}
$$
For the first bound the marked endpoint is at
least the image from $(1+\epsilon)u$ on the indicated
event. For the second, on $R_p<(1-\epsilon)u$ it
is bounded above by the image from $(1-\epsilon)u$.
There are no atoms of $R_p$ at positive fixed points.
The Gaussian errors are negligible compared with
the displayed exponential lower bound. Taking
negative logarithms, dividing by $u$, and sending
$\epsilon$ to zero proves equality of the respective
upper and lower limits.
