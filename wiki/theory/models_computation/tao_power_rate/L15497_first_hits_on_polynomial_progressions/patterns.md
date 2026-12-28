---
name: theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/patterns
desc: |
  An adjacent pair detects the threshold for residue classes.
  Forced parity prefixes from one least miss give delays and
  allow recursive prescriptions with exact clock classes.
tags: []
sources: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/patterns

***

These are the consequences of the [joint law](_index.md).
The visitor supply uses L13795 at ternary depth zero. Every
odd site of an odd Syracuse orbit occurs on its shortcut orbit,
so the density of visitors to any odd positive $y$ prime to
three is $\gg 1/y$.

## 1. The uniform threshold

A monomial of maximal ordinary degree keeps its own coefficient
times $\prod q_j^{\alpha_j}$ in the translated polynomial.
Hence $\max_j\nu_2(q_j)=o(\sqrt N)$ implies all $H_i=o(\sqrt N)$,
uniformly in the classes. All $z_i$ vanish in the limit.
In each first-stage group couple copies from the two initial
lists by running their union as one coalescing system. Each list
retains its law by deletion of particles. Reflection bounds the
probability that corresponding copies remain apart at the end of
the first stage by $O(|z_i|/\sqrt g)$. Once matched, continue
together. This proves sufficiency, since any choice of a bad
class at each size would itself be a sequence of classes.

Conversely pass to a subsequence with $\nu_2(q_j)\ge c\sqrt N$
for some fixed $c>0$ and coordinate $j$. Take $[1,2)^\ell$,
the pair $n_j,n_j+1$ and $F=\{5\}$. The visitor density $p$
at 5 is positive. The odd target 85 has positive visitor density
and goes through 32. From 5 and 32 the orbits meet at 8 without
ever visiting the other site, and the tail from 8 avoids both.
Thus $p<1$.

Restrict only $n_j$ to zero modulo $2^k$ for the largest even
$k\le c\sqrt N$. The positions tend to $-c\sqrt\gamma,0$
since $J_k(0)=0$ and $J_k(1)=k/2$. They share a group of
duration $w_j$. The difference before contact is a Brownian
motion of variance rate two. By reflection the probability of
disagreement of the two visit indicators tends to
$$
 2p(1-p)\operatorname{erf}
       \left(\frac{c\sqrt\gamma}{2\sqrt{w_j}}\right)>0 .
$$
The zero-start prediction is zero. This restricted sample is a
mixture over the finer prescribed systems. At least one of them
has discrepancy at least the mixture discrepancy. This proves
necessity for the assertion over **all** tests.

## 2. Delay from the original orbit

Assume a least positive miss $m$. No iterate of $m$ falls below
$m$. Even starts halve, and $n>1$ congruent to one modulo four
falls below $n$ after two steps. Hence $m\equiv3\bmod4$ and
$Tm=(3m+1)/2$ is odd and prime to three. It lies in a different
component from one. For $F=\{1,Tm\}$ both labels have positive
mass $p_0\gg1$ and $p_1\gg1/m$.

For every $H$ the product identity gives
$$
 H\le \log(2^H T^H m/m)
 =\sum_{v<H,\ T^v m\ {\rm odd}}\log(3+1/T^v m)
 \le J_H(m)\log(3+1/m).
$$
In contrast $J_H(a)=H/2+O_a(1)$ for $0<a<m$ by the cycle
at one. More generally two fixed positive starts whose orbits
meet have odd counts differing by $O(1)$ at every common time,
since their tails agree up to a fixed shift.

Take $x$ uniform on the multiples of $2^k$ in $[2^N,2^{N+1})$,
$k$ even, $k/\sqrt N\to\infty$, $k=o(N)$. For $x^D+a$,
$1\le a\le m$, one has $H=Dk$ and $j=J_{Dk}(a)-Dk/2$.
For each fixed positive integer $D$ the lower constants start
within $o(1)$ of each other in scaled units, while the position
for $m$ escapes to the right. Reflection gives one lower block
and a separate block for $m$ with probability $1-o(1)$.
Distinct degrees are in different groups throughout.

For any fixed finite list of such degrees and any fixed $F$
the labels thus have independent limiting draws per indicated
block. Outside probability $o(1)$ the lower constants have a common
label and, on hits, identical times and odd counts since $a_i=b_i=0$
in the leading forms. On double finite hits, writing $t_F$ for time,
$$
 t_F(x^D+m)-t_F(x^D+a)=
 \frac{\theta}{\gamma}\big(J_{Dk}(m)-J_{Dk}(a)\big)
                         +O_{\Pr}(\sqrt N).
$$
Here tightness refers to the finite-hit submeasure. The difference
is positive with probability tending to one conditional on any
such event of positive limiting mass. For $F=\{1,Tm\}$ either
assignment of opposite targets has limiting mass $p_0p_1$.
All these finite hits occur by $5DN$ except on probability $o(1)$,
since $1/\gamma<5$. The argument uses the same $m$ at every
depth, whether its orbit eventually repeats or escapes.

## 3. Three states at the critical scale

Now set $N=k^2$ and let even $k$ grow. At any one step of the
construction take $x\in[2^N,2^{N+1})$ with
$x\equiv2^k\bmod 2^{k+1}$ and a prescribed residue modulo a
fixed odd integer. The combined class $r\bmod q$ satisfies
$\nu_2(r)=k$, $\nu_2(q)=k+1$.

For each fixed polynomial $P(x)=A+x^t B(x)$ with nonnegative
integer coefficients, $t\ge1$, $B(0)>0$, the nonconstant
coefficients after substitution $r+qv$ are divisible by $2^{tk}$.
The coefficient of $v^t$ from the lowest term has valuation
$t(k+1)+\nu_2(B(0))$ and contributions from higher terms have
valuation at least $(t+1)k$. Thus $H=tk+O_P(1)$. Also
$P(r)\equiv A\bmod 2^{tk}$, so
$j=J_{tk}(A)-tk/2+O_P(1)$.

The three states of $A$ give separated scaled positions. Zero
gives the limit $-t\sqrt\gamma$. A positive visitor to one gives
zero. For any fixed positive miss $A$, all odd orbit sites are
at least 11 since $1,3,5,7,9$ each reach one by iteration.
The product identity with $T^{tk}A\ge1$ gives
$$
 \liminf z\ \ge\
 2t\sqrt\gamma\left(\frac1{\log(34/11)}-\frac12\right)>0 .
$$
The positions are bounded at this stage because $H=O_P(k)$.
For the simpler class $x=0\bmod 2^k$ the same three conclusions
hold directly. For instance $x^D+1,x^D+m$ on that class have
lower limiting probability at least
$$
 p_0p_1\operatorname{erf}\left(\sqrt{\gamma D}
                  \left(\frac1{\log(3+1/m)}-\frac12\right)\right)
$$
of the respective visits to one and $Tm$, by the sharper bound
for $m$ and reflection over duration $D$.

## 4. Selecting one integer at a time

Maintain the auxiliary condition that two nonzero polynomials
in the allowed bounds in the earlier variables have evaluations
in a ratio $s\in G$ only if they are formally proportional by
that very $s$. This holds for constants. At step $j$ the new
list is finite. Substitute the earlier choices in
$P=A+\sum_{d=1}^{D_j}B_d X_j^d$ and regard the result as a
polynomial in $x=X_j$. The earlier evaluations carry the required
states by induction and disjointness of the two targets.

In the first group of any particle the other substituted
nonconstant parts are proportional by elements of $G$. Comparing
each coefficient $B_d$ and using the auxiliary condition shows
that the original parts $U$ are formally proportional. A zero
evaluation here implies the zero polynomial by nonnegativity.
The lowest degree $t$ is common in this group. By Section 3,
among particles tied at any subsequential limiting position
within that group, the states of the older parts agree. Hence
their target requests agree as well.

On any subsequence extract one with all positions converging.
In each first-stage group join limiting ties. Choose distinct
destinations for all remaining particles across the list, ordered
within each group. During the first stage take straight paths to
these destinations, thereafter constant paths until removal.
Sufficiently narrow tubes keep them apart whenever they are
eligible to meet. Independent Brownian paths have positive
probability in these tubes, by the positive bridge probability
of a bounded deviation on each linear segment and positive
normal densities at the endpoints. The limiting experiment then
gives all requested labels with positive probability. Its law is
continuous at the limiting positions by the union coupling in
Section 1, also for the endpoint displacements. In particular
the desired fraction cannot tend to zero on any subsequence.

For $K=m$ the positive older parts of state one are either
the constant $m$ or visitors to $Tm$. Those of state zero
all visit one. Within each $(j,[U],s(A))$ the odd counts
differ by $O(1)$ at this step by Section 2, or the older
parts are all zero. Their scaled positions coincide in the
limit. Thus these classes are exactly the first-stage limiting
ties within groups. The preceding tubes can keep distinct
classes separate, with distinct endpoint intervals. On the
requested labels all hits are finite. The joint law gives
identical adjusted times, sites and adjusted odd counts within
each class except on a vanishing error.

For distinct classes of equal degree $D$ at this step,
$\gamma(t_i-t_{i'})/(\theta M)$ is the difference of
$C_i+z_i$ and $C_{i'}+z_{i'}$. Require all such endpoint gaps
to exceed a sufficiently small positive tolerance along the
chosen subsequence. A bounded Lipschitz test vanishing at gaps
below half the tolerance and equal to one above the tolerance,
multiplied over the pairs and by the discrete label and partition
requirements, still has positive limiting lower expectation.
The adjustments $\nu_2(B)$ are fixed here. Distinct degrees
already separate at order $N$, and every new time grows beyond
any fixed previous time on the desired hits outside a vanishing
error. This proves a positive lower fraction for the exact
requirements by contradiction along subsequences.

Finally, positive evaluations of all polynomials through this
step are bounded by $X^{O(1)}$ with the older data fixed.
For each pair there are $O((\log X)^2)$ possible ratios in $G$
by bounding the reduced numerator and denominator. For each
ratio the equation has at most $D_j$ roots unless it is an
identity in $x$. An identity implies formal proportionality
by applying the auxiliary condition also to the constant
coefficient. Discarding the extraneous roots costs a vanishing
fraction of the $\asymp X/q$ choices. Select one remaining
$h_j$ with $k\ge j$ meeting the growth requirement. This
preserves all earlier conditions and completes the induction.
