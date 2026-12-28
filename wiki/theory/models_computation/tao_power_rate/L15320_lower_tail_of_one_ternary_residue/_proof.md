---
name: theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_proof
desc: |
  Transfer the residue cutoff to the binary grid. Split at the
  first small site, retaining its arrival time and label. Sum
  the tail law over logarithmic scales. Transport the signed
  change in a ternary period to control successive increments.
tags: []
sources: []
created: 2026-12-25T22:38:29Z
updated: 2026-12-25T22:38:29Z
---

# theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_index|the statement]].
The first hit law and the product estimate suffice for the tail
and the harmonic slope. To pass to individual increments we
also use the mean difference of consecutive ternary densities.

## 1. The grid and the first small site

Put
$$
 d(y)=\begin{cases}3y/(3y+1)&y\text{ odd},\\1&y\text{ even},\end{cases}
 \qquad D_n(x)=\prod_{i=0}^{n-1}d(T^i x).
$$
By [[theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses/_proof|L15319, Section 1]],
the words correspond bijectively to integers $1\le x\le2^n$,
with $\delta_n=x/2^n$ and $Z_n=\delta_n/D_n(x)$. Thus for
$b>0$ and $X=2^n t$,
$$
 \frac{\Pr(\delta_n^{1-b}Z_n^b\le t)}{t}
   =\frac1X\#\{1\le x\le X:x/X\le D_n(x)^b\}\le1.             \tag{4}
$$
Here the restriction to $x\le X$ follows from $D_n\le1$.

For uniform integers through $X$, let $\tau$ be the first
hit of $[1,M]$ for fixed integer $M\ge1$, including time zero.
Write $Y=T^\tau x$ on a hit and $\tau=\infty$ on a miss.
Let $\pi_M$ be the limiting first-site law, including the miss
symbol, from
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
The limiting miss probability $e_M$ tends to zero as
$M\to\infty$. Indeed a miss forces the site minimizing
$2^{i/16}T^i x$ to exceed $M$, and that site has a tight law.

Take any subsequence on which $z\to z_*$ in the extended
real line. Write $p=\Phi(z_*)$, with endpoint values zero
and one. For any $0<u\le1$ and $y\le M$,
$$
 \Pr(x\le uX,\ \tau\le n,\ Y=y)\longrightarrow u p\pi_M(y).
                                                                    \tag{5}
$$
Apply [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131, finite targets]]
at $uX$. Its center $\ln(uX)/c$ differs from $\ln X/c$ by a
constant, and the ratio of scales tends to one. Its normal
approximation is uniform in the threshold. Multiplying by
$\lfloor uX\rfloor/\lfloor X\rfloor$ gives (5). With
$\tau<\infty$ in place of $\tau\le n$, L14130 gives the same
formula with $p$ replaced by one. For any integers
$\ell=o(\sqrt{\ln X})$ with $\ell\ge0$, replacing $n$ by
$n-\ell$ in (5) preserves the limit. Thus the probability of
$n-\ell<\tau\le n$ tends to zero.

Before a finite first hit all departure sites are distinct,
since a repetition would prevent the hit. By
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_proof|L14316, Section 1]],
the sum of reciprocals on the part of any distinct path above
$M$ tends to zero uniformly as $M$ grows. In fact its bound on
the number of sites in $[2^k,2^{k+1})$ is
$k+O(2^{49k/50}+3^{3k/5})$, summable after multiplication by
$2^{-k}$. Since $-\ln d(y)\le1/(3y)$, on a finite hit
$$
             1-\epsilon_M\le D_i(x)\le1
                \quad(0\le i\le\tau),\qquad \epsilon_M\to0.       \tag{6}
$$
The same estimate over all octaves gives $q(x)\ge d_*>0$
on escape, with $d_*$ absolute.

## 2. The moving threshold

Let $b=a_n$ and choose
$\ell=\lfloor(\sqrt{\ln X}/a_n)^{1/2}\rfloor$.
Since $a_n$ is bounded and $a_n\sqrt{\ln X}\to\infty$,
we have $\ell\to\infty$, $\ell=o(\sqrt{\ln X})$, and
$a_n\ell\to\infty$. For $y\le M$ define
$$
            f_a(y)=\begin{cases}
                 q(y)^a&y\in E,\\
                 0&y\notin E.
                   \end{cases}
$$
Uniformly over this finite set and all $k\ge\ell$,
$D_k(y)^{a_n}-f_a(y)\to0$. On escape the products decrease
to $q(y)\ge d_*$. Otherwise the path enters a cycle, and
every full lap multiplies the product by a fixed factor
strictly below one. Here $a_n\ell\to\infty$ matters even
if $a=0$.

On $\tau\le n-\ell$, factor $D_n(x)=D_\tau(x)D_{n-\tau}(Y)$.
By (6) and boundedness of the exponents, $D_n(x)^{a_n}$ differs
from $f_a(Y)$ by at most $O(\epsilon_M)+o_M(1)$, where $o_M(1)$
tends to zero as $X\to\infty$ at fixed $M$. On $n<\tau<\infty$
it differs from one by $O(\epsilon_M)$. The infinite miss
can cost the whole probability $e_M$ in the limit.

For each hit label, (5) gives a uniform limiting first
coordinate $x/X$ with the indicated mass. Replacing a cutoff
by another within $\eta$ can therefore change the limiting
proportion by at most $2\eta$ times that mass, including
cutoffs zero and one. Sum over labels before letting $M$
grow. The short band costs $o_M(1)$, so (4) equals
$$
 (1-p)(1-e_M)+p\sum_{y\le M}\pi_M(y)f_a(y)
       +O(e_M+\epsilon_M)+o_M(1).
$$
Replacing $\lfloor X\rfloor$ by $X$ costs at most $1/X$.

On a hit, $x\in E$ exactly when $Y\in E$. In this case
$q(x)=D_\tau(x)q(Y)$. Thus the finite sum differs from
$\kappa_a$ by $O(e_M+\epsilon_M)$, by (6) and the weak
limit on $E$ in
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]].
For $a=0$ the test is the constant one on $E$. Letting $M$
grow proves (1) on the subsequence. Every sequence admits
such an extraction, giving the formula with $\Phi(z)$.

## 3. The missing part of the escape density

On escape $q(T^i x)\to1$ by convergence to a positive
product. For odd $v\in E$,
$$
 q(Tv)^a-q(v)^a=q(v)^a\left((1+1/(3v))^a-1\right).
$$
The difference is zero for even $v$. Telescope along each
escaping path. Each site is visited at most once, and all
visitors to an escaping site escape. The part above $M$
is uniformly small, since each term is $O_a(1/v)$ and
Section 1 bounds the reciprocal tail. Average over starts,
use [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
for each visitor density through $M$, and let $M$ grow.
This proves (2).

If $E$ is nonempty, take an odd site $v$ on an escaping
path after its first odd departure. Such a site exists
since consecutive halvings eventually end. It is prime to
three, so $\lambda_v>0$ by L14132.
This gives $p_E\ge\lambda_v>0$ and a strictly positive
term in (2) when $a>0$. The lower bound for $\kappa_a$
follows from $q\ge d_*$.

## 4. From the lower tail to a harmonic sum

Since $2^{-n}\le Z_n\le1$, integrating the distribution
function gives
$$
 \frac{F_n}n=\frac1n+\int_0^{\ln2}
          \frac{\Pr(Z_n\le t_s)}{t_s}\,ds,\qquad
                 t_s=2^{-n}e^{sn}.
$$
The integrand is at most one by (4). At fixed $0<s<c$
it tends to $\kappa_1$ by (1), and at $c<s<\ln2$ it tends
to one. Bounded convergence gives
$F_n/n\to c\kappa_1+(\ln3)/2$.

For one word put $M=3^{n-j}$. Its contribution to the
uncentered period sum before averaging is
$$
 \sum_{h=0}^{M-1}\frac1{h+Z_n}
      =\frac1{Z_n}+\ln M+g(Z_n)+O(1/M),
$$
where
$$
 g(u)=\sum_{h=1}^\infty
         \left(\frac1{h+u}-\ln(1+1/h)\right).
$$
On $[0,1]$ each summand is $O(h^{-2})$ with integral zero
and Lipschitz constant at most $h^{-2}$. Hence $g$ has
integral zero and is Lipschitz. The grid gives
$\mathbb E g(\delta_n)=O(2^{-n})$.

Write $w_i$ for bit $i$ from the left, starting at zero,
and $J_{i+1}$ for the one count through that bit. Then
$$
 \mathbb E(Z_n-\delta_n)
     =2^{-n}\sum_{i=0}^{n-1}2^i\mathbb E[w_i3^{-J_{i+1}}]
     =\tfrac12\big((2/3)^n-2^{-n}\big),
$$
since the expectation in the sum is $(2/3)^i/6$.
The difference is nonnegative, so $\mathbb E g(Z_n)=O((2/3)^n)$.
Also $\mathbb E(1/M)=(2/3)^n$ and $\mathbb E\ln M=n(\ln3)/2$.
Subtracting $\sum_{v\le3^n}1/v=n\ln3+\gamma_{\rm E}+O(3^{-n})$
proves the first line of (3) and $H_n/n\to c\kappa_1$.

## 5. Individual increments

Let $V$ push a signed mass along $T$ with multiplier $d(x)$
on departure from $x$. The word density $K_n$ has $K_0=1$
and satisfies
$$
 K_{n+1}(y)=\tfrac12 K_n(2y)
          +\tfrac32[y\equiv2\bmod3]K_n((2y-1)/3),
$$
omitting the second term unless integral. Indeed, appending
a zero replaces the offset by $R_n/2$, while appending a
one replaces it by $(3R_n+1)/2$ and triples the modulus.
Thus $K_{n+1}(y)/y$ is the value at $y$ of $V$ applied to
$x\mapsto K_n(x)/x$. Each site has at most two parents, so
this identity needs no infinite summation.

Each $K_n$ is nonnegative of mean one on its period $3^n$.
By [[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (4)]],
$$
      b_n=3^{-n-1}\sum_{y\le3^{n+1}}|K_{n+1}(y)-K_n(y)|
             \ll(1+n)^{-4}.
$$
Put $W_n(y)=(K_{n+1}(y)-K_n(y))/y$, $P=3^{n+1}$, and
$A_n(y)=[y\le P]W_n(y)$. Then $W_{n+1}=V W_n$. Every
$x\le P$ maps below $3P$, and an input above $P$ mapping
to at most $3P$ satisfies $x\le6P$. Hence
$$
 \|A_{n+1}-VA_n\|_1\le\sum_{P<x\le6P}|W_n(x)|\le5 b_n .
$$
For $m_n=\sum_y A_n(y)$ this gives
$$
 \begin{aligned}
 |m_{n+1}-m_n|
   &\le 5b_n+\sum_x (1-d(x))|A_n(x)|\\
   &\le 10b_n+\|A_n\|_1-\|A_{n+1}\|_1 .
 \end{aligned}
$$
Indeed $\|VA_n\|_1\le\sum_x d(x)|A_n(x)|$. Summation
shows that $m_n$ has finite total variation.

The remaining term is
$$
 \Delta H_n-m_n=\sum_{3^n<y\le3^{n+1}}\frac{K_n(y)-1}{y}.
$$
Replacing $K_n$ by $K_k$ for $k=\lfloor n/2\rfloor$ costs
at most $2\sum_{i=k}^{n-1} b_i$, since the interval consists
of whole periods at each depth. Partial sums of $K_k-1$
are bounded by $2\cdot3^k$, so summation by parts bounds
the new sum by $O(3^{k-n})$. Both errors are summable in
$n$. Thus $\Delta H_n$ has finite total variation. Its limit
equals its Cesàro limit $c\kappa_1$. The exponentially small
remainder in Section 4 gives both assertions for $\Delta F_n$.
