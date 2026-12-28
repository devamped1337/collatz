---
name: theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_proof
desc: |
  Add mutually singular stopped laws. Match the reciprocal
  mass bound to a cover of the closure. Approximate all targets
  and escaping families by finite lists. Transfer the mass
  and length distributions to arbitrary meshes and windows.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_proof

***

Use [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|the conventions and hypothesis of L15452]].
We first work at fixed $y$, using a logarithmic coordinate in
which the entire mark range fits without overlap. We will use
the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows|stopped measures and two clocks]],
their [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/moments|cell moment calculation]],
and the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/cover|cover by perturbed tracks]].
In this proof put $a_0=\gamma^{3/2}$ and $c_0=2a_0/\sqrt\pi$.

## From a stopped label to unrestricted visits

In the notation of (6) choose $L=A+\theta$ with $A$ an integer
large enough that $L$ exceeds the binary log range of
$[D_*/2,2]$, and $\rho=-1$. Take $F=\{y\}$. Write $\nu_y$ for
the image of $\mu_y$ under $s=\{\log_2(yu)/L\}$. This is
injective on that interval. For each stopping site $z$ that
visits $y$, let $t_z,j_z$ be its first visit date and odd
count, and let $\mathcal R$ denote translation of a measure.
Concatenating at the stop gives
$$
        \nu_y=\sum_{z\to y}
           \mathcal R_{\alpha(Aj_z+t_z)}\lambda_z .             \tag{20}
$$
Every first visit is included since $y\in F$. The landing tail
justifies the countable sum, with no bound on $t_z$. The
summands are mutually singular by the end of the moment calculation.

Put $a=a_0/L$. On a summand $\lambda$ of (20), (6) gives, for
the density $P_b\lambda$ on any translated dyadic grid,
$$
 \int\varphi(s)\left(\frac{aP_b\lambda(s)}{\sqrt b}\right)^l
              d\lambda(s)
 \ \longrightarrow\ \frac{2\Gamma((l+3)/2)}{\sqrt\pi}
                                      \int\varphi\,d\lambda       \tag{21}
$$
for integers $l\ge0$ and continuous $\varphi$. Replace the
test by its cell averages at vanishing cost and apply (6)
with $k=l+1$, translating the grid. These are the moments
of $M$ in the statement. Its exponential moments are finite,
so tightness and higher moments yield convergence for bounded
continuous tests, first with any nonnegative continuous
location weight, then on intervals by atomlessness.

On $\lambda$ the ratio of its cell mass to that of $\nu_y$
tends to one in measure, uniformly in the origin. Indeed
the cell ratios are conditional averages of the indicator
separating this summand from the rest. Approximate it in
$L^1(\nu_y)$ by continuous functions and use uniform continuity.
Thus bounded tests in (21) work with the full density on
each summand. Truncating the sum in total mass gives the law
of $M$ for $aP_b\nu_y/\sqrt b$ sampled by $\nu_y$, on every arc.
Uniformity in arcs at fixed $y$ follows by a finite grid of
arbitrarily small marginal masses.

## The sharp length at one target

For a compact interval $J$ inside the interior of a short
interval $I\subset[D_*/2,2]$, take cells of rank $b=H+O(1)$
meeting the image of $J$ in positive mass. For $b-H$
sufficiently large they pull back into
$I\cap(K'_y)_{2^{-H}}$, by the bounded inverse derivative.
Their length times $\sqrt b$ is at least
$\int_{s(J)}\sqrt b/(P_b\nu_y)\,d\nu_y$. By truncating the
reciprocal and using (21), the lower limit is at least
$a\,\mathbb E(1/M)\mu_y(J)=2a\mu_y(J)/\sqrt\pi$. In the
physical coordinate the length element is $du/(Lu\ln2)$.
Exhaust the interior and apply (13) to $I$. The resulting
upper and lower limits for both sets coincide.

A finite partition into short intervals and approximation
of $u\ln2$ by step functions now give, for $K=K_y$ or $K'_y$,
$$
          \sqrt H\,|I\cap K_\epsilon|
             \longrightarrow c_0\int_I u\ln2\,d\mu_y(u),
       \qquad H=\log_2(1/\epsilon).                              \tag{22}
$$
Squeezing between successive binary radii allows real $H$.
The same conclusion holds for $3\mid y$ since then
$K_y=\{1\}$ and $\mu_y=0$. The limits are uniform over
intervals for fixed $y$, by atomlessness and compact support.

In the coordinate $-\log_2 u$ projected modulo $P$, (22)
gives the length coefficient $c_0$ times the projected measure.
Indeed on each of finitely many charts the derivative has
absolute value $1/(u\ln2)$ and a bounded factor in the
radius leaves the limit unchanged. Trim chart boundaries
first, using (22) on shrinking fixed strips to justify the
trimming. The chart measures are mutually singular by
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
applied to distinct lifts, whose scales differ by $2^{kP}$,
$k\ne0$. Thus the sum of the upper estimates is attained
in the lower limit. Take disjoint compact subsets within
an open arc retaining arbitrarily nearly each chart mass,
then disjoint finite unions of open subarcs around them.
Use the chart bounds there and atomlessness at endpoints.

## Uniformity and the escaping family

Here we use the covers of
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_proof|L15106]]
and [[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_proof|L15107]].
Write $P(v)$ for the starts that visit $v$, including $v$.
For nonperiodic $y$, let $w$ visit $y$ and restrict first
visitors to $\mathcal B=P(y)\setminus P(w)$. Write $K_\mathcal B$
for the closure of their marks at $y$, $d_y=\|\mu_y\|$. Then
$$
        \sqrt H\,|(K_\mathcal B)_\epsilon|
                          \ll d_y-d_w+o(1)                     \tag{23}
$$
uniformly in the pair. Here are the modifications to L15106.
Every suffix through the visit remains in $\mathcal B$.
In “Counting a cover” group just these odd witnesses by
remaining odd count. Omit $z,z+1$ reaching either target by
$k=\lfloor\alpha_0 h\rfloor$ in octave $h$ with $\alpha_0$
small. There are $O(2^k)$ exceptions by the two inverse choices
at each step. On agreement of site and count a neighbor of a
witness belongs to the same group. Removing its initial halvings
still leaves a visitor in $\mathcal B$ since the required
remaining odd count is positive. Thus the same shorter witness
contradiction holds. L14135 leaves a fraction $O(h^{-1/2})$
of low-bit classes. In each the proportion in $\mathcal B$
is $d_y-d_w+o(1)$ by the proof there. Specifically, remove
the class modulo $3^i$, $i\le k$, at a further $\lfloor h/4\rfloor$
steps by L13897 and subtract the two uniform visit counts
on the full interval. Visits during the omitted prefixes cost
$O(2^{k+\lfloor h/4\rfloor-(h-k)})$ for either target.
Thus the same sum of cover lengths through $Q$ is
$O(\sqrt{\ln Q})(d_y-d_w+o(1))$ with the fixed residual bound
of L15106. The multiplicity argument on a single path uses
only its suffixes and the same discarded sets. Divide by
$\gg H$ at $Q\asymp1/\epsilon$ as there. This proves (23).

For fixed $R$, targets unreached from $[1,R]$ have
$d_y\ll R^{-\delta}$ by `first_visit_minima` and
`first_visit_series` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
as in L15106. Their length is bounded by L15106. Only finitely
many reached targets are periodic. For every other reached
$y$, take $w$ the earliest common site on the path of the least
member of $P(y)\cap[1,R]$ reached by all members of this
finite set. There are only finitely many such $w$ at fixed $R$,
one per relevant subset. Every visitor meeting $[1,R]$ by
the visit to $y$ visits $w$. With $\lambda=D_y(w)\in[D_*,1]$
we have
$$
 K_y=\lambda K_w\cup K_\mathcal B,\quad
 \mu_y=(u\mapsto\lambda u)_*\mu_w+\omega,\qquad
 \omega\ge0,\qquad \|\omega\|=d_y-d_w\ll R^{-\delta}.          \tag{24}
$$
Here nonperiodicity ensures that every visitor to $w$
first visits $y$ via $w$. In particular the scaled support
is contained in $K'_y$. Adjust the radius by $1/\lambda$
on the main piece. Physical lengths and the factor $u\ln2$
both scale by $\lambda$, while the projection just translates.
The bounded chart distortion transfers the error from (23).
Let $H$ tend to infinity and then let $R$ grow. This proves
uniformity over $y$ and intervals or arcs.

For a union $A$ of escaping components take one odd $v$ prime
to three in each such component meeting $[1,R]$, after the
paths of all its members through $R$ have joined. There are
arbitrarily late such sites since odd departures give sites
prime to three. As in L15107 the visitor sets are disjoint.
On each, the limiting infinite mark is $D_\infty(v)D_v(x)$.
Thus the sum of the translated phase laws accounts for all
but mass $b_R=O(R^{-\delta})$ uniformly in $A$, by the
landing tail. Their supports are contained in $S_A$ by the
support identity in L15107. The measures are mutually singular
by the disjoint-branch assertion in the proof of L14174 on
the log lifts. Add the lower bounds by disjoint compact pieces
as above. At fixed $R$ there are finitely many possible sums.

For the upper bound the closure of the remaining phases costs
at most $O(b_R)+o_R(1)$ in scaled length, with an absolute
constant in the first term. In “Cover on an infinite path”
of L15107 restrict witnesses to escaping members of $A$
avoiding all the chosen $v$. Every suffix still qualifies.
A synchronized neighbor can fail avoidance only by an early
visit to one of the excluded sites, costing $O_R(2^k)$
inputs per octave as in (23). Removing initial halvings
preserves avoidance. In the exceptional low-bit classes
subtract the disjoint visitor proportions from the escaping
proportion in $A$, discarding early visits as in (23).
The result is $b_R+o_R(1)$ uniformly in $A$, by the uniform
convergence in L15107. The rest of its proof uses just
suffixes, with distinctness of sites and approach of the
infinite mark to one. This proves the upper bound after the
same division by multiplicity. Add the finitely many full
translated closed sets. Let $H\to\infty$ and then $R\to\infty$.
This gives the sharp length for $S_A$ and $F_A$ alike.
The extra singleton in $B(\mathcal S)$ costs $O(\epsilon)$.

## A uniform positive moment

We give a bound independent of the size of the first target.
Use $F=\varnothing$. Let $\chi_z$ denote the real law of the
mark at the first tilted minimum on $\Lambda=z$. Write
$\beta=15/(16\theta)$ and $\eta=1-H_2(\beta)$. In octave $j$
the number of $z\in\mathcal H$ is $O(2^{(1-\eta)j})$.
Indeed
$$
        2^j\le 2^{j/16}T^jz\le3\cdot 2^{j/16}3^{J_j(z)}
$$
by minimality and the affine formula. Thus $J_j(z)\ge\beta j-O(1)$.
Use parity bijectivity and the binomial entropy bound, noting
that $1/2<\beta<1$.

Every $\mu_y$ is dominated by a sum of at most two dilates
per $\chi_z$, with factors in $[D_*,1/D_*]$. A visit at or
after the minimum appends the fixed first segment from $z$
to $y$. For an earlier visit the minimum lies at
$z=\Lambda(y)$ and we divide by the fixed mark from $y$ to
$z$. For escaping components use just the factor $D_\infty(z)$
on included heads. Pass to the limit by nonnegative continuous
tests and the uniform landing tail. Restrict the copies to
the common mark range before any further change of coordinate.

Let $P$ average on cells of comparable lengths $\asymp2^{-b}$
in any of our coordinates. For a single resulting copy $\chi$
of head $z$,
$$
 \|\chi\|\ll 1/z,\qquad \|P\chi\|_2\ll b^{1/4}/\sqrt z
        +O_N(b^{-N}),\qquad \|P\chi\|_\infty\ll b              \tag{25}
$$
for $b\ge1$. The middle estimate is (12) on the large injective
chart. Pullbacks of cells can be covered by boundedly many
rank $b$ cells with bounded overlap, also across the finitely
many projected sheets. The last estimate follows from
`strict_bands_measure` and `strict_size_law` in the first-visit
file. At a head these are strict arrivals. In $U=z(1-D)$
the strict law has weight $O(1/z)$ against a measure of bounded
mass giving any interval of width $r\le1$ mass
$O(r(1+\log_2(1/r)))$. Thus a mark interval of length $l$
costs $O(l(1+\log_2(1/(zl))))$ for $zl\le1$ and $O(1/z)$
otherwise, implying (25).

Choose $1<p<\min(2,1/(1-\eta))$, $d=1/p-(1-\eta)>0$.
For $z\le b^B$ interpolate the first two bounds, taking $N>B$.
For larger $z$ use the first and last. The bounds on $\|P\chi\|_p$
are respectively $O_B(b^{(p-1)/(2p)}z^{-1/p})$ and
$O(b^{(p-1)/p}z^{-1/p})$. Since the tail of $\sum z^{-1/p}$
over heads above $R$ is $O(R^{-d})$, taking $Bd>(p-1)/(2p)$
and summing gives
$$
                  \|P\mu\|_p\ll_p b^{(p-1)/(2p)}               \tag{26}
$$
for all the measures under consideration. Constants may depend
on fixed distortion bounds and periods. In particular a cell
density divided by $\sqrt b$ has bounded $(p-1)$st moment
when sampled by $\mu$. We have $H_2(\beta)>1/2$, for instance
by $1/2<\beta<2/3$ and concavity. To check the numerical
example, $3^{200}<2^{317}$ gives $\beta>0.591$ and
$\ln2<0.694$ follows from the first six terms of $\exp(0.694)$.
Integrate $-H_2''(x)\ge4/\ln2$ twice from $1/2$ to get
$\eta\ge2(\beta-1/2)^2/\ln2>1/42$.

## Grids in physical and projected coordinates

We justify changes of mesh carefully. First on the injective
circle for a fixed $y$, the bounded test limit in (21) for
$\nu_y$ extends to $\ln$ by (26) and bounded reciprocal moment.
The latter is $\sqrt b/a$ times the length of the occupied
cells, bounded by (22) on this chart. The logarithm is uniformly
integrable since both tails are bounded exponentially on its
own scale.

Here is a comparison used twice. Suppose cell densities $F_j$
of a measure $\mu$ on nested grids satisfy the log test limit
for $c(s)F_j(s)/\sqrt j$, where $c$ is fixed, positive, and
bounded above and below on the support. Use rank $j$ cells
of width $C_*2^{-j}$, $C_*>0$ fixed. For $b=\lceil H\rceil$,
$n=b-\lfloor\sqrt b\rfloor$, $m=b+\lfloor\sqrt b\rfloor$,
$$
 \int F_m\ln(F_m/F_n)\,ds
       =\int\ln(F_m/F_n)\,d\mu=o(1).                            \tag{27}
$$
Indeed the two log limits cancel and $\ln(m/n)=o(1)$.
This implies $\|F_m-F_n\|_1=o(1)$ by Cauchy–Schwarz and
$(\sqrt x-1)^2\le x\ln x-x+1$, since the masses agree and
are bounded. Thus for each fixed $C$,
$\sup_{|v|\le C\epsilon}\|F_m(\cdot+v)-F_m\|_1=o(1)$, by
the translation bound $2^{n+1}|v|\|\mu\|/C_*$ for $F_n$.

Let $J(s)$ be any measurable choice of intervals containing
$s$ with lengths between fixed positive multiples $c\epsilon$
and $C\epsilon$. Put $A(s)=\mu(J(s))/|J(s)|$. For a fine cell
$D$ of width $l=C_*2^{-m}$ and density $F_D$, bracket each
interval by unions of fine cells. This gives
$$
 \sup_{s\in D}|A(s)-F_D|
 \le (c\epsilon)^{-1}\int_{D_{C\epsilon+l}}|F_m(v)-F_D|\,dv
                       +2lF_D/(c\epsilon).
$$
Multiply by $|D|$ and sum. The translation estimate bounds
the result by $o(1)$. Consequently
$$
          \|A-F_m\|_1=o(1),\qquad
          \int |A/F_m-1|\,d\mu=o(1),                            \tag{28}
$$
using the ratio only in positive cells. All estimates are
uniform whenever the log test limits are uniform.

At fixed $y$ use (28) on the large chart for the preimages
of any physical cells of width $\asymp\epsilon$. Complete
the intervals off the chart arbitrarily within the same
bounds, extending the chart slightly around the mark range.
The preimage in the angular coordinate has length
$(1+O(\epsilon))$ times the physical width divided by
$Lu\ln2$. Thus (21) holds in physical cells with normalized
statistic $a_0g(u)P\mu_y(u)/\sqrt H$, $g(u)=u\ln2$.
For projection to circumference $P_0$ use $g=1$. On each
logarithmic sheet an arc cell pulls back to angular length
its width divided by $L$. First trim small neighborhoods of
the finitely many sheet boundaries, then let those neighborhoods
shrink. The singularity of the sheet measures proved above
permits summing them by the conditional-average argument
after (21). The same argument adds the finitely many
translated measures in the approximation for escaping families.
Here and below $P$ used as an operator denotes cell averaging.

These bounded test limits are uniform over the stated intervals
and over partitions of comparable mesh, at each fixed target.
For uniformity in targets use (24), and for escaping families
use the finite sums above. Dilating by $\lambda$ rescales
$g$ and the cell width by the same factor, and a translation
preserves both on the circle. On adding a positive remainder
$\omega$ to the main measure $\nu$, the change on $\nu$
for a bounded Lipschitz test of the log statistic is bounded
by its Lipschitz constant times
$$
 \int\ln\frac{P(\nu+\omega)}{P\nu}\,d\nu
   =\sum_{D:\nu(D)>0}\nu(D)\ln(1+\omega(D)/\nu(D))\le\|\omega\|.
$$
The extra measure costs at most $\|\omega\|$ times the test
bound. Let the resolution increase before the finite cutoff.
This gives uniform tightness on the log scale and hence
bounded continuous test convergence.

For cells of width $l\asymp\epsilon$ write $X=a_0gP\mu/\sqrt H$.
The integral of $1/X$ against $\mu$ differs by $o(1)$ from
$\sqrt H/a_0$ times the integral of $1/g$ over the occupied
cells. Indeed $g$ varies by relative $O(\epsilon)$ there
and their scaled length is bounded. Those cells lie in
$F_{C\epsilon}$ for a fixed $C$ by support containment.
The sharp length limits give the upper bound
$2\|\mu\|/\sqrt\pi+o(1)$, using interval approximations to
$1/g$. This is the limiting reciprocal integral by
$\mathbb E(1/M)=2/\sqrt\pi$ and truncation from below in
the integral, that is, using $\min(1/X,K)$ before sending
$K$ to infinity. It proves uniform integrability at this
endpoint and shows that the uncovered scaled length in
$F_{C\epsilon}$ is $o(1)$ when $C$ bounds the relative cell
width. Together with (26), this proves all the stated measure
tests on cells. On the circle of circumference $P_0$, one can
take the nested grids of width $P_0 2^{-j}$ in (27).

## Centered windows and length sampling

Apply (27)–(28) again, now uniformly in the final coordinate,
to the intervals $[s-\epsilon,s+\epsilon]$. The ratio estimate
transfers bounded continuous tests to the centers sampled
by $\mu$. For negative powers down to $-1$, the centered
density dominates a fixed multiple of the cell density on a
grid of width comparable to $\epsilon$ and below $\epsilon$.
For positive powers it is bounded above by a fixed multiple
of the sum of densities of boundedly many neighboring cells.
For $r=p-1$ the integral of such a neighbor's $r$th power
against $\mu$ is bounded by $\|P\mu\|_p^p$ by Hölder on
the cell sums, using equal widths. Thus (26) gives uniform
integrability at every smaller positive exponent after
normalization. This proves the measure formula including
the log test.

The occupied fine cells of rank $m$ lie inside $F_\epsilon$
eventually. Their scaled total length agrees with that of
$F_\epsilon$ up to $o(1)$ by the reciprocal result at rank
$m$, $m/H\to1$, and the sharp length law. On full fine cells
change from length to $\mu$ by dividing by $F_m$. At most
two cells are cut by the testing interval. Freezing $g$
on each cell incurs vanishing error for bounded Lipschitz
tests, by uniform continuity and the bounded total mass.
Thus with $X_m=a_0 g F_m/\sqrt H$ the length distribution
gets weight $a_0g/X_m$ from the measure formula. By truncation
and uniform integrability this gives the coefficient
$c_0\int_I g\,d\mu$ times the probability law with density
$2r e^{-r^2}$, since its density is proportional to that
of $M$ divided by $r$. The first estimate in (28) replaces
$F_m$ by the centered density at cost $o(1)$ for Lipschitz
tests after scaling length by $\sqrt H$. Tightness gives
all bounded continuous tests. This proves both formulas.

## Why conditioning breaks uniformity

For every fixed $R$ the orbits from $[1,R]$ miss arbitrarily
large targets prime to three. Each is eventually periodic
or has only $O(X^{1-\delta})$ sites through $X$ by L14150.
For such a missed target $y$, $0<d_y\ll R^{-\delta}$ and
$K_y\subset[1-O(R^{-\delta}),1]$ by the reciprocal tail
on simple paths. Choose $R$ so large at $\epsilon=2^{-b}$
that $d_y\le\epsilon^2$ and the support lies within
$\epsilon^2$ of one. The statistic tends uniformly to zero
there, so sampling by $\mu_y/d_y$ cannot give a uniform
Maxwell limit. The neighborhood has length at least
$2\epsilon$, ruling out an additive error $o(d_y)$ in
the length formula as well.
