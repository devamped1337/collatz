---
name: theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_proof
desc: |
  Lift each low word to an affine map. Recover every fixed
  nonempty pattern by inversion, identify the rare low hit by
  varying the outer height, and count the components by restarting
  Brownian motion at the first qualifying return.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_proof

***

For [[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_index|L15457]] the relative comparison of [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]] handles
individual affine pairs. The macroscopic input for identifying
the conditional shape is [[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]. We give the
[prescription estimate](prescribed_bits.md) and the
[ordinary Fourier comparison](ordinary_frequencies.md)
separately. All probabilities refer to uniform input bits
unless another distribution is specified.

## 1. Arbitrary pairs of low words

Write $x=2^u m+v$, $y=2^u m+w$ as on the card. First fix
$v,w$. Both original sites have size at most $2^N$ and maximum
atom $2^{-N+u}$, so visits to $E$ before date $u$ cost
$O(2^{-cN})$ by the short-visit estimate in
[[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/affine_pairs|the affine proof of L15458]].
This includes the cost of a zero start. Off these exceptions
the actual sites after $u$ dates for either rule are
$$
 \Phi_v(m)=3^{J_u(v)}m+T^u v,\qquad \Phi_w(m)=3^{J_u(w)}m+T^u w .
$$
These identities follow by induction since the first $u$
parities are determined by the low word. For the same reason
the counts there are exactly the exponents. Order the maps
by exponent and write the second as $3^d$ times the first
plus $I$. The offset $(0,0)$ becomes $(0,-d)$ by the
translation rule of L15458. A square is translated, and
negated as well if the rows are exchanged.

The smaller affine map samples one ternary class of exponent
at most $u$ through log height $N+O(1+u)$, up to exponentially
small endpoint costs. For example $T^u v\le2^u v<2^{2u}$,
so even this many omitted initial integers are negligible.
Also $d\le u$ and $\log(2+|I|)=O(1+u)$. Nonidentical maps
therefore satisfy the sublinear version of L15458. Its uniform
relative error follows by subsequences, since each fixed pair
at each height is allowed. Changing the log height to $N$
inside the error function has vanishing relative cost by
concavity. Identical maps give agreement and equal labels
after the lifts except at the initial costs. Integration over
the words proves all joint conclusions with
$$
 P_*=\mathbb E\operatorname{erf}(D_u(v,w)\sqrt{\gamma/N}),
 \qquad \text{error }o(P_*)+O(2^{-cN}).
$$
Here and below an $o(P_*)$ bound means at most
$\epsilon_N P_*$ with $\epsilon_N\to0$, also when $P_*=0$.
On nonidentical maps $D_u\ge1$ by [[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]], so the exponential
error is negligible even for a prescribed pair of such words.

For uniform marginal words the two counts are marginally
binomial with $u$ fair trials. Indeed each step of a parity
word determines a low bit and leaves an odd slope in the
unread quotient. Thus $\mathbb E d^2\le u$ by subtracting
the individual means, whatever the coupling. The bound
$$
 0\le D_u-d\ll\sqrt{\ln(2+|I|/(1+3^d))}\ll\sqrt u
 \tag{1}
$$
from [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/affine_pairs|the affine distance estimate]]
gives $\mathbb E D_u^2=O(u)$. Taylor's bound
$|\operatorname{erf}(s)-2s/\sqrt\pi|\ll s^2$ for $s\ge0$
now replaces $P_*$ by $c_N\mathbb E D_u$ at cost
$O(u/N)=o(\sqrt{u/N})$. Equivalently the tail $d>\sqrt N$
can be dropped on this scale, also in the linear term by
Cauchy–Schwarz.

For a bounded mark invariant off $E$, integrate its squared
difference against the ordered label law. It vanishes on
equal labels. On the independent product its mean is $2V$.
For $V>0$ this gives the same main terms and errors after
division by $2V$ or by $2V_N$, where $V_N$ is the variance
on the entire uniform cube. Indeed $V_N\to V$ by the natural
label law and boundedness.

## 2. Patterns at fixed positions

Write $v\oplus h$ for exclusive or. For $h<2^u$ the pair
$x,x\oplus h$ has the same high word and uniform marginals.
Walsh orthogonality and the omission of the empty frequency
give
$$
 \frac{\mathbb E(f(x)-f(x\oplus h))^2}{2V_N}
 =1-\mathbb E\chi_{A_N\cap[0,u)}(h).
$$
For fixed $u$ this equals
$c_N\mathbb E_v D_u(v,v\oplus h)+o(c_N)$ by Section 1.
Multiply by $\chi_D(h)$ for nonempty $D\subseteq[0,u)$ and
average over $h$. The constant disappears, giving
$$
 c_N^{-1}\Pr(A_N\cap[0,u)=D)
   \longrightarrow
 -2^{-2u}\sum_{v,w<2^u}\chi_D(v)\chi_D(w)D_u(v,w).
 \tag{2}
$$
The right side is strictly positive. Group terms with equal
affine maps and sum their character coefficients. The vector
has sum zero and is nonzero. The map for $v=0$ has coefficient
one as the unique map with zero exponent, since $u$ even
departures require $v$ divisible by $2^u$. The strict
quadratic form in [[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]] applies to these distinct maps.

For existence independently of any given mark one can use
the indicator of ever visiting five. It is invariant off
$\{5\}$ and has positive limiting variance. Both visitors
to five and visitors to sixteen have positive density by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]], and the two sets are disjoint because the latter
orbit through sixteen goes straight to the cycle through one
and the former goes from five to eight. Consistency of (2)
for nonempty restrictions follows by summing the limits for
a larger fixed $u$. At a fixed minimum divide the finite
masses by their total. The consistent probabilities define
a law on infinite bit sequences, for example by sampling one
bit at a time from the conditional probabilities. Restore the
masses and sum over minima. The resulting measure $\Lambda$
is unique since the cylinders determine the law at each
minimum.

For a fixed set of positions $S\subseteq[0,u)$ resample the
bits in $S$ independently. Conditioning on the retained bits
projects exactly onto the Walsh characters missing $S$. Hence
the normalized squared difference in Section 1 equals
$\Pr(A_N\cap S\ne\varnothing)$. At fixed $u$ take the limit
in (2) and sum. The exact $\Lambda$ mass of this hit is
$\mathbb E D_u(v,w)$ under that resampling. In particular
$C_u=\mathbb E D_u(v,w)$ for independent uniform words.
This equality, once proved for each integer $u$, has no
dependence on an outer cube height.

## 3. A shrinking interval at the low end

Fix a finite list of intervals $[a,c)$ in $[0,1]$ with $a<c$.
Write $F$ for their union, $F_u$ for the union with endpoints
$\lfloor au\rfloor,\lfloor cu\rfloor$ in the digit positions,
and $F^\dagger$ for the union of $(\gamma a,c)$.
Let $C_u(F)=\Lambda(A\cap F_u\ne\varnothing)$. By the exact
identity in Section 2 and the uniform comparison in Section 1,
$$
 \Pr(A_N\cap F_u\ne\varnothing)
        =c_N C_u(F)+o(\sqrt{u/N}),\qquad u=o(N).
 \tag{3}
$$

To compute $C_u(F)$ use the visit-five mark at auxiliary
height $N=mu$ with integer $m\ge2$. At each fixed $m$ the
digit blocks are exactly those of $F/m$ in [[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]. Its
mixture law gives the limiting hit probability, by the
resampling identity, as
$$
 p_m=\Pr\{B_s=0\text{ for some }s\text{ with }
                         m(1-s)\in F^\dagger\}
$$
for standard Brownian motion from zero. Choose $m$ increasing
so slowly that the difference from $p_m$ stays below $1/m$.
This is possible by taking increasing thresholds in $u$ for
each fixed $m$. Equation (3) applies along this sequence.
No rate in the fixed-union limit is needed.

On $[1-1/m,1]$ rescale space by $\sqrt m$ and time by $m$.
The starting density becomes
$$
 (2\pi(m-1))^{-1/2}\exp(-x^2/(2(m-1))).
$$
It is integrated against the probability of a zero in
$1-F^\dagger$. An integrable upper bound for that test is
the probability of hitting zero by time one, whose integral
over Lebesgue starting points is
$\kappa=2\sqrt{2/\pi}$ by reflection. Therefore
$\sqrt m\,p_m$ tends to $(2\pi)^{-1/2}$ times the integral
of the test under Lebesgue starting points. This path measure
is invariant under reversal on $[0,1]$ by symmetry of the
Gaussian transition densities on cylinders. To pass to the
whole measure, restrict to cylinders where both endpoints
are in $[-K,K]$ and then increase $K$. Thus the same integral
can use zero times in $F^\dagger$.

Normalize the paths that hit zero by one. The first zero $V_0$
has distribution function $\sqrt t$ for $0\le t\le1$, by
scaling the hitting integral. From there the process is an
independent Brownian motion from zero by the strong Markov
property. A zero at $t$ contributes
$[t,\min(1,t/\gamma)]$ to $K^\circ$ on the card. This
interval meets $(a,c)$ exactly when $\gamma a<t<c$.
Deterministic zero-time endpoints have zero measure. The
integral is therefore $\kappa\Pr(K^\circ\cap F\ne\varnothing)$.
For one interval its value is $\kappa\sqrt{c-\gamma a}$
because Lebesgue measure is invariant under the transition
to time $\gamma a$. Combining this with (3) at $N=mu$
and $\kappa/\sqrt{2\pi}=2/\pi$ yields
$$
 \frac{C_u(F)}{\sqrt{u/(\pi\gamma)}}
          \longrightarrow \Pr(K^\circ\cap F\ne\varnothing).
$$
This conclusion is about $u$ alone. Taking the full interval
and then substituting into (3) proves the probabilities in
the original regime for every allowed mark.

The random set $K^\circ$ is compact by projection from the
closed graph of the contributed intervals over the compact
zero set. Almost surely the contributing times are positive
and less than one, with no zeros at deterministic endpoints.
Every point belongs to a nontrivial contributed interval.
For each fixed equal-mesh partition into $q$ cells the hit
estimates for all sublists give the conditional occupancy
law by inclusion and exclusion. Approximate by occupied
cell midpoints as in [[theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_index|L14140]]. The Hausdorff errors are at
most $1/(2q)+1/u$ for the digit sets and $1/(2q)$ for the
limit, also at grid boundaries. Continuous tests are uniformly
continuous on the compact space of nonempty compact subsets
of $[0,1]$. Take $u$ and then $q$ to infinity. This proves
both conditional compact-set limits.

## 4. Number of components and coverage of one

Write $p=\sqrt{1-\gamma}$. The last interval reaches one
precisely when there is a zero in $[\gamma,1]$. The ratio of
its Lebesgue-started hitting integral to $\kappa$ is $p$.

Condition on $V_0=v$. An interior gap corresponds to a
completed excursion $(g,h)$ in the zero-time coordinate with
$g<\gamma h$. Indeed the interval endpoints increase with
their starting times, leaving $(g/\gamma,h)$ exactly in
that case. Each gap gives such a pair by taking the nearest
contributing times on both sides. By the intensity calculation
in [[theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_proof|Section 2 of L14140]] or
`lem_excursion_intensity` in
`paper/parts/p02_two_starts/spectral_sample.tex`, shifted by
$v$, the mean counting measure of completed excursions is
$$
 \frac{dg\,dh}{2\pi\sqrt{g-v}(h-g)^{3/2}},\qquad v<g<h<1 .
$$
Immediate recurrence excludes an initial excursion from $v$.
Integrate over $dv/(2\sqrt v)$ on $0<v<g$. The expected
number of gaps is
$$
 \int_0^1\int_0^{\gamma h}\frac{dg\,dh}{4(h-g)^{3/2}}
       =\frac1p-1 ,
$$
so there are finitely many almost surely.

Scale the times by $1/v$. The zeros now start at time one,
independent in law of $v$, and the logarithm of the terminal
time $1/v$ is independent exponential of rate $1/2$. On the
unbounded process let $\tau$ be the end of the first completed
excursion satisfying $g<\gamma h$, or infinity. Such excursions
have length at least $1/\gamma-1$ since $g\ge1$. This is
a stopping time by inspecting the completed excursions
straddling rational times up to each date, as in
`spectral_sample_endpoints` of the same file.

Given $\tau<1/v$, the remaining logarithmic horizon is fresh
exponential by memorylessness. From $\tau$ onward the zeros
rescaled by $1/\tau$ restart at one by the strong Markov
property and Brownian scaling. No earlier interval reaches
$\tau$, by the strict gap condition. Thus the component count
after the first gap, jointly with coverage of the terminal
time, has the original law. If $q$ denotes the probability
of a gap, the probability of at least $j$ gaps and either
specified coverage outcome equals $q^j$ times that outcome's
probability by induction. The mean number of gaps fixes
$1-q=p$. This proves the geometric law and independence.
