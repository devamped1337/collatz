---
name: theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_proof
desc: |
  Average each fixed endpoint with binomial weights.
  Use the first input trit to control the accumulated
  error at a fixed phase, then truncate the dates.
tags: []
sources: []
created: 2026-12-26T23:07:29Z
updated: 2026-12-26T23:07:29Z
---

# theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_proof

***

Use the notation and equation numbers of [[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|L15647]].

## The integer formula

At an odd endpoint $y$ the jump interval is
$2^n3^{-j}[y,y+1/3)$. Substitution of $m=n-k$ gives the test.
If $m\le0$ its only contribution has $m=j=0$ and $y=1$,
since the endpoint of a word with an odd departure is a unit
modulo three. The additional input is $2^n$. All inputs in (3)
are at most $2^n$.

## The lower bound and the moving phase

Write $R_{n,j}(y)=2^{-n}3^j\#\{x:T^nx=y,\ J_n(x)=j\}$.
For an odd $y$ put
$$
       V_y(s)=\sum_k2^{-k-s}[y\le2^{k+s}<y+1/3].
$$
The contribution to $L_n$ from this one endpoint is
$$
                   \sum_j R_{n,j}(y)V_y(s+j\theta).
$$
By (5) of [[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646]], for this fixed endpoint one
may replace $R_{n,j}(y)$ by $R(y)b_n(j)$ at a cost $o_y(1)$
uniform in $s$. Here $R$ is the odd-site limit in that claim
and $b_n(j)=2^{-n}\binom nj$. For every Riemann integrable
periodic $V$,
$$
       \sum_j b_n(j)V(s+j\theta)\longrightarrow\int_0^1 V
                                      \quad\text{uniformly in }s .
$$
This holds on nonconstant Fourier characters by
$|(1+e^{2\pi i h\theta})/2|<1$ for $h\ne0$, and then by
trigonometric approximation and continuous upper and lower
bounds on intervals. Hence each fixed odd $y$ contributes in the
limit $R(y)/(y(3y+1)\ln2)$. These terms sum to $\lambda$
by (4)–(5) of the same claim. Positivity gives
$\liminf_n\inf_s L_n(s)\ge\lambda$, and integration gives
$\int L_n\to\lambda$ by (4) there. These facts imply both
claims without time averaging. Indeed the negative part of
$L_n-\lambda$ tends uniformly to zero, so the integral of its
positive part also tends to zero. The infimum lies below the
mean. Together with the uniform Cesàro bound proved below,
the lower bound gives the asserted lower limit at every
fixed phase.

On escape [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]] gives
$\sum_n1/T^nx<\infty$. Each odd departure multiplies
$Z_n$ by $1+1/(3T^nx)$, hence $Q(x)<\infty$.
If $x$ escapes then $T^n x$ eventually leaves every prescribed
finite set. At dates when it is odd choose the phase
$s=\{\log_2 Z_n(x)\}$. In addition to the terms from a fixed
finite set this contributes $1/Z_n(x)\ge 1/Q(x)$. The length
of the phase interval available is
$\log_2(1+1/(3T^n x))\gg_x (2/3)^n$ by
$T^nx+1\le(3/2)^n(x+1)$. Thus taking the first mesh point on
the right still gives at least $2^{-2^{-n}}/Q(x)$ for large
$n$. Finally $T^M x=3^{J_M}2^{-M}Z_M(x)\ge1$ implies
$J_M\ge(M-\log_2 Q(x))/\theta$. Enlarge the finite set
after taking the lower limit. This proves (2).

## Uniform averages over dates

For $\chi(y)=3[y\equiv2\bmod3]-1$ set
$$
 E_n(s)=\tfrac12\sum_{y\ge1}\chi(y)W_n(y;s+\theta),\qquad
 (\mathcal P V)(s)=\tfrac12\{V(s)+V(s+\theta)\}.
$$
Splitting the inputs into evens and odds gives exactly
$$
        L_{n+1}=\mathcal P L_n+E_n.                            \tag{4}
$$
Indeed the even inputs double the height at date $n$ of their
images, and the odd ones give $2/3$ times the height, using
precisely the images in class two. These sums converge uniformly
for each fixed $n$ as shown below.

Write $E_{n,\ell}$ for the part with $2^\ell\le y<2^{\ell+1}$.
Then for every $A>0$
$$
          \sup_s\sum_{n\ge0}|E_{n,\ell}(s)|
                       \ll_A(\ell+1)^{-A}.                    \tag{5}
$$
For $n\ge\ell$ group by $(T^\ell y,J_\ell(y))$. Within
each group $W_n(y;s+\theta)$ is common, with sum over $n$
at most $2^{1-\ell}$. By [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at modulus three with interval length $2^\ell$ and time $\ell$ the sum of
the absolute group sums of $\chi$ is
$O_A(2^\ell(\ell+1)^{-A})$.

For $n<\ell$, the interval $[Z_n(y),Z_{n+1}(y))$ lies between
$2^\ell$ and $3\cdot2^\ell$. Indeed the increment at an odd
step $i$ is $2^i3^{-J_i(y)-1}$, and there are at most $n+1$
steps. Thus there are at most two possible boundaries at any
phase. Given the boundary and $J_n$, the odd endpoint is unique
if any exists, by the interval of width $1/3$. A fixed positive
endpoint has at most $2\cdot3^{\lfloor n/2\rfloor}$ ancestors
at depth $n$. In two inverse steps there are at most three
choices since a node with two parents is $2\bmod3$ and its
even parent is $1\bmod3$. Hence
$$
          |E_{n,\ell}(s)|\ll (1+n)2^{-\ell}3^{n/2}
$$
with the same bound for absolute summation on the block.
Summing the geometric bound in $n<\ell$ gives exponential
decay in $\ell$ since $\sqrt3<2$. This proves (5) and justifies (4). At any
fixed date $L_n$ and $E_n$ are uniform limits of bounded Riemann integrable
functions of phase.

It remains to justify averaging (4) with the absolute value.
Replace $E_n$ by its finite part from $y<2^\ell$, retaining
$L_0$ unchanged. By (5) the remainder $U_n$ satisfies
$\sup_s\sum_n|U_n(s)|=O_A((1+\ell)^{-A})$. The propagated
remainder has Cesàro mean of absolute value uniformly within
that bound, since
$$
 \frac1M\sum_{n<M}\sum_{i<n}\mathcal P^i |U_{n-1-i}|(s)
 \le \frac1M\sum_{i<M}\mathcal P^i\left(\sum_{r\ge0}|U_r|\right)(s).
$$

For the finite part also remove forcing dates $r\ge R$.
The corresponding sum of absolute values is bounded by a fixed
finite sum of translates of
$$
 \sum_{r\ge R}W_r(y;s)
   =\sum_{k\in\mathbb Z}2^{-k-s}
                   [Z_R(y)\le2^{k+s}<Q(y)] .
$$
For fixed $R,y$ this is Riemann integrable, also at $Q=\infty$
by a geometric tail. Its integral tends to zero with $R$.
Thus the preceding bound and the uniform convergence of
$\mathcal P^i$ on each such function to its mean, followed by
$R\to\infty$, justify the date truncation for each fixed $\ell$.
A fixed finite forcing, together with $L_0$, gives a uniform
limit constant by (4). That constant tends to $\lambda$ when
the cutoffs are removed, by integrating over phase and using the
known limit of the phase averages. This proves (1).
