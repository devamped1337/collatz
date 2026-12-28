---
name: theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/moments
desc: |
  Unfold products on the logarithmic circle. Ordered count
  differences give the constants. A projected recurrence
  carries the estimates to limiting measures.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/moments

***

We continue the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows|two-clock comparison]]
in the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_proof|proof of L15452]].
Here $P_b$ denotes averaging on any translated dyadic grid
of rank $b$ on the unit circle, on measures as well as
functions. For bounded $f_i$ on the stops, continuous $\varphi$,
and each integer $k\ge1$, we show
$$
 b^{-(k-1)/2}\int\varphi\prod_{i=1}^k P_b\lambda_{f_i}\,ds
 \longrightarrow C_k\int\varphi\,d\lambda_{\prod_i f_i},
 \qquad C_k=\frac{k\Gamma(k/2)}{\sqrt\pi\,a^{k-1}} .           \tag{6}
$$
All grid estimates are uniform in the origin.

## The density at one height

Take $\xi$ uniform on $[H,H+L)$ and $n=\lfloor2^\xi\rfloor$.
Use $\xi$ in place of $\log n$ in the angle. The resulting
density weighted by $f(z(n))$ is
$$
 G_H^f(s)=\sum_q f(z(n_q))\mathbf1_{Q(n_q)=q},\qquad
 n_q=\lfloor2^{H+L\{s-\alpha q-H/L\}}\rfloor .                 \tag{7}
$$
Each slice is a translation of a uniform circle parameter.
There are $O(H)$ possible $q$. By partial summation and the
$O(2^{-H})$ change in angle the measures converge weakly to
$\lambda_f$.

First use $G_{H_i}^{f_i}$ in (6) with $H_i=H+O(1)$ and $H$
in place of $b$. Integrate in the first input and put
$d_i=q_i-q_1$, $d_1=0$. The contribution of each difference
tuple before normalization is
$$
 \mathbb E\left[\varphi(\{\xi/L+\alpha Q(n_1)\})
   \prod_i f_i(z(n_i))\,
   \mathbf1_{\{Q(n_i)-Q(n_1)=d_i\ \forall i\}}\right],         \tag{8}
$$
where $\xi$ is uniform on $[H_1,H_1+L)$,
$\xi_i=H_i+L\{(\xi-d_i\rho-H_i)/L\}$, and
$n_i=\lfloor2^{\xi_i}\rfloor$. Every $\xi_i$ is marginally
uniform on its interval. For $R=\max_i|d_i|>M\sqrt H$,
$M\ge1$, (2) bounds the contribution by $O_r((\sqrt H/R)^r)$.
Summing costs $O_r(H^{(k-1)/2}M^{k-1-r})$ for $r>k-1$.
If all functions indicate a single $z$, the second estimate
in (2) saves $1/z$ here and in the trivial central bound. Thus
$$
 \int (G_H^{\mathbf1_{\{z\}}})^k\,ds\ll_k H^{(k-1)/2}/z.       \tag{9}
$$

Let $d_i/\sqrt H\to x_i$ with distinct $x_i$, $x_1=0$.
On each of boundedly many intervals of $\xi$,
$$
 \xi_j-\xi_i=(d_i-d_j)\rho+lL=\theta m-\ell,\qquad
 Am+B\ell=d_i-d_j,\qquad m=(d_i-d_j)/L+O(1)
$$
with integers $l,m,\ell$, by the determinant condition.
Take subsequences of converging piece lengths, discarding
pieces of vanishing probability. On every other piece (3)–(5)
apply in the appropriate orientation. In fact the floors
give a bounded rounding and each input is log-uniform there.

For $x_i<x_j$ they imply $Q(n_i)-d_i\ge Q(n_j)-d_j$ off
probability $o(1)$. Equality gives a common label and the
corresponding date and count differences with the same
exception. On this equality the continuous angles agree
exactly modulo one. Thus agreement at the two extremes
forces agreement throughout, by the finitely many pair
comparisons. Applying (3) to the extremes gives the limit of (8)
$$
 \operatorname{erfc}(a\operatorname{diam}\{0,x_2,\ldots,x_k\})
                \int\varphi\,d\lambda_{\prod_i f_i}.
$$
This also accounts for the location test if the first input
is not an extreme. For $k\ge2$, integrate over the difference
tuples by dominated convergence on rescaled boxes, then use
the tail estimate. The volume of diameter at most $R$ is
$kR^{k-1}$, by splitting according to the minimum. If zero is
the minimum the volume is $R^{k-1}$. Each other choice allows
the minimum in $[-R,0]$ and each remaining variable in a range
of length $R$. Integration against the complementary error
function gives $C_k$. The first moment is weak convergence.

For the second moment also translate the second factor by
$r\alpha$, with integral $0<|r|\le M\sqrt H$. In its $\xi_2$
replace $-d_2$ by $r-d_2$. Along $r/\sqrt H\to v$ apply
(3)–(5) at every $d_2/\sqrt H\to x\ne v$. The desired equality
now requires $E=r$. Its probability tends to zero even when
$v=0$. The tails use the same marginal moments. Thus the
translated integral divided by $\sqrt H$ tends to zero,
uniformly over those $r$ for each fixed $M$.

## Transferring a projection

Fix $b$ large, $H_*=b+b^{4/5}$, and $\|f\|_\infty\le1$.
For $1\le p<\infty$ and every $N>0$, at $H\ge H_*$,
$$
 \left\|P_b\left(G_H^f-\tfrac12(G_{H-1}^f+G_{H-1+\theta}^f)\right)
       \right\|_p\ll_{N,p}(H-b)^{-N}.                           \tag{10}
$$
Ignore the first $R+1$ steps for stopping, $R=\lfloor(H-b)/4\rfloor$,
restoring prefix dates and counts. At the two shifted heights
ignore $R$ steps. A changed record requires $h\le R+O_F(1)$
and hence $\Lambda\ge2^{H-R-O_F(1)}$ by $T^i n\ge n/2^i$.
The landing tail makes this exponentially rare in $H$. Both
densities are $O(H)$, so all fixed finite norms incur
exponentially small errors.

For fixed $q$ and a cell, the inverse in $\xi$ has length
$L2^{-b}$, possibly in two pieces. On the branch of first
parity $e$ write $\xi'=\xi-1+e\theta$ and $v=2^{\xi'}$.
The suffix has $Q'=q-B-Ae$ and the angle conditions coincide.
The suffix test is a bounded function of site and count after
$R$ more steps. For an even input $2j$ integrate with this
test at $j$ on $[j,j+1/2)$. For an odd input $2j+1$ use the
test at $3j+2$ on $[3j+3/2,3j+3)$. The weight is
$dv/(Lv\ln2)$. Replacing weights by their integer values costs
$O(2^{-H})$ in total, including partial endpoint intervals.
The even branch gives half of the full integral. The odd one
gives $3/2$ times a sum over the class $2\bmod 3$.

Write $S=H-b$. The physical length is $O(2^S)$. On every
subinterval with at least $2^{S/2}$ integers,
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes the class with relative-to-length error $O_P(S^{-P})$
for every fixed $P$, since $R$ exceeds a fixed fraction of the
log length. Shorter sums cost $O(2^{S/2})$. Partial summation
gives the odd factor $(3/2)/3=1/2$ at absolute cost
$O_P(2^{-b}(S^{-P}+2^{-S/2}))$. Divide by cell length and
sum over $O(H)$ possible $q$. Since $H\ll S^{5/4}$ this
proves (10).

Iterate the fair walk with increments $-1,\theta-1$ to first
entry below any $H_0\ge H_*$. The expected occupation of each
unit interval is bounded independently of the start. After
first entry, a return after $j$ steps requires displacement at
least $-1$, of exponentially small probability for large $j$
by the mean $-\gamma$. The accumulated norm error is
$O_{p,N}(b^{-N})$ on increasing the exponent in (10).
At fixed starting height we may truncate and pass to the
limit since the probability of no entry decays exponentially
and the row bound grows at most linearly. Letting the starting
height tend to infinity at fixed $b$ gives
$$
 \operatorname{dist}_{L^p}\left(P_b\lambda_f,\,
  \overline{\operatorname{conv}}\{P_bG^f_{H_0+s}:-1\le s\le0\}
                    \right)\ll_{p,N} b^{-N}.                   \tag{11}
$$
For complex weights use $|G_H^f|\le\|f\|_\infty G_H^{\mathbf1}$.
The positive majorants have an atomless weak limit. Continuous
approximation off small boundary strips thus gives convergence
on cells at fixed rank, uniformly in their origins.
In particular, take $H_0=H_*$.
The mixed second moments give
$\|G^f_{H_*+s}-G^f_{H_*}\|_2=o(b^{1/4})$ uniformly there.
The same moment calculation with $|f|$ bounds both projected
and unprojected absolute moments of integer order $k$ by
$O_k(b^{(k-1)/2})$. For a single label, (9) and (11) give
$$
                 \|P_b\lambda_z\|_2\ll b^{1/4}/\sqrt z
                                      +O_N(b^{-N}).              \tag{12}
$$

## Removing the projection from the finite row

For $G=G^f_{H_*}$ one has $\|G-P_bG\|_1=o(1)$. Bound this
norm by twice the average translation cost over
$|\delta|\le2^{-b}$. In (7) use the same $q$ in both terms
and unfold each slice separately. The two arguments are
$\xi,\xi+L\delta$ with wrap at the endpoints, independently
of $q$ after the change of variables. The sum over $q$ has
at most one nonzero term per side at a given $\xi$. It
suffices to bound the probability of different $(Q,z)$.

The seam costs $O(2^{-b})$. Elsewhere each integer displacement
has size $O(2^{H_*-b})$ and conditional probability at most
$O(2^{b-H_*})$ for fixed $\xi$. For each fixed displacement
use L14135 at zero gap on $\lfloor H_*/4\rfloor$ bits. The
failure probability is $O(\sqrt{(1+H_*-b)/H_*})+o(1)$, using
bounded density relative to uniform physical sampling.
Early stops cost $o(1)$ by (2). Sum these unconditional bounds
with the conditional majorant. A fixed-shift estimate by itself
would not control an input-dependent displacement.

Interpolate with the third moment for an $o(b^{1/4})$ error
in second norm. Together with (11) this gives
$\|P_b\lambda_f-G\|_2=o(b^{1/4})$. Interpolation with higher
moments gives $o(b^{(p-1)/(2p)})$ in each fixed $2\le p<\infty$.
Hölder now proves (6), and the shifted second moments transfer
as well, including separate grid origins.

Finally the positive measures $\lambda_z$ translated by
$r\alpha$ are pairwise mutually singular for distinct pairs
$(z,r)$ with $r$ integral. For two such measures $\nu,\nu'$
the integral of $P_b\nu\,P_b\nu'$ is $o(\sqrt b)$ by (6)
or the shifted bound. The cells carrying $\nu$ have total
length $O_z(b^{-1/2})$ by
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
on the bounded logarithmic charts at $z$. Cauchy–Schwarz on
those cells gives $\int\min(P_b\nu,P_b\nu')\,ds=o(1)$, which
bounds the mass of any common positive submeasure.
