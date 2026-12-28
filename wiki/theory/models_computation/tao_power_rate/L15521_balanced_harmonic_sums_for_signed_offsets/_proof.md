---
name: theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_proof
desc: |
  Expand the two inverse branches with a common reciprocal
  weight. Remove its large corrections by a residue sum.
  The binomial masses average the terminal test over each
  balanced cycle. Invariance identifies the remaining weights.
tags: []
sources: []
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521]]
using the interval estimate in L15322 (c) and the density and
positivity assertions in L14710 (b) and (c). Write $J_j=J_j^q$
until the reflection calculation.

## 1. The two predecessors

As $3\nmid q$, a nonzero start never reaches zero. At $y\ne0$
there is the even predecessor $2y$. There is also the odd
predecessor $(2y-q)/3$ just when $2y\equiv q\bmod3$. Its
reciprocal absolute value is $g_q(y)/2$, and its cutoff is
$|y-q/2|\le3X/2$, also for a negative predecessor.

Separate $[|y|\le3X/2]/(2|y|)$ from the odd weight with
its cutoff. Suppressing the unchanged test $B$ in $U$ gives
for $N\ge1$
$$
 \begin{aligned}
 U(N,K,X)&=\tfrac12 U(N-1,K,X/2)+\tfrac12 U(N-1,K-1,3X/2)\\
 &\quad+\tfrac12\sum_{y\ne0}[J_{N-1}(y)=K-1]
           F_q(y,3X/2) B(T_q^{N-1} y).
 \end{aligned}
$$
Repeat on the first two terms. After $t$ choices with $r$
odd branches the multiplier is $p_t(r)$, the count is $K-r$,
and the cutoff is $X3^r2^{-t}$. In a correction at that point
$j=N-1-t$ and $r=K-1-J_j(y)$. Its cutoff after the next
factor $3/2$ is $Y_j(y)$. At $t=N$ only $r=K$ survives,
with the harmonic sum of $B$. This proves (1), including
$N=0$ by the empty sum convention.

## 2. Cancellation on one octave

Take $b$ large in terms of $q$. In $w_q$ replace the factor
$1/|y-q/2|$ by $1/|y|$. This costs $O_q(2^{-b})$ on the
whole octave. The remaining numerator is
$$
                 3[2y\equiv q\bmod3]-1.
$$
Write $G_j(y)=G(T_q^j y,J_j(y))$. For $j\ge b/4$ use
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322 (c)]]
at $t=\lfloor b/4\rfloor$ on any subinterval of $I$ of
length $D$ in integers. The test $G_j$ is a bounded function
of $(T_q^t y,J_t(y))$, since one can continue the path and
add the remaining count. The absolute sum of the numerator
times $G_j$ is thus
$$
                     \ll_A D t^{-A}+q2^t .
$$
Partial summation against $1/|y|$ gives (2) for $w_q$.

For $j<b/4$ take the stated periodic test. Lifting a start by
$2^j u$ preserves its $j$ parities and shifts the final site
by $3^{J_j(y)}u$, by induction. Thus $G_j$ has period $q2^{j+i}$.
Here and in the periodicity calculation we may include the
start zero with the map fixing zero and the test extended
periodically. Since the period is prime to three, the
numerator times $G_j$ has sum zero on any three such periods.
The incomplete part contributes $O(q2^{j+i})$ before weighting.
Partial summation gives the desired bound for fixed $i$.

For $F_q$ first use $|y|\le Z3^{-J_j(y)}$ in both terms.
The cutoffs for successive counts differ by a factor three.
One test on $I$ can keep all counts whose cutoff includes
the whole octave. At most one further count has its boundary
inside the octave. Apply the estimate to the corresponding
subinterval with the count fixed in the test. Restoring the
displacement changes the odd term only within $q/2$ of a
boundary in absolute value. Only boundedly many cutoffs are
that close to the octave. Each affects $O_q(1)$ integers and
costs $O_q(2^{-b})$. Enlarging the implied constant handles
the bounded initial octaves. This proves (2).

For periodic $B$, divide the binomial mass in (1) by its
maximum over the count. This produces an admissible test in
(2). Sum (2) with exponent $A+2$ beyond $2^b$ and use
$$
       \sum_{j=0}^{N-1}\max_r p_{N-1-j}(r)
               \ll\sum_{t=0}^{N-1}(1+t)^{-1/2}\ll\sqrt N
$$
to get the asserted tail. This argument bounds the sum after
grouping. It never takes absolute values of all individual
source terms.

## 3. Weights of invariant sets

By [[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710 (b)]]
every invariant set has density on the positive integers.
Apply this also at offset $-q$ to the reflected set, using
$T_{-q}(-x)=-T_q(x)$. Adding gives the required normalization
on both signs. Uniform approximation of any bounded invariant
$f$ by invariant functions of finite range gives $d(f)$.

Let $S(X)=H(X,f)$. For fixed $0<u<v$, partial summation gives
$$
                  S(vX)-S(uX)\ \longrightarrow\ d(f)\ln(v/u).
$$
By invariance and the odd predecessor,
$$
 \begin{aligned}
 \sum_{0<|y|\le X} w_q(y)f(y)
   &=2\sum_{\substack{x\text{ odd}\\|3x+q|\le2X}}
                   \frac{f(x)}{|x|}-S(X)\\
   &=2S(2X/3)-S(X/3)-S(X)+O_{q,f}(X^{-1}).
 \end{aligned}
$$
The shift in the endpoints affects $O_q(1)$ terms, and
$f(2x)=f(x)$ removes the even terms. Apply the interval
limit to $[X/3,2X/3]$ and $[2X/3,X]$ with opposite signs.
The factor is $\ln2-\ln(3/2)=\lambda$. This proves (3).

Starting at any site on a balanced cycle of length $2r$,
one full lap acts there as $x\mapsto (3/4)^r x+c$ with
$c>0$. Hence all sites are positive. The least site $m$ is
odd since halving decreases a positive even site. If $m>q$,
every odd step has ratio $(3+q/x)/2<2$, so the product
over a lap is less than one. Thus $m\le q$. Distinct cycles
have distinct minima, giving finiteness. The first odd step
puts the orbit in a nonzero class modulo three and all
subsequent steps preserve coprimality to three. In particular
$3\nmid m$. Apply L14710 (c) to the invariant basin containing
$m$. Even its positive part has density $\gg1/(m+q)\gg1/q$.

## 4. Which orbits contribute

Under the hypotheses of (4), periodicity gives
$H(X3^K/2^N,B)=2\overline B\ln(X3^K/2^N)+O_{q,i}(1)$.
Stirling's formula gives $p_N(K)/p_n\to1$ and
$np_n\sim\sqrt{2n/\pi}$. The first term in (1), divided
by $np_n$, therefore equals $\overline B\ln3+o(1)$.

Fix $y\ne0$. An active correction satisfies
$J_j(y)\le\min(j,K-1)$, so
$$
                Y_j(y)\ge (X/2^N)2^K.
$$
This grows exponentially. For this $y$ every active correction
eventually uses $w_q(y)$. Write $t=N-1-j$. The doubled
deviation in $p_t(K-1-J_j(y))$ equals
$$
                2K-N-1-(2J_j(y)-j).
$$

On a nonrepeating orbit the distinct integers leave each
bounded interval. Consequently
$$
 \ln |T_q^j y|
 =\ln|y|-j\ln2+J_j(y)\ln3+
 \sum_{\substack{0\le s<j\\ T_q^s y\ {\rm odd}}}
        \ln\left|1+\frac q{3T_q^s y}\right|
 =-j\ln2+J_j(y)\ln3+o_y(j).
$$
Since $|T_q^j y|\ge1$, the lower limiting odd fraction is
at least $\log_3 2>1/2$. On an eventual unbalanced cycle
the limiting fraction differs from $1/2$ as well. In either
case $|2J_j(y)-j|\gg_y j$ for large $j$. The terms through
$j\le n^{2/3}$ have total binomial mass $O(n^{1/6})$. Later
terms have doubled deviation of size at least $c_y n^{2/3}$.
The elementary binomial tail bound gives a total
$O_y(n\exp(-c'_y n^{1/3}))$. Both totals are $o(np_n)$.

If $y$ reaches a balanced cycle $C$, then $2J_j(y)-j=O_y(1)$.
The terms with $t\le\sqrt n$ have total mass $O(n^{1/4})$.
On the rest Stirling's formula for doubled deviation
$O_y(\log n)$ gives
$$
                  p_t(K-1-J_j(y))=(1+o_y(1))\sqrt{2/(\pi t)}
$$
uniformly. The sequence $B(T_q^j y)$ is eventually periodic.
After subtracting its cycle average the partial sums are
bounded in terms of $y,q$ alone. Summation by parts against
$t^{-1/2}$ then makes this centered part negligible, while
the sum of $\sqrt{2/(\pi t)}$ over $\sqrt n<t<N$ is
asymptotic to $2np_n$. Thus
$$
 \frac1{2np_n}\sum_{j<N}p_{N-1-j}(K-1-J_j(y))B(T_q^j y)
            =\frac1{|C|}\sum_{z\in C} B(z)+o_y(1).
$$

First restrict (1) to $|y|\le2^b$ in its correction term.
The normalized tail is uniformly $O_{q,i,A}((1+b)^{-A})$.
Apply the preceding estimates on this finite set. Now send
$b$ to infinity, using (3) for each of the finitely many
basins and $|B|\le1$. This proves (4) even for varying
tests of the fixed period.

## 5. Reflection

At $q=1$, both signs are preserved. In (1) take
$B(z)=[z<0]$. The harmonic term and all corrections then
restrict to the negative side. The same tail bound holds,
since the test of the sign is constant on each half of an
octave. For $y<0$ one has
$$
          1\le |T_1^j y|\le |y|3^{J_j^1(y)}2^{-j}.
$$
The doubled imbalance grows at least linearly for large
$j$. The two binomial estimates for an unbalanced source
apply uniformly for **every** cutoff since $|F_1(y,Y)|$
is bounded for each fixed $y$. Thus the normalized
correction tends to zero uniformly in $X$.

For $N=n$, $K=k$, $X=2^{bn}$ the harmonic term divided by
$np_n$ is the one-sided harmonic sum through
$2^{(b-\gamma)n}$ divided by $n$. This equals
$(b-\gamma)_+\ln2+O(1/n)$. At $b=1$ it tends to
$\tfrac12\ln3$. The only balanced cycle is $(1,2)$ by the
minimum bound. Its basin has no negative members. Subtracting
the negative contribution from (4) at $B=1$ gives the positive
limit in (5). Negation carries the negative starts to positive
starts under $T_{-1}$ with the same counts.
