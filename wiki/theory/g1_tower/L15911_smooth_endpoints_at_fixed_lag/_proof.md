---
name: theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/_proof
desc: |
  Read the alternating runs from the valuations of a
  unit equation. Apply Yu first at two to its successive
  tails and then at odd primes to its last term.
  A separate group count uses two endpoint coordinates.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/_proof

***

Use the notation of the [statement](_index.md). The search
uses Yu's first consequence and the count uses L611.
We derive the common equation directly.

## 1. The ordered terms

At odd sites $T(x)+1=3(x+1)/2$. Hence the first even
site from $x_i$ is $3^{k_i}t_i-1$ after $k_i$ steps.
It is positive, so the number $\ell_i$ of subsequent
halvings to the next odd site is finite and positive.
This gives
$$
 3^{k_i}t_i+2^{\ell_i}-1=2^{\ell_i+k_{i+1}}t_{i+1}. \tag{1}
$$
Set $d_j=\sum_{0\le i<j}(\ell_i+k_{i+1})$ and
$u_j=\sum_{1\le i\le j}k_i$. Multiply (1) by
$2^{d_i}/3^{u_i}$ and sum for $0\le i<h$.
The intermediate odd parts cancel. Moving the initial
constant to the right yields $\sum_{i=1}^n y_i=1$ with
$$
\begin{aligned}
 y_1&=A,\qquad y_2=2^{\ell_0},\\
 (y_{2j+1},y_{2j+2})&=3^{-u_j}(-2^{d_j},2^{d_j+\ell_j})
                    &&(1\le j<h),\\
 y_n&=-2^{d_h}t_h/3^{u_{h-1}}.
\end{aligned} \tag{2}
$$
Write $v_i=v_2(y_i)$. From $v_1=0$ the successive
increments are
$\ell_0,k_1,\ell_1,k_2,\ldots,\ell_{h-1},k_h$.
Every nonempty subsum has a unique term of least valuation,
so cannot vanish. Also $-y_n/y_{n-1}=2^{k_h}t_h=x_h+1$,
including at $h=1$.

## 2. Bounding the first start

For $2\le j\le n$ put $B_j=1-\sum_{i=2}^{j-1}y_i$.
This is a unit at two. Since $A-B_j$ is minus the tail
starting at $j$,
$$
 A/B_j\ne1,\qquad v_2(A/B_j-1)=v_j. \tag{3}
$$
In this prefix every denominator is a power of three
with exponent at most $v_{j-1}$ by (2). Clearing the
largest denominator gives $B_j=N_j/D_j$, where
$$
 \max(|N_j|,D_j)<n6^{v_{j-1}}.
$$
Indeed there are at most $n-1$ terms including the
constant, each at most $2^{v_{j-1}}3^{v_{j-1}}$ in
absolute value after clearing. The binary log of this
maximum is less than $n+3v_{j-1}$.

Here is the precise rational case of
[[../library/yu_2007_padic_logarithmic_forms_iii/_index|Yu's first consequence, pages 190 to 191]].
For nonzero rationals $a_i$ and integers $b_i$ with
$\Xi=\prod_{i=1}^m a_i^{b_i}\ne1$, take
$B\ge\max(3,|b_1|,\ldots,|b_m|)$ as in (1.18).
Write $h_*(a/b)=\max(\ln\max(|a|,b),1/(16e^2))$
in reduced terms with $b>0$. For a prime $q$ the field
degree, ramification index and residue degree are all
one. The bound is
$$
 v_q(\Xi-1)<
 (16e)^{2m+2}m^{5/2}\ln(2m)\ln 2\,
 \frac{q}{(\ln q)^2}\left(\prod_{i=1}^m h_*(a_i)\right)\ln B.
$$
This consequence requires neither (1.5) nor (1.15),
independence of the bases nor a unit condition at $q$.
In particular roots of unity are allowed.

Take the primes in $P$ with exponents $v_p(A)$ and
the base $B_j$ with exponent $-1$. This gives $A/B_j$
even when $B_2=1$, since the first mark puts all prime
factors of $A$ in $P$. Each prime exponent is below $H$,
so take $B=H$. We have $h_*(B_j)<n+3v_{j-1}$,
$h_*(p)=\ln p<p$ and $\ln H<L$. For $q\in P\cup\{2\}$,
$q\ln 2/(\ln q)^2<4\max(P)$, using $2/\ln 2<4$ at two.
Thus $16e<48$, $m^{5/2}\le m^3$ and $\ln(2m)<2m$
give
$$
 v_q(A/B_j-1)<Y(n+3v_{j-1})L. \tag{4}
$$
Put $R=Y(n+3)L$. Equations (3) and (4) give
$v_j<R^{j-1}$ inductively for $j\ge2$, since
$v_1=0$ and $n+3v_{j-1}\le(n+3)R^{j-2}$.

At the last term retain the original exponent
$u=u_{h-1}$. We have $A-B_n=2^{v_n}t_h/3^u$.
For every $p\in P$ this gives
$$
 v_p(t_h)=v_p(A/B_n-1)+v_p(B_n)+u\,\mathbf{1}_{p=3}
          <3R^{n-1}. \tag{5}
$$
The first summand is bounded above by (4), the second
by $\log_2|N_n|<n+3v_{n-1}\le R^{n-1}$, and
$u\le v_{n-1}$. Cancellation does not remove the last
summand. For example $8153,6115,215$ give $B_5=-57$
and the three summands at three are $0,1,2$.

Now $y_2\ge2$ and each internal pair in (2) has positive
sum, so $B_n\le-1$. By the last mark,
$$
 x_0<A<A-B_n\le 2^{v_n} t_h
 \le 2^{v_n+\sum_{p\in P}b(p)v_p(t_h)}.
$$
The exponent is integral. Using (5) and $3<2R^{n-1}$
for the floor in $H$ gives $H\le C L^{n-1}$.

For $L\ge2(n-1)$ the consecutive ratio of
$C L^{n-1}/2^{L-1}$ is at most $e^{1/2}/2<1$.
The ratio bound guarantees a cutoff exists. Since
$2^{L-1}<H$, the cutoff forces $L<L_0$. For $h=1$
and $P=\{3\}$, $Y=14089640214528$ and direct
multiplication gives $2^{109}<C\,110^2$ and
$C\,111^2<2^{110}$. To search in general, take every
positive odd start below $2^{2^{L_0-1}}$, iterate (1)
for $h$ runs and test both marks by removing factors in
$S$. This proves (a).

## 3. Counting sites and cycles

In the multiplicative group of rational $n$-tuples use
the sign vector of (2) and one generator for each of
the $2h$ valuation increments. For the increment at
coordinate $i$ use ones up to $i-1$, then a constant
suffix. The constant is $2$ for every $\ell_j$ and for
$k_h$, and $2/3$ for each $k_j$ with $1\le j<h$.
Add each prime of $P$ on the first coordinate alone and
each prime of $S$ on the last alone. Raising the suffix
generators to the respective increments and using the
prime factors of $A,t_h$ gives (2) after applying the
sign vector.

Successive differences of the coordinate valuations at
two give the identity matrix on the suffix generators.
The remaining generators of infinite order are independent
by prime valuations at the two ends. The sign has finite
order. Thus the group has rank $2h+|P|+|S|$.

On a lap of $h$ runs, $t_0=t_h$ and $k_0=k_h$. Replace
the last suffix generator by $(3,1,\ldots,1,2)$.
Use only the primes of $S$, each acting simultaneously
at both ends. This still gives (2). The same valuation
differences and then the first coordinate give rank
$2h+|S|$.

Apply [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611's Theorem 1.1 count]]
in the algebraic closure of the rationals with all
coefficients one. Section 1 proves nondegeneracy, so at
most $N(h,r)$ tuples occur in the corresponding group.
The last ratio recovers the terminal site. Distinct
cycles are disjoint, and a divergent orbit has no repeated
site since a repetition gives a periodic tail. Thus one
witness per cycle, or all qualifying pairs on one divergent
orbit, gives the bounds in (b).

## 4. Spacing and unit endpoints

Under (a) there are only finitely many possible first
starts for each $h$, hence finitely many qualifying pairs
on a divergent orbit. Under (b) use the terminal sites
instead. For fixed $J\ge1$ there are only finitely many
pairs at lags through $J$. After a prefix of some length
$F_J$, consecutive marks are more than $J$ apart.
In any interval of $D$ indices there are at most
$F_J+\lceil D/(J+1)\rceil$ marks. Let $D$ tend to
infinity first and then $J$ tend to infinity.

On a divergent orbit $x_i\ge3$. If $k_i=1$ then
$x_{i+1}\le(3x_i+1)/4\le5x_i/6$. If $2\le k_i\le B$
then $x_{i+1}<(3/2)^B(x_i+1)/2<2^B x_i$.
Multiplying the bounds and using $x_i\ge1$ gives a
lower limiting fraction at least
$\ln(6/5)/(B\ln 2+\ln(6/5))$ of runs of length at
least two when $B$ bounds all lengths. Finite prime
support on these runs would contradict the mark density
for that support. This proves (c).

For (d), put $a=k_0$, $b=k_1$, $l=\ell_0$ in (1).
Then $3^a-1=2^l(2^b-1)$. For odd $a$ reduction modulo
four gives $l=1$, then modulo eight forces $b=1$, hence
$a=1$. For even $a$ reduction modulo three forces $b$
odd. If $4\mid a$ then $5\mid2^b-1$, impossible.
Thus $a$ is twice an odd number and $3^a\equiv9$
modulo sixteen, giving $l=3$. Now
$$
 (2^{(b+3)/2})^2-(3^{a/2})^2=7.
$$
The positive factors are one and seven, forcing $a=2$
and $b=1$. The starts one and three both reach one
at the next run.
