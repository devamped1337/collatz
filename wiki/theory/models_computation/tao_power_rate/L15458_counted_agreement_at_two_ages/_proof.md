---
name: theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_proof
desc: |
  Reduce a shared binary prefix to two independent count clocks
  and a common point. For rare disagreement lift the low words
  first, controlling the tails before taking a relative limit.
  An auxiliary height then identifies the growing coefficient.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_proof

***

For [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]] we use the [affine comparison](affine_pairs.md)
and its [separated-scale argument](separated_scales.md).
They prove the integer affine and rational assertions in the
card. We use their labels and readings, their short-visit
constant $\rho$, and their translation rule for offsets.
A test below may keep the whole coset for each rule and the two
labels, unless a restriction on that test is stated.

## 1. Shared prefixes of positive relative length

Write $L=b^{3/4}$. In any row of log height $B\asymp b$ one
can replace the point by an independent draw in its depth-$j$
cell at cost
$$
 O\left(\sqrt{\frac{1+(B-j)_+}{B}}\right)+o(1)
 \tag{1}
$$
if $(B-j)_+=o(B)$. This is an average over the cells.
Indeed, with $D=\max(1,2^{B-j})$, only $O(D)$ integer shifts
are possible. The mass of each pair is $O(2^{-B}/D)$ by the
first marginal and the conditional uniform draw. For a fixed
shift compare through $\lfloor\rho B\rfloor$ dates on the
whole octave. The bound in [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] on complete low-bit
blocks plus one remainder gives the displayed cost for failing
to meet with equal counts. The two marginals avoid $E$ to that
date except on exponentially small mass. Summing over shifts
with the pair mass bound proves (1) and preserves the readings.
This proof includes $j>B$.

Suppose first $0<\alpha<1$. Keep the original depth $j$,
take $s$ nearest to $(b-j-L)/\gamma$, and use the independent
points within the common cell. For $\alpha=1$ first identify
the first point with the second by (1), unless they were already
the same. Then redraw only the first at depth
$j'=\lfloor b-L\rfloor$ by (1). Use $j'$ in place of $j$ for
the rest of this comparison and take $s$ nearest to
$L/(2\gamma)$. In both cases the row starting at the greater
height may have a much longer cell image. Only the first row
needs (1) at the start.

Restart the first and second rows for $s$ and $s+r$ steps,
respectively. This gives independent fair counts
$A\sim\operatorname{Bin}(s,1/2)$,
$B'\sim\operatorname{Bin}(s+r,1/2)$ and new log heights
$$
 b_1=b-s+\theta A,\qquad b_2=b-s+\theta(B'-k),
 \qquad D=B'-A-k .
$$
Add $(s,A)$ and $(s+r,B')$ to their readings. To justify the
restart discard generated histories where either count strays
by more than $b^{2/3}$ from half its date. This costs $o(1)$
by the binomial tails and a union bound over $O(b)$ steps.
The deterministic log lengths decrease to $L+O(\sqrt b)$
or $L/2+O(\sqrt b)$, respectively in the two cases. Thus
the actual log lengths stay above $L/4$ and end below $2L$.
All full log heights are at least a fixed positive multiple
of $b$.

Freeze one row while applying `tracks_restart` of
`paper/parts/p02_two_starts/pair_law.tex` to the other in
its single-row form. Use delay $m=\lfloor\rho L/20\rfloor$
on the child and $m+1$ on the parent. Twice the delay fits
with room to spare. The error comparing sites and counts is
$O(L^{-4})$ per step. Translate the readings by the accumulated
counts and dates, including the delay. This preserves the
desired tests unless a path visits $E$ before observation.
At any fixed generated history, averaging each row over all
cells gives a uniform real point over its whole octave before
and after each step. The sparse bound applies there through the
delay at exponentially small cost. It suffices to bound these
marginal probabilities, since all test errors are bounded and
the fair history weights are independent of the cell. The
fresh points remain independent given cell and generated
history. Summing the errors proves the comparison.

Apply (1) to the second row at its terminal height to return
to a common point. The target is now $(0,-D)$ and $b_2-b_1$
equals $\theta D$. Order the two sites by height. At fixed
fractional part $z$ in the lower row they are
$$
 u,\qquad 3^d u+\lfloor3^d z\rfloor,\qquad d=|D| ,
$$
up to exponentially small endpoint errors in sampling $u$.
The same description applies directly for $r=0$, $k\ne0$
and a common point, with $d=|k|$.
If $d=0$ the ordered sites coincide. Otherwise the normalized
intercept is at most one, so the affine distance is $d+O(1)$
by (3) of [the affine comparison](affine_pairs.md). That
comparison applies uniformly at $|D|\le H\sqrt b$ for fixed
$H$. The failure probability there is
$\operatorname{erf}(d\sqrt{\gamma/(\alpha b)})+o(1)$ in
the averaged experiment, since the lower height divided by
$b$ tends to $\alpha$ in probability. For a square test use
its translated center conditional on the history. Reversing
row order preserves the product law.

The gap $D$ has mean $m_0=r/2-k$ and variance $(2s+r)/4$.
The binomial central limit theorem, or the variance bound
when this variance is $o(b)$, gives
$$
 \frac{D}{\sqrt b}\ \Longrightarrow\
 \xi+\sqrt{\lambda/4+(1-\alpha)/(2\gamma)}\,G .
$$
Let $H$ increase. This proves the agreement formula and the
joint conclusions with additive errors. At $\xi=0$, write
$\operatorname{erfc}(t)=\Pr(|G'|>\sqrt2\,t)$ for $t\ge0$
and an independent standard normal $G'$. Uniform angle of
$(G,G')$ gives the stated arcsine expression.

## 2. A prefix of negligible relative length

Let $j=o(b)$. In a single row of log height $B\asymp b$,
draw two independent points sharing a depth-$\lfloor\delta B\rfloor$
cell, $0<\delta<1$ fixed. Section 1 at $r=k=0$ bounds the
probability of any hit in a square about zero of radius
$o(\sqrt b)$ by $(2/\pi)\arcsin\sqrt\delta+o(1)$ for either
rule. We transfer this estimate to the coarser common prefix.

Keep finitely many components carrying arbitrarily high marginal
mass. Fix the requested radius $h=o(\sqrt b)$. Within each
nonperiodic component group integer readings in squares of side
$1+\lceil h\rceil$. Within a periodic component group the
integer values $pR_2-qR_1$ into intervals of length
$1+\lceil(p+q)h\rceil$. Include the component in each category.
A hit in a prescribed square permits only boundedly many second
categories at each first one, and conversely, by translating
these cells by the center or its linear image. Equal categories
force a hit in a square about zero of radius $O_C(1+h)$. In the
periodic case the scalar bound controls distance to the cycle
line. Adding integer multiples of $(p,q)$ then leaves at most
half a spacing along the line.

Given the common cell write the vectors of category probabilities
for the two independent draws. By Cauchy–Schwarz and bounded
degrees, the probability of a permitted pair is at most a
constant times the product of their Euclidean norms. Conditional
Jensen bounds the mean squared norm of each row by the same
quantity at its own finer depth $\lfloor\delta B\rfloor$.
This is the probability of equal retained categories in the
finer experiment, bounded by the preceding same-row estimate.
Average using Cauchy–Schwarz again, let $\delta\downarrow0$
and then enlarge the finite list. Thus any prescribed square
has vanishing probability, including either target.

For each label indicator, the variance of its projected mean
at the finer depth is at most $(2/\pi)\arcsin\sqrt\delta+o(1)$
by Section 1 and the marginal law. Jensen gives vanishing
variance at depth $j$. Conditional independence and
Cauchy–Schwarz yield product probabilities for each label pair.
Marginal tightness makes this convergence in total variation.
This proves the endpoint, where agreement for both rules has
probability tending to zero.

## 3. A common point and the relative constant

Now $U=U'$, $r=o(b)$, $(r,k)\ne(0,0)$. With
$k_\pm=\max(\pm k,0)$ put $B=3^{k_+}$ and write
$$
 2^b U=B(m+z),\qquad 0\le z<1,\qquad
 v=\lfloor2^r3^{k_-}z\rfloor,\qquad J=J_r(v).
$$
Discarding partial cells costs $2^{-b+o(b)}$. On complete
cells $z$ is uniform and independent of the consecutive
uniform integer $m$. Then
$$
 x=Bm+\lfloor Bz\rfloor,\qquad
 T^r y=3^{k_-+J}m+T^r v .
$$
Use $T(0)=0$ in lifts. The count $J$ is binomial with $r$
fair trials by the uniform low $r$ bits of $v$. At fixed $z$
the second row avoids $E$ through date $r$ except with
exponentially small probability by injectivity in $m$.
The target becomes $(0,k-J)$, hence $(0,-d)$ after ordering
the maps by exponent, where $d=|J-k|$. Let $L_z$ be the
affine distance of those two maps. The smaller slope
samples one ternary class of exponent $o(b)$ in an octave of
log height $b+o(b)$, up to endpoint errors $2^{-b+o(b)}$.
The ordered intercept has log size $o(b)$. Identical maps give
zero failure and identical labels after the lifts.

Write $D_0=\sqrt r+|m_0|$. Then
$\mathbb E d\asymp D_0$ and $\mathbb E d^2=O(D_0^2)$.
Indeed the centered binomial has fourth moment $O(r^2)$ and
second moment $r/4$, so its mean absolute deviation is
$\gg\sqrt r$ by Hölder. Centering minimizes that deviation
by symmetry. Also $\mathbb E d\ge|m_0|$. These arguments allow
$r=0$. The second moment inequality and $D_0=O(\sqrt b)$
give
$$
 \mathbb E\operatorname{erf}(d\sqrt{\gamma/b})
          \gg D_0/\sqrt b .
$$
In particular this lower bound holds using the affine distance
in place of $d$.

One can restrict to $|J-r/2|\le\sqrt b$ before invoking
the square-root range of the affine comparison. The cost on
both sides, also for all bounded tests, is at most
$r/(4b)=o(D_0/\sqrt b)$. This step matters because for
even $r$ of order $b^{3/4}$, $k=r/2$ and $0<z<2^{-r}$,
the gap is $r/2$. On the retained histories the relative
comparison is uniform. Multiplying the argument of the error
function by $1+o(1)$ changes a positive value by relative
$o(1)$ by concavity. Integrating proves the formula with
distance $L_z$ and the relative joint conclusions. The law
of $L_z$ is exactly the law of $L_*$ at $l=0$ by taking
$a=\lfloor Bz\rfloor$, $z'=Bz-a$ in the card.

For the simplification, put $U_r(v)=T^r v-3^J2^{-r}v$.
Compare each lifted site to its slope times $m+z$. The first
rounding error is at most one and the second is bounded by
$U_r(v)+3^J2^{-r}$. If the second slope is larger divide
this last bound by $3^d$ in the normalized intercept. Otherwise
$J\le k$. Thus
$$
 \frac{|I|}{1+3^d}\le1+U_r(v)+3^k2^{-r},\qquad
 \mathbb E(L_z-d)\ll 1+\sqrt{(\theta k-r)_+}
$$
by the bounded half moment of $U_r$ proved in Section 2 of
[separation of scales](separated_scales.md) and the affine
distance bound. Since $(\theta k-r)_+\le\theta|m_0|$, the
last error is $o(D_0)$ as $r+|k|\to\infty$. Lipschitz
continuity proves the binomial formula. For fixed parameters,
linearization gives the exact leading coefficient. At $r=2k$
with $k\to\infty$ and $k=o(b)$, linearization of the binomial
formula costs $O(k/b)$ by the second moment. The central
limit theorem and uniform integrability from that moment give
$\mathbb E|J-k|\sim\sqrt{k/\pi}$, hence the balanced equivalent.

For the integer sampler $x$ uniform on the octave and
$y=\lfloor2^r3^{-k}x\rfloor$, take $z$ uniform over
$j/B$, $0\le j<B$. Use the full sublinear range of the
affine comparison at each $j$ whenever $r+|k|=o(b)$.
For $k\ne0$ the value $j=0$ contributes at least a constant
times $B^{-1}b^{-1/2}$ to the predicted probability. This
dominates all endpoint and visit errors. No binomial law is
used here. For $k=0$, $r$ halvings give the target exactly
under $T$. For $W$ apply the short-visit bound directly to
$y=2^r x$, also on the entire initial segment. The row has
size at most $2^{b+o(b)}$ and maximum atom $O(2^{-b})$, so
visits before the $r=o(b)$ halvings cost exponentially little.
For $k\ne0$ sum octaves for an initial segment, keeping the top
$\lceil\sqrt{b(1+r+|k|+\log b)}\rceil=o(b)$ octaves so the
discarded portion is negligible even compared to
$B^{-1}b^{-1/2}$.

## 4. Integer log height with a shared prefix

When $b$ is integral, depth $j>b$ or a common point has
exactly the same law of the pair of floors as depth $b$.
The first floor is fixed on each depth-$b$ cell and the
second point remains uniform there. Clip $j$ accordingly.
Write $l=b-j$, $R=l+r+(r-2k)^2$. At $R=0$ the sites
coincide. If $R/b$ stays bounded below by a positive constant,
Sections 1 and 2 give the relative conclusions and the normal
formula by subsequences, since every disagreement limit is
positive.

For $0<R=o(b)$ write the cell index in $[2^j,2^{j+1})$ as
$Bm+a$ where $B=3^{k_+}$. Up to $2^{-b+o(b)}$ endpoint
error take $a$ uniform in $[0,B)\cap\mathbb Z$ independent
of the consecutive uniform $m$. With independent uniform
$z,z'$ in $[0,1)$ use
$$
 v=\lfloor2^l(a+z)\rfloor,\qquad
 w=\lfloor2^{l+r}3^{-k}(a+z')\rfloor .
$$
After $l,l+r$ steps the sites are
$$
 3^{k_++J_l(v)}m+T^l v,\qquad
 3^{k_-+J_{l+r}(w)}m+T^{l+r}w .
$$
The first count depends only on $z$. The second uses $a,z'$
with $a+z'$ uniform on $[0,B)$. The counts are independent
binomials with $l,l+r$ fair trials. The exponent difference
has mean $m_0$ and variance $(2l+r)/4$. Its centered law is
a centered binomial by reflection of the first count.
Thus its absolute value $d$ has mean comparable to $\sqrt R$
and second moment $O(R)$ by the estimates of Section 3.
Both intercepts and the ordered one have log size $O(R+1)$,
since each affine step multiplies by at most $3/2$ and adds
at most $1/2$. The distance $L_*$ therefore satisfies
$$
 d\le L_*\le d+O(\sqrt R),\qquad
 \mathbb E L_*\asymp\sqrt R,\qquad \mathbb E L_*^2\ll R .
$$
The target after the lifts and ordering is $(0,-d)$. Both
advances avoid $E$ except at exponentially small cost as in
Section 3. The class exponent is $O(R)$ and the lower height
$b+O(R+1)$. Truncate at $d\le\sqrt b$ before applying the
affine comparison. The tail costs $O(R/b)$, also in the
predicted linear term by Cauchy–Schwarz. Linearization costs
$O(R/b)$ by the bounded second derivative. These errors are
$o(\sqrt{R/b})$, proving the exact distance formula and the
relative joint conclusions.

To identify the coefficient for $R\to\infty$ pass to a
subsequence where $l/R\to a$, $r/R\to t$,
$m_0/\sqrt R\to z_0$. The expectation of $L_*$ depends only
on $l,r,k$, so this calculation allows all $R\to\infty$,
including $R$ comparable to $b$. At auxiliary integer height $b'=mR$ and depth
$j'=mR-l$ with fixed integer $m\ge2$, Section 1 gives the
following disagreement limit
$$
 Q_m=\mathbb E\operatorname{erf}\left(
 \sqrt{\frac{\gamma}{m-a}}\,
 |z_0+\sqrt{t/4+a/(2\gamma)}\,G|\right).
$$
Choose $m$ increasing sufficiently slowly that the difference
from $Q_m$ is $o(m^{-1/2})$. For example, pass each integer
threshold only once the absolute error for that integer stays
below $1/m$ and the preceding thresholds have passed. Now
$R=o(b')$, so the distance formula just proved applies along
this sequence. Multiply both estimates by $\sqrt m$ and
use dominated convergence in $\sqrt m Q_m$ to obtain
$$
 \mathbb E L_*/\sqrt R\ \to\
 \mathbb E|z_0+\sqrt{t/4+a/(2\gamma)}\,G|.
$$
This is positive since $a+t+4z_0^2=1$. Consequently
$\mathbb E L_*\sim\mathbb E|m_0+s_0G|$ where
$s_0^2=r/4+l/(2\gamma)$. Linearizing the normal formula at
$R=o(b)$ and using $j\sim b$ proves the claim. This argument
explains why the erased length has a different variance
coefficient from the first pair of independent binomials.

## 5. Marks and cycle masses

If $f$ is bounded and invariant away from $E$, it factors
through $L_E$. The contribution of agreement to its expected
squared difference is negligible by the unequal-label bound.
On failure the product law gives $2V$ times its mass, up to
the stated errors. This is a relative equivalent for $V>0$
in the relative regimes.

For the two-age samplers the marginal law of the first label
is natural up to $o_{\rm TV}(1)$. Subtracting its law on
failure gives $(1-P_b)\mu+o_{\rm TV}(1)$ on agreement. There
the offset set is exactly $(r,k)+\Gamma_C$, so the origin is
attained precisely when $(r,k)\in\Gamma_C$. Outside agreement
the origin is one of the prescribed squares. This proves the
same-date formula even when agreement has vanishing probability.

For fixed $r>0$, $k\ge0$ and a common point, $P_b\to0$.
Writing $M_W(p,q)$ for the natural mass of components of
least period $p$ and cycle odd count $q$, we get
$$
 H_W(r,k)=\sum_{a\mid\gcd(r,k)} M_W(r/a,k/a).
$$
Here $\gcd(r,0)=r$. Divisor inversion recovers all the
masses. For $T$ and $r=2k>0$ only a cycle of odd fraction
$1/2$ qualifies. Multiplying the step ratios around it shows
that the mean over odd cycle sites $z$ of
$\log_2(1+1/(3z))$ is $2-\theta$. This is the maximum
possible value, attained only at $z=1$. The cycle through
one does qualify. Hence $H_T(2k,k)$ is exactly the natural
mass of visitors to one.
