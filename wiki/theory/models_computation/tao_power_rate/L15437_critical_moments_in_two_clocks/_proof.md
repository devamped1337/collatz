---
name: theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof
desc: |
  Scale each bit weight by its cost to obtain the exponential
  rate. A scalar recursion gives the lower bound at equality
  and the correction for rapidly approximable sources.
tags: []
sources: []
created: 2026-12-26T08:11:26Z
updated: 2026-12-26T08:11:26Z
---

# theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof

***

For [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_index|L15437]]. The [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leaf_records|marked estimate]]
supplies first norm convergence. The
[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leading_term|band comparison]] supplies the upper bound
when the stronger overlap estimate is unavailable.

## 1. Rates away from and at criticality

The contribution of $w$ to the row is

$$
 a(w)\mathbf1_{[w]}(y)g(T_w y),\quad
 a(w)=q^{H-d}(3p)^d,\quad [w]=Y(w)+3^d\mathbb Z_3,\quad
 T_w y=2^H(y-Y(w))/3^d .
$$

This follows by composition. On that ball $T_w$ takes normalized
Haar measure to Haar probability. In particular $Z_k(p,\cdot)$
contracts $L^1$. Its integral is the mean of $g$ times the
probability of hitting cost $k$ with bits of bias $p$. For
$k\ge0$ that probability is one if $a=0$ and
$(1-(-p)^{k+1})/(1+p)$ if $a=1$ by the two-step recursion.

Take $g\ge0$ of positive mean. The integral gives a positive
lower bound for the norm. The separate powers give

$$
 M_k\ge q^r M_{k-1}+3^{r-1}p^r M_{k-1-a}\qquad(k\ge1).
$$

The positive initial values at zero and one imply
$M_k\gg\rho^k$ by induction.

For the reverse rate put $\omega=\max(1,\rho)$ and divide the
row by $\omega^{k/r}$. Its original bit probabilities $q,p$
become $u=q/\omega^{1/r}$ and $v=p/\omega^{(1+a)/r}$.
Then $u+v\le1$, $u^r+3^{r-1}v^r\le1$. Bound the source by its
supremum. Split by length $H$ and by the counts in successive
groups of $h$ bits, with a possible shorter end. Within each
group of count $j$ the weights have sum at most one and sum
of $r$th powers at most $3^{-(r-1)j}$ by the two inequalities.

Encode zero as $E$ and one as $EO$ in inverse order. These
ordinary strings have no adjacent $O$ letters, at most $h$
of them per group, and total length $H+d$ between $k/2$
and $2k$. By
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
the counting norm for a specified list is at most
$\exp(o_h(k))3^{-d(1-1/r)}$. Passage to Haar density cancels
the power of three. Sum the norms over at most
$(k+1)(h+1)^{\lceil k/h\rceil}$ lists. At fixed $h$ let $k$
tend to infinity and then let $h$ increase. This proves the
first limit in (1).

For any $r>1$,

$$
 \|Z_k(p,g)\|_r\le\|Z_k(p,g)\|_\infty
       \le\|g\|_\infty 3^{k/r}\|Z_k(p,1)\|_r
$$

by depth-$k$ constancy of the full row. From its equation
$\rho^{1/r}$ tends to $\max(q,(3p)^{1/(1+a)})$ as
$r\to\infty$. Indeed at least one of the two summands lies
between $1/2$ and one. Taking the two limits gives (1).

If $B_r<1$, $f\in L^r$ by [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|L15435]].
The full row uses a prefix-free collection of words, including
only exact hits. Its integral against a nonnegative test $h$
is bounded by $\int f\sup_j P_j h\,du$. Indeed the test on
each word uses the mean over the entire corresponding ball.
This is bounded by the trit maximal function at every actual
continuation. Thus the full row has norm at most $r\|f\|_r$
by Hölder and the martingale maximal inequality. This proves
boundedness by domination. When $B_r>1$ we have $\rho>1$,
and equality is handled below.

## 2. Positive cross terms and the lower bound

Now $B_r=1$. Write $A_k,B_k$ for the two summands in the
row recursion, or for

$$
  qW_k(2y),\qquad
  3p\,\mathbf1_{y\equiv2\bmod3}W_{k-1}((2y-1)/3)
$$

in the projection case. These sum to $W_k$ by stopping on
the $k$th one, with zero using no trits of the budget.
Let $D_k=\Phi(A_k,B_k)$ and $C_k=\int D_k\,du$ for $k\ge1$.
Changes of variable give

$$
 \begin{aligned}
  \theta(M_k-M_{k-1})&=C_k &&\text{for projections},\\
  M_k&=(1-\theta)M_{k-1}+\theta M_{k-1-a}+C_k
                                      &&\text{for rows}.
 \end{aligned}                                                     \tag{6}
$$

With $U_j=1$ for $a=0$ and
$U_j=(1-(-\theta)^{j+1})/(1+\theta)$ for $a=1$,
the row solution is

$$
                 M_k=U_k M_0+\sum_{j=1}^k U_{k-j} C_j .            \tag{7}
$$

The branches converge in measure to $mA,mB$ by the strict
test at any smaller exponent and the marked estimate. For
bounded sources first approximate by $P_b g$ and use the first
norm contraction. If $g\ge0$ and $m>0$, or for projections,
$D_k\ge0$ and $\liminf C_k\ge m^r C$ by Fatou on a subsequence
attaining the lower limit and a further almost everywhere
convergent subsequence. Thus

$$
                     \liminf M_k/k\ge m^r C/\lambda
$$

by (6), (7) and convergence of $U_j$. This proves the infinite
case and unboundedness at equality since $C>0$.
By [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_index|L15436]] finite $C$ is equivalent to weak
$L^r$ for $f$.

## 3. The correction in the expanding range

Assume $\theta>\log_3 2$. For $v,w$ of either sign,

$$
        |\Phi(v,w)|\ll_r \min(|v|,|w|)(|v|+|w|)^{r-1}.             \tag{8}
$$

Apply the mean-value theorem after assuming $|v|\ge|w|$
and absorb $|w|^r$. The same right side works with either
input clipped toward zero. The projections and full rows
come from prefix-free collections with Haar remainders.
Thus the minimum of the absolute branch values has a uniformly
bounded moment above $r$ by L15436, also for bounded $g$ by
domination. Their sum in absolute value has every smaller
moment uniformly bounded by Section 1 and projection.
Hölder gives a uniform $L^{1+\epsilon}$ bound for the right
side of (8) for some $\epsilon>0$, also on the limiting branches.

For the projections and the indicated rapidly approximable
sources the individual branches converge in first norm faster
than every inverse power by L15435 and the marked estimate.
Clip at height $T\ge1$ in absolute value. The change to each
cross term costs $O(T^{-c})$ in first norm for some $c>0$
by (8), Hölder and the first moments. On the clipped square
$\Phi$ has Lipschitz constant $O_r(T^{r-1})$. Taking $T$ a
sufficiently high power of $k$ and using a still higher power
in the first norm estimate gives, for every $D>0$,

$$
          \|D_k-|m|^r\Phi(A,B)\|_1\ll_D (1+k)^{-D}.               \tag{9}
$$

This estimate is uniform at each large $k$ also for varying
sources of bounded supremum and trit depth at most
$(k-2)^{1-\delta}$ for fixed $0<\delta<1$.

Write $c_*=|m|^r C$. Summation of (6) for the projections
gives (3) with

$$
       D_0=1+\frac1\theta\sum_{j\ge1}(C_j-C).
$$

In the row case $\sum_{j\ge0}(U_j-1/\lambda)=a\theta/\lambda^2$.
Use (7) to get

$$
        D_0=\frac{M_0+\sum_{j\ge1}(C_j-c_*)}{\lambda}
                                +\frac{a\theta c_*}{\lambda^2}.
$$

The tails of the convergent series save every power. The
convolution of the rapidly decreasing errors with the
exponentially decreasing correction in $U$ does too, by
splitting at $k/2$. This proves (3), including for mean zero.
