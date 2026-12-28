---
name: theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/_proof
desc: |
  At a fixed prefix imbalance, the suffix lengths of one
  parity give consecutive intervals for the correction.
  Freezing the Gaussian at a date set by the actual suffix
  recovers the full mass at each head.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/_proof

***

For [[theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/_index|L15695]]
work first with weight $1/x$, dividing by $2c$ at the end.
Put $L=\tfrac12\ln3$ and let $\phi$ be the standard normal
density. We first retain the date, odd count, and correction
jointly on the way to a tilted minimum.

## Strict rows

At a positive integer $z$, a strict arrival of length $t$
from $x$ has $T^t x=z$ and $T^{t-i}x>2^{i/16}z$ for
$1\le i\le t$. Write
$$
 h=J_t(x),\qquad d=2h-t,\qquad U=z-3^h2^{-t}x,\qquad
 \chi=-\ln(1-U/z).
$$
Then
$$
 \ln x=\ln z+ct-Ld-\chi,\qquad 0\le\chi\le8/z,\qquad 0\le U\le8 .
$$
Indeed $\chi$ sums $\ln(1+1/(3y))$ over the odd departures
$y$ before $t$. Strictness bounds the sum by
$\sum_{i\ge1}2^{-i/16}/(3z)<8/z$ and $U\le z\chi$.

Let $W_{z,t,d}$ put mass $1/x$ at each such mark $\chi$.
For $t\ge1$, $|d|\le t$, and $d\equiv t\bmod 2$, uniformly
on all intervals $I$ with any endpoint convention,
$$
 W_{z,t,d}(I)=\frac{2}{\sqrt t}\phi(d/\sqrt t)\sigma_z(I)
       +O\left(\frac{e^{-a d^2/t}}{zt}+\frac1{zt^5}\right)          \tag{3}
$$
for some absolute $a>0$. The measure $\sigma_z$ is atomless,
supported on $[0,8/z]$, and has mass $O(1/z)$. Also
$\sum_d W_{z,t,d}(\mathbb R)\ll1/z$ for all $t\ge0$.

To prove this, use `paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
Its strict rows $D_t(h)$ put weight $3^h2^{-t}=(z-U)/x$
at $U$. Set $p_m(i)=2^{-m}\binom mi$ for $0\le i\le m$
and zero outside this range. Use the count convolution
$E_\ell=D_\ell-p_1*D_{\ell-1}$ with $D_{-1}=0$.
For $0\le U\le8$ take
$$
 q(U)=\max(z-U,ze^{-8}),\qquad
 A_I(U)=\frac{[-\ln(q(U)/z)\in I]}{q(U)} .
$$
On the rows $q(U)=z-U$. The supremum plus total variation
of $A_I$ is $O(1/z)$ by monotonicity of the two underlying
functions. Put $a_{\ell,i}=\int A_I\,dE_\ell(i)$.
By `strict_bands_variation`, for every $D>0$,
$$
 \sum_i |a_{\ell,i}|\ll_D z^{-1}(1+\ell)^{-D}.
$$
Iteration gives
$$
 W_{z,t,d}(I)=\sum_{\ell=0}^t\sum_{i=0}^\ell
                     p_{t-\ell}(h-i)a_{\ell,i}.
$$
This proves the row sum bound. The sum of all $a_{\ell,i}$
over lengths and counts equals $\sigma_z(I)=\int A_I\,dB_z$,
where $B_z$ is the limiting atomless measure in
`strict_bands_measure`. Indeed, summing first over the count
telescopes the differences in length. The finitely many
possible jumps of the test have zero limiting mass.

For $\ell\le\sqrt t$ and large $t$ write $m=t-\ell$,
$v=d-2i+\ell$, and $g(m,v)=2\phi(v/\sqrt m)/\sqrt m$.
Stirling's formula at $|v|\le m^{5/8}$ gives
$p_m((m+v)/2)=g(m,v)(1+O(m^{-1}+v^2/m^2+v^4/m^3))$
by expanding the entropy through the quadratic term.
Here $v$ has the parity of $m$. Farther out, the fair
binomial tail and the Gaussian bound absorb any fixed
inverse power of $m$ after reducing the exponential constant.
The derivatives of $g$ in $v,m$ are respectively
$O(m^{-1}e^{-a'v^2/m})$ and $O(m^{-3/2}e^{-a'v^2/m})$
for an absolute $a'>0$. Since $|v-d|\le\ell\le\sqrt t$,
$$
 p_m(h-i)=g(t,d)+O\big((1+\ell)t^{-1}e^{-a d^2/t}\big).
$$
Sum against the coefficients. For $\ell>\sqrt t$ both
the convolution tail and the omitted limiting coefficients
cost $O(1/(zt^5))$ with $D=12$. This proves (3), with
bounded $t$ absorbed by the row sum bound.

Call $z$ permanent if $2^{i/16}T^i z\ge z$ for all $i\ge0$.
Strict arrivals there are precisely the inputs with $Z(x)=z$.
By `strict_size_law` their density is
$\int dB_z(U)/(c(z-U))$. Thus
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives $\|\sigma_z\|=c\varpi(z)$ there. A head is a permanent
odd site prime to three. Only heads have positive limiting mass.

## The two inclusive tests

Cut first at the earliest minimum of $2^{i/16}T^i x$
through date $n$. Write $t$ for that date, $z=T^t x$,
$s=n-t$, and $K_i=J_i(z)$. A strict prefix and the weak
inequalities $2^{i/16}T^i z\ge z$ through $s$ characterize
the cut. In particular
$$
 15s/32\le K_s\le s                                             \tag{4}
$$
by $2^{-s/16}z\le T^s z\le 4^{K_s}2^{-s}z$.

Fix $z,d$. For every $s$ define
$$
 F_s(d)=\ln z+\tfrac c2(n-s-2K_s)-(L+c/2)d .
$$
On a cut of this length $F_s(d)-\chi=\ln x-cJ_n(x)$.
For $s\ge2$, selection is precisely
$$
 F_s(d)\le\chi<F_{s-2}(d),\qquad s\equiv n-d\pmod2.              \tag{5}
$$
Indeed $b(x)\ge J_{n-2}(x)$ means
$\ln x>c(J_{n-2}(x)-1)$, giving the open upper end in (5).
The width is $c(1+K_s-K_{s-2})$, still $c$ if both
departures are even. Each decrement $F_s(d)-F_{s+1}(d)$
is $c/2$ or $3c/2$. Thus the intervals of one parity are
consecutive and disjoint. Only a bounded number meet
$[0,8/z]$, uniformly in all parameters.

## Restricting the cut

Even when $s<2$, selection requires
$-3c<F_s(d)-\chi\le0$ since $J_n-J_{n-2}\le2$.
For $s<n/5$, the bounds $K_s\le s$, $\ln z\ge0$, and
$\chi\le8$ force $d\gg n$ at large $n$. Here $t>4n/5$
and (3) bounds each eligible row by $O(1/(zn^5))$.
There are $O(n)$ imbalances, a bounded number of eligible
$s$ for each $z,d$, and $z\le x\le e^{cn}$. The loss
sums to $O(n^{-3})$.

For $s\ge n/5$, let $\mathcal Z_n$ consist of the sites
$z\le e^{cn}$ satisfying the weak suffix inequalities
through $\lfloor n/5\rfloor$. Then
$$
 \sum_{\substack{z\in\mathcal Z_n\\z>Y}}\frac1z
       \ll Y^{-\eta}\qquad(Y\ge1)                               \tag{6}
$$
for some absolute $\eta>0$, counting each such site once.
On $2^r\le z<2^{r+1}$ use
$m=\min(\lfloor r/2\rfloor,\lfloor n/5\rfloor)$ steps.
Since $r=O(n)$, $m\gg r$ for large $r$. Every departure
through these steps exceeds 16 for large $r$, by halving
at worst. Therefore
$$
 2^{15m/16}\le (49/16)^{K_m}.
$$
The required fraction of odd departures exceeds $1/2$
by a fixed margin. The length $m$ parity words occur
equally often on the octave since adding $2^i$ preserves
the earlier bits and changes the site at $i$ by the odd
integer $3^{J_i}$. The fair binomial tail gives an
exponentially small fraction in $r$. Summing proves (6).
For permanent sites at arbitrary heights use $m=\lfloor r/2\rfloor$
without the date restriction.

Choose sufficiently small positive constants $\epsilon,\kappa$.
For $z>e^{\epsilon n}$, (6) times the row sum bound over
the $n+1$ dates gives exponentially small total cost.
For smaller $z$ and $s\ge n/5$, $2^{s/16}>z$ so the minimum
is global. Also $t>\kappa n$, since otherwise $|d|\le t$
and (4) give
$$
 F_s(d)\le\epsilon n+(L+c)\kappa n
           -(15c/32)(1-\kappa)n<-3c
$$
for large $n$. This contradicts selection. A permanent
site is odd since halving decreases the tilted value.
If three divides it, the prefix can have only halvings,
since after an odd step all sites are prime to three.
Then $d=-t$, excluded below.

## Summing at a head

Take a sufficiently small $\delta>0$ with $\delta<\kappa$.
For $|d|>\delta n$, (3) at $t>\kappa n$ costs $O(n^{-4}/z)$
after summing over $d$ and the bounded number of eligible
$s$ for each $d$. This includes the multiples of three.

At a head $z\le e^{\epsilon n}$ and $|d|\le\delta n$, take
all $s$ of the parity in (5) with $n/5\le s<n-\kappa n$.
The intervals cover $[0,8/z]$ exactly once. At the first
such $s$ we have $F_s(d)>8$ by $K_s\le s$, and at the last
$F_s(d)<0$ by (4), for large $n$ and the constants sufficiently
small. This uses only the bounds at distances at most two
from the endpoints. Every admissible $t=n-s$ has $|d|\le t$.

Interpolate $K_s$ linearly and let $s_0$ solve $F_{s_0}(0)=0$.
The endpoint bounds and strict decrease give a unique root.
Set $t_0=n-s_0$, so $t_0\asymp n$. For every contributing
interval $|t-t_0|\ll1+|d|$ by the spacing in (5).
Replace $g(t,d)$ by $g(t_0,d)$ in (3). By the derivative
bound the additional error per interval is at most
$$
 \ll\frac{1+|d|}{zn^{3/2}}e^{-a''d^2/n}
$$
for some $a''>0$. This and the errors in (3) sum to
$O(1/(z\sqrt n))$ by Gaussian summation.

For **each** central integer $d$, summing the interval
masses of $\sigma_z$ gives $c\varpi(z)$. Parity has already
fixed the allowed $s$. Thus the leading term uses
$$
 \sum_{|d|\le\delta n}g(t_0,d)=2+O(n^{-1/2})
$$
by integral comparison and the Gaussian tail. The retained
mass at this head is $2c\varpi(z)+O(1/(z\sqrt n))$.
Sum the errors by (6) and use $\varpi(z)\ll1/z$ from L14130
to discard the limiting tail too. The omitted inputs have
small total mass regardless of their global labels. This
proves (1) after division by $2c$.

## Classifying the starts

At a fixed head (3) and (5) allow us to discard
$|d|>n^{3/5}$ with vanishing selected mass. Thus
$$
 b(x)=t_0+O_z(n^{3/5}),\qquad t_0=2K_{n-t_0}+O_z(1)
$$
by the log size formula and the root equation. If $z$ enters
a cycle with odd fraction $P$, then $K_s=Ps+O_z(1)$ and
$$
 t_0=\frac{2P}{1+2P}n+O_z(1).
$$
The ordinary cycle gives $n/2+O_z(1)$. For any other cycle
all sites exceed six since the integers through six reach
one. For a lap of length $p$ with $q$ odd sites the product
identity gives $3^q<2^p\le(22/7)^q$. Since $(22/7)^3<2^5$,
$3/5<P<\alpha$. The fraction $2P/(1+2P)$ is therefore
strictly between $53/100$ and $\xi$.

On escape the odd departures are distinct and exceed one.
Their product of $1+1/(3y)$ is below $29/20$ by
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]].
Thus $1\le T^s z\le(29/20)z3^{K_s}2^{-s}$, so
$K_s\ge\alpha s-O_z(1)$, also after interpolation.
This gives $t_0\ge\xi n-O_z(1)$. The subtraction of
$n^{2/3}$ at the upper cut absorbs the $O_z(n^{3/5})$
errors, even without a positive lower growth rate.

Each fixed head therefore has vanishing misclassified mass.
First retain a finite set of heads of arbitrarily large
$\varpi$ mass and then use (1) on its complement. This
proves the second conclusion of (2). Since each $E_i$ is
invariant, L14130 and (1) give the first conclusion.
Every nonempty invariant set contains a head. Take an odd
step after stripping initial halvings and then minimize on
the remaining path, which stays prime to three. By L14130
that head has positive mass. This proves the stated
subsequence implications.
