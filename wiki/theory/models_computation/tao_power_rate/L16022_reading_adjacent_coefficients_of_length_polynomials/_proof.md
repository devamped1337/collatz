---
name: theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/_proof
desc: |
  Sum over the possible dates of one mark number. Read the
  last two eligible dates from three length differences,
  or use a common phase to distinguish escape.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/_proof

***

For [[theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/_index|L16022]] use the
head rows $A_i(v)$ of [[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
at tilt $1/16$. The estimates for the inverse tree and
simple paths come from [[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_proof|the proof of L16021]].

## 1. One contribution at each rank

The cutoff defining the minimum is finite because
$2^{t/16}S^t x\ge x$ for $t\ge16\log_2 x$.

Omit the upper bound on $x$ temporarily. Group by $(i,v)$
to get exactly
$$
 \sum_v\sum_{t=0}^{m-1}
 A_{N-t}(v)e_t(v)[M_t(v)=r-1].
$$
By L16020 (1), the sum of the absolute errors over all
$r$ in replacing $A_i(v)$ by $w_v$ is bounded by
$$
 \sum_{i\ge L}\sum_v|A_i(v)-w_v|
      \ll_B \sum_{i\ge L}(1+i)^{-B-1}\sum_v1/v\ll_B L^{-B}.
$$
Each pair $(i,v)$ can occur at only one rank. For each
fixed $v$ the contributing values of $M_t(v)$ are exactly
$0,1,\ldots,M_m(v)-1$, each once. Thus the replacement
gives the desired tail probabilities with weights $w_v$.

Restore the upper bound on $x$. At $v>2^{N+1}$ the
discarded weight is $O((N+1)2^{-\eta(N+1)})$ for some
$\eta>0$ by the head tail and $A_i(v)\ll1/v$. At smaller
heads the estimate $\sum_{Ux=y}x^{-1/2}<5y^{-1/2}$
from L16021 (10) bounds the discarded weight by
$$
 2^{-6(N+1)}\sum_{i=0}^N5^i
                     \sum_{v\le2^{N+1}}v^{-1/2}.
$$
Both errors decay exponentially in $N$, also if $L=0$.
This proves (1). For positive counts the differences of
the tails recover the mass function, with at most twice
the sum norm error.

## 2. Three binary length increases

Since $R(du)=d(3u+c(u))$ for $d$ a power of two and
$u$ odd, the odd part of $R^i(v)$ is $U^iv$. Consecutive
ratios equal $3+c(u)/u$ and lie in $(3,4]$. Hence the
binary length increases by either one or two.

If three successive increases equal two, the ratio over
these three steps is strictly greater than $32$. When
each of the three starting odd parts is at least seven,
the ratio is at most $(22/7)^3<32$, including the
changed step since $35/1201<1/7$. Thus one of the three
odd parts is $1$, $3$, or $5$. The first stays at one, and
$5$ reaches one in a single odd step. The value $3$ can
only occur at the very start of the path, since all
odd return images are prime to three. It reaches one in
two odd steps. Consequently a triple ending at date $t$
forces $U^tv=1$. Every length increase after arrival at
one equals two.

For $m=2h$ the $h$ even dates always contribute.
Successful odd dates form a terminal interval among
$3,5,\ldots,2h-1$, possibly empty. At least one success
there is equivalent to marking $2h-1$. At least two
are equivalent to marking $2h-3$. The former events
increase with $h$ to the event of hitting one. Equation
(1) now gives the three entries of (2). Multiplication
gives the determinant since the entries are uniformly
bounded. Its limit is zero exactly when all starts hit
one by L16020. For $F$ the cycle of $1201$ in L16021
gives a positive missed weight, hence a positive limit.

For (3) use the exact grouped sum with $L=0$ before the
exponentially small truncation. Each missing head has only
even marks, so its mark $h+1$ has date $2h$. This gives
$A_0(v)=1/v$ and the next two marks are too late. For a
fixed hitting head all dates from some point on contribute.
Its mark of large rank $r$ therefore has date $r-1+c_v$
with a fixed number $c_v$ of unmarked dates. At all three
ranks the remaining prefix length in odd steps tends to
infinity, giving $w_v$ for each coefficient. The bound
$A_i(v)\ll1/v$ allows summation. If there is a least
miss, every future site of that start is a miss and at
least as large. Thus the least miss itself is a head,
proving $E\ge1/m_0$.

## 3. The shifted length

For the second choice of marks $0\le\eta_m<1$ gives
$M_0=0$. Each step before applying the floor adds a
number in $(0,1]$ since the ratios belong to $(3,4]$.
This gives binary marks. The counts can be computed by
integer comparison because
$2^{\eta_m}=2^{h_m+m}/3^m$. Expanding the product gives
$$
 M_m(v)=h_m+
 \left\lfloor\sum_{j=m}^{2m-1}
      \log_2\left(1+\frac{c(U^jv)}{3U^jv}\right)\right\rfloor.
                                                                 \tag{6}
$$
For each escaping head the sum tends to zero by L16021
(12), so $M_m(v)=h_m$ eventually.

For an eventually periodic head the sum in (6) tends
to infinity. On the cycle itself the factor accumulated
by $R$ over $q$ odd steps is $2^A$, since each odd
numerator contributes its full binary valuation to the
power of two. Thus a full cycle adds $A-q$ to the
unrounded count. For $s=A/q-1$, summing in full periods
and one remainder gives $M_m(v)=ms+O_v(1)$ as $m$
tends to infinity. We have $\alpha<s\le1$, with equality
in the upper bound only for the cycle through one. Indeed
every ratio is at most four, with equality only when
the odd part is one.
Whenever $m$ is divisible by $q$ and the path is already
periodic at $m$, the formula is exactly $M_m(v)=ms$.

In particular $M_m\ge h_m$ for all heads. At every fixed
head $[M_m=h_m]$ eventually equals the indicator of
escape and $[M_m=m]$ eventually equals that of reaching
one. Apply (1) and dominated convergence to get (4).
For a fixed rational $s\in(\alpha,1]$ the rank $ms$ is
integral for all sufficiently large factorial $m$. The
event $M_m=ms$ then holds eventually at each head of
slope $s$, and fails eventually at each other head by
convergence of the ratio. This gives the factorial
claim.

## 4. All labels at once

Distinct reduced fractions of denominator at most
$m^{1/4}$ are at distance at least $m^{-1/2}$. For
large $m$ this exceeds $2m^{-2/3}$. For each fixed
cyclic head the positive difference $s-\alpha$ and
$M_m/m=s+O_v(1/m)$ ensure $M_m\ne h_m$ eventually.
Its true rational slope is within the required tolerance
and its fixed denominator eventually qualifies, so its
label is correct. An escaping head has the correct label
eventually by (6).

Moving each exact mass from its true label to that of
$M_m(v)$ costs at most twice the total misclassified
weight in sum norm, which tends to zero by dominated
convergence. Replacing these exact count masses by the
signed jumps costs $O_B(L^{-B})$ by Section 1, since
grouping by label can only decrease the sum norm. This
proves (5).
