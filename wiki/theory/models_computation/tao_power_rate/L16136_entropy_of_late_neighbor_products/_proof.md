---
name: theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/_proof
desc: |
  Isolate mixed pairs by nine products. Count the possible
  arrival dates in a leading cell, then bound every shorter
  list by stopping a fair walk. On an escaping orbit a
  repeated product block forces a rational approximation.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/_proof

***

For [[theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/_index|L16136]]
write $G=\{Y\ne\bot\}$, $j_0=\lfloor3N/4\rfloor$.
Allow $h=0$ for no conditioning, with $\alpha=0$ then.
All probabilities use the stated octave unless otherwise
specified.

## 1. What the local test sees

The odd part of $R^i y$ is the site at odd date $i$
from the odd part of $y$. Indeed
$R^{J_s(y)}y=2^s T^s y$ by induction and $R(2y)=2R(y)$.
The bits $b_i$ are in $\{0,1\}$ since the growth factor
is $3+1/v$ at odd part $v$. They vanish from the first
visit to one. Call such a tail dead. A path missing one
is high, meaning every odd part is at least 33. Iteration
on odds $1,3,\ldots,31$ gives respective odd dates to one
$$
              0,2,1,5,6,4,2,5,3,6,1,4,7,41,5,39.
$$
On a high row there are no adjacent ones, each triple
has a one, and each five consecutive bits have at least
two. Sum the floor increments using $3^2>8$,
$(3+1/33)^3<32$, and $(3+1/33)^5<256$.

Suppose both rows are each dead or high through the
eleven bits of the test. For two high rows a positive
product flanked by zeros is impossible. A positive product
forces $101$ against $010$ in some order. The second
row has another one just outside this triple by the
five-place bound, forcing a neighboring positive product.
Two dead rows give zero. Against one dead row the central
nine high bits contain at least three ones with successive
gaps two or three. Two consecutive gaps three contradict
the five-place bound, so there is a gap two giving the
required isolated product. Thus the test detects exactly
one dead row in this case.

For sufficiently small fixed $\delta>0$ put $s=\lfloor\delta B\rfloor$
and let $A$ be inequality of the two pairs $(T^s y,J_s(y))$
for $y=x,x+1$. Then $G\subseteq A$ by the lift identity.
$A$ depends only on $x\bmod2^s$, because for equal counts
the two unread slopes coincide. By
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
for shift one and counting incomplete residue periods,
$\Pr(A)\asymp N^{-1/2}$. In every leading cell
$\Pr(A\mid D_h)\ll N^{-1/2}$ uniformly, since each cell
has length $2^{B-h}$.

## 2. The first minimum on an octave

For a start $y$ let $Z$ be the site at the first minimum
of $2^{l/16}T^l y$ over $l\ge0$ and $I$ the number of
odd departures to it. Then $Z$ is a head, the first
such site on the path, and $l\le16\log y$. Record the
corresponding variables separately on both rows.

We give some estimates on a fresh uniform octave
$2^z\le y<2^{z+1}$, with $z$ tending to infinity.
There is $c>0$ with
$$
 \Pr(Z>v)\ll v^{-c},\qquad
 \Pr\big(|I-z/(2g)|>\sqrt z\log z\big)=o(1).                   \tag{3}
$$
For deviations exceeding any fixed positive multiple
of $z$ the second probability is $O_P(z^{-P})$ for
each fixed $P>0$.

Indeed at cut site $v$, count $i$, and duration $l$,
strictness gives
$$
                 l=z+\theta i-\log v+O(1).                    \tag{4}
$$
The log correction to the homogeneous multiplier is
bounded by a constant times $\sum_{a<l}1/T^a y=O(1/v)$
because $T^a y>2^{(l-a)/16}v$. In particular there are
only boundedly many $l$ per $i,v$. The probability of
a given triple is at most $2R_l(i;v)/v$, where $R_l$
is the strict row of
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020 (4)]].
For any $P>0$ its signed expansion gives
$$
 R_l(i;v)\ll_P (1+l)^{-1/2}
   (1+|i-l/2|/\sqrt{1+l})^{-P}.                                \tag{5}
$$
To see this convolve each signed error at date $a$ with
a fair binomial row of length $l-a$. For $a\le l/2$
the binomial atom estimate from Stirling and the successive
ratios gives the displayed majorant times $O_P((1+a)^P)$
for every count shift between zero and $a$. For $a>l/2$
use the trivial atom bound and arbitrarily rapid decay of
the total absolute error at $a$. Summing proves (5).

For $v\le2^{z/2}$ we have $l\asymp z$ by halving and the
cut bound. Here $i-l/2=gi-(z-\log v)/2+O(1)$. Summing (5)
therefore gives $O(1/v)$ at a given head. Larger heads
cost at most $O((1+z)/v)$ each by the bounded total row
per date. L16020 gives a power tail for the sum of $1/v$
over heads, so the latter range costs exponentially little
and the first bound of (3) follows, decreasing the power
if necessary. For the second bound restrict first to
bounded $v$ and sum the tails in (5). For a linear deviation
restrict to $\log v$ below a sufficiently small multiple
of $z$ instead and choose $P$ arbitrarily large. This
proves the estimates.

## 3. A surviving low prefix

Under $A$, on either row we have
$$
 \begin{aligned}
 H(Z\mid A)&=O(1),\\
 \Pr(|I-N/2|>C\sqrt N\log N\mid A)&=o(1),\\
 \Pr(I>j_0\mid A)&=O(N^{-4})                                  \tag{6}
 \end{aligned}
$$
for some fixed $C$. To prove these and the leading-cell
comparison below, consider one row at a time. For the
second translate the interval by one and use its own
leading cell. Replacing this interval by the original
octave changes probabilities by $O(1/X)$ before conditioning,
and its low-bit test is translated accordingly. The two
leading indices differ by at most one, costing at most
one bit in either direction even on a further event.

Given its low prefix with count $i=J_s(y)$, take the leading
cell independently uniform at cost $O(2^{s+h-B})$ by
counting. Put $d_0=1+2^{-h}D_h$ for that cell and
$z=B-s+\theta i$. The start after $s$ steps is uniform
in one class modulo $3^i$ on
$$
                       2^z[d_0,d_0+2^{-h})
$$
up to boundedly many end terms, by the affine formula
whose additive part is at most $3^i$. Replace this by
uniform integers in the interval for the law of $(Z,I)$,
adding $i$ to the count from the new start. The error
in total variation averaged over cells and prefixes given
$A$ is $O(N^{-5})$. Indeed
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
compares the site and count after $\lfloor B/4\rfloor$
more steps with this accuracy. Take $c=1/8$ in that input
and $\delta$ sufficiently small for $3^s$ to be within
the permitted power of $2^{z-h}$. On either experiment
a cut by the retained date costs exponentially little
on average. A head there or earlier is still of size
at least $2^{B-s-B/4-O(1)}$ by halving. Its next
$l=\lfloor B/4\rfloor$ steps must contain at least
$(15l/16-1)/\theta$ odd departures, by the head condition
and $T^l v\le 3^{J_l(v)}2^{-l}(v+2^l)$. This is a fixed
upward deviation. On the original octave use the parity
bijection through $s+2l$ before conditioning on $A$.
On the replacement use it through $2l$ inside the cell.
The bijection follows by the odd slope on unread bits,
and the incomplete periods cost exponentially little.
If no early cut occurs, the later marks are recovered
from the delayed pair and the known count. This proves
the replacement.

Averaging the independent cell gives the fresh octave
up to exponential error. The prefix has
$|i-s/2|\le\sqrt N\log N$ except on a superpolynomially
small conditional event by binomial concentration.
Use $i+z/(2g)=B/(2g)+(i-s/2)/g$ and (3) for the last
two bounds of (6). The power tail in (3) gives bounded
expected $\log(1+Z)$ and hence bounded entropy by comparison
with probabilities proportional to $v^{-2}$. The replacement
error costs $o(1)$ bits by revealing whether a coupling
failed, since all log ranges are $O(N)$. This proves (6)
and also tightness of $Z$ given $A$.

## 4. A list of possible counts

Consider any sequence of subevents $E\subseteq A$ of
conditional probability bounded below on $A$, on which
$Z=v$ is fixed and $|I-N/2|\le C\sqrt N\log N$ on the
chosen row. We show
$$
                   H(I\mid D_h,E)
                 =\big((1-\alpha)/2+o(1)\big)\log N.           \tag{7}
$$
All arguments use just the marginal bounds under $A$,
since conditioning on $E$ increases probabilities there
by a bounded factor.

For given $I=i$, (4) leaves boundedly many choices of $l$
and
$$
            y/X=\frac{2^l v}{3^i X}\,\frac{y3^i}{2^l v}.
$$
The first factor is bounded above and below. The second
is a first-visit mark at $v$ by strictness. By
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
the length within $O(2^{-h})$ of their closure is
$O_v((1+h)^{-1/2})$, using a fixed bounded interval
and the trivial bound at small $h$. Thus at most
$O_v(2^h/\sqrt{1+h})$ cells occur at this $i$. Each
cell has probability $O(2^{-h})$ under $A$ by counting
the low residues. Summing over the permitted counts
shows the expected number of possible counts in the
observed cell is $O_v(\sqrt{N/(1+h)}\log N)$ on $E$.
Concavity of log proves the upper bound.

For the lower bound take $\alpha<1$, choose any small
$\epsilon>0$, and set $H=\max(4h,N^\epsilon)=o(N)$.
In the replacement experiment of Section 3 follow the
real height walk
$$
           z_l=z-l+\theta K_l
$$
with independent fair bits, $K_l$ their count of ones.
Stop at the first $l$ with $z_l\le H$, almost surely finite
by negative drift. Draw a fresh uniform integer in
$2^{z_l}[d_0,d_0+2^{-h})$ and use its cut count $I'$.
The resulting pair $(D_h,i+K_l+I')$ has distance $o(1)$
in total variation from $(D_h,I)$ under $A$.

Here is the justification of the last comparison.
At height $u>H$ in the cell the parity is fair up to
$O(2^{h-u})$. The even child is uniform on the scaled
cell and the odd child uniform in a class modulo three
in its cell, up to bounded end terms. Use L13897 (1)
after $\lfloor u/4\rfloor$ further steps at cost $O(u^{-3})$,
with the same early-head argument through twice that
delay plus one. The cell length is at least $2^{3u/4}$,
and the low bits on the progression also have exponentially
small rounding error because its step is odd. This compares
the count law with the average of the two fresh child
laws, adding the first parity. Telescope down the stopped
walk, first truncating the number of steps and then letting
the truncation grow. Expected visits to any unit strip
are bounded absolutely since after first entry a return
$r$ steps later requires displacement at least $-1$, of
exponentially small probability for large $r$. The sum of
errors is $O(H^{-2})$.

Given the prefix, each atom of $K_l$ at the stop is
$O(N^{-1/2})$. Its value permits at most two dates by
$H-1<z_l\le H$, both at least $z-H\gg N$, so the binomial
atom bound suffices. The leading cell is independent of
this walk. Averaging over it, (3) gives
$|I'-H/(2g)|\ll\sqrt H\log N$ except on $o(1)$
mass. Therefore any list of at most $m$ guesses chosen
from the cell succeeds with probability at most
$$
                 O(m\sqrt{H/N}\log N)+o(1)
$$
on $A$. Indeed away from the exceptional mass $i+K_l$
must belong to the union of $m$ intervals of this width
specified by the cell. No independence of $I'$ from
the cell is required. For $m=\lfloor N^{(1-\alpha)/2-2\epsilon}\rfloor$
with $\epsilon$ sufficiently small this tends to zero,
also on $E$. Take the list of posterior atoms of mass
at least $1/m$ given the cell and $E$. Except on $o(1)$
mass the information is at least $\log m$. Letting
$\epsilon$ decrease proves (7). For $\alpha=1$ use
nonnegativity.

## 5. Recovering a count on escape

On a mixed pair with one row dead and the other escaping
through the window, $W$ is a block of $u_i=b_i b_{i+2}$
from the escaping row. On this row
$u_i=b_i+b_{i+1}+b_{i+2}-1$ by Section 1.
In any $l$ successive steps on an escaping path, all
odd sites are distinct. The extra gain in log length
over $l\theta$ is at most a constant times the sum of
their reciprocals, hence $O(\log(2+l))$. Telescoping
the floors shows that a block of $l$ symbols of $u$
has weight
$$
                    (5-3\theta)l+O(\log(2+l)).                  \tag{8}
$$

From date $I$ the bits are those from $Z$ shifted by
$I$ since $R$ commutes with doubling. Fix the escaping
$Z$ in (7). If two counts at distance $m$ give the
same $W$ and $1\le m\le c q/\log N$, the two occurrences
in the same sequence force period $m$ on their union.
It contains $\gg N/m$ whole repeats. Apply (8) to the
whole repeats together and divide by their number to get
$\|3m\theta\|\ll m\log N/N$ with distance to the nearest
integer. But $3m<q$ and the rational approximation gives
$\|3m\theta\|\ge1/q-3m/q^2$. Choosing $c$ small gives a
contradiction. Therefore at most $O((\log N)^2)$ counts
in the range of (7) give any one word. The entropy
difference between $I$ and $W$ there is at most
$O(\log\log N)$ even after conditioning on $D_h$.
For a fixed head leading to another cycle, the window
eventually follows that cycle and requires only the count
modulo its fixed odd period.

## 6. Entropy of the selected word

On $A$ each hitting row has reached one by $j_0$ except
on $o(1)$ conditional mass. Indeed by (6) restrict to
finitely many heads and counts in its central range,
then use the fixed remaining delays at the hitting heads.
Outside $A$ the two paths already agree in site and count.
Thus by Section 1 the event $G$ differs from exactly one
hit by $o(N^{-1/2})$ in probability. By
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
with shift one, empty finite set, and trivial clock
quotients, the probability of permanent disagreement
is asymptotic to $C_0/\sqrt N$ with $C_0>0$ finite.
Conditional component labels tend to two independent
draws from their natural law. Different types cannot
merge. Hence
$$
 \sqrt N\Pr(G)\to2C_0 d(1-d),\qquad
 \sqrt N\Pr(G,\ \text{one hit and one escape})\to2C_0 d e.
$$
The entropy of the selection given $D_h$ lies between
$\Pr(G)(\tfrac12\log N-O(1))$ by the cell bound in
Section 1 and the unconditional binary entropy. This
gives the first term of (1), including when the limiting
coefficient vanishes.

For the remaining term compute $\Pr(G)H(W\mid D_h,G)$.
On $A$ restrict both rows to any fixed finite set of
heads and the central ranges of (6), recording the two
heads and a discard symbol. This costs bounded entropy
for the fixed set. Each retained mixed pair with an
escaping row has the entropy in (7) up to $o(\log N)$
by Section 5, whenever its conditional mass given $A$
is bounded below. Each retained mixed cyclic pair costs
$O(1)$.

For any discarded or vanishing part of conditional mass
$r$ given $A$, the corresponding conditional entropy of
$W$ weighted by this mass is at most
$2r\log N+O(1)$. Indeed reveal the two sites, at bounded
weighted cost by (6), and the two counts, each at most
$16(B+2)$. These determine the word unless a cut is
late, an event costing $O(N^{-4})$ in conditional mass
even when charged the full $O(N)$ bits. Revealing a
part indicator costs at most one bit. Thus one may pass
to subsequences with all retained weights converging,
discard the zero limits, and then increase the finite
sets, by tightness. Multiplying the conditional contributions
by $\Pr(A)$ gives the second term $C_0de(1-\alpha)$
in the normalization of (1). This proves both limits.
