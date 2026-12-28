---
name: theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/_proof
desc: |
  Bound the total mass of each first contraction
  date and obtain single class lower bounds from
  strict arrivals. Restrict the resulting class law
  to a positive-probability mark.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/_index|the size and date laws]].
On $0\le p<1/\theta$ extend the formulas for $z,I$
temporarily, calling the latter function $I_0$. Then
$$
 z(p)=\beta\left(\frac1{1-\theta p}-\frac1\gamma\right),
 \qquad z'(p)=\frac{\gamma}{(1-\theta p)^2}.
$$
Differentiating in the interior gives
$I_0''(z(p))=-H''(p)(1-\theta p)^3/\gamma^2>0$.
The minimum zero is at $p=1/2$ and $I_0$ equals one
at both ends of $D$. It exceeds one for $p>p_*$.
In particular $I$ is continuous on $D$ and each
level there has zero length.

## 1. Upper estimate with one vote per start

Fix $C'>C$ sufficiently close so that $C'L<142b/95$
eventually. By
[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_index|L16096(c)]]
every contraction occurs by $C'L$ with probability
tending to one. If $\tau=t$ and $J_t=k$, then
$L\le t-\theta k<L+1$, so at most one count occurs
per date. For each fixed offset from the random anchor
the starting sample is a uniform interval of $2^b$
integers. For $t\le b$ each parity word occurs with
probability $2^{-t}$ by the lifting bijection. Thus
the probability of count $k$ is at most
$2^{-t(1-H(k/t))}$. For $b<t\le C'L$ use
[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_proof|L16096, proof Section 3, extended (6)]].
It gives the same upper bound with an added $o(b)$
in the exponent, uniformly. Indeed $k/t\le1/\theta$
and $k/t>(1-(L+1)/t)/\theta>1/2$ eventually by
$C>20$, $\theta<8/5$ as in L16150. In this case
$b=O(L)$.

Taking expectations of the window fractions, using
Markov's inequality with factor $2^{\sqrt L}$, and
summing the error probabilities over $O(L)$ dates
gives with probability tending to one the simultaneous
bounds
$$
       2^{-L}\#\{y:\tau(y)=t\}
              \le 2^{-t(1-H(k/t))+o(L)}.                      \tag{5}
$$
No independence across offsets is used. With $p=k/t$
we have $0\le p\le(1-1/C')/\theta<1/\theta$. Uniformly,
$$
       q'_y=z(p)+O(1/L),\qquad
       t(1-H(p))=L I_0(z(p))+O(1),
$$
because $t(1-\theta p)\in[L,L+1)$.
If occupied, a date contributes at least $2^{-L}$,
so $I_0(z(p))\le1+o(1)$. All limit positions must
belong to $D$. By
[[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_index|L16150(b)]],
$\max|q_y-q'_y|=o_{\Pr}(1)$. We can restrict to
deterministic vanishing tolerances for these errors
with probability tending to one, by a diagonal choice.

For either coordinate in a fixed closed set $E$, every
sequence of contributing dates has a subsequence with
$z(p)$ tending to a point in $E\cap D$. Thus if the
intersection is empty there are eventually no such dates
on the good events. Otherwise the minimum contributing
rate is at least $\inf_E I-o(1)$ by compactness and
continuity. Sum (5) to get the upper bound in (1).
This argument also proves uniform proximity of both
supports to $D$ and works for any coordinate differing
by $o_{\Pr}(1)$ in the maximum norm.

## 2. Both size bounds for a class

By L16150(a) all but $o_{\Pr}(f)$ classes have a
common record, hence a common $q_y$. Cover $D$ by
finitely many closed intervals of oscillation of $I$
at most $\epsilon/4$, and extend the two end intervals
slightly outwards using $I(\widehat z)$. All positions
lie in the cover with probability tending to one.
For any common-record class the upper bound just
proved for its interval bounds its entire class mass.
Use tolerance $\epsilon/4$ simultaneously on this
fixed cover. Thus
$$
                 -L^{-1}\log M(y)\ge I(\widehat q_y)-\epsilon/2
$$
for every member of these classes.

For the other direction use the retained entries in
[[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_proof|L16150, proof Sections 1, 2, 4 and 5]].
We specify the order of parameters. For any proposed
small positive proportion and exceptional probability,
take $C'$ close enough to $C$, the interior margin
$\delta$ small, the label cutoff large and then the
block multiplier $K$ large, all fixed before letting
$b$ increase. By (9) and (11) in that proof, with at
most the proposed limiting exceptional probability all
but the proposed proportion of the classes can be taken
from retained entries with a common record across all
their members. Here the total number divided by $f$
converges in probability to the strictly positive
$2\sqrt{\gamma/\pi}\,|D|$.

Each such class contains all starts of a witness at
some date $d$ in $[(1+\delta)L,(C-\delta)L]$.
For $p_d=(1-L/d)/\theta$ formula (5) of that proof
gives mass at least
$$
       2^{-d(1-H(p_d))-o(L)}
                      =2^{-L I(z(p_d))-o(L)}.                  \tag{6}
$$
The uniform witness time estimate in its Section 2
gives $h=d+B/\gamma+o_{\Pr}(L)$, so
$q_y=z(p_d)+o_{\Pr}(1)$ uniformly on the retained
classes. It is important here that the date $d$ need
not be a first contraction. The witness gives the
lower size bound, and equality of $h$ gives the
coordinate for every other member. Uniform continuity
on $D$ yields the other half of (2). Since both the
proportion and exceptional probability were arbitrary,
the number of exceptional classes is $o_{\Pr}(f)$.

The class convergence in L16150(a), (2) and continuity
of $z\mapsto I(\widehat z)$ imply the joint law in (b).
For instance, first restrict the labels to a finite
set and the positions to a compact enlargement of $D$,
losing arbitrarily little probability. On that product
the test is uniformly continuous since the size
coordinate lies in $[0,1]$. Thus (2) permits the
substitution. The level sets of $I$ have zero length,
so the limit at $I\le a$ holds for every specified
threshold. Multiplying by the limiting class count
divided by $f$ gives (3).

## 3. Marks and open sets

Enlarge $F$ to include the finite exception set of
$g$. Then $g(y)=g(W(y))$ since the mark is unchanged
up to the first visit to $D_0\cup F$, where
$D_0=\{x:h(x)=0\}$. This also proves existence of its
natural law from the law of $W$. If the specified
mark is a first hit label, include the target set in
$F$. The label determines the future trajectory from
$W$ and the difference between its first hit time
and $h$ on hits, including when the hit comes first.

Restrict the desired positive-probability mark to
one value of $W$ of positive limiting mass giving it.
Choose a fixed interior subinterval of positions within
$\epsilon/3$ of $z$ with $I$ differing from $I(z)$ by
less than $\epsilon/3$. By L16150(a) a positive fraction
of classes have that label and lie in this subinterval,
with probability tending to one. Discard the negligible
classes without a common record and the exceptions
in (2) at tolerance $\epsilon/3$. Every remaining
class in this restriction has the required mass and
common mark. Uniform closeness of $q'$ holds for all
its members. At the chosen value of $W$, any required
first hit has a fixed finite signed delay from $h$.
This proves (c).

For an open set with finite infimum of $I$, take
an interior point of $D$ in that set with rate within
$\epsilon/2$ of the infimum. This is possible even
when an endpoint realizes the infimum by continuity
from inside. Apply (c) with constant mark and a smaller
positive tolerance so that the positions remain in
the open set. This proves the lower bound in (1).
For infinite infimum it is automatic. A fixed finite
net of interior points gives the remaining Hausdorff
bound. The same reasoning works under any uniformly
$o_{\Pr}(1)$ change of coordinate by keeping the
chosen neighborhoods strictly inside the open set.

## 4. Visits and extrema

Apply the support limits to the endpoints
$\beta(1-1/\gamma)$ and $\beta(C-1/\gamma)$ to get (4).
For $R$ as in (d), L16150(b) gives $\Lambda\le R$
simultaneously with probability tending to one.
The first time $t_R$ in $[1,R]$ then satisfies
$$
                 t_R\le h\le t_R+16\log R.
$$
Indeed the remaining minimum time from the first site
is bounded by sixteen times its log size by comparing
with the tilted value at date zero. Since $\log R=o(L)$
the uniform change of coordinate used above applies.

Finally, for a hit at time $t$ of a fixed finite target
$F$, $h\le t+\max_{v\in F} h(v)$. This gives the lower
bound on the earliest hit from (4). Positive visiting
density gives a first hit label of positive mass.
Apply (c) near the left endpoint for the matching
upper bound and near the right endpoint for the
existence of a late visitor, taking coordinate
tolerances small compared with $\beta\epsilon$.
These two applications complete (d).
