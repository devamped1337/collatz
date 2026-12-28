---
name: theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/_proof
desc: |
  At count gap N the normalized intercept contracts before a
  tie can occur, so the constant is N up to a bounded error.
  Two midpoints of a long pair are then far apart while each
  lies near a shortest route.
tags: []
sources: []
created: 2026-12-24T10:34:28Z
updated: 2026-12-24T22:16:28Z
---

# theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/_index|L14685]].
The proof uses
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
for the metric and its right invariance,
[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]]
for the bound of $d$ by the degree,
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
for the one-step relations at integral intercepts and
[[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_index|L14683]]
for the growth on translations. By right invariance
$d(\alpha,\beta)=\psi(\beta\alpha^{-1})$, and as in L14683
$\psi(g^{-1})=\psi(g)$ and $\psi(gh)\le\psi(g)+\psi(h)$. Theorem
`pair_absolute_gap` of `paper/parts/p02_two_starts/pair_law.tex` gives an
absolute constant $C_0$ with
$$
 0\le L(a,I)-a\le C_0\sqrt{\ln\bigl(2+|I|/(1+3^a)\bigr)}
 \qquad(a\ge0,\ I\in\mathbb Z,\ (a,I)\ne(0,0)).                  \tag{1}
$$

## 1. The word metric and the degree

Each generator has $\psi$ equal to $L(0,1)$ or $L(1,0)$. By the triangle
inequality $\psi(g)\le\max(L(1,0),L(0,1))\,|g|$, and right invariance of
both metrics turns this into a Lipschitz bound for all pairs.

Let $g=g_1\cdots g_l$ with each $g_i$ a generator or its inverse. In the
composition, a factor $s^{\pm1}$ at place $i$ adds $\pm3^{e}$ to the
intercept, where $e$ is the degree of $g_1\cdots g_{i-1}$. So
$|e|\le l-1$, and the intercept of $g$ has absolute value at most
$l\,3^l<8^l$. For $s^{2^n}=(0,2^n)$ this gives $2^n<8^l$, so
$|s^{2^n}|>n/3$. By (1),
$\psi(s^{2^n})=L(0,2^n)\le C_0\sqrt{\ln(2+2^{n-1})}\le C\sqrt n$. If the
identity map were a quasi-isometry there would be $A\ge1$ and $B$ with
$|g|\le A\psi(g)+B$ for all $g$, which fails at $s^{2^n}$ for large $n$.

The degree map is 1-Lipschitz by L14682 (d) and is onto. The maps of
degree zero include all $(0,k)$, and $L(0,k)$ is unbounded by L14683
(b). So $d(\alpha,\beta)\le A|\deg\alpha-\deg\beta|+B$ fails for every
$A,B$. This proves (a).

## 2. Contraction of the intercept

For a state $z=(a,I)$ with integers $a\ge0$ and $I$ put
$$
 \Gamma(z)=\sqrt{\frac{|I|}{1+3^a}},\qquad
 \kappa=\frac{1+\sqrt3}{2\sqrt2}<1 .
$$
Let $z_0,z_1$ be the successors of $z\ne(0,0)$ in the one-step relations
of L14558 (e), and let both successors of $(0,0)$ be $(0,0)$. Then
$$
 \tfrac12\Gamma(z_0)+\tfrac12\Gamma(z_1)
     \le\kappa\,\Gamma(z)+\tfrac1{\sqrt2}.                        \tag{2}
$$
This is bound (M) of the page on the
[[research/spine_potential/adjacent_pair_trace/pair_kernel|kernel of a pair]].
It is also the drift bound of `eng_pair_chain` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`, with a smaller
additive constant. A direct proof follows. Use
$\sqrt{x+y}\le\sqrt x+\sqrt y$ and write $\Gamma=\Gamma(z)$.

* *$I$ even.* The successors are $(a,I/2)$ and $(a,(3I+1-3^a)/2)$. So
  $\Gamma(z_0)=\Gamma/\sqrt2$, and
  $\Gamma(z_1)^2\le\frac32\Gamma^2+\frac12$. The mean is at most
  $\kappa\Gamma+\frac1{2\sqrt2}$.
* *$I$ odd, $a\ge1$.* Put $\theta=3^{a-1}\ge1$. The successors are
  $(a+1,(3I+1)/2)$ and $(a-1,(I-\theta)/2)$. Since
  $|I|=(1+3\theta)\Gamma^2$,
  $\Gamma(z_0)^2\le\frac12\rho_0\Gamma^2+\frac12$ and
  $\Gamma(z_1)^2\le\frac12\rho_1\Gamma^2+\frac12$ with
  $\rho_0=\frac{3(1+3\theta)}{1+9\theta}=1+\frac2{1+9\theta}$ and
  $\rho_1=\frac{1+3\theta}{1+\theta}=3-\frac2{1+\theta}$. By concavity of
  the square root $\sqrt{\rho_0}\le1+\frac1{1+9\theta}$ and
  $\sqrt{\rho_1}\le\sqrt3-\frac1{\sqrt3(1+\theta)}$. Since
  $\sqrt3(1+\theta)\le1+9\theta$, the sum
  $\sqrt{\rho_0}+\sqrt{\rho_1}$ is at most $1+\sqrt3$. The mean is at most
  $\kappa\Gamma+\frac1{\sqrt2}$.
* *$I$ odd, $a=0$.* Both successors have degree one and intercept of
  absolute value at most $(3|I|+1)/2$, and $|I|=2\Gamma^2$. So
  $\Gamma(z_i)^2\le\frac{3|I|+1}8\le\frac34\Gamma^2+\frac18$. As
  $\sqrt{3/4}<\kappa$, the mean is at most
  $\kappa\Gamma+\frac1{2\sqrt2}$.

At $z=(0,0)$ both sides of (2) are clear.

## 3. A large gap

Let $N\ge1$ and $I$ be integers, $z=(N,I)$ and
$\Gamma_0^2=|I|/(1+3^N)$, with $N\ge17\ln(2+\Gamma_0^2)$. The lower bound
$L(N,I)\ge N$ is in (1).

**The number of steps.** Let $K\ge0$ be the least integer with
$\kappa^K\Gamma_0\le1$. Then $K\le N$, as follows. If $\Gamma_0\le1$ then $K=0$.
Otherwise $K\le1+\ln\Gamma_0/\ln(1/\kappa)$. Here
$\ln\Gamma_0\le\frac12\ln(2+\Gamma_0^2)$, and
$\kappa^2=(2+\sqrt3)/4$ gives
$2\ln(1/\kappa)\ge1-\kappa^2=(2-\sqrt3)/4$. So
$$
 K\le1+4(2+\sqrt3)\ln(2+\Gamma_0^2)
   \le\Bigl(\frac1{\ln2}+4(2+\sqrt3)\Bigr)\ln(2+\Gamma_0^2)
   \le17\ln(2+\Gamma_0^2)\le N,
$$
since $1/\ln2<1.45$ and $4(2+\sqrt3)<14.93$.

**After $K$ steps.** Let $Z_0=z$ and let $Z_{j+1}$ be either successor of
$Z_j$ with probability $1/2$. Write $Z_j=(a_j,I_j)$. The intercepts are
integers. The relations of L14558 (e), with $L(0,0)=0$, say
$L(Z_j)=\mathbb E(L(Z_{j+1})\mid Z_j)$. So
$$
 L(N,I)=\mathbb E\,L(Z_K).                                        \tag{3}
$$
The degree changes by at most one in a step. So $a_j\ge N-j\ge1$ for
$j<K\le N$. At degree at least one the mean of the degrees of the two
successors is the degree. Hence $\mathbb E\,a_K=N$. Iterating (2),
$$
 \mathbb E\,\Gamma(Z_K)\le\kappa^K\Gamma_0+\frac1{\sqrt2(1-\kappa)}
   \le1+\frac1{\sqrt2(1-\kappa)}=:C_2 .
$$
Since $\ln(2+x^2)\le1+x^2\le(1+x)^2$ for $x\ge0$, (1) gives
$L(Z_K)\le a_K+C_0(1+\Gamma(Z_K))$, which holds also at $(0,0)$. Take the
mean and use (3):
$$
 L(N,I)\le N+C_0(1+C_2).
$$
This proves (b) with $C_1=C_0(1+C_2)$.

## 4. Four maps

Let $k$ and $N\ge17\ln(2+|k|)$ be integers. Then $N\ge1$. Put
$$
 p=\mathrm{id},\quad q=t^{2N}=(2N,0),\quad
 x=t^N=(N,0),\quad y=s^kt^N=(N,k).
$$
All four lie in $M$. For $\alpha=(a,I)$, $\beta=(b,J)$ with $a\le b$ the
quotient $\beta\alpha^{-1}$ is $(b-a,J-3^{b-a}I)$. So
$$
\begin{aligned}
 d(p,q)&=L(2N,0)\ge2N, & d(x,y)&=L(0,k),\\
 d(p,x)&=L(N,0), & d(q,y)&=L(N,-3^Nk),\\
 d(p,y)&=L(N,k), & d(q,x)&=L(N,0).
\end{aligned}
$$
The normalized intercepts $|I|/(1+3^N)$ of $(N,0)$, $(N,k)$ and
$(N,-3^Nk)$ are at most $|k|$. So (b) applies to all three and each of
the four last distances is at most $N+C_1$. Hence
$$
 h(p,q,x,y)\ge2N+L(0,k)-2(N+C_1)=L(0,k)-2C_1 .
$$
This proves (c).

**Clause (d).** Let $N\ge24$ and $w=\lfloor N/12\rfloor-1\ge1$. By
L14683 (b) with $r=1$ and the integers $0\le k<2^w$, some $k$ with
$1\le k<2^w$ has $L(0,k)\ge\frac12\sqrt w$. Then
$2+k\le2^{w+1}$ and
$17\ln(2+k)\le17(w+1)\ln2\le12(w+1)\le N$, so (c) gives
$h\ge\frac12\sqrt w-2C_1$. Since $w\ge N/12-2$, this is at
least $c\sqrt N$ for some absolute $c>0$ and all large $N$. The distances
from $\mathrm{id}$ to $t^N$, $s^kt^N$ and $t^{2N}$ are at most $N+C_1$,
$N+C_1$ and $2N+C_1$ by (b).

If $(M,d)$ were Gromov hyperbolic, $h$ would be bounded above on $M$, and
the same holds for $(G,d)$, which contains $M$ with the same distances.
This proves (d).
