---
name: theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_proof
desc: |
  Bound large prime factors by matching products. Center
  prime phases at the sign character after subtracting
  durations within each endpoint. Transfer to time averages
  with a separate moment order for each size interval.
tags: []
sources: []
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_proof

***

For [[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_index|L15518]] use the estimates in
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|L15516]] and [[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_index|L15517]] to
compute the random prime moments. Then use the source and
truncation estimates of [[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]] and
[[theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_index|L14171]] to compare the two time samples
with those moments. Write $V$ for the endpoint vector
restricted to the chosen list.
Its second norm is $\sqrt{G_j}$. We first work at finite
input height $X$. Absolute convergence at each endpoint
and the uniform second-norm tails of L15516 allow passage
to $X=\infty$ at fixed depth and order.

## 1. Removing starts with a large prime

Take $0<\epsilon<1/2$ fixed and $Y=p^{1+\epsilon}$.
Write $V'$ for the part from inputs with a prime above
$Y$. In $\mathbb E\|V'\|_2^{2p}$ each such prime must occur
equally often on the two sides of the expansion. Indeed
these primes are free in both models and, for large $p$,
only the starts carry them. Each of the $p$ starts on
either side carries at least one. Ignore all other conditions
including the endpoint tests and take absolute weights.
The two date choices and the harmonic sums over small-prime
parts cost at most $(C\ln Y)^{2p}$ by
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_proof|L15516 (6)–(7)]].

Write $\Omega(m)$ for the total number of prime factors
with multiplicity and $d_p(m)$ for the number of ordered
factorizations into $p$ positive integers. The common
large-prime product gives the bound
$$
 \mathbb E\|V'\|_2^{2p}\le
 (C\ln Y)^{2p}\!
 \sum_{\substack{q\mid m\Rightarrow q>Y\\\Omega(m)\ge p}}
       \frac{d_p(m)^2}{m^2},
$$
where $q$ denotes primes. We have $d_p(q^a)\le p^a$ by
assigning each occurrence to one factor. Multiply by
$R^{\Omega(m)-p}\ge1$ with $R=Y/p$. The sum is bounded by
$$
 R^{-p}\prod_{q>Y}(1-p^2R/q^2)^{-1}\le R^{-p}e^{O(p)}.
$$
Indeed the largest ratio is at most $p/Y=o(1)$ and
$\sum_{q>Y}q^{-2}\ll1/Y$. Hence
$$
 \big\|\|V'\|_2\big\|_{2p}\ll\ln Y\sqrt{p/Y}=o(1).
$$
For the remaining smooth terms use the uniform upper bound
of L15517 with $\ell=\ln Y$, $h=\min(b,\ell)$. This proves
$$
 \big\|\|V\|_2\big\|_{2p}
       \le\sqrt{D_jR_j(b,\ell)}+o(h^{j/2}).                    \tag{5}
$$

## 2. Concentrating the small primes

Now take $Y=p^{1-\epsilon}$, $\ell=\ln Y$, $h=\min(b,\ell)$,
and $J=\lceil\ell^4\rceil$. For each free prime $q\le Y$
take the kernel
$$
 K_q=\frac1J\left|\sum_{a=0}^{J-1}
                (U(q)\overline{\chi(q)})^a\right|^2,
 \qquad K=\prod_{q\le Y,\ q\ {\rm free}}K_q .
$$
We have $\mathbb E K=1$ and $\ln\|K\|_\infty\le Y\ln J=o(p)$.
For a monomial with exponents $a_q$, averaging against $K$
gives zero if any $a_q\ne0$ above $Y$. Otherwise the average
is the value at $\chi$ times
$$
 \prod_{q\le Y,\ q\ {\rm free}}(1-|a_q|/J)_+ ,                 \tag{6}
$$
by expanding the geometric sums. If two is fixed, its value
already agrees with $\chi(2)=1$.

Before averaging, remove a common duration from each endpoint.
Fix $\delta>0$ and use the retained smooth terms of L15516.
At each represented endpoint choose one such term in advance,
with duration $H$, and multiply that entire coordinate of
$V$ by $U(2)^H$. Leave other coordinates unchanged. Denote
the result by $\widetilde V$. This does not change the norm.
On retained terms the new exponent at two is $O_\delta(h)$.
Also the retained starts have $\ln x=O_\delta(h)$ by the
construction in L15516, Sections 3–4, so the sum of absolute
exponents at odd primes is $O_\delta(1+h)$. This control
of the exponent at two is needed even at small starting
values when $n$ can grow arbitrarily fast.

Thus (6) is $1-o_\delta(1)$ uniformly on retained terms
as $h\to\infty$ for fixed $\delta$. Their positive norm
is $O(h^{j/2})$ by the positive comparison on the first
date and its shifted version on the second. An error
$o_\delta(1)$ per unit weight therefore costs
$o_\delta(h^{j/2})$ in second norm. All inputs containing
a larger prime average to zero. All other discarded terms
cost at most $\delta h^{j/2}$ both in the average and at
$\chi$, by positive domination. The rephasing is trivial
at $\chi$. By L15517 the smooth vector at $\chi$ has norm
$\sqrt{D_j R_j(b,\ell)}+o(h^{j/2})$. Hence
$$
 \|\mathbb E(K\widetilde V)\|_2
 \ge\sqrt{D_j R_j(b,\ell)}-(2\delta+o_\delta(1))h^{j/2}.
$$
Jensen's and Hölder's inequalities give
$$
 \|\mathbb E(K\widetilde V)\|_2^2
 \le\mathbb E(K G_j)
 \le\|K\|_\infty^{1/p}\|G_j\|_p .
$$
This right side is independent of the choice of references.
Let $\delta\downarrow0$ after taking the limit. The factor
$\|K\|_\infty^{1/p}$ tends to one.

For $\ell'\ge\ell$ monotonicity of $\rho$ and rescaling the
integrals give
$$
 1\le R_j(b,\ell')/R_j(b,\ell)\le(\ell'/\ell)^j.
$$
Combine the kernel lower bound with (5) and send
$\epsilon\downarrow0$. Since $R_j(b,\ln p)\asymp\min(b,\ln p)^j$
this proves (1) on the card, including $D_j=0$. The argument
works for an arbitrary height. In particular it does not
require $\ln X/\ln p\to\infty$.

## 3. Keeping a finite list for time averages

Here and below put
$$
 L=\ln B,\qquad J=\ln L,\qquad X_*=B^{1/(10p)},\qquad
 k=\lceil32\ln(2B+2)\rceil,\qquad r=\min(n,k).
$$
First take unrestricted height. At date $n+e$ keep just
$$
 x\le2^{20k},\qquad S^{r+e}x\le3^k .                           \tag{7}
$$
The vector error in second norm is $O_A(k^{-A})$ for every
$A>0$, pointwise on either sample. Both obey $|t|\le e^{k/10}$
for large $B$. Every $x\le X_*$ passes (7), since $Sx\le2x$
and $2^{k+1}B^{1/10}\le3^k$ for large $B$.

We give the details including endpoint one.
[[theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_proof|L14171 (4)]] or `frequency_truncation` in
`paper/parts/p04_backward_tree/inverse_frequencies.tex` uses
the deletion convention. On **all** positive odd sites define
$\alpha(x)=3x/(3x+1)$, $f(x)=1/x$, and
$$
 (L_t a)(y)=\sum_{Sx=y}\alpha(x)^{\mathrm i t}a(x).
$$
This operator contracts the first norm. For a path from
$x$ to $y=S^m x$ the product of the factors $\alpha$ is
$3^m x\,2^{-H_m(x)}/y$. Hence $d_n=L_t^n(L_t-I)f$
equals the two-date vector up to sign and the common
phase $(3^n/y)^{\mathrm i t}$ at each endpoint.

Use [[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|L14170 (1)–(4)]] or `mass_source` in
`paper/parts/p04_backward_tree/inverse_mass.tex`. Before any
endpoint deletion there are $\beta_0=f$, $\beta_i$ supported
on $x>3^{i-1}$ for $i>0$, and sources
$\sigma_i=L_t\beta_i-\beta_{i+1}-\mathbf1_{\{i=0\}}f$
such that
$$
 \begin{aligned}
 d_m&=\beta_{m+1}+A_m,\qquad A_m=\sum_{i=0}^m L_t^{m-i}\sigma_i,\\
 \|\beta_i\|_2&\ll(2/3)^{i/2},\qquad |\beta_i(x)|\ll 2^i/x,\\
 \|\sigma_i\|_1&\ll_A(1+i)^{-A-2}+(1+|t|)(2/3)^i .
 \end{aligned}                                                 \tag{8}
$$
Above the support cutoff the numerator $x\beta_i(x)$ for
$i>0$ is the difference of nonnegative periodic densities
of periods dividing $3^i$, each of mean one and maximum
at most $2^i$. Replacing $\alpha^{\mathrm i t}$ in the source
by $\alpha$ gives a source supported on $y\le3^i$.
The identity also holds at $i=0$ since the first density at
one is $\sum_{g\ge2,\ g\ {\rm even}}3\cdot2^{-g}=1$.

At date $r$ the real-weight sources transported another
$r-i$ steps stay through $2^{r-i}3^i\le3^k$. The change
of multiplier costs at most $(1+|t|)/(3x)$ per unit weight.
Consequently
$$
 \sum_{y>3^k}|A_r(y)|
 \ll(1+|t|)\sum_{i=0}^r2^i\sum_{x>3^k/2^{r-i+1}}x^{-2}
 \ll(1+|t|)(k+1)(2/3)^k .
$$
For $n\ge k$ the sources with $i>k$ have total first norm
$O_A(k^{-A})$ by (8), $\beta_{k+1}$ vanishes through $3^k$,
and $\|\beta_{n+1}\|_2\ll(2/3)^{k/2}$. For $n<k$ the part of
$\beta_{n+1}$ above $3^k$ has squared norm $O(2^{n+1}3^{-k})$.
Indeed its numerator has mean square $O(2^{n+1})$ on blocks
of length $3^k$ by the mean and maximum bounds. Sum the
squares against $x^{-2}$ over successive blocks. Thus
$L_t^{n-r}(\mathbf1_{\{y\le3^k\}}d_r)$ suffices in both cases.
Only summable errors were transported further.

At the retained sites through $3^k$, inputs above $2^{20k}$
have total gap sum greater than $18k$. The gap-list estimate
of L15516, Section 3, gives total first norm at most
$$
 O\left((1+k)4^{k+1}2^{-9k}(\sqrt2-1)^{-k-1}\right)
$$
by summing $1/y$ through $3^k$. This is exponentially small
and remains so under transport. This proves (7). We can
project onto either list or their union at date $n$.

## 4. Frequencies and the longest inputs

For any sublist of terms fixed independently of $t$, the
squared norm expands over pairs at the same endpoint. A pair
$(x,e),(z,f)$ has weight of magnitude $1/(xz)$ and frequency
$$
 \ln(3^ex/(3^fz))+d\ln2,\qquad d\in\mathbb Z .
$$
In the $q$th power at inputs at most $M$, frequencies have
the form $\ln(u/v)+d\ln2$ with $u,v$ positive odd and at most
$(3M)^q$. On the line the constant terms are precisely those
with $u=v$ and $d=0$. On the lattice they require just $u=v$.
These are exactly the matching prime exponents in the two
models.

Every other exponential has average $O((3M)^q/B)$ in
absolute value. For a frequency close to zero, move the
power of two to the appropriate side. The two unequal
integers are then within a factor two and at most
$2(3M)^q$, so the absolute logarithmic difference is
$\gg(3M)^{-q}$. Integrate the exponential on $[B,2B]$.
On the lattice use the nearest integer multiple of $\ln2$
and a geometric sum, with the same lower bound for nonzero
distance.

For retained starts above $B^{1/10}$ use a second moment
first. Split both inputs into dyadic octaves, with left
endpoints $Y\ge Z'$ after interchanging the two if necessary.
Fix $z,e,f$. The points $\log_2(3^ex/(3^fz))$ modulo one
are spaced by $\gg1/Y$. Within $[Y,2Y)$ this follows by
the derivative bound, including across the ends since
distinct integer inputs cannot have ratio two there and
$2x-x'$ has magnitude at least one for $x'<2Y$. Nonzero
distances to zero modulo one are also $\gg1/Y$ by the
integer comparison. Thus for either sample the nonzero
distances contribute
$O(\ln(2Y)/B)$ per octave pair. Indeed the sum of reciprocal
distances at fixed $z$ is $O(Y\ln(2Y))$ and the weights
are $1/(xz)$. Distance zero requires $3^ex=3^fz$ by
oddness. Even counting all such terms absolutely costs
$O(B^{-1/10})$ over the entire range.

There are $O(k)$ octaves. The mean square is therefore
$O(B^{-1/10}+k^3/B)$, whereas the pointwise second norm is
$O(k)$ by absolute summation. Interpolation gives cost in
$L^{2p}$ of the norm at most
$$
 O(k)(B^{-1/10}+k^3/B)^{1/(2p)}=o(1)
$$
since $p=o(L/J^2)$. The same proof holds for arbitrary
sublists above $B^{1/10}$ through $B^{10}$.

## 5. A different moment on each intermediate octave

For $X_*<x\le B^{1/10}$ use $O(L)$ consecutive intervals
$(N,2N]$ starting at $X_*$, truncating the last. The vector
$W_N$ on any one of them has pointwise norm bounded by an
absolute constant $C$ by harmonic summation. Set
$$
 q=\min\{p,\lfloor L/(4\ln(6N))\rfloor\}.
$$
For large $B$ this gives $1\le q\le p$, $(6N)^q\le B^{1/4}$,
and $q\ln N\gg L$. If $q=p$ use $N\ge X_*$, and otherwise
the floor costs at most a factor two.

Expand the mean of $\|W_N\|_2^{2q}$. The nonconstant terms
cost $O(C^{2q}B^{-3/4})$ by Section 4. For constant terms
require only that the products of starts agree after
removal of powers of three. Put $s=1/J$. Majorize $1/x$
by $N^{-s/2}x^{-1+s/2}$ within the octave. Sum the powers
of three independently by a geometric series and drop the
other restrictions. The constant terms cost at most
$$
 C_1^{2q}N^{-sq}\sum_{m\ge1}\frac{d_q(m)^2}{m^{2-s}} .          \tag{9}
$$
The logarithm of the Euler product is $O(q\ln(2J))$.
At primes $a\le16q^2$ use
$$
 \sum_{i\ge0}d_q(a^i)^2 a^{-i(2-s)}
 \le\left(\sum_{i\ge0}d_q(a^i)a^{-i(1-s/2)}\right)^2
 =(1-a^{-1+s/2})^{-2q}.
$$
Since $q\le L$, $a^{s/2}$ is bounded on this range.
Use the prime reciprocal bound in L15516 (6). For
$a>16q^2$ use $d_q(a^i)\le q^i$. The geometric ratios
$q^2a^{-2+s}$ are bounded away from one and their sum is
$O(q^2(16q^2)^{-1+s})=O(1)$ since $q^{2s}\le e^2$.

Now $q\ln(2J)=o(L/J)$ whereas $sq\ln N\gg L/J$.
Hence the mean at order $2q$ is at most $\exp(-c L/J)$
for some absolute $c>0$. Use the pointwise bound for the
remaining $2p-2q$ powers to obtain
$$
 \big\|\|W_N\|_2\big\|_{2p,B}\le C\exp(-c L/(2pJ))=o(1/L).
$$
This absorbs the sum over all intermediate octaves. If
$p=1$ the range is empty.

For inputs through $X_*$ compare the $p$th power of the
square directly. The discrepancy between the time mean and
the prime mean is at most
$$
 (C\ln(2X_*))^{2p}(3X_*)^p/B\le B^{-4/5}
$$
for large $B$ since $p\ln\ln(2X_*)=o(L)$. Taking $2p$th
roots costs $o(1)$ as $p=o(L)$. The triangle inequality
for discarded vectors proves (4) at unrestricted height.
For $X\le B^{10}$ use the same estimates directly on
$x\le X$, without (7). The bounds for full or partial
octaves hold for sublists, and the short inputs end at
$\min(X,X_*)$.

## 6. The sharp height boundary

Suppose $B^{10}<X<\infty$ and let $Q$ restrict to $x>X$.
The omitted vector, up to the phases in Section 3, is
$L_t^n(L_t-I)Qf$. Commuting $Q$ through (8) gives
$$
 L_t^n(L_t-I)Qf
 =Q\beta_{n+1}+
  \sum_{i=0}^n L_t^{n-i}\big(Q\sigma_i+[L_t,Q]\beta_i\big),
 \qquad [L_t,Q]=L_tQ-QL_t .
$$
Indeed the summand before transport is
$L_t Q\beta_i-Q\beta_{i+1}-\mathbf1_{\{i=0\}}Qf$, so the
sum telescopes. These identities hold sitewise by the
absolute gap bounds and $|\beta_i(x)|\ll2^i/x$. The last
$\beta$ term has bounded second norm.

The first norm of a commutator is at most the sum of
$|\beta_i(x)|$ on edges crossing the boundary $X$.
For $i\ge1$ this is $O((1+i)^{-2})$ by
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|L14170 (3)]]. For $i=0$ upward crossings
have $X/2<x\le X$. Downward crossings on
$(2^a X,2^{a+1}X]$ require $2^a\mid3x+1$, so at most
$X+1$ inputs qualify and cost $O(2^{-a})$.

For $3^i\le X$ only the change from the real multiplier
can contribute to $Q\sigma_i$. Every parent of a site
above $X$ exceeds $X/2$, giving first norm
$O((1+|t|)2^i/X)$. Sum this up to $\lfloor\log_3 X\rfloor$
and use (8) thereafter. The total first norm is
$$
 O(1+(1+|t|)X^{\log_3 2-1})=O(1)
$$
on both samples because $|t|=O(B)$ and
$10(1-\log_3 2)>1$. First norm contraction on these
summable errors proves the bounded cost in (4) relative
to the unrestricted comparison. Here $X>X_*$, so the
prime vector in (4) has the same cutoff in both cases.

## 7. Joint limits and maxima

In (4) the prime height uses the effective depth
$b_*=\min(b,\ln X_* /(2\kappa))$. Since
$\ln X_*/\ln p\to\infty$ for growing orders in range,
$R_j(b_*,\ln p)\sim R_j(b,\ln p)$. Indeed if $b_*<b$
both integrals after rescaling extend to an upper endpoint
tending to infinity and their integrands are integrable.
The bounded error in (4) is negligible on the diverging
scale $\min(b,\ln p)^{j/2}$. Applying (1) and squaring
proves (2), including the case $D_j=0$.

Take $p=\lfloor L/J^3\rfloor$. Then $\ln p\sim J$.
If $J\ge(2\kappa-o(1))b$, the integral formulas give
$R_j(b,\ln p)\sim\kappa^2 b^j$. The norm bounds the maximum
from below. The unrestricted frequency bound of L15517
gives the other direction and proves (3). The functions at
finite depth are continuous by uniform second-norm
truncation, so the interval maximum exists.
