---
name: research/models_computation/prime_lifts/sparse_words
desc: |
  The frequency estimate in the reported visit argument.
  Small rational denominators have a small total reciprocal
  weight even when many binary cells are sampled.
tags: []
sources:
  - "P. Corvaja and U. Zannier (2005), rational Subspace Theorem on page 741"
created: 2026-12-26T08:33:27Z
updated: 2026-12-26T08:33:27Z
---

# research/models_computation/prime_lifts/sparse_words

***

This is the arithmetic step of the
[[research/models_computation/prime_lifts/_index|reports on prime lifts]].
Write $X=2^B$, $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$R=\lceil B^{2/3}\rceil$. Use a nonnegative weight on
$X<n\le2X$ with an expansion
$$
 W_0(n)=\sum_{\substack{q\le X^{1/4}\\q\ {\rm odd}}}
             \sum_{b\bmod q} c_{q,b}{\bf1}_{n\equiv b\bmod q},
 \qquad \sum_b|c_{q,b}|\le X^{o(1)},\qquad
                     \sum_{q,b}c_{q,b}/q=1 .                    \tag{1}
$$
The constant weight one is allowed. On every interval of
length $H=\lfloor X^W\rfloor$, $1/2<W\le1$ fixed,
its mean is $1+O(X^{1/4+o(1)}/H)$ by counting residues.
A uniform word of $\lfloor B/3\rfloor$ low bits on the
whole octave also has total variation error
$O(2^{\lfloor B/3\rfloor} X^{-3/4+o(1)})$ by oddness of $q$.

## 1. Observations

Take a fixed number of groups $c$ with nonnegative integers
$e_c=O(B)$ and distinct limits of $e_c/B$.
At positive even dates $t_i\asymp B$ in group $c_i$, observe
$$
          P_i=3^{e_{c_i}+t_i/2-R}2^{-t_i}n .
$$
Keep $\lfloor P_i\rfloor\bmod 2^{l_i}$ and the cell of the
fractional part in a partition into $X^{o(1)}$ intervals
allowed to depend on that word. Here $l_i$ are positive
integer lengths. Suppose
$$
              \gamma t_i-\theta e_{c_i}\le (W-\rho)B
$$
for some fixed $0<\rho<W$. Within a group require consecutive
runs $[t_i,t_i+l_i)$ to have gaps at least a fixed positive
multiple of $B$.

For a sufficiently small fixed $a>0$, if
$\sum_i l_i\le aB/2$, the observations in every full interval
of length $H$ have total variation error $o(1)$ from
independent uniform words and independent uniform fractions.
Normalize (1) in that interval. Choose $a$ small for $W,\rho$,
the gaps between limiting exponents and the lower bounds
for $t_i/B$. It can be fixed before the number of runs and
the positive gaps between them, which are then held fixed
as $B\to\infty$. For one run the choice need not depend on
the lower bound on $t_i/B$ either.

## 2. Spacing

Choose $v>0$ small after fixing the number of runs and
all gaps, with $v<a$. For integer vectors in the box
$|h_i|\le 2^{l_i} X^v$, consider
$$
       \omega_{\mathbf h}=\sum_i z_i,\qquad
       z_i=h_i3^{e_{c_i}+t_i/2-R}2^{-t_i-l_i}.
$$
We use
$$
          \|\omega_{\mathbf h}\|\ge X^{100a}/H
                      \quad(\mathbf h\ne0),                    \tag{2}
$$
where the norm is distance to the nearest integer.
This holds also on dilating the box by $X^v$. Require
$400a<W$, $120a<\rho$ and choose $v$ so that even the
dilated box has size $\le X^{a+o(1)}$ and $2v$ is less
than each normalized gap and initial date. Discard zero
coordinates. With the ordinary, 2-adic and 3-adic absolute
values the product of the norms of all coordinates over
all three places is at most $X^{a+o(1)}$, by the bound on
$\prod_i|h_i|$. Clearing a common power of two preserves
the product and gives integral coordinates of size $X^{O(1)}$.

Here and below use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
A product of independent rational forms at the three places
bounded by $X^{-c}$ for fixed $c>0$ implies a fixed rational
dependence on a subsequence. The dimension is fixed and
the height bound permits a fixed positive exponent in the
theorem. In dimension one the product formula gives a
contradiction directly. All choices of supports and of
forms from finite lists can be fixed on subsequences.

There is no such dependence among the $z_i$. Within one
group the valuations at two are separated by the gaps,
since $v_2(h_i)\le l_i+2vB$. For a minimal dependence
involving two groups, the product over places of the
largest norm on its support is at least $X^{c_0}$ with
$c_0>2a$. To see this write $z_i=h_i2^{u_i}3^{p_i}$.
The binary log of the product is at least
$$
  \max_i(u_i+\theta p_i)-\min_i u_i-\theta\min_i p_i-2aB .
$$
If two dates from different groups differ by less than
half the limiting separation of their $e_c/B$ times $B$,
the exponents at three still differ by a fixed fraction
of $B$. Otherwise those at two do, since all $l_i\le aB/2$.
Take $a$ sufficiently small for these separations.
Eliminate one variable by the dependence. At each place
use all original coordinates except a largest there,
independent forms on the remaining variables by minimality.
The product is at most $X^{a-c_0+o(1)}$, contradicting
minimality by the theorem.

At two or infinity any fixed nonzero rational combination
of the $z_i$ therefore has norm at least $X^{-3a}$ times
the largest norm on its support for large $B$. Otherwise
replace that coordinate at that place by the combination
and apply the same theorem.

If the nearest integer to the sum is zero, a largest
ordinary norm is at least $X^{-W+\rho-a+o(1)}$, proving
(2). A nonzero nearest integer $M$ cannot be a fixed
rational combination of the $z_i$, by the bound at two
and $t_i-2vB>3aB$. For a single coordinate one just uses
$t_i-2vB\gg B$ and its exact 2-adic norm, independently
of $a$. Append $M$ to the coordinates and replace a largest
ordinary $z_i$ at infinity by the difference from $M$ of
the sum. Since $|M|\ll\max_i|z_i|$, the product is at most
$X^{a+o(1)}\|\omega_{\mathbf h}\|$. Failure of (2) would
give a dependence by the theorem. This proves (2).

## 3. Small denominators

In the undilated box suppose some nonzero indices have
been assigned reduced fractions modulo one with
$$
           q_{\mathbf h}\le X^{4a},\qquad
       \|\omega_{\mathbf h}-b_{\mathbf h}/q_{\mathbf h}\|
                                             \le X^{40a}/H .
$$
For some $c>0$ depending on $a,v$ the report uses
$$
                           \sum_{\mathbf h}1/q_{\mathbf h}
                                    \le X^{-c}.                 \tag{3}
$$

Put $L=\lfloor X^{v/2}\rfloor$. Equal rational sums modulo
one of at most $L$ terms on either side force equal index
sums, by (2) on the dilated box. In particular $q_{\mathbf h}>L$
by comparison with the empty sum. If $M_q$ indices have
denominator $q$, their $L$-fold sumset has size at least
$L(M_q-1)+1$ when nonempty, by lexicographic order and
$|A+B|\ge |A|+|B|-1$. But the rational sums have at most
$q$ values and determine the vector sums. Thus $M_q/q\le2/L$.

Let $\mu_d$ denote the sum of $1/q_{\mathbf h}$ on multiples
of $d$. Suppose $\mu_1\ge X^{-c}$ and choose $d$ maximizing
$d^\epsilon\mu_d$ for small fixed $\epsilon>0$. Then
$$
              \mu_d\ge X^{-c-4a\epsilon},\qquad
                    \mu_{dt}\le t^{-\epsilon}\mu_d .
$$
Among these multiples a dyadic range
$V\le q_{\mathbf h}/d<2V$ carries mass $\gg\mu_d/B$.
Necessarily $V\ge X^{v/4}$ by the fixed-denominator bound.
Take $s$ least with $V^s\ge X^{4a}$, so
$s\le s_0=\lceil16a/v\rceil+1$. Here choose $c,\epsilon$
so that $c+4a\epsilon<\min(v/8,a/(2s_0))$.

Make $s$ independent draws on that range with weights
proportional to $1/q_{\mathbf h}$. With probability
$1-o(1)$ every pair of $r_i=q_i/d$ has gcd at most
$X^\lambda$ for any fixed $\lambda>0$. Indeed, conditioning
on one factor, each of its $X^{o(1)}$ divisors $t>X^\lambda$
divides the other with probability $O(B)t^{-\epsilon}$.
The elementary divisor bound used here follows by bounding
$a'+1\le p^{\epsilon' a'}$ for all exponents $a'$ at all
sufficiently large primes, with a constant factor at the
finitely many smaller primes, for any $\epsilon'>0$.

For such tuples the denominator $D$ of the rational sum
satisfies
$$
        D\ge\frac{\prod_i r_i}{\prod_{i<j}(r_i,r_j)^2}
                                            \ge X^{3a}
$$
when $\lambda$ is sufficiently small. At a prime with
unique positive maximum exponent, the largest denominator
power survives addition. In case of a tie the exponent
on the right is nonpositive. Also
$\ell={\rm lcm}(q_i)\le d(2V)^s\le X^{12a+o(1)}$ by
minimality of $s$. Equal index sums now give equal rational
sums, since the approximation error is smaller than
the spacing $X^{-24a-o(1)}$. There are at most $X^{a+o(1)}$
sums by the size of the $s$-fold box.

For each sum, count denominator tuples of lcm $\ell$,
a multiple of $D$. There are at most $X^{o(1)}$ tuples at
each $\ell$. Given the denominators, there are at most
$\prod_i q_i/\ell$ numerator tuples because addition on
the product of the residue groups has image of order $\ell$.
Each reduced fraction determines its index by (2). After
weighting by $\prod_i1/q_i$, summation over $\ell$ costs
at most $X^{o(1)}/D$. Thus the total weight of the good
tuples is at most $X^{-2a+o(1)}$, contradicting the lower
bound $\gg_s(\mu_d/B)^s$. This proves (3).

## 4. Counting on a bin

For each nonzero $\mathbf h$ in the box, take a reduced
Dirichlet approximation $b/d$ to $\omega=\omega_{\mathbf h}$
with
$$
       1\le d\le Q=\lfloor H X^{-12a}\rfloor,\qquad
               |\omega-b/d|\le1/(dQ)
$$
modulo one. This follows by pigeonholing $Q+1$ multiples
in $Q$ arcs. For the average of $W_0(n)\exp(2\pi i\omega n)$
on the bin, (1) and geometric summation give the bound
$$
 \frac{X^{o(1)}}H\sum_{q\le X^{1/4}}
        \min(2H/q,1/\|q\omega\|)
       \ll X^{o(1)}\left(\frac1d+\frac{X^{1/4}}H+\frac dH\right).
$$
Indeed in blocks of length $\lfloor d/2\rfloor$ distinct
multiples have spacing at least $1/(2d)$, and in the initial
block they have at least this distance from zero too.
The reciprocal distances apart from one exceptional term
per later block cost $O(d\ln(2d))$ per block. The exceptions
cost $O((H/d)\ln X)$ together. For $d=1$ use the trivial
bound. Summing over the box gives $o(1)$ by its size and
(3) on $d\le X^{4a}$.

Apply this to the torus with coordinates $P_i/2^{l_i}$
modulo one. Smooth any bounded test of the retained labels
by independent Fejér kernels of degrees
$\lfloor 2^{l_i}X^v\rfloor$. Its Fourier coefficients are
bounded by the supremum norm. Thus the preceding sum gives
the comparison with independent uniform circle variables
for the smoothed test. The chance of a smoothing displacement
larger than $2^{-l_i}X^{-v/2}$ is $O(X^{-v/2})$ by integrating
the kernel bound $O(1/(\text{degree}\cdot\|x\|^2))$.
Neighborhoods of this radius at the label boundaries have
uniform mass $O(X^{-v/2+o(1)})$ per coordinate. For the
sampled mass use the smoothed indicator of double-radius
neighborhoods, which is at least $1-o(1)$ throughout the
smaller neighborhoods. This removes smoothing uniformly
on bounded tests and finishes the comparison.
