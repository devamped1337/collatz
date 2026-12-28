---
name: theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/_proof
desc: |
  The last prescribed odds give a reflected first visit
  padded at one. Sum the remaining exact rows over these
  suffixes. Two different second moment estimates handle
  fixed excess and the tail of the sum.
tags: []
sources: []
created: 2026-12-26T23:01:43Z
updated: 2026-12-26T23:04:20Z
---

# theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/_proof

***

For the [[theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/_index|exceptional lifts]] we use a finite
decomposition valid at every lift. Only Sections 3 and 4
need the additional arithmetic hypothesis.

## 1. Decomposition by reflected first visits

Write $n_{H,q}(z)$ for the number of binary words of length
$H$ with $q$ ones ending at a target $z$, using the full
shortcut inverse tree. Set the count to zero if $H<q$.
For $H\ge q$ a word with ones at $0\le j_1<\cdots<j_q<H$
is admitted just when
$$
        2^H z\equiv\sum_{i=1}^q 3^{q-i}2^{j_i}\bmod3^q .       \tag{4}
$$
Indeed the right side is the affine correction after
multiplication by $2^H$. At a last zero the inverse doubles
the target. At a last one the congruence forces $2z\equiv1$
modulo three, giving the inverse $(2z-1)/3$. Subtraction of
$2^{H-1}$ and division by three give the shorter congruence.
This proves sufficiency and positivity for any positive target.
Thus each admitted word gives one start, the count extends
to $z\in\mathbb Z_3$, and under Haar probability
$$
                     \mathbb E n_{H,q}=3^{-q}\binom Hq.
$$
Each parity word occurs for one residue. In particular (4)
applied with $H=B$, $q=r$ gives the asserted dependence on
the lift.

Read the last $\ell$ odd departures backwards. At each one
a gap $g\ge1$ includes the step itself and all following
halvings up to the next odd departure or the end. The inverse
gap is $(2^g z-1)/3$. Since $y\equiv-1\bmod3^\ell$, the
same lists of $\ell$ gaps are admitted at $y$ and $-1$,
by (4) applied to the suffix starting with the earliest
of these odd departures.

At $-1$ all inverse values are negative and odd. On absolute
values the inverse gap sends $w$ to $a=(2^g w+1)/3$.
Since $w$ is odd, the forward reflected orbit from $a$
returns to $w$ in exactly $g$ steps with one odd departure.
Put $d(a)$ equal to the number of odd departures up to the
first visit to one for $a\in V_h$. As in the
[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_proof|reflected tree in L15547, Section 3]],
the lists with duration $\ell+h$ correspond bijectively
to $a\in V_h$ with $d(a)\le\ell$. The unique padding is
$\ell-d(a)$ loops at one, each with gap one, taken first
in inverse order.

The count $\#V_h$ is finite. Every odd departure before
hitting one starts at least at three and increases the value
by a factor at least $4/3$. Thus $a(4/3)^{d(a)}\le2^h$.
Taking $\ell$ large enough for all $a$ in a given $V_h$,
the lists above are exactly the length-$\ell$ lists of excess
$h$ admitted at $-1$. By
[[theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_index|L14451 (1)]],
$$
                         \#V_h\le (3/2)^h 2^{o(h)}.             \tag{5}
$$
Indeed the congruence in (4) divided by $2^{\ell+h}$ is
the gap congruence of that result. Only the upper bound
is needed.

The inverse slope of such a list is $2^{\ell+h}/3^\ell$.
Changing the terminal from $-1$ to $y$ therefore changes
the inverse output from $-a$ to a site congruent to
$2^h v-a\bmod3^q$. Write $S_B^{(0)}=S_B$ and $S_B^{(1)}=E_B$.
For sufficiently large $B$ we have $q\ge1$ and
$$
 S_B^{(i)}(v)=
   \sum_{h\ge0}\ \sum_{\substack{a\in V_h\\ d(a)\le\ell}}
             n_{N-h-i,q}(2^h v-a),\qquad i=0,1.                \tag{6}
$$
The prefix has $q$ ones, so it is nonempty. An even start
is exactly a prefix beginning with a zero. Removing that
letter leaves all words with the shorter length and the
same count and target.

## 2. The average and the number of large lifts

For $H\ge q$ put $D_{H,q}=3^q n_{H,q}/\binom Hq$, of mean
one. After division by $b_B$, a term in (6) has coefficient
$$
           w_{B,h,i}=\frac{\binom{N-h-i}{q}}{\binom Nq}.
$$
Omit terms with $N-h-i<q$. The ratio is a product of
$h+i$ factors $(N-q-j)/(N-j)$ for $0\le j<h+i$.
It tends to $\alpha^{h+i}$ for fixed $h$, and is bounded by
$(1-q/N)^{h+i}\le\alpha^{h+i}$ since $\ell\le\delta B$.
Each change $v\mapsto2^h v-a$ preserves Haar probability.
Since $\alpha<2/3$, (5) gives a summable bound on the
first norms, uniform in $B$. For fixed $h$ all of $V_h$
eventually occurs. Taking expectations proves (1), with
$A\ge1$ from $1\in V_0$.

Use binary logs and write $\theta=\log 3$. Stirling's formula
gives
$$
 \frac1B\log\frac{b_B}{2^B3^{-r}}
    =(1-\delta)H_2(p)-1+\delta\theta+o(1).
$$
The main expression is zero at $\delta=0$ and has derivative
$\log(3p)>0$ on $0<\delta<1/4$. This proves exponential growth.

Let $S=S_B/b_B$, $E=E_B/b_B$ and let $G$ be the event in (2).
By (1),
$$
                \mathbb E(E-(\alpha-\epsilon)S)\to\epsilon A .
$$
On $G^c$ a positive contribution requires $S<\epsilon/4$.
The integrand is at most $S$, so for large $B$,
$\mathbb E[S{\bf1}_G]\ge\epsilon/2$. Truncate (6) for $S$
at a fixed $h\le K$ large enough that the omitted mean is
below $\epsilon/4$. Write $S'$ for the truncated sum.

At each fixed $h$, $q/(N-h)\to p<1/2$. The order two
case of [[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
on its first branch, with $H=N-h$, gives
$$
     \log\sum_{z\bmod3^q} n_{H,q}(z)^2
           =2H H_2(q/H)-q\theta+o(H).
$$
The residue there is exactly (4) after division by $2^H$.
Thus $\|D_{H,q}\|_2=2^{o(B)}$ by Stirling. There are only
finitely many retained terms and all coefficients are at
most one, so $\|S'\|_2\le2^{o(B)}$. Cauchy-Schwarz applied
to $\mathbb E[S'{\bf1}_G]\ge\epsilon/4$ gives
$\Pr(G)\ge2^{-o(B)}$, as required.

## 3. The limiting function on the lifts

Assume now the rational Subspace Theorem at infinity,
two and three. By
[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506 (3)]]
the density $f_p$ exists and is positive almost everywhere
on the units. Indeed $p<1/2$ is below the positive root of
$H_2(x)=x\theta$. For $H\ge q$ and $x=q/H$ in a compact
interval $I\subset(0,1/2)$, use
[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
with the full shortcut count and expansion order one. Its
term of degree one is zero by centering. Consequently
$$
                   |D_{H,q}(z)-f_x(z)|\le G(z)/H              \tag{7}
$$
for a common $G\in L^2$. We use the almost everywhere smooth
version there. We may enlarge $G$ to dominate $\sup_{x\in I}f_x$
as well. In detail,
[[theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_index|L15033]]
gives smoothness in $L^2$ locally below $1/2$, so
$\|f_x-f_{x'}\|_2\le C_I|x-x'|$. Along nested finite
partitions of $I$ with dense union, the sum of absolute
successive differences has second norm at most $C_I|I|$.
These sums increase, and their limit bounds oscillation
by pointwise continuity. Add the value at one endpoint
to bound the supremum.

For $0\le h\le 3\delta B/4$ and either $i$, all ratios
$q/(N-h-i)$ lie eventually in such an $I$. The limiting
upper endpoint is at most
$(1/2-\delta)/(1-7\delta/4)<1/2$. The normalized terms
in this range are dominated by a constant times
$$
                \alpha^h G(2^h v-a).
$$
By (5) these bounds sum to an $L^2$ function. Equation (7)
gives convergence for each fixed $h,a$ almost everywhere,
since the ratio tends to $p$. There are countably many
changes of variable and each preserves Haar probability.
Dominated convergence for the sum and then in second norm
gives limits $F$ and $\alpha F$ for these truncated rows.

For the remaining $h$ write
$$
 R_q(z)=3^q\Pr\left(\sum_{j=1}^q3^{j-1}2^{-H_j}
                      \equiv z\bmod3^q\right)
$$
using fair gaps of probabilities $2^{-t}$ in this formula
only. Every word counted by $n_{H,q}(z)$ gives a distinct
list of $q$ gaps with $H_q\le H$, after removing initial
zeros. The number of those zeros is fixed by $H-H_q$.
The list has probability at least $2^{-H}$, hence
$3^q n_{H,q}(z)\le 2^H R_q(z)$. By
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]]
we have $\|R_q\|_2\ll\sqrt q$.
Thus the remaining part of either normalized row has
second norm at most
$$
 \begin{aligned}
 \frac{O(\sqrt q)\,2^N}{\binom Nq}
       \sum_{h>3\delta B/4} \#V_h\,2^{-h}
      &\le 2^{B\{D(\delta)-(3\delta/4)\log(4/3)\}+o(B)},\\
 D(\delta)&=(1-\delta)(1-H_2(p)).
 \end{aligned}
$$
This decays exponentially. Indeed $D(0)=0$ and
$D'(\delta)=-\log(2p)$ is increasing, so
$$
 D(\delta)\le 4\delta D(1/4)
        =3\delta(1-H_2(1/3))<(3\delta/4)\log(4/3).
$$
The last inequality reduces to $2^{14}<3^9$.
The norms are summable in $B$, giving almost everywhere
convergence of the omitted parts to zero as well.

Finally $1\in V_0$ and $3\in V_2$ give the arguments
$v-1$ and $4v-3$. At least one of these is a unit at
every $v$. Hence $F(v)>0$ almost everywhere, completing (3).

## 4. Initial parities

Fix $0<\eta<1$ and $m=\lfloor B^{1-\eta}\rfloor$. Consider
one fixed $h,a$ in (6) for $i=0$. At $z=2^h v-a$ a nonunit
gives no paths since $q>0$. For almost every unit $z$ the
prefix count is eventually positive by (7). Within that
term the prefix is uniform on the length $H=N-h$ words of
count $q$ admitted at $z$. Since $m\le H^{1-\eta/2}$ for
large $B$ and $q/H\to p$, apply
[[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_index|L15054 (2)]]
with no leaf residue, the full tree and the shortcut clock.
The first $m$ bits differ in total variation by $o(1)$
from sampling without replacement from $H$ bits with $q$
ones. Indeed the expected absolute centered count is
$O(\sqrt m)$ by the sampling variance, and $(m+1)/H^2\to0$.

For completeness this last sampling law is within $o(1)$
of independent Bernoulli bits of parameter $p$. If $R_j$
is the number sampled in $j$ draws, the next success
probability is $p_j=(q-R_j)/(H-j)$. We have
$\mathbb E R_j=jq/H$ and $\operatorname{Var}R_j\le j$
by negative pair covariances. Also $q/H=p+O_h(1/B)$.
Hence $\mathbb E(p_j-p)^2\ll_h(j+1)/B^2$ for $j<m$.
The relative entropy against the product law is bounded by
$$
       \sum_{j<m}\frac{\mathbb E(p_j-p)^2}{p(1-p)}=o(1),
$$
by factoring path probabilities and applying $\ln u\le u-1$
to the two conditional terms. This implies vanishing total
variation by Cauchy-Schwarz and
$(\sqrt u-1)^2\le u\ln u-u+1$ for $u\ge0$.

For almost every $v$ the preceding conclusions hold for all
fixed $h,a$ at once. The row law is a mixture with weights
proportional to the terms in (6). For any fixed truncation
these normalized terms converge individually by (7), and
their total over all terms tends to $F(v)>0$ by (3).
The limiting proportion beyond the truncation thus tends
to zero as the cutoff grows. This proves the assertion for
the entire row.
