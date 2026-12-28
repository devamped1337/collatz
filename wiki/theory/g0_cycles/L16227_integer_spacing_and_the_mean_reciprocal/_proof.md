---
name: theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/_proof
desc: |
  Average a weighted count of windows with fixed
  carries, paying for the final level by its width.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/_proof

[[theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/_index|..]]

***

## The missing part of the reciprocal

Write $\log_2(x_i/m)=h_i+w_i$ with integer $h_i\ge0$
and $0\le w_i<1$. Set $\theta=\log_2 3$, $\beta=\theta-1$.
For the arrival at position $i$,
$$
 \epsilon_{i-1}=\log_2(1+1/(3x_{i-1}))\in(0,1/m),\quad
 w_{i-1}+\theta+\epsilon_{i-1}=a_i+w_i.
$$
The integer $a_i$ is one or two for large $m$.
The gap $e_{i-1}=\nu_2(3x_{i-1}+1)$ equals
$h_{i-1}+a_i-h_i$. Thus $0\le h_i\le h_{i-1}+a_i-1$.
If $a_i=1$ then $w_i\ge\beta>1/2$, so $a_{i+1}=2$
when it exists. If $a_i=2$ then $w_i<\beta+1/m$.

Take $r=\lceil\log_3 m\rceil$. In any $r$ steps the
phases differ on the circle from the rotation by $\theta$
by at most $r/m=o(1)$. They are uniformly distributed
in the limit, uniformly in the initial phase. Indeed
each fixed nonconstant Fourier mode has bounded partial
sums on the rotation by the geometric series and irrationality
of $\theta$. Approximate continuous functions by trigonometric
polynomials and bound intervals from both sides by continuous
functions. A fixed fine mesh gives uniformity over intervals.
In particular, the fraction of twos tends to $\beta$.
Partitioning the segment into $r$-blocks with a negligible
tail gives
$$
 \frac1n\sum_i 2^{-w_i}\longrightarrow\int_0^1 2^{-w}\,dw
                   =1/(2\ln2).
$$
It remains to get mean loss $D_i=2^{-w_i}(1-2^{-h_i})$
at least $1/10-o(1)$.

## A window starting at level zero

Renumber from zero. Record which of $r$ equal intervals
contains $w_0$ and the $r$ carries $a_i$. There are
$\exp(o(r))$ possible records. Indeed the cumulative
carry is the floor of $w_0+i\theta+\sum_{j<i}\epsilon_j$.
Within one initial interval the floor can vary only when
the rotation of its left endpoint is within $1/r+r/m$
of zero, at $o(r)$ times, with at most two choices each.
For a fixed record the phases at each time differ by
$o(1)$ in ordinary distance since the floors agree.

A height path for this record fixes all gaps. Distinct
endpoints with the same gaps differ by a multiple of $3^r$
by subtracting the two iterates and cancelling powers of two.
Level $h$ has width $2^h m\le2^h 3^r$ and the upper end
is open. Thus there are at most $2^h$ windows per path.

Put $u=3/4$ and let $q_i$ be the supremum of $u^{6\cdot2^{-w_i}}$
over the windows of this record. An arrival at height $h$
has weight
$$
        Q_i(h)=1,\ q_i,\ q_i^{3/2}
        \quad\text{for }h=0,\ h=1,\ h\ge2,\text{ respectively}.
$$
This majorizes $u^{12D_i}$. Put $\Psi_i(0)=1$ and
$\Psi_i(h)=t_i2^{h-1}$ for $h\ge1$, with $t_i=8/5$
if the next carry is one and $7/5$ otherwise, including
$t_r=7/5$. We claim
$$
 \sum_{h=0}^{b+a_i-1}Q_i(h)\Psi_i(h)
 \le\Psi_{i-1}(b)
 \begin{cases}
 1 & (a_i=1),\\
 1+8q_i/5 & (a_i=2).
 \end{cases}
$$
For $b=0$ this is immediate. For $b\ge1$ the left side is
$$
            1+t_i q_i+(2^{b+a_i-1}-2)t_i q_i^{3/2}.
$$
After division by $\Psi_{i-1}(b)$ it is affine in $2^{1-b}$.
For $a_i=1$ use $t_i=7/5$, $t_{i-1}=8/5$, and $q_i\le u^3$.
The two endpoint tests follow from $1+7u^3/5<8/5$
and $14u^{9/2}<8$. For $a_i=2$ use $t_i\le8/5$,
$t_{i-1}=7/5$, and $q_i\le u^4+o(1)$. It suffices that
$$
             16u^6<2(1+8u^4/5),\qquad 32u^6<7,
$$
since $q^{3/2}/(1+8q/5)$ is increasing. Both are strict.

Iterating from height zero and using $2^h\le10\Psi_r(h)/7$
bounds the weighted count by $(10/7)\prod_{a_i=2}(1+8q_i/5)$.
On $[0,\beta]$ the function $u^{6\cdot2^{-w}}$ is convex:
the sign of its second derivative is that of
$6\cdot2^{-w}\ln(4/3)-1$, positive since $\ln(4/3)>1/4$.
On arrivals with carry two the mean of $q_i$ is therefore
at most $(u^4+u^6)/2+o(1)$ by the chord bound and uniform
distribution. The suprema cost $o(1)$ by the within-record
phase bound. The arithmetic mean of the factors is at most
$1+4(u^4+u^6)/5+o(1)=1429/1024+o(1)<7/5$.

## Summing the losses

If $\sum_{i=1}^r D_i<r/10$, the product of the arrival
weights exceeds $u^{6r/5}$. Using the geometric mean bound
and $\beta<3/5$, the number of these windows over all records
is at most
$$
       \exp(o(r))\left[(4/3)^{6/5}(7/5)^{3/5}\right]^r.
$$
The base is below $\sqrt3$ since $4^{12}7^6<3^{17}5^6$.
Thus their number is $o(n/r)$ by $r\le(2+o(1))\log_3 n$.

Partition from the left. At positive height take just
the current site, whose loss is at least $1/4$. At zero
take that site and the next $r$, stopping if they do not
fit. Outside $o(n)$ sites in the exceptional windows and
the tail, the loss averages at least $r/(10(r+1))$.
This proves the segment bound.

On least cycles $m\to\infty$, since a bounded site can
occur in at most one least cycle per value. Multiplying the
odd transition equations gives
$2^{l/n}=3\exp(n^{-1}\sum_i\ln(1+1/(3x_i)))$. Expanding
uniformly gives $m/X=n^{-1}\sum_i m/x_i+O(1/m)$,
as claimed.
