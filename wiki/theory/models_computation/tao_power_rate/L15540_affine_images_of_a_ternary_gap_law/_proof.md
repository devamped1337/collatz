---
name: theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_proof
desc: |
  Repeated residual maps force rational coefficients. A
  prescribed string of ones excludes the wrong sign and
  other denominator primes. Synchronizing two shortcut paths
  then reduces positive overlap to an exact prefix match.
tags: []
sources: []
created: 2026-12-26T11:46:42Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_proof

***

For [[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_index|L15540]].
Write $M(\phi)$ for the common mass in
[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_index|L15539]].
We use its finiteness conclusion and the following facts
from [[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_proof|its proof]].
With $n=|v|$, duration $G_v$, and probability $p_v=3^n4^{-G_v}$,
write
$$
 F_v(z)=2^{-G_v}(M_v+3^n z),\qquad B_v=M_v/3^n.
$$
The numerator $M_v$ is odd for $n\ge1$. At fixed length
the duration, the residue $F_v(0)\bmod 3^n$, and
$\lfloor B_v\rfloor$ determine $v$. For a random prefix
$V_n$, $B_{V_n}$ has a bounded fractional moment uniformly
in $n$. Fix $4/3<t<\log_2 3$. The probability of $G_{V_n}>tn$
tends to zero.

The address $Z$ recovers the gaps almost surely. Thus at
each length distinct prefix laws $(F_v)_*\nu$ are mutually
singular. Given $M(\phi)=\delta>0$, decode a point and its
preimage under $\phi$ on the largest common submeasure.
This gives a fixed measure of mass $\delta$ on pairs
of gap lists with both marginals dominated by the product
law. The first address is $\phi$ of the second.

## 1. Rationality from a finite set of maps

First suppose $v_3(b)=0$. Then $a\in\mathbb Z_3$, since
the two supporting balls meet. Prefixes $v,w$ of length $n$
in the pairing must satisfy
$$
 F_v(0)\equiv\phi F_w(0)\pmod{3^n}.                     \tag{3}
$$
Either residue determines the other because $b$ is a unit.

Restrict both $B_v,B_w$ to $[0,K]$ and both durations to
at most $tn$. For $K$ large enough and all sufficiently
large $n$ the loss is at most $\delta/4$. Put
$D_K=\lfloor K\rfloor+1$. At fixed $w$ and $G_v-G_w=i>0$
there are at most $D_K$ possible $v$, since there are only
that many integer parts. Each has mass $p_v=4^{-i}p_w$.
Summing first over $w$ and then using the same calculation
with the two arms exchanged bounds the loss from
$|G_v-G_w|>R$ by $2D_K\sum_{i>R}4^{-i}$. Fix $R$ large
enough to retain mass at least $\delta/2$.

Each remaining $v$ now has at most $J=(2R+1)D_K$ possible
partners. A pair with residual map $\psi=F_v^{-1}\phi F_w$
has mass at most
$$
 \max(p_v,p_w) M(\psi)\le4^R p_v M(\psi).
$$
Indeed the two tail measures are bounded by $p_v\nu$ and
$p_w\nu$, and $\psi$ sends the second address to the first.
Consequently residual maps with $M(\psi)<\epsilon$ cost at
most $J4^R\epsilon$. For sufficiently small fixed $\epsilon$
we retain mass at least $\delta/4$ at every large $n$, with
all residual maps in one finite set by L15539.

Write $\psi(z)=a'+b'z$. Direct composition gives
$$
 b'=2^{G_v-G_w} b,\qquad
 a'=\frac{2^{G_v}a+b'M_w-M_v}{3^n}.                    \tag{4}
$$
There are at least $(\delta/4)(4/3)^n$ distinct retained
$v$ because $p_v\le(3/4)^n$. At a sufficiently large depth
two distinct $v,\tilde v$ have the same duration and
residual map, since the number of durations is at most $tn$.
Their partners have equal durations as well. Hence
$$
 b'(M_w-M_{\tilde w})=M_v-M_{\tilde v}\ne0.
$$
The last inequality uses recovery from the numerator and
duration. It follows that $b'$ and $b$ are rational.
Some residual map occurs at two distinct depths. In (4)
the coefficients $2^{G_v}/3^n$ of $a$ at those depths
cannot agree, by their ternary valuations. Subtracting the
two equations proves $a\in\mathbb Q$.

## 2. A rare block and the sign of the slope

Keep the unit slope assumption. Write
$\phi^{-1}(z)=A+Bz$ and $\mathcal R=\mathbb Z[1/6]$.
The set $\mathcal D=\{F_v(-1)\}$ lies in
$\mathcal R\cap[-1,\infty)$ in the real ordering. By
(5) of the [[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_proof|mass bounds]],
for $\alpha=3/4$ and $z\in\mathbb Z_3$,
$$
 \nu(z+3^j\mathbb Z_3)\le 2\alpha^j,\qquad
 \nu(z+3^j\mathbb Z_3)=o_z(\alpha^j)\quad(z\notin\mathcal D).
 \tag{5}
$$

Suppose first that $A$ or $B$ lies outside $\mathcal R$.
For each $v$ choose $s(v)\in\{1,2\}$ such that
$$
 y_v=\phi^{-1}F_v F_{s(v)}(-1)\notin\mathcal R.
$$
If both candidates lay in $\mathcal R$, their difference
up to sign, $B3^n2^{-G_v-1}$, would force $B\in\mathcal R$,
and either candidate would then give $A\in\mathcal R$.

Alternatively suppose $B<0$. Use $s(v)=2$. For $G_v\le tn$,
$$
 F_v F_2(-1)=3^n 2^{-G_v}(B_v-1/2)\longrightarrow+\infty
$$
uniformly in real size, since $B_v\ge1-(2/3)^n$ by (6)
of the same mass argument. Thus $y_v<-1$ for all large $n$.

In either case, for a compatible pair in (3) with $G_v\le tn$
and $n$ large, put
$$
 \begin{aligned}
 z_{v,w}&=F_w^{-1} y_v\\
 &=2^{G_w}3^{-n} A+
 B2^{G_w-G_v}(B_v-2^{1-s(v)})-B_w.
 \end{aligned}                                                   \tag{6}
$$
It belongs to $\mathbb Z_3$ by (3). It lies outside
$\mathcal D$, since $F_w$ maps $\mathcal R$ into itself
and $[-1,\infty)$ into itself.

### Choosing a bounded list

We need (5) at the scale of a string of ones after the
first prefix. Make all cutoffs below independent of the
length $L$ of that string. In each residue at depth $n$
list the words with $B_v\le K$ and $G_v\le tn$, then keep
only durations within $J$ of the smallest among them,
leaving empty lists empty. Among the words in the first
cut the fraction of probability lost in the second is at
most $D_K\sum_{i>J}4^{-i}$ in every nonempty class, by
comparison with a shortest word there. Taking $K$ and
then $J$ large gives lists of size at most $K_0=(J+1)D_K$
per class whose union has product probability at least
$1-\delta/4$ for every sufficiently large $n$.

For fixed $L\ge1$ require a listed first prefix $v$ followed
by $s(v)$ and then $L$ ones. Let $P_{n,L}$ be the paired
mass of this event. We claim
$$
 \liminf_{n\to\infty}P_{n,L}\ge
 \frac{3\delta}{4}\frac{3}{16}\alpha^L=:c_\delta\alpha^L.
 \tag{7}
$$
The first marginal has a density $f\le1$ relative to the
product law. Replacing it by its conditional expectation
on the first $n$ gaps costs $o(1)$ in first norm. Indeed
approximate $f$ in first norm by a function of finitely
many gaps and use contraction of conditional expectation.
The approximation follows since cylinders generate the
product sigma field. This replacement preserves the mass
of listed prefixes, at least $3\delta/4$, and restores
independence of the following gaps. The cost of the
prescription is at least $(3/16)\alpha^L$, proving (7).

### Discarding mass relative to the block probability

For each second prefix $w$ there are at most $K_0$ listed
choices of $v$ by (3). A prescription after $v$ forces the
first tail into the ball at $F_{s(v)}(-1)$ of depth $L+1$,
because $F_1(-1)=-1$. The second tail must therefore lie
in the ball at $z_{v,w}$ of that depth, since
$F_w^{-1}\phi^{-1}F_v$ has unit slope. By (5) each pair
costs at most $2p_w\alpha^{L+1}$. Discarding $B_w>K'$ or
$G_w>tn$ thus costs at most
$$
 2K_0\alpha^{L+1}\Pr(B_{V_n}>K'\ \text{or}\ G_{V_n}>tn).
$$
Choose $K'$ so this is below $c_\delta\alpha^L/4$ for
all sufficiently large $n$.

For $G_v-G_w=i>R$, fix $w$. There are at most $D_K$
choices of $v$ for each $i$, and the first marginal costs
at most $4^{-i}p_w\alpha^L$ per pair including the block.
For $G_w-G_v=i>R$, fix $v$. There are at most $D_{K'}$
choices of $w$ for each $i$, and the second marginal costs
at most $2\cdot4^{-i}p_v\alpha^{L+1}$ per pair by (5).
Take $R$ large enough that the sum of both losses is below
$c_\delta\alpha^L/4$. These choices leave lower limit at
least $c_\delta\alpha^L/2$ for each $L$.

Now (6) ranges over a fixed finite set. Its real absolute
value is at most $|A|+|B|2^R(K+1)+K'$ since $2^t<3$.
If $D$ clears the denominators of $A,B$, the denominator
in (6) divides $D2^{R+1}3^n$. Ternary integrality removes
every factor of three in the reduced denominator. Hence
the second estimate in (5) is uniform on the retained
set, all of it outside $\mathcal D$. Summing over $w$
and at most $K_0$ choices per $w$ gives $o(\alpha^L)$
as $L\to\infty$, contradicting the lower limit.

Thus $A,B\in\mathcal R$ and $B>0$. Apply the result also to
$\phi^{-1}$, which has the same common mass. We get
$a,b\in\mathcal R$ and $1/b\in\mathcal R$. A positive
unit of this ring with ternary valuation zero is $2^d$
for some integer $d$.

For general $k=v_3(b)\ge0$, expand $\nu$ as a countable
mixture of prefix laws at length $k$. Some prefix law
has positive common mass with $\phi_*\nu$, since otherwise
the whole mixture is singular to it. Applying $F_v^{-1}$
for that prefix gives a unit slope. The unit result and
composition with $F_v$ give $a\in\mathcal R$ and
$b=3^k2^d$. When $k<0$ use inversion and then invert the
resulting map back.

## 3. Synchronization with bounded duration

Let $\psi(z)=2^e z+c$ with integers $e\ge0,c$ such that
$2^e+c$ is odd. There exist words $u,v$ of equal length
satisfying
$$
 F_u\circ\psi=F_v,\qquad G_u+G_v\ll 1+e+\ln(2+|c|).
 \tag{8}
$$

Use the shortcut $T(x)=x/2$ on even integers and
$T(x)=(3x+1)/2$ on odd ones. Start at $2^e y$ and
$2^e y+c$ with $y=2z+1$. Their first $e+1$ parities are
fixed since the inputs are fixed modulo $2^{e+1}$.
After those steps the two sites are affine in the free
integer $z$ with slopes $3^i,3^j$, where $i,j$ are the
two counts of odd departures. We can prescribe any next
$m$ low bits of either site because its slope is odd.
Substituting the corresponding residue of $z$ modulo
$2^m$ and advancing both sites $m$ steps preserves the
slope rule in the free quotient. These substitutions may
use signed integers. A large final lift will make both
inputs positive.

Order the sites by odd count as $X,3^h X+C$ with $h\ge0$
the count difference. Initially $h\le e+1$. Evaluating
at $z=0$ and using $|T(x)|+1\le(3/2)(|x|+1)$ gives
$$
 |C|\le \exp\big(O(1+e+\ln(2+|c|))\big).
$$
For $h>0$ and $C$ odd take $X$ odd. The second site is
even, so $h$ decreases by one and $C$ becomes
$(C-3^{h-1})/2$.

For $C$ even put $\ell=v_2(3^h-1)$ and use
$v_2(0)=\infty$. If $v_2(C)\le\ell$, halve $C$ until odd
by prescribing even $X$ at each step. Otherwise prescribe
one odd $X$. Both sites are odd, so $C$ becomes
$(3C+1-3^h)/2$ of valuation $\ell-1$. Halve until odd.
Including the decrease of $h$ this costs at most $\ell+1$
steps. For odd $h$ we have $\ell=1$ and for even $h$,
$\ell=2+v_2(h)$ by factoring differences of squares.
The costs sum to $O(e+1)$ because
$\sum_{h\le e+1}v_2(h)=\sum_{i\ge1}\lfloor(e+1)/2^i\rfloor$,
where the left sum starts at one. Each update bounds the
new $|C|$ by $3|C|/2+3^{e+1}$, so the same exponential
bound holds on reaching equal counts.

With counts equal, order by value and let $a$ be the
nonnegative difference. For $a>0$ even take the smaller
site even and halve the difference. For odd $a>1$, prescribe
the smaller site to be $1\bmod4$ if $a\equiv1\bmod4$ and
$2\bmod4$ otherwise. Two steps give one odd departure on
each side, leaving $(3a+1)/4$ and $(3a-1)/4$ respectively,
both at most $5a/6$. At $a=1$ prescribe residues $4,5\bmod8$.
Three steps give the same site with one odd departure each.
These contractions cost $O(1+e+\ln(2+|c|))$ further steps.

At equality take a free bit to make the common site odd
and lift to positive inputs. If the path length is $m$,
remove the initial $e$ halvings from the first path. Both
paths now begin and end at odd sites. Reverse the list of
gaps between successive odd sites on the second path to
give $u$, and on the shortened first path to give $v$.
They have equal odd counts, $G_u=m$, and $G_v=m-e$.
The maps $F_u\circ\psi,F_v$ agree at $y$ and have the same
slope. This proves (8).

If $\psi$ is nonidentity the words differ. Applying $F_u$
to $\nu,\psi_*\nu$ gives distinct equal-length prefix laws.
Their singularity proves $M(\psi)=0$.

## 4. Matching the prefixes

For the necessary direction in (1) we now have
$a\in\mathcal R$ and $b=3^k2^d$. By inversion take $k\ge0$.
Choose $n\ge1$ large enough that $2^n a\in2\mathbb Z[1/3]$.
Split the first law by words $v$ of length $n+k$ and the
second by words $w$ of length $n$ before applying $\phi$.
The relative map is $F_v^{-1}\phi F_w(z)=2^e z+c$, where
$$
 e=G_v+d-G_w,\qquad
 3^{n+k}c=2^{G_v}a+3^k2^e M_w-M_v .
$$
If the corresponding laws share mass then $c\in\mathbb Z_3$
by intersection of the supporting balls. When $e\ge0$ the
right side lies in $\mathbb Z[1/3]$. Thus $c$ is an integer.
The two odd numerators give $2^e+c$ odd. When $e<0$ multiply
the identity by $-2^{-e}$. The only odd term is $-3^kM_w$,
so the inverse map has odd integral translation and positive
binary exponent. Section 3 applies in either direction.
It forces the relative map to be the identity.

If every pair across the two mixtures is singular, then so
are the mixtures, by taking countable intersections and
unions of separating sets. Thus some pair matches. Conversely,
if $F_v=\phi F_w$, the two laws share at least
$\min(p_v,p_w)(F_v)_*\nu$. This proves (1).

If the two laws are mutually absolutely continuous then
every prefix on either side in the split must match. An
unmatched prefix law would be singular to the whole opposite
law. The matching is one-to-one by distinctness of prefix
laws at a fixed length. For every match $G_v+d=G_w$ and
$p_v/p_w=3^k4^d$. Summing over the matching forces
$3^k4^d=1$, so $k=d=0$. The all-one word now has to match
itself, since it alone has duration $n$ at length $n$.
This forces $\phi$ to be the identity.

Finally only finitely many maps have $M(\phi)\ge1/2$ by
L15539. Each nonidentity map in that finite set has common
mass strictly below one. This gives (2).
