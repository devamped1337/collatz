---
name: theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/_proof
desc: |
  Difference the strict arrival row before summing over
  dates. Count ordered intervals in each band together.
  A finite set of limiting phases determines the number
  of shifts needed to detect a given escape.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/_index|L15863]].
We use the duration convolution and expansion in the
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_proof|proof of L15862]].
The extra factor gained by differencing permits a
polynomial bound on successive denominators.

## 1. Adjacent counts

A head is a positive integer $z$ with $P(z)=z$. It is
odd, since the tilted value decreases on halving.
For each head let
$$
 A_{h,j}(z)=3^j2^{-h}\#\{x:P(x)=z,\ h(x)=h,\ J_h(x)=j\}
$$
with zero extension. The part of $L_n$ from $h(x)>n$
converges uniformly to a constant by L15862, Section 2
of its proof. Its difference is therefore uniformly $o(1)$.
For $h(x)=h\le n$ the two heights defining the crossing
are $2^h3^{-j}$ times the heights at $z$ starting at
date $n-h$. Thus the remaining part of $\Delta L_n$ is
$$
 \sum_z\sum_{h=0}^n\sum_{j=0}^{h+1}
       (A_{h,j-1}(z)-A_{h,j}(z))W_{n-h}(z;s+j\theta).          \tag{5}
$$
Indeed the shift in the first sum is $+\theta$. The
outer sum runs over heads.

Uniformly in these indices,
$$
 \begin{aligned}
 |A_{h,j-1}-A_{h,j}|&\ll (1+h)^{-1}B(h,j),\\
 A_{h,j}&\ll (1+h)^{-1/2}B(h,j),\\
 B(h,j)&=\left(1+\frac{|h-2j|}{\sqrt{1+h}}\right)^{-4}.
 \end{aligned}                                                \tag{6}
$$
For $3\mid z$ this follows from $A_{h,j}=2^{-h}[j=0]$.
Otherwise use (10) in Section 3 of the proof of L15862,
with $b_t(j)=2^{-t}\binom tj$ and impossible entries zero.
After the initial halvings are summed, that formula is
$$
 A_{h,j}=\sum_{u,k\ge0} E_k^*(u)b_{h-u}(j-k),\qquad
 \sup_z\sum_{u,k}(1+u+k)^6|E_k^*(u)|<\infty ,
$$
where the dependence on $z$ is suppressed and the term
$k=u=0$ has coefficient one.

For $t\ge0$ the identity
$$
 b_t(j-1)-b_t(j)=2\left(\frac{2j}{t+1}-1\right)b_{t+1}(j)
$$
holds also at the outer indices. The central binomial
estimate and multiplication of successive ratios give
$b_t(j)\ll(1+t)^{-1/2}\exp(-c(t-2j)^2/(1+t))$ for an
absolute $c>0$. Thus both bounds in (6) hold for the
kernel $b_h(j)$, including the row at zero. For $u\le h/2$,
shifting by $(u,k)$ in each bound costs a factor at most
$C(1+u+k)^4$, by the triangle inequality. For $u>h/2$ the total contribution is
$O((1+h)^{-6})$, enough since $0\le j\le h+1$.
This proves (6). In particular
$$
 \sum_j|A_{h,j-1}-A_{h,j}|\ll(1+h)^{-1/2},\qquad
 \sup_{z,j}\sum_h A_{h,j}(z)\ll1.                            \tag{7}
$$
For the second sum take $j\le h\le4j$ around the center
$2j$ on scale $\sqrt{1+j}$, then use
$O((1+h)^{-5/2})$ on $h>4j$.

## 2. One head over all dates

We show uniformly in $n,s,z$ that
$$
 \sum_{h=0}^n\sum_{j=0}^{h+1}
       |A_{h,j-1}(z)-A_{h,j}(z)|W_{n-h}(z;s+j\theta)
                   \ll 1/z.                                  \tag{8}
$$
For **fixed** $z$ the part $h>D$ tends to zero uniformly
in $n,s$ as $D\to\infty$.

Write $r_t=\log_2(Z_t(z)/z)$, $I_t=[r_t,r_{t+1})$, and
$u_t=|I_t|$. These intervals are ordered and disjoint, with
$$
 u_t=[T^tz\ {\rm odd}]\log_2(1+1/(3T^tz))<1.
$$
Group dates by the integer $m=\lfloor r_t\rfloor\ge0$.
In this band all intervals lie in $[m,m+2)$ and each
crossing has weight at most $2^{-m}/z$. A given $j$
can contribute on at most two dates of the band, since
$s+j\theta-\log_2 z$ has at most two integer translates
there. Work without the weight bound until summing bands.

First consider any consecutive segment of distinct sites
in the band. For $0<\delta<1$,
$$
 \#\{t:u_t\ge\delta\}\ll\delta^{-\rho},\qquad
 \sum_{u_t<\delta}u_t\ll\delta^{1-\rho},\quad
 \rho=H_2(\log_3 2)<1,                                      \tag{9}
$$
where $H_2$ is binary entropy. Indeed $u_t\ll1/T^tz$,
so the elementary estimate of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives the count. Summing it on dyadic length ranges gives
the second estimate.

For $J\le h=n-t<2J$ with $J$ dyadic, take the largest
convergent denominator $q\le J$ of $\theta$. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
the next denominator is less than $360q^\beta$, where
$\beta=133/10$, so $q\gg J^{1/\beta}$. In any block of
$q$ consecutive indices the points $j\theta$ have circular
spacing at least $1/(2q)$ by best approximation with the
preceding convergent. The case $q=1$ requires no spacing.

Each date with $u_t\ge\delta$ costs $O(J^{-1/2})$ by (7).
Removing these dates leaves $O(1+\delta^{-\rho})$ runs.
If the intervals of one run have total length $U$, they
form one interval on the line. Among $0\le j\le2J+1$
there are $O((1+J/q)(1+qU))$ incidences by the spacing
and the two-lift bound. This counts **all** its dates at
once. Each incidence costs $O(J^{-1})$ by (6). Summing
over runs gives the total block bound
$$
 O\left(J^{-1/2}\delta^{-\rho}
          +q^{-1}\delta^{-\rho}+\delta^{1-\rho}\right).
$$
Take $\delta=J^{-a}$ with $0<a<1/(\beta\rho)$ for $J>1$.
All three terms are negative powers of $J$, since
$\beta>2$. The bounded ages are immediate. These estimates
are summable and give a uniform tail on distinct segments.

## 3. Repeated visits

An orbit either has distinct sites throughout or has a
distinct initial segment followed by a periodic part.
Write $p$ for the least period and $k$ for the odd count
per lap. The increase per lap is $\alpha=p-k\theta>0$
since some site of the lap is odd. If $\alpha\ge1$ a
band contains at most $p$ periodic dates and they are
distinct. Otherwise put $D_0=p/\alpha$. A band contains
$O(D_0)$ consecutive periodic dates.

Use the distinct estimate on the periodic dates with
$h<p$. In an age block meeting $h\ge p$ one has $J\ge p/2$.
The remaining periodic intervals in the band and block
form one run of length at most
$\min(2,(1+J/p)\alpha)\ll\min(1,J/D_0)$. The run count
of Section 2 with no deletions gives cost
$$
                  O(q^{-1}+\min(1,J/D_0)).
$$
The first term is summable over dyadic $J$, as is $J/D_0$
for $J\le D_0$. Only a bounded number of larger blocks
meet the consecutive dates of the band. This proves the
uniform bound after restoring and summing $2^{-m}/z$.

For a fixed eventually periodic head, each fixed band has
finitely many dates. Each such date with $h>D$ costs
$O((1+D)^{-1/2})$ by (7). First discard the high bands
by the uniform geometric bound, then increase $D$.
For a head with distinct sites use the tail from Section 2.
This proves both assertions of (8).

## 4. Finite sets and fixed phases

Section 4 of the proof of L15862 gives
$\sum_{z:P(z)=z}1/z<\infty$, including heads divisible by
three. We may therefore discard $z>Z$ in (5) by (8).
For fixed $Z$ we may discard $h>D$ with vanishing error
as $D$ increases. The finitely many retained starts in
eventually periodic components have $Z_n(x)\to\infty$ by
the positive increase per lap. Their contributions tend
uniformly to zero. Since no orbit with distinct sites can
stay in or revisit a fixed finite set infinitely often,
the other starts escape. This proves (1).

On escape $\sum_t1/T^tx<\infty$ by L14150, so the formula
for $u_t$ gives $Q(x)<\infty$. A fixed phase then has
only finitely many thresholds in $[x,Q(x)]$, each crossed
at most once. Applying this to both fixed phases on each
finite set in (1) proves the first part of (2). With no
escape all those sets are empty, proving uniform decay.

## 5. A drop in finitely many shifts

Fix an escaping $x$ and let $s_n=\log_2 Z_n(x)$. For
fixed $Z,D$ and integer $l\ge0$ consider the contribution
of one escaping head $z$ to $V_{Z,D,n}(s_n+l\theta)$.
For given $h,j$ an infinite sequence of hits requires
$$
 \log_2 Q(z)-\log_2 Q(x)\equiv(j+l)\theta\pmod1,
$$
by convergence of both endpoints of the crossing from $z$.
For each $z$ there is at most one integer $j+l$ compatible
with this equality, by irrationality. Thus for fixed $l$
at most one $j$ survives in the upper limit. By (7) the
head contributes at most $C/z$ in that limit with $C$
independent of $Z,D,l$. We have passed to the limit only
on a finite list.

Choose $Z_0$ so that the sum of $C/z$ over heads beyond
$Z_0$ is less than $1/(4Q(x))$. Choose a positive integer
$K$ larger than all the possible nonnegative values of
$j+l$ for escaping heads up to $Z_0$. At $l=K$ none of
these heads can contribute in the limit, as $j\ge0$.
Consequently for **every fixed** $Z,D$,
$$
 \limsup_n V_{Z,D,n}(s_n+K\theta)\le1/(4Q(x)).
$$
Now take $Z,D$ retaining $x$ with upper limit of the error
in (1) less than $1/(8KQ(x))$. At every odd departure,
$V_{Z,D,n}(s_n)\ge1/Z_n(x)\ge1/Q(x)$ by the closed left
endpoint. Telescoping $K$ differences gives, at every
sufficiently late such date,
$$
 L_n(s_n)-L_n(s_n+K\theta)\ge1/(2Q(x)).
$$
This proves (3). Finally $3^{J_M(x)}2^{-M}Q(x)\ge T^Mx\ge1$,
giving $J_M(x)\ge(M-\log_2 Q(x))/\theta$. Thus (4) holds
and proves the converse in (2).
