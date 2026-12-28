---
name: theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/_proof
desc: |
  Generate conditional biases by predictable interventions.
  Charge nonzero levels to moves, bound large ties by a
  logarithmic potential, and count trials interrupted at small ties.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/_proof

***

For [[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/_index|L15462]] the upper bound is a direct fair-bit comparison
with interventions. We use [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] for the matching example.
The [dilation estimate](dilation.md) provides an input law
to which the bound applies.

## 1. Conditional bias and the affine pair

At a given prefix put $p=\Pr(b_j=1\mid b_0,\ldots,b_{j-1})$.
With probability $|2p-1|$ prescribe the more likely value,
otherwise draw a fresh fair bit. This generates the required
law and its expected number of interventions is $K$. More
generally allow arbitrary randomized interventions decided
from the past before the next fair draw. We prove the bound
with their expected count in place of $K$. Expectations
at a fair or exceptional step condition also on this decision.

For a fixed integer $h$ use $x,x+h$ with the sampled low bits
of $x$. One may choose higher bits to make both positive.
After $t$ steps both states are affine in the same unread
quotient with slopes $3^{J_t(x)},3^{J_t(x+h)}$. The counts
and intercepts are fixed by the first $t$ bits. At a count
tie the two slopes agree, so equality of sites then depends
only on the exposed bits. It persists after every further
step. Counted agreement by $n$ is thus well defined on
the residue class.

Let $D$ denote the signed count difference, second minus
first. Order by exponent, breaking ties consistently. If
$z=3^{|D|}$ the upper site is $z$ times the lower plus an
integer $I$. The next bit selects the lower parity bijectively
since its slope is odd. Whether the two parities disagree is
determined by $I\bmod2$. On disagreement $D$ moves by a
unit, a fair sign if the bit is fair. Otherwise $D$ holds.

Set $G=\sqrt{|I|/(1+z)}$. For upper and lower parities
$e,f$ the next intercept before reordering is
$$
 I'=(3^e I+e-z3^{e-f}f)/2 .
$$
Dividing its absolute value by $1+z3^{e-f}$ gives the same
normalization after reordering. Hence the additive part in
the bound for $G'$ costs at most one. At a parity agreement
the two homogeneous factors are $1/\sqrt2,\sqrt{3/2}$.
At a disagreement their squares are
$$
 \frac{3(1+z)}{2(1+3z)},\qquad
 \frac{3(1+z)}{2(3+z)} .
$$
The average of these squares is below one at finite $z\ge1$
and tends to one at infinity, where the roots are distinct.
Concavity and compactness on $[1,\infty]$ therefore give
absolute constants $0<\kappa<1$, $C\ge1$ with
$$
 \mathbb E(G'\mid\text{past, fair})\le\kappa G+1,\qquad
 G'\le C G+1\text{ always}.
 \tag{1}
$$

## 2. Starting the stopped process

Put $b=1+\ln(2+|h|)$ and $t_0=\lceil C_0 b\rceil$ with
$C_0$ sufficiently large. If $t_0>n/2$ the claimed bound
follows by increasing its constant. Otherwise
$$
 \mathbb E|D_{t_0}|\ll\sqrt b+K,\qquad
 \mathbb E\ln(1+G_{t_0})\ll1+K .
 \tag{2}
$$
The fair increments, with zero at each intervention, form a
martingale sum of second moment at most $t_0$. The expected
absolute total of all other increments is at most $K$.
For the second bound write $K_t$ for the actual number
of interventions before $t$ and $D_*=C/\kappa$. Equation
(1) gives by induction
$$
 \mathbb E(D_*^{-K_t}G_t)\le\kappa^t G_0+(1-\kappa)^{-1}.
$$
The right side at $t_0$ is bounded since $G_0\le\sqrt{|h|}$.
Now use $\ln(1+G_t)\le K_t\ln D_*+\ln(1+D_*^{-K_t}G_t)$
and Jensen. This argument only uses an expected count.

Let $a=\lceil\sqrt n\rceil$. From $t_0$ stop at the first
of counted agreement, $|D|\ge a$, or date $n$. Write
$\sigma$ for this stop, possibly immediate. Let $A_i,M_i$
be the expected numbers of dates and moves at signed level
$i$ in $[t_0,\sigma)$. At a fair step the drift of $|D-i|$
is one for a move at level $i$, zero otherwise. Each exceptional
step has absolute drift at most one and contributes at most
one move. Telescoping gives
$$
 \begin{aligned}
 \mathbb E|D_\sigma|&\le\mathbb E|D_{t_0}|+M_0+K,\\
 M_i&\le\mathbb E|D_\sigma-i|-\mathbb E|D_{t_0}-i|+2K\\
    &\le M_0+3K+2\min(|i|,\mathbb E|D_{t_0}|).
 \end{aligned}
 \tag{3}
$$
The last line uses both triangle lower bounds at the initial
level and $|D_\sigma-i|\le|D_\sigma|+|i|$.

At level $i\ne0$, having no move for the next $s$ fair dates
means equality of the two parity words. For consecutive fair
bits this is equivalent to equality of the sites modulo $2^s$
by the parity bijection. Indeed each parity fixes one low bit
and leaves an odd slope in the unread quotient. With lower
site $y$ this requires
$$
 (3^{|i|}-1)y+I=0\pmod{2^s}.
$$
The lower site is uniform in these bits given the prefix.
The probability is at most $\min(1,2^{v-s})$ where
$v=\nu_2(3^{|i|}-1)\le2+\nu_2(|i|)$ by successive squaring.
For odd $i$ this valuation is one. For even $i$ start with
$\nu_2(3^2-1)=3$, with each further squaring adding one.
Thus the mean length of a fair run including its first move
is at most $v+2$. With adaptive interventions pre-draw a
fresh all-fair continuation. The actual run truncated by the
first exceptional decision is no longer. Each entry starts
a run and each exceptional step can start another. The number
of entries exceeds the number of exits by at most one.
Counting the exceptional dates themselves gives
$$
 A_i\ll(1+M_i+K)(4+\nu_2(|i|)),\qquad i\ne0 .
 \tag{4}
$$

## 3. Large ties

Choose $\kappa<r<1$, $M\ge1$ and put
$Y=r^{|D|}G$, $V=\ln(1+Y/M)$. At a fair step (1) gives
$$
 \mathbb E(Y'\mid\text{past, fair})\le(\kappa/r)Y+r^{|D|-1}.
$$
By concavity, the conditional drift of $V$ is at most
$$
 \frac{r^{|D|-1}}{M}-c_0\mathbf1_{\{Y\ge M\}}
$$
with $c_0=-\ln((1+\kappa/r)/2)>0$. Indeed when $Y\ge M$
the homogeneous term alone decreases the logarithm by at
least $c_0$. At any intervened step the increase is bounded
by an absolute constant since $Y'\le(C/r)Y+1$.
Sum to the bounded stop, counting exceptional dates separately.
By (2) the expected initial potential is $O(1+K)$. Thus the
expected number $A_0^{\rm large}$ of tie dates with $G\ge M$
satisfies
$$
 A_0^{\rm large}\ll1+K+\frac1M\sum_i r^{|i|}A_i
               \ll1+K+\frac{A_0}{M}.
$$
Here use $M_i\le M_0+3K+2|i|$ in (4), the geometric weights
and $M_0\le A_0$. The constants do not depend on $M$.

## 4. Small ties and the terminal bound

At a remaining tie $0<|I|<2M^2$ there is a probability
bounded below in terms of $M$ to coalesce within $l=l(M)$
consecutive fair steps. For an even difference choose both
sites even to halve it. For odd difference $d=|I|>1$,
order the larger site first. If $d=1\bmod4$ use the pair
of residues $(2,1)$ modulo four, otherwise $(1,2)$. After
two steps both have made one odd departure and the positive
difference is $(3d+1)/4$ or $(3d-1)/4$, respectively.
Both are smaller than $d$. At difference one use residues
$(5,4)$ modulo eight. They agree after three steps with one
odd departure each. All choices have positive conditional
probability because the current slope in the unread input
is odd. The number of required steps is bounded in terms
of $M$ by strict decrease of the integer difference.

Start a trial at every available small tie with at least $l$
steps left. Stop the trial on termination, at the first
intervention including that date, or after $l$ steps, and
begin no other trial during it. Given the past just before
starting, the chance of termination or an interruption is
at least the success probability in the all-fair continuation.
Indeed pre-draw that continuation. On a success word, either
it is followed to termination or a decision interrupts it.
Reaching the boundary also terminates. The expected number
of these outcomes in disjoint trials is at most $1+K$.
Summing the conditional lower bounds gives $O_M(1+K)$
trials. Since each covers at most $l$ dates and at most
$l$ final dates lack enough time, the small ties have the
same bound. Choose a fixed $M$ large enough to absorb the
$A_0/M$ term from Section 3. We obtain $A_0\ll1+K$.

Now (2) and (3) give $\mathbb E|D_\sigma|\ll\sqrt b+K$.
Using the other bound on the minimum in (3) in (4), with
$\sum_{i=1}^a\nu_2(i)\le a$, yields
$$
 \mathbb E(\sigma-t_0)=\sum_{|i|<a}A_i\ll a(\sqrt b+K).
$$
A surviving pair either reached the boundary, of probability
at most $\mathbb E|D_\sigma|/a$, or spent at least $n/2$
steps in this last stage. Markov's inequality proves the
upper bound.

## 5. Sharp dependence on the bias sum

For $1\le k\le n$ prescribe the first $k$ bits to be ones
and leave the rest fair. Then $K=k$. Take $h=1$ and
$x=2^k m-1$. The first $k$ parities of $x$ are odd and
those of $x+1$ even. There is no counted meeting through
$k$, and the sites are $3^k m-1,m$ at that date. For
$k=n$ the failure probability is one. Otherwise $m$ is
uniform on $n-k$ low bits. Apply the lower bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] in the order $m,3^k m-1$ with offset $k$ and
intercept $-1$, choosing positive representatives. Failure
has probability at least an absolute constant times
$\min(1,k/\sqrt n)$, as claimed.
