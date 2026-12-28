---
name: theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure
desc: |
  Two samples at powers of 4/3 have an arcsine covariance
  after observing a binary prefix of their common multiplier.
  If the mark has positive natural variance, each interval
  of scaled depths inside (0,2) contributes to the mean
  square change when the averaging length doubles.
tags: []
sources: []
id: L15318
statement: |
  Use T(2n)=n, T(2n+1)=3n+2 on positive integers. Let f be
  bounded real, invariant under T except at finitely many
  positive sites, and zero at nonpositive integers. Write
  p,V for its natural mean and variance. Fix any absolutely
  continuous probability law for U>0. Put q=4/3, Delta=log_2 q,
  X_i=f(floor(q^i U)), and P_j conditional expectation given
  floor(2^j U) for integer j>=0, with P_infinity the identity.
  As N tends to infinity take positive integer indices i,k
  with i/N -> s>0, k/N -> t>0 and j/(Delta N) -> a
  in [0,infinity]. Then Cov(P_j X_i,P_j X_k) tends to
  V K_a(s,t), K_a=(2/pi) arcsin sqrt(2 min(a,s,t)/(s+t)).
  For different depths use their minimum. For fixed S>0 and
  finite signed Borel measure w on (0,S] set
  L_N(w)=integral X_ceil(Ns) w(ds) and
  C_w(a)=double integral K_a(s,t) w(ds) w(dt).
  Var(P_j L_N(w)) tends to V C_w(a). For depths j_1<=j_2
  of scaled limits a_1<a_2 the mean square difference of
  these projections tends to V(C_w(a_2)-C_w(a_1)), positive
  iff V>0 and the restriction of w to (a_1,S] is nonzero.
  Let B_N be the average of X_i for 1<=i<=N and D_N=B_(2N)-B_N.
  For density -1/2 on (0,1), 1/2 on (1,2), write C=C_w.
  E[(P_j D_N)^2] tends to V C(a), where C(infinity)=C(2)
  =4-sqrt(2)/2-(9 arctan sqrt(2)+sqrt(2))/pi and
  C(2)-C(1)=2(2-sqrt(2))(3pi/4-2)/(3pi).
  For U,U' conditionally independent with the same law
  given their common cell at j=floor(Delta N), the mean square
  difference of their averages over N<i<=2N tends to
  8V(C(2)-C(1)). For the mark of never reaching one,
  vanishing along a subsequence of this last mean square
  or of E[((P_(j_2)-P_(j_1))D_N)^2] for any one pair of
  scaled limits a_1<a_2 with a_1<2 is equivalent to every
  positive integer reaching one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14133]
created: 2026-12-25T22:36:59Z
updated: 2026-12-25T22:37:05Z
---

# theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_proof|_proof]]: Restart two conditional means for different durations.
The remaining scales differ by a power of three. Compute
the covariance by a Gaussian angle and express the gain
from revealing more bits as an integral of squares.

***

**The first digits of one multiplier explain a calculable share
of the change in a sampled average when its length doubles.**

## Statement

Take $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers. A mark
$f$ is a bounded real function with $f(Tx)=f(x)$ except at
finitely many positive integers. Extend it by zero at nonpositive
integers. Its natural mean and variance are
$$
 p=d(f),\qquad V=d(f^2)-p^2,\qquad
 d(g)=\lim_{X\to\infty}\frac1X\sum_{1\le x\le X}g(x).
$$
Give $U>0$ any fixed absolutely continuous probability law.
For example, use the uniform law on $[0,1)$ or $[1,2)$.
For positive integers $i$ set
$$
 q=4/3,\qquad \Delta=\log_2 q,\qquad X_i=f(\lfloor q^iU\rfloor).
$$
For integers $j\ge0$ let $P_j$ be conditional expectation given
$\lfloor 2^jU\rfloor$, retaining the integer part and the first
$j$ fractional bits. Put $P_\infty=I$. A depth $j=j(N)$ has
scaled limit $a$ if $j/(\Delta N)\to a\in[0,\infty]$.

**Two ages.** If $i/N\to s>0$ and $k/N\to t>0$, then
$$
 \operatorname{Cov}(P_j X_i,P_j X_k)\longrightarrow V K_a(s,t),
 \qquad
 K_a(s,t)=\frac2\pi\arcsin\sqrt{\frac{2\min(a,s,t)}{s+t}} .
 \tag{1}
$$
For different depths use their minimum. Equal ages are allowed.

**Doubling.** Put
$$
 B_N=\frac1N\sum_{i=1}^N X_i,\qquad D_N=B_{2N}-B_N,\qquad
 w_*(ds)=\tfrac12(\mathbf 1_{(1,2)}(s)-\mathbf 1_{(0,1)}(s))\,ds .
$$
Then
$$
 \mathbb E[(P_jD_N)^2]\longrightarrow V C(a),\qquad
 C(a)=\iint K_a(s,t)\,w_*(ds)w_*(dt).                          \tag{2}
$$
The function $C$ increases strictly from zero through depth $2$.
In particular,
$$
 \begin{aligned}
 C(\infty)=C(2)&=4-\frac{\sqrt2}{2}
              -\frac{9\arctan\sqrt2+\sqrt2}{\pi},\\
 C(2)-C(1)&=\frac{2(2-\sqrt2)}{3\pi}
                       \left(\frac{3\pi}{4}-2\right).
 \end{aligned}
$$

**Signed weights.** Fix $S>0$ and a finite signed Borel measure
$w$ on $(0,S]$. Write
$$
 L_N(w)=\int X_{\lceil Ns\rceil}\,w(ds),\qquad
 C_w(a)=\iint K_a(s,t)\,w(ds)w(dt).
$$
Then $\operatorname{Var}(P_j L_N(w))\to V C_w(a)$. For two
depths $j_1\le j_2$ with scaled limits $a_1<a_2$,
$$
 \mathbb E\bigl[((P_{j_2}-P_{j_1})L_N(w))^2\bigr]
    \longrightarrow V\bigl(C_w(a_2)-C_w(a_1)\bigr).             \tag{3}
$$
The limit is positive exactly when $V>0$ and the restriction of
$w$ to $(a_1,S]$ is nonzero. This tests the measure on that
interval even if its total mass there is zero.

**Two multipliers in one cell.** Draw $U'$ independently of $U$
given $\lfloor 2^j U\rfloor$, with the same conditional law as
$U$, at $j=\lfloor\Delta N\rfloor$. Set
$A_N(U)=N^{-1}\sum_{N<i\le 2N}X_i(U)$. Then
$$
 \mathbb E[(A_N(U)-A_N(U'))^2]\longrightarrow
                 8V\bigl(C(2)-C(1)\bigr).                       \tag{4}
$$

For the indicator of never visiting one, every positive integer
visits one if and only if the left side of (4) tends to zero
along some subsequence. The same equivalence holds with (3)
for $w=w_*$ and any one band $0\le a_1<a_2\le\infty$ with $a_1<2$.

## What it says

At $j=o(N)$ the predicted change in (2) tends to zero in mean
square for every mark. If $V>0$, the first $\lfloor\Delta N\rfloor$
fractional bits together with the integer part explain the
fraction $C(1)/C(2)$ of the limiting variance. The unexplained
part persists even though the two multipliers in (4) differ
by less than $2q^{-N}$.

## What it does not give

There is no estimate here forcing vanishing for the indicator
of a miss. The formulas also apply to the indicator of visiting
five, which has one defect and positive natural variance by
`mark_five_mean` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
The limits give no rate for shrinking bands or conclusion for
one prescribed multiplier.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]
includes the block variance at a single height. Its full law
allows erasing several separate intervals of digits.
[[theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling/_index|L14141]]
gives both extreme averages at ratio $4/3$ for binary marks of
positive variance and almost every multiplier. A separate
geometric sampling argument using the finite-place Subspace
Theorem gives the unprojected two-age law as part of a limit
for whole profiles. Here the observation depth varies on
the scale of both ages. The second moments, including the
unprojected case, use no Subspace Theorem.

**The search behind "new".** On 2026-12-25 the ledger, theory,
research, and library were searched for powers of $4/3$,
geometric samples and progressions, binary erasure, arcsine
laws, projected covariance, and doubling differences. The
comparison includes the two-start sections of the paper and
the geometric profile calculation in a separate submission.
No external literature search was made or priority claimed.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof derives the
covariance by restarting the two averages for different
durations. It obtains the endpoint cases by projection,
extends the calculation to densities, and derives the
signed integral and the doubling constants.

**Dependency roles.** The paper's `landing_law` (d) gives
the natural moments. In Part II, `tracks_restart_labels`
and `tracks_row_shifts` (2) give the comparison on each
cell and the error averaged over cells. The proposition
`prop_two_marks_one_argument` gives the scalar loss for two
ternary shifts. These estimates are used as stated.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive density for each nonempty invariant class in
the criterion for reaching one.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_proof|the proof]].
Check that the two auxiliary counts are independent even for
equal indices. Remove the last projection only after averaging
over the cells. Check the sign of the cross term in (2), the
restriction at an atom in (3), and the factor eight in (4).

## Roadmap

An upper bound tending to zero in a single fixed band in (3)
for the doubling difference of the miss indicator would prove
convergence. The sublinear depths alone cannot supply that test.
