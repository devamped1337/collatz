---
name: theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_proof
desc: |
  Restart two conditional means for different durations.
  The remaining scales differ by a power of three. Compute
  the covariance by a Gaussian angle and express the gain
  from revealing more bits as an integral of squares.
tags: []
sources: []
created: 2026-12-25T22:36:59Z
updated: 2026-12-25T22:36:59Z
---

# theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_proof

***

Use [[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_index|the notation of L15318]].
We take the mark estimates below from Parts I and II of
the paper. For the last assertion we also use the invariant
density bound of L14133.

## Estimates for one mark

Put $\theta=\log_2 3$, $\gamma=1-\theta/2=\Delta/2$,
$F_b(u)=f(\lfloor 2^bu\rfloor)$, and $M=\|f\|_\infty$.
By `landing_law` (d) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
$f$ and $f^2$ have natural means. For $U$ uniform on any
fixed bounded interval of positive length in $[0,\infty)$,
$$
 \mathbb E F_b(U)\to p,\qquad
 \mathbb E F_b(U)^2\to d(f^2)\qquad (b\to\infty).
$$
Indeed subtract the two initial sums and allow for the two
partial unit intervals.

We use two estimates of
`paper/parts/p02_two_starts/several_tracks.tex`.
For an interval $J\subset[0,\infty)$ of length $2^w$, let
$L(J)$ be the average of $f(\lfloor u\rfloor)$ on $J$.
By `tracks_labels_and_marks` the mark is a bounded function
of the first defect visited, or of the eventual meeting
component if no defect is visited. Thus the single-point
formula for real floors in `tracks_restart_labels` gives,
uniformly for large $w$,
$$
 L(J)=\tfrac12\bigl(L(J/2)+L(3J/2)\bigr)+O_f(w^{-4}).            \tag{5}
$$
On $[0,1)$ with uniform measure, for integer $j\ge4$ and
real $l\ge1$, `tracks_row_shifts` (2) gives
$$
 \|F_{j+l}-P_jF_{j+l}\|_2^2\ll_f\sqrt{(1+l)/j}.                \tag{6}
$$
For uniform $U$ on any fixed dyadic cell $I$ of depth $j_0$,
(6) holds for $j\ge\max(4,j_0)$ with a constant depending
also on $I$. Choose an integer $h\ge0$ with $I\subset[0,2^h)$
and scale $U$ down by $2^h$. Both the height and depth increase
by $h$ in (6). The rescaled cell is a union of whole cells at
depth $j+h$, so their means are unchanged by restriction.
The squared norm increases by at most the factor $2^h/|I|$.

Finally, on $[0,1)$ with uniform measure,
`prop_two_marks_one_argument` in
`paper/parts/p02_two_starts/erased_digits.tex` gives
$$
 \tfrac12\|F_{b+\theta m}-F_b\|_2^2
    = V\bigl(2\Phi(m\sqrt{2\gamma/b})-1\bigr)+o(1),            \tag{7}
$$
where $\Phi$ is the standard normal distribution function.
This is uniform for integers $0\le m\le H\sqrt b$ for each
fixed $H>0$, as real $b\to\infty$. The same holds on a fixed
bounded interval as above. On an initial interval $[0,A)$
with $A>0$ replace $b$ by $b+\log_2 A$. The change in the
argument of $\Phi$ tends uniformly to zero. Subtract initial
integrals and divide by the interval length. Only this scalar
estimate is needed from the argument on erased digits.

## Two restarts on a cell

Take $U$ uniform on $I$ and suppose $0<a<\min(s,t)$.
Set
$$
 \ell=\lfloor j/\Delta\rfloor+\lceil N^{3/4}\rceil .
$$
For $r=i,k$ we have $m_r=2(r-\ell)>0$ eventually. On a
depth $j$ cell $Q\subset I$, $P_jX_r$ is $L(q^r Q)$. Iterate
(5) for $m_r$ steps. With $R_v$ the count of ones in $v$
independent fair bits, the log length in base two after $v$
steps is
$$
 w_v=\Delta r-j-\gamma v+\theta(R_v-v/2).
$$
This walk generates the weights of the successive interval
averages. It does not describe the parities of a point
conditional on belonging to $Q$.

The deterministic part decreases to
$\Delta\ell-j=\Delta N^{3/4}+O(1)$. The probability of
$|R_v-v/2|>N^{2/3}$ at some $v\le m_r=O(N)$ is $o(1)$ by
the binomial tail bound and a union bound. Stop at the first
failure. The total error from such histories is at most $2M$
times their probability. At the other steps $w_v\gg N^{3/4}$
and the errors in (5) sum to $O_f(N^{-2})$ for fixed limiting
ages. These estimates are uniform in $Q$.

The last height is $\Delta\ell+\theta Z_r$, with
$Z_r=R_{m_r}-m_r/2$. First we obtain the average of
$P_jF_{\Delta\ell+\theta Z_r}$ over the auxiliary count.
On the retained histories the height exceeds $j$ by an
amount of order $N^{3/4}$. Since $j\sim\Delta aN$, (6)
bounds the squared norm of the projection error by
$O_{f,I,a}(N^{-1/8})$. The count law is independent of the
cell. Average over all cells in $I$ before applying Jensen's
inequality over histories. Boundedness controls the discarded
histories. We have proved
$$
 P_j X_r=\mathbb E_{Z_r} F_{\Delta\ell+\theta Z_r}
                          +o_{L^2(I)}(1).                     \tag{8}
$$

## The angle

In the product of the averages in (8) use independent draws
$Z,Z'$ with the laws of $Z_i,Z_k$, even when $i=k$. Both
functions inside the product still use the same $U$.
Boundedness makes the errors $o(1)$ in the expected product.
For fixed counts put
$$
 b=\Delta\ell+\theta\min(Z,Z'),\qquad m=|Z-Z'|.
$$
When both centered counts have absolute value at most
$H\sqrt N$, we have $b\sim\Delta aN$ and $m=O_H(\sqrt N)$.
The identity $2xy=x^2+y^2-(x-y)^2$, the marginal limits,
and (7) give uniformly on this range
$$
 \mathbb E_U[F_{b+\theta m}F_b]
    =p^2+2V\bigl(1-\Phi(m/\sqrt{aN})\bigr)+o(1).
$$
Both original projected means tend to $p$. The count variances
are $(i-\ell)/2$ and $(k-\ell)/2$, so the probability outside
the range is $O(H^{-2})$ as $H$ grows. By the central limit
theorem
$$
 \frac{Z-Z'}{\sqrt N}\ \Longrightarrow\
             \sqrt{(s+t-2a)/2}\,G_1
$$
for a standard normal $G_1$. Passing to the limit and removing
the cutoff gives $V$ times
$$
 \Pr\!\left(|G_2|\ge
             \sqrt{\frac{s+t-2a}{2a}}\,|G_1|\right)
      =\frac2\pi\arcsin\sqrt{\frac{2a}{s+t}},
$$
using an independent standard normal $G_2$ and the uniform
angle of the pair. This proves (1) in the interior on $I$.

## Density and endpoints

For a finite mixture of uniform laws on disjoint dyadic cells,
a sufficiently deep observation determines the cell in the
mixture. Since both means have the same limits on every cell,
the interior formula follows by averaging. Such densities
approximate every probability density on $(0,\infty)$ in
$L^1$, by truncation and dyadic step approximation.

To control the projections under this approximation, write
$P_j^\rho$ for the operator under density $\rho$, setting
the mean on cells of zero mass to zero. For $|Y|\le M$
and another density $\sigma$, on each cell $Q$ we have
$$
 \int_Q\rho\,|P_j^\rho Y-P_j^\sigma Y|
  =\left|\int_Q(\rho-\sigma)(Y-P_j^\sigma Y)\right|
  \le 2M\int_Q|\rho-\sigma|.
$$
The equality uses $\int_Q\sigma(Y-P_j^\sigma Y)=0$.
Replacing two projected factors and the integration density
therefore changes the expected product by at most
$5M^2\|\rho-\sigma\|_1$, uniformly in the finite depth and
indices. The marginal moment limits pass directly by
boundedness. This proves (1) in the interior for the stated
law of $U$.

At $a=0$ bound each projected variance from above by the
variance at $\lfloor\Delta uN\rfloor$ with $0<u<\min(s,t)$.
Apply (1) on the diagonal, let $u\downarrow0$, and use
Cauchy-Schwarz. Now take $a\ge s=\min(s,t)$, interchanging
the rows if necessary. Put $j'=\lfloor\Delta uN\rfloor$ with
$0<u<s$. Eventually $j'\le j$. The covariance difference
between depths $j$ and $j'$ is
$$
 \mathbb E[((P_j-P_{j'})X_i)((P_j-P_{j'})X_k)] .
$$
By orthogonality its absolute value is at most
$M\|X_i-P_{j'}X_i\|_2$. The squared norm tends to
$$
 V\left(1-\frac2\pi\arcsin\sqrt{u/s}\right)
$$
by the natural moments and the interior diagonal formula.
Let $u\uparrow s$. This proves (1) also for equal ages and
for $j=\infty$. For any two depths the tower property gives
the same covariance as projecting both to their minimum.

## A band of depths

Integrate (1) against $w(ds)w(dt)$, taking $i=\lceil Ns\rceil$
and $k=\lceil Nt\rceil$. Bounded convergence against the total
variation measures applies also to atoms on the diagonal.
This gives the variance limit and hence (3) by orthogonality.
For $w_*$ the integral of the samples is exactly $D_N$, and
its mean tends to zero by the marginal limits. This gives (2).

For $0<u<\min(s,t)$ the derivative of $K_u(s,t)$ is
$$
 \frac{\sqrt2}{\pi\sqrt u\sqrt{s+t-2u}} .
$$
Integrate up to the smaller age, after which the kernel is
constant. The derivative is integrable even at $s=t$.
Using $\int_0^\infty e^{-zv}z^{-1/2}\,dz=\sqrt{\pi/v}$
for $v>0$ gives
$$
 C_w(a_2)-C_w(a_1)=
 \frac{\sqrt2}{\pi^{3/2}}\int_{a_1}^{a_2}\frac{du}{\sqrt u}
 \int_0^\infty
   \left|\int_{(u,S]} e^{-z(s-u)}\,w(ds)\right|^2\frac{dz}{\sqrt z}.
 \tag{9}
$$
Take the inner measure to be zero for $u\ge S$. With $|w|$
in place of $w$ the entire integral including the prefactor
is at most $|w|((0,S])^2$ since the kernel increases by at
most one. This justifies the exchanges for signed measures.

For fixed $u$ the inner integral in $z$ can vanish only if
the transform vanishes at every $z>0$, by continuity.
Taking derivatives at zero then gives all polynomial moments
of the restricted measure equal to zero. Polynomial density
on the compact interval gives a zero restriction. If the
restriction to $(a_1,S]$ is nonzero, it remains nonzero on
$(u,S]$ for every $u$ sufficiently close to $a_1$ from above,
by continuity of the total variation measure. This proves
the strict assertion in (3). For $w_*$ it gives strict
increase on $[0,2]$.

## The doubling constants

Write $K(x)=K_\infty(x,1)$ for $0<x\le1$ and $K(0)=0$.
By homogeneity and symmetry the kernel integral on $[0,L]^2$
is $L^2\kappa$ with $\kappa=\int_0^1 K(x)\,dx$. Put
$$
 J=\int_1^2\int_0^1 K(s/t)\,ds\,dt .
$$
The signed square in (2) gives $C(2)=\kappa-J$. Indeed
the full square contributes $4\kappa$ before division by
four, and reversing the signs of both cross rectangles costs
$4J$. Substituting $s=tx$ gives
$$
 J=2\int_0^{1/2}K(x)\,dx-\frac{\kappa}{2}
           +\frac12\int_{1/2}^1 K(x)x^{-2}\,dx .
$$
We have $K(1/2)=2\arctan(\sqrt2)/\pi$ and
$K'(x)=\sqrt2/(\pi(1+x)\sqrt{x(1-x)})$.
Integration by parts gives
$$
 \begin{aligned}
 \kappa&=2-\sqrt2,\\
 \int_0^{1/2}K(x)\,dx&=\tfrac32K(1/2)-1/\sqrt2,\\
 \int_{1/2}^1 K(x)x^{-2}\,dx&=-2+3K(1/2)+2\sqrt2/\pi .
 \end{aligned}
$$
For these evaluations take $x=\sin^2 v$ in the derivative
terms and use
$\int_0^v(1+\sin^2 u)^{-1}\,du
 =\arctan(\sqrt2\tan v)/\sqrt2$ for $0\le v<\pi/2$.
Substitution yields the stated $C(2)$.

On $1<u<2$ the weights above $u$ are both $1/2$.
Integrating $(s+t-2u)^{-1/2}$ over $[u,2]^2$ gives
$\tfrac83(\sqrt2-1)(2-u)^{3/2}$. Hence
$$
 C(2)-C(1)=\frac{2(2-\sqrt2)}{3\pi}
                 \int_1^2 (2-u)^{3/2}u^{-1/2}\,du .
$$
With $u=2\cos^2 v$ the integral becomes
$8\int_0^{\pi/4}\sin^4 v\,dv=3\pi/4-2$.

## Resampling and the miss test

For $j=\lfloor\Delta N\rfloor$ the two multipliers in (4)
give independent copies conditional on the cell. For any
square integrable function $Y$ their mean squared difference
is $2\|Y-P_jY\|_2^2$. Apply this first to $B_N$, which equals
$L_N(w)$ for Lebesgue measure on $(0,1]$. By (3) with depths
$j,\infty$ the result tends to zero since there is no weight
after age one. For $D_N$ it tends to $2V(C(2)-C(1))$.
Since $A_N=B_N+2D_N$, the cross term tends to zero by
Cauchy-Schwarz and (4) follows.

For the indicator of never reaching one, both the missed set
and its complement are invariant, since one returns to one.
The complement contains one. By
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|the positive density bound of L14133]],
if there is even one miss then $0<p<1$, giving $V=p(1-p)>0$.
Both specified limits are then positive by (9). With no miss
the indicator vanishes identically. This proves the two
equivalences.
