---
name: theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_proof
desc: |
  Follow each vertex to the ray. Before the dyadic denominator
  clears, the reflected first visit and that denominator
  identify the vertex. On the remaining paths a product over
  odd departures controls the ratio to height.
tags: []
sources: []
created: 2026-12-26T11:38:12Z
updated: 2026-12-26T11:38:12Z
---

# theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_index|the assertions about the lift]]
assuming the finite limit $H_*$ of
[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|L15547]].
Write $x_n=(-1,y_n)$ as on the card.

## 1. Height and agreement

On the ray $g=1$ and $Sx_n=x_{n+1}$. At an inverse image
of $x=(b,z)$ under a gap $g$, the first coordinate $b'$ has
$3b'+1=2^g b$ with $b$ odd. Thus the gap is exactly $g$ and
$S$ returns to $x$. Every vertex has a deterministic forward
path eventually following the ray.

At $x_n$ the definitions give
$$
 H(x_n)=\lim_{j\to\infty}B^{-j}R(y_{n+j})=B^n H_*,
 \qquad L(x_n)=\tfrac13\sum_{j\ge0}B^{-j}=1 .
$$
The limit and sum at any vertex differ from their ray versions
by the finite initial path. In particular both are finite and
positive. With $r_g=3/2^g$ the definitions give
$$
 H(Sx)=r_g H(x),\qquad L(Sx)=r_g(L(x)-1/3)
 \quad\text{for }g=g(x).
$$
These rules agree for any two descriptions of the same vertex,
since after its first meeting with the ray the remaining
forward steps are prescribed.

For $a=C/H_*>0$ the lift $u=aH-L$ equals $y_n$ on $x_n$.
It obeys the forward affine rule on the card, hence it follows
the same $P_g$ as the second coordinate in reverse. Every such
value belongs to $\mathcal D_C$ of L15547, where inverse steps
preserve positive dyadic values. The trit coordinate is its
image in $\mathbb Z_3$. Two dyadic rationals with the same
image are equal, since clearing denominators makes their
difference an integer divisible by every power of three.
Thus agreement at a single vertex gives $(a'-a)H(x)=0$,
forcing $a'=a$.

## 2. The nonintegral part

Reverse $r\le n$ gaps of total duration $h$ from $x_n$.
Put $t=h-r$. By the reflected path calculation in
[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_proof|L15547, section 3]],
the first coordinate is $-v$ for a $v\in V_t$ with
$r(v)\le r$. The two coordinates start a distance $CB^n$
apart as rationals. The inverse composition multiplies this
difference and the height by $2^h/3^r$. Therefore
$$
 u(x)=C2^t B^{n-r}-v,\qquad H(x)=H_*2^t B^{n-r}.               \tag{5}
$$
Since $C$ is odd, this value of $u$ is integral exactly for
$h\ge n$. In particular after $n$ gaps it is a positive
integer $C2^t-v$. Every further admitted inverse gap takes a
positive integer to a positive odd integer. Thus all
nonintegral vertices occur in (5) with $h<n$.

Set $k=n-h$. Then $2^t B^{n-r}=3^t B^k$, giving (1) with
reduced denominator $2^k$. Conversely, take $t,v,k$ as in
(1) and start at $x_n$ with $n=r(v)+t+k$. Negate the
first-visit path from $v$ to one and reverse its gaps.
They are admitted at $y_n$ because $y_n\equiv-1\bmod3^n$.
Their total duration is $r(v)+t$. Formula (5) gives the
desired pair. Its first coordinate determines $v$, hence
$t$ by first arrival. Its second coordinate fixes the dyadic
rational, hence $k$. Thus extra loops used for padding give
no extra vertex.

## 3. Counts and powers

An integer stays integral under doubling. A value in (1)
stays nonintegral exactly for $0\le e<k$ doublings. This gives
the exact formula for $M(Y)$. There are
$O_{H_*}((1+\ln Y)^3)$ eligible triples $(t,k,e)$ for large
$Y$. For any $\epsilon>0$, the upper bound in L15547 (2)
gives $\#V_t\ll_\epsilon 3^{(\tau+\epsilon)t}$ for every
$t\ge0$. Since $3^t\le Y/H_*$, it follows that
$\limsup_{Y\to\infty}\ln M(Y)/\ln Y\le\tau$.

For all sufficiently large $Y$, take
$$
 e=0,\qquad k=1,\qquad
 t=\left\lfloor\log_3\frac{Y}{BH_*}\right\rfloor .
$$
Every $v\in V_t^\times$ gives $u\in\mathbb Z+1/2$ and
$z\equiv-v\bmod3$. Thus $J(Y)\ge\#V_t^\times=Y^{\tau+o(1)}$
by L15547 (2). The inclusions in (2) prove all three exponents.
Since $\tau<1$, they give $N(Y)=o(Y\ln\ln Y/\sqrt{\ln Y})$.

For $0<s<\tau$, the vertices counted by $J(Y)$ alone
contribute at least $J(Y)/(2Y)^s$ to (3), which tends to
infinity. For $s>\tau$, take $0<\epsilon<s-\tau$.
On $2^j<H\le2^{j+1}$ the contribution for large $j$ is
$O(2^{j(\tau+\epsilon-s)})$ by (2). The bounded initial
range contains only finitely many nonzero terms by the
formula for $M$. Summing proves convergence.

## 4. The cycle condition

By (5) and $v\le2^t$ we have $u/H\ge(C-1)/H_*$
through the first $n$ inverse gaps from $x_n$. The values
reached after exactly $n$ gaps as $n$ varies are precisely
the integers $y=C2^t-v$ on the right of (4). Indeed one
can take $n=r(v)$.

A further admitted gap from an integer target $y$ gives a
positive odd predecessor $w=(2^g y-1)/3$. One odd shortcut
and $g-1$ halvings carry $w$ to $y$. If $y$ is even, the
segment stops there before the next odd return. Successive
inverse gaps therefore trace actual shortcut paths up to
$y$. The binary coordinate is still updated by every gap,
independently of the parity of the real target.

Across this inverse gap the ratio $u/H$ is multiplied by
$3w/(2^g y)=3w/(3w+1)$. For a longer path to $y$ multiply
these factors over the odd departures. If $y$ is nonperiodic,
the segment through $y$ has distinct states because a
repetition would put every subsequent state on a cycle.
By the elementary finite-segment bound in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]],
the number $A(X)$ of its states at most $X$ is bounded by
$10X^{1-\eta}$ for an absolute $\eta>0$ and all $X\ge1$.
Consequently
$$
 \sum_{w\ \mathrm{on\ the\ segment}}\frac1w
      =\int_1^\infty A(X)\frac{dX}{X^2}\le\frac{10}{\eta}.
$$
Using $\ln(1+1/(3w))\le1/(3w)$ gives a product at least
$\exp(-10/(3\eta))$. This is uniform in $y$ and in the
length of the path. It gives
$u/H\ge(C-1)\exp(-10/(3\eta))/H_*$ when every indicated
$y$ is nonperiodic.

If some $y$ is periodic, take an odd site of its cycle and
follow the cycle to $y$, inserting arbitrarily many full laps.
There is an odd site since pure halving cannot form a cycle.
Use a positive length also when starting at $y$. The odd
departures divide this word into gaps ending at $y$, with
the final gap possibly stopping at an even integer. Reversing
them is admitted at the vertex with value $y$ since the real
values are integers agreeing with the trits. Each extra lap
multiplies the ratio by the same factor strictly between zero
and one. Hence the infimum is zero. This proves (4).
