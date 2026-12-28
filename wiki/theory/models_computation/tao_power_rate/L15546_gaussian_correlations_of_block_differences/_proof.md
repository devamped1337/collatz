---
name: theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/_proof
desc: |
  The norms of forward differences determine all derivatives
  on the diagonal of a limiting kernel. A Taylor bound then
  determines the kernel everywhere. Summation and a binary
  prefix give the test at a fixed start.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/_index|L15546]].
The fixed orders and the estimate for one class come from
[[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/_index|L15545]]. We work first with
the real span of the differences of labels.

## 1. The limits of the squared norms

With $\Delta$ the forward difference in the degree, set
$$
     u_k(H)=\|\Delta^k A_0(H)\|_*^2\qquad(k\ge1).
$$
The polynomial of this combination is $(z-1)^k$. Hence by
L15545 (2) and right invariance from
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (b)]],
$$
       u_k(H)\sim C_k t^{1/2-k},\qquad
       \|\Delta^k A_i(H)\|_*^2=u_k(3^i H).                     \tag{7}
$$
For the identity, compose every label at length $3^i H$
on the right by $x\mapsto3^i x$. This raises every degree by
$i$ while keeping the same intercept list.

For each integer $k\ge0$ define a step function on $[0,\infty)$,
$$
  V_{k,H}(u)=\frac{t^{1/4+k/2}}{\sqrt{C_1}}\,
                  \Delta^{k+1}A_{\lfloor u\sqrt t\rfloor}(H).
$$
On any compact interval, $\ln(3^{\lfloor u\sqrt t\rfloor}H)/t$
tends uniformly to one. Thus (7) gives uniform convergence
of the squared norms to
$$
       m_{2k}=\frac{C_{k+1}}{C_1}=(2\kappa)^k(2k-1)!!,
                    \qquad m_0=1 .                             \tag{8}
$$
The equivalents in (7) need no uniformity in $k$. For fixed
$k$ all their arguments are at least $H$.

## 2. Identifying the limiting kernel

Interpolate each $V_{k,H}$ linearly at the mesh points
$i/\sqrt t$ and denote the interpolant by $I_{k,H}$. Its
derivative on each open mesh interval is $V_{k+1,H}$. By (8)
that derivative is bounded uniformly on compact sets. The
interpolant and step function are within $O_k(t^{-1/2})$
in norm on each fixed compact interval.

Consider all the real functions
$$
     \langle I_{k,H}(u), I_{l,H}(v)\rangle_*,\qquad k,l\ge0.
$$
Each family with $k,l$ fixed is uniformly bounded and Lipschitz
on each compact square. From any sequence of lengths tending
to infinity extract a subsequence giving uniform limits
$R_{k,l}$ simultaneously on compact squares. For example, take
a diagonal subsequence at rational arguments for every pair of
orders and use finite nets and the Lipschitz bounds.

The integral of the derivative in the first argument uses
$V_{k+1,H}$ in place of $I_{k,H}$. Replacing this step function
by $I_{k+1,H}$ costs $o(1)$ uniformly on compact intervals,
by (8) at order $k+2$. Passing to the limit in the integral
and doing the same for the second argument gives
$$
    \partial_u R_{k,l}=R_{k+1,l},\qquad
    \partial_v R_{k,l}=R_{k,l+1}.
$$
These identities use right derivatives at zero. In particular
every kernel has continuous derivatives of every order.

On the diagonal write $r_{k,l}(u)=R_{k,l}(u,u)$. We have
$r_{k,k}=m_{2k}$ and $r_{l,k}=r_{k,l}$. Differentiating $r_{k,k}$
gives $2r_{k,k+1}=0$. For a gap $l-k\ge2$ differentiate the
constant $r_{k,l-1}$, inducting on the gap. This gives
$r_{k,l}=-r_{k+1,l-1}$, also constant. Thus for the derivatives
in $v$ of $R_{0,0}(u,v)$ at $v=u$, all odd orders vanish and
order $2k$ gives $(-1)^k m_{2k}$.

By Cauchy–Schwarz, $|R_{0,n}(u,v)|\le\sqrt{m_{2n}}$. Taylor's
remainder after order $n-1$ on $[0,B]^2$ is bounded by
$\sqrt{m_{2n}} B^n/n!$. The ratio of successive bounds is
$B\sqrt{2\kappa(2n+1)}/(n+1)$, which tends to zero. Consequently
$$
  R_{0,0}(u,v)=\sum_{k\ge0}
        \frac{(-1)^k (2\kappa)^k(2k-1)!!}{(2k)!}(v-u)^{2k}
             =e^{-\kappa(u-v)^2}.
$$
Every subsequence gives this same further limit. Returning to
the step functions proves (1) uniformly on each compact square.

## 3. Summing the correlations

For $i\le j$, sum the inner products of $D_a,D_b$ for
$i\le a,b<j$. Dividing by $\sqrt t$ gives the left side of (2).
By (1) each summand after division is
$$
          \frac{C_1}t\left(e^{-\kappa(a-b)^2/t}+o(1)\right)
$$
uniformly for $j\le B\sqrt t$. There are at most $B^2 t$
terms. The resulting Riemann sum on a square of side
$(j-i)/\sqrt t$ differs from the integral by $o(1)$ uniformly,
by uniform continuity. This proves (2).

For the first case of (3) use right invariance to replace
$i,j,H$ by $0,d,3^i H$. The new logarithm $t'=t+i\ln 3$
satisfies $t'\sim t$. All $d^2$ products in the sum are
$(C_1+o(1))/\sqrt{t'}$ uniformly. This yields the relative
estimate even for $d=1$.

For the second case, replacing $A_i(H)$ by $E(i,0)$ costs
$O((t+i)^{1/4})$ in norm by the triangle inequality and the
translation bound of
[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_index|L14665 (b)]].
The same holds at $j$. The first labels have squared distance
$L(d,0)/L=(d+O(1))/L$, by
[[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_index|L14683 (d)]],
using [[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_proof|its proof, (3)]]
at integral intercept zero. The combined cost is $o(\sqrt d)$
since $j=o(t)$ and $d/\sqrt t\to\infty$. This proves (3).

## 4. Two prescribed residues

For $0\le r<q$ the binary prefix identity is
$$
          T^h(qy+r)=3^{j_r}y+v_r,\qquad 0\le v_r<3^{j_r}.
$$
The first $h$ parities agree with those of $r$ and each odd
departure contributes a factor of three to the slope after
the $h$ divisions by two. Taking $y=-1$ proves the upper
bound since $T$ preserves the negative integers.

As $j_r\le h\le\sqrt t$, (1) of L15545 gives
$\|R(j_r,v_r,H)-A_{j_r}(H)\|_*\ll_B t^{-B}$ for every $B>0$
uniformly in $r$. Equation (2) bounds the norm of the difference
of two such blocks by $O(t^{1/4})$. The triangle inequality
therefore gives (4) after squaring.

A visitor to one follows the alternating cycle $1,2$ after a
fixed date. Hence $J_h(m)-J_h(1)=O_m(1)$ and (4) tends to
zero. A miss never visits two either. Each odd site $z$ then
has $3+1/z\le10/3$. Multiplying the step ratios gives
$$
            3\le T^h m\le m\,2^{-h}(10/3)^{J_h(m)} .
$$
This implies $\liminf_h J_h(m)/h\ge1/\log_2(10/3)>1/2$.
Since $J_h(1)/h\to1/2$ and $h/\sqrt t\to1$, continuity and
strict increase of $G$ on $[0,\infty)$ imply (5). The increase
follows from positivity of its integrand.

For the mark interpretation use L15545 under its stated
Subspace Theorem hypothesis. Fix $H$ first, so that $h,q$ and
the list of labels are fixed when $X$ grows. All sufficiently
large $x$ avoid the finite defect set on every prefix of length
$h$ used here, since $T(z)\ge z/2$ on positive inputs. Apply
the prefix identity inside $W_{r,s,H}$ to obtain the row
difference of (4), up to finitely many $x$. The limiting
second moment is exactly (6).

Finally the indicator of visiting five is invariant away from
five and has positive natural variance. Indeed
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives positive natural densities for visits to five and to
sixteen. The sets are disjoint since both sites go to eight
and then follow $4,2,1,2,\ldots$. This verifies the example
without assuming the existence of a miss.
