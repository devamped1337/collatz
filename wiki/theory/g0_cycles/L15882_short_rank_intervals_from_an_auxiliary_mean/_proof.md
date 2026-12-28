---
name: theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_proof
desc: |
  Use the third derivative mean on each band of
  auxiliary frequencies. Check the outer spacing
  and level bounds on a polytope cut by the
  switch between two choices of length.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_proof

***

For [[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_index|L15882]]
use Sections 1–3 of the [[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_proof|proof of L15881]]
with its uniform Bourgain hypothesis. The additional
input is [[../library/robert_sargos_2003_third_derivative_test/theorem_1|Robert and Sargos, Theorem 1, (1.9)]].
Keep the notation of that reduction.

## 1. Required mean

Put $P=K^{-\kappa}$, $1/250\le\kappa\le3/100$,
$d=57/35-4\kappa/9$. We have $3/2<d<785/482$.
Equation (5) of L15881 leaves the region
$$
 \sigma-\frac{70}{99}\omega\ge\frac{35}{22},\qquad
 \rho\ge0,\qquad
 \sigma+\rho-2\omega\le34/21,\qquad
 \sigma/250\le\omega\le3\sigma/100.                          \tag{1}
$$
Here $K=M^\sigma$, $P=M^{-\omega}$, $\omega=\kappa\sigma$,
$H=M^\eta$, $\eta=2-\sigma-\rho$, $L=M^\ell$,
$\ell=1-\rho$, $\tau=-1+2\rho$. Take
$$
 q_0=\frac{187}{1000}-\frac{11}{20}\omega,\qquad
 r_0=\eta-q_0,\qquad n_0=\min(-\tau/3,2q_0).
$$
The lengths $Q,R,N$ are the integer parts of the
corresponding powers of $M$. We need the bound
$$
 \frac1R\sum_{r=1}^R
    \left|\sum_{m\in D'}e(rF(m))\right|
                \ll M^{D_0+o(1)},                           \tag{2}
$$
where $e(x)=\exp(2\pi i x)$, $F(m)=-A\ln(1-\exp(-m/A))$,
$A=K/\ln 2$, and $D'$ is any common interval from
the reduction, of length $X\asymp PL$ at $m\asymp L$.

Write $x=\ell-\omega$ and $t=\sigma-3+3\rho$. We claim
(2) with
$$
 D_0=\max\left(
    x+(t+r_0)/6-r_0/9,\ x+(t+r_0)/5,\ 3x/4,\ -t/3
                \right).                                   \tag{3}
$$
For $H'<r\le2H'$ on a dyadic band $H'=M^v$, translate
$D'$ by an integer to start at one. Use the function
$f=-H'F$ with this translation, taking the entire
length for every summand. This produces $-rF$ in
the exponent, which conjugates the sum. We have
$$
   f'''\asymp H'K/L^3=M^{t+v}>0
$$
from the logarithmic expansion in Section 2 of L15881.
This third derivative tends to zero since $t+r_0<0$
below. Choose $\lambda'$ a sufficiently small fixed
multiple of $M^{t+v}$ so $\lambda'\le f'''\ll\lambda'$.

Robert and Sargos give an upper bound for the band
average with denominator $H'$ of
$$
 \ll_\varepsilon X^\varepsilon\left(
        X(\lambda')^{1/6}(H')^{-1/9}
           +X(\lambda')^{1/5}+X^{3/4}\right)
                +(\lambda')^{-1/3}.
$$
The first two exponents, before the epsilon loss,
increase with $v$, and the last decreases. Thus (3)
bounds them for $0\le v\le r_0$. For $r=1$ take
$H'=1$ and $f=-F/2$ with the same translation. The
theorem sums over the single index two and gives
the same estimate at $v=0$. Complete a final partial
band by positivity. Weighting these bounds by $H'/R$
and summing proves (2).

## 2. Outer comparisons

In the notation of L15881 set
$$
 \begin{aligned}
 b_x&=\max(0,-\tau-\eta-2q_0-n_0),\qquad p=1/2+13(2-\rho)/84,\\
 z&=\min(r_0-q_0,\ \eta-2q_0,\ q_0-(\eta-r_0+\omega)/2,\
                   q_0-3\omega/2,\ r_0-\omega),\\
 2t_0&=\rho+\max(2x-q_0-r_0,\ x+D_0-q_0,\ x+n_0),\\
 4t_3&=3+q_0-3\omega+b_x .
 \end{aligned}
$$
The required comparisons from (6) and (10) there are
$$
 \begin{gathered}
 \omega<q_0\le n_0\le-\tau/3,\qquad
 0<r_0<\eta-\omega,\qquad r_0+n_0\le\eta+q_0,\qquad
 n_0<x,\qquad x+\tau+q_0>0,\\
 2\max(t_0,t_3)\le\sigma+\rho-2\omega,\qquad
 4t_3-z+2p\le3(\sigma+\rho-2\omega).                         \tag{4}
 \end{gathered}
$$
No assumption on the sign of $z$ is needed.

For an exact evaluation split (1) by $2q_0=-\tau/3$.
On each side all the tests split into affine comparisons.
The vertices before splitting come from
$k=1/250,3/100$. For each take
$$
 l=1/(22/35-4k/9),\qquad h=(34/21)/(1-2k),\qquad
 \omega=k\sigma,\qquad
 (\sigma,\rho)=(l,0),(h,0),(l,(h-l)(1-2k)).
$$
Indeed the three remaining faces of (1) cannot meet
at the same point with $\omega\ge0$, since that would
force $35/22=\sigma-70\omega/99\ge34/21$.
Check the edges of both triangles and the three segments
joining corresponding vertices. On any edge with
endpoints $a,b$ and opposite signs of
$D=2q_0+\tau/3$, also substitute
$(D(b)a-D(a)b)/(D(b)-D(a))$. There are four such cuts.
At these ten points substitution gives $t+r_0<0$ and
(4). The minimum slacks in the two level comparisons
are $0$ and $225959/103656000$, respectively. The
[[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/evidence/_index|finite calculation]]
checks the exponents directly from the two pair counts.
This completes the reduction and proves the stated
fourth moment.
