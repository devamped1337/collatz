---
name: theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/joint_digit_mass
desc: |
  Compare low digit patterns and their empirical mass to binary
  transitions and trigonometric weights at one ordinary frequency.
  Doubling bounds limiting densities, and tripling excludes
  equality at the upper endpoint.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/joint_digit_mass

***

For [[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_index|L15457]] let $u\to\infty$, $u=o(N)$. Use the uniform
cube and $V_N$ from [the main proof](_proof.md). Write
$P_u=\Pr(\min A_N<u)\sim c_N C_u$ and $\sigma_N$ for
the ordinary Fourier probability in
[the representation proof](ordinary_frequencies.md), now
for the given mark. All little-oh estimates hold along any
such sequence.

## 1. Two normalized comparisons

Fix a finite union $F$ as in the main proof and use its digit
blocks $D=F_u$. For $S\subset[0,u)$ consider
$$
 \mathbf1_{\{A\cap D=\varnothing\}}(-1)^{|A\cap S|}.
 \tag{1}
$$
For the finite Walsh law its expectation is the normalized
inner product of the centered mark and the same mark after
flipping $S$ and refreshing $D$. Indeed the two operators
are diagonal in the Walsh basis. One minus that expectation
is the normalized squared difference, and the complementary
test vanishes off a low hit. At each fixed $u$, (2) of
[the main proof](_proof.md) identifies its $\Lambda$ integral
as the mean affine distance for that coupling. The uniform
low-word comparison there shows that the conditional
expectations of (1) under the finite law and under $\Lambda$
differ by $o(1)$ for growing $u$, after dividing by the
respective low-hit masses. This step allows all $S$.

Put $Z_D(\xi)=\prod_{i\in D}\cos^2(\pi2^i\xi)$,
$Z_u=Z_{[0,u)}$. For each fixed $M$ and $|h|\le M2^u$,
$$
 \int(1-\cos(2\pi h\xi))\,d\sigma_N
                   =c_N L(h)+o(P_u)
$$
uniformly, by [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]], $L(h)\ll_M\sqrt u$, Taylor's bound
and the wraparound error $O_f(M2^{u-N})$. Here
$L(h)=L(0,|h|)$. Each $Z_u^j$ for $j=1,2$ is the
characteristic function of a sum of $j$ independent differences
of uniform $u$-bit words. Its displacement has maximum atom
$2^{-u}$ or smaller and magnitude at most $2^{u+1}$.
Part (b) of [[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]] gives mean distance asymptotic to $C_u$
by domination as in the representation proof. Therefore
$$
 \int(1-Z_u^j)\,d\sigma_N\sim P_u,\qquad
 \int Z_u(1-Z_u)\,d\sigma_N=o(P_u).
$$
Let $\sigma^*$ be $\sigma_N$ weighted by $1-Z_u$ and
normalized. We have
$$
 \int\cos(2\pi h\xi)\,d\sigma^*
         =1-L(h)/C_u+o(1),\qquad |h|\le M2^u.
 \tag{2}
$$
Indeed $1-\cos(2\pi h\xi)\ll_M1-Z_u$. For
$\|\xi\|\le2^{-u}$ use displacements in
$[2^{u-3},2^{u-2}]$ in the difference representation to
obtain $1-Z_u\gg2^{2u}\|\xi\|^2$, where the norm is
distance to the nearest integer. Otherwise the geometric
sum gives $Z_u\le1/4$. The preceding integral bound controls
the cost of the weight in the complementary test.

## 2. Matching the block operators

For $|S|=o(u^{1/4})$, the conditional Walsh expectation of
(1) equals
$$
 \int Z_D(\xi)\prod_{i\in S}\cos(2\pi2^i\xi)\,d\sigma^*
       +o(1).
 \tag{3}
$$
It suffices to work at $N=u^2$ by Section 1. The Walsh side
agrees with the conditional $\Lambda$ expectation up to $o(1)$.
On the other side the integrand is an average of cosines of
integer frequencies at most $2^{u+1}$ in magnitude, so (2)
applies at both heights.

At this auxiliary height use the centered mark $g$ on the
cyclic cube. Let $P_D$ average over the bits in $D$, $X_S$
flip $S$, and $B_D$ convolve with the sum over disjoint
blocks $[l,v)$ of $2^l$ times the difference of two independent
uniform $(v-l)$-bit words, independently between blocks.
The last operator is a self-adjoint contraction with multiplier
$Z_D$. We claim
$$
 \langle g,X_S(P_D-B_D)g\rangle=o(P_u).
 \tag{4}
$$
Merge adjacent intervals. Enlarge and shrink each right
endpoint by $m=\lfloor\epsilon u\rfloor$ to form
$D^+,D^-$, using small fixed $\epsilon>0$ so all blocks
remain disjoint and nonempty. Positions beyond $u$ are
allowed. By nested projections
$$
 \|(P_{D^-}-P_{D^+})g\|_2^2
   =V_N\Pr(A_N\text{ hits }D^+\text{ and misses }D^-).
$$
Divided by $P_u$ the upper limit tends to zero with
$\epsilon$ by the finite-union result on the $2u$ scale.
One can sandwich rounding errors by fixed endpoint changes.
The Brownian hit test is continuous in these endpoints since
there is almost surely no zero at a specified positive time.

We have
$$
 \|(B_D-I)P_{D^+}g\|_2+\|B_D(I-P_{D^-})g\|_2
                       =O_f(2^{-m/2})
$$
with constants allowed to depend on the list. For the first
term, adding each block summand to a uniform point propagates
outside the enlarged block with probability $O(2^{-m})$,
including borrows. For the second, changing bits in $D^-$
changes $B_D f_1$ for bounded $f_1$ by $O(2^{-m}\|f_1\|_\infty)$.
Each block change can be absorbed into its uniform summand at
that total variation cost by translation. Take
$g_1=(I-P_{D^-})g$, $f_1=B_D g_1$ and write
$\|B_D g_1\|_2^2=\langle g_1,(I-P_{D^-})B_D f_1\rangle$.

Splitting $g$ by the two nested projections gives
$\|(P_D-B_D)g\|_2=o(\sqrt{P_u})$ after sending $\epsilon$
down to zero. Also $\|X_S g-P_{D^+}g\|_2=O_f(\sqrt{P_u})$
since each difference from $g$ is supported in Walsh
frequencies hitting the first $2u$ positions. In the remaining
inner product transfer $P_D-B_D$ to $P_{D^+}g$ and use the
first exponential estimate at fixed enlargement. Here
$P_u\asymp u^{-1/2}$, so these errors prove (4).

The inner product with $X_S B_D$ divided by $V_N$ is one
minus the normalized squared difference for the combined
displacement. Given the flipped signs and block translations
it is an additive displacement $h$ of absolute value at most
$2^{u+1}$ with at most $|S|$ prescribed bits. A zero shift
contributes no difference. Negative shifts use the same
[prescription proof](prescribed_bits.md) starting with
translation by $h$ and the two parity branches on signed
intercepts. The initial distance is unchanged by inversion,
and the log size bound uses $|h|$. Exclude nonpositive sites
and wrapping at cost $O(2^{u-N+|S|})$ in each conditional
sample. Thus (1) and (2) of that proof change the mean
distance from $L(h)$ by $O(|S|u^{1/4}+|S|^2)=o(\sqrt u)$
and give $A_*=O(\sqrt u)$. The normalized squared difference
is $c_N L(h)+o(P_u)$ uniformly. Average the signs and block
translations and apply (2). Their cosine average supplies
the multiplier in (3). Since one minus (1) vanishes off a
low hit, division by $P_u$ after (4) proves (3).

## 3. Binary transitions

Number the bits of the fractional expansion of $\xi$ from
zero, using the terminating expansion when possible. A
transition at $i$ means that bits $i$ and $i+1$ differ.
For a single block $D=[l,v)$ use $D^-$ as above and let
$D^{--}$ shrink the right endpoint by $2m$. A transition
in $D^-$ gives $\|2^l\xi\|\ge2^{-(v-l-m+1)}$ and therefore
$Z_D=O(2^{-2m})$ by the geometric sum. With no such
transition the first $v-l-m$ digits are equal, so
$Z_{D^{--}}\ge1-O(2^{-2m})$ by the same sum or its
difference representation. Any transition in $D$ gives
$Z_D\le1/2$ from its single factor. These facts imply
$$
 |\mathbf1_{\{\text{no transition in }D\}}-Z_D|
    \le Z_{D^{--}}-Z_D+O(2^{-2m}).
$$
Use (3) for the empty mask and the interval hit law, and
send $\epsilon$ to zero. The left side has mean $o(1)$
under $\sigma^*$. Summing errors gives the result for
unions. The full block shows that the probability under
$\sigma^*$ of no transition tends to zero.

Let $G_u$ be at least one such transition in $[0,u)$.
The integral of $1-Z_u$ over its complement under $\sigma_N$
is $o(P_u)$ by the last result. On $G_u$ we have
$Z_u\le2Z_u(1-Z_u)$. Section 1 therefore gives
$\sigma_N(G_u)\sim P_u$ and
$\|\sigma_N(\cdot\mid G_u)-\sigma^*\|_{\rm TV}\to0$.

For the joint law, take products of a fixed number of integrals
of continuous tests against the empirical digit measure. Expand
the moments over tuples of indices. Repeated indices contribute
$O(1/u)$. For distinct indices expand the membership indicators
in parity tests. Apply (3) with any fixed grid avoidance event
and replace $Z_D$ by the no-transition indicator. Each factor
of membership becomes
$(1-\cos(2\pi2^i\xi))/2=\sin^2(\pi2^i\xi)$ inside the
integral. This gives the mixed moments for the empirical
measure and the transition set from the card. The conditional
$\Lambda$ law has the same comparisons by Section 1.
Inclusion and exclusion on the grid and polynomial
approximation give the corresponding joint laws up to
$o(1)$ on continuous tests of finitely many integrals and
the grid pattern. All measures have mass at most one and
live on $[0,1]$, so these integrals determine their weak
limits. The occupied-cell approximation of the main proof
then gives joint comparison with Hausdorff distance on the
compact sets. Every limiting measure is dominated by Lebesgue
measure, by comparison with the whole grid Riemann sum.
It is supported on the limiting compact set, by the Walsh
description and closedness of the support constraint under
joint convergence.

## 4. Strict upper bound for the density

Under $\sigma^*$ set $c_i=\cos(2\pi2^i\xi)$. For any
consecutive window $J\subset[0,u)$ of length tending to
infinity let $U_J$ be the average of $c_i$ there and $V_J$
the average of $4c_i^3-3c_i$. From $c_{i+1}=2c_i^2-1$,
$$
 |J|^{-1}\sum_{i\in J}(c_i-U_J)^2
       =(1+U_J)/2-U_J^2+O(1/|J|).
$$
Every joint limit $(U,V')$ therefore has $-1/2\le U\le1$.
The two coordinates have the same law. Indeed the second
uses frequencies tripled, and
$|L(3h)-L(h)|\le2L(1,0)$ by conjugating translations by
multiplication by three in [[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]]. Expand any fixed moment
into cosines with $|h|=O(2^u)$ and use (2), then approximate
continuous functions by polynomials. On $U=-1/2$ or $U=1$
the displayed variance forces $V'=4U^3-3U=1$ by Lipschitz
continuity and Cauchy–Schwarz. Equality of the marginal laws
therefore excludes $U=-1/2$ almost surely.

Partition into consecutive windows of length $\lfloor\sqrt u\rfloor$
and discard the last fragment. All limit laws of
$M_J=(1-U_J)/2$ are supported on $[0,3/4]$ with no mass
at $3/4$. They form a compact collection by a diagonal
choice of windows. With $g_t(x)=(x-3/4+t)_+/t$ this gives
$$
 \lim_{t\downarrow0}\limsup_u\sup_J\mathbb E g_t(M_J)=0 .
$$
Indeed at fixed $t$ the test is bounded and continuous, and on
the compact collection its integrals decrease uniformly to
zero by monotone convergence of continuous functions to a
continuous limit. For any fixed partition of $[0,1]$ into
equal intervals $I$, Jensen bounds
$\sum_I |I|\mathbb E g_t(\nu(I)/|I|)$ for a limiting random
measure $\nu$ by the inner upper limit above. Apply Jensen
first to full windows within each interval, ignoring cut
windows at vanishing cost for fixed $t$. No endpoint has
positive limiting mass. Refine the partition and use
differentiation of integrals and bounded convergence. The
result bounds the integral of $\mathbb E g_t(q(s))$ for the
density $q$ of $\nu$. Since $g_t\ge1$ at and above $3/4$,
the asserted strict upper bound follows.

## 5. Mean density from a single shift

We give the short fair-bit argument needed for a power of
two. Put $h=2^i$, $n=\lceil i/\gamma+i^{3/4}\rceil$,
$m=n-i$, and let $D_j$ be the signed difference of odd
counts at date $j$ for $x,x+h$ on fair low bits. It is
zero through date $i$. We claim
$$
 L(h)\le(1+o(1))\sqrt{(1-\gamma)i/(\pi\gamma)} .
 \tag{5}
$$
First $L(h)=\mathbb E|D_n|+O(1)$. Indeed, conditioning
on the prefix leaves the mean distance unchanged. For the
ordered state at $n$ its normalized intercept is bounded by
$$
 U_n(x)+U_n(x+h)+2^{i-n}3^{\min(J_n(x),J_n(x+h))},
 \qquad U_n(y)=T^n y-3^{J_n(y)}2^{-n}y .
$$
The first two terms have bounded half moments by the
affine recursion with a fair parity word in each
marginal. The last is at most one except at binomial
tail cost $O(\exp(-c\sqrt i))$, and its log when positive
is bounded above by $O(i)$. Use the affine distance bound
of Section 1 in [the main proof](_proof.md).

Set $Y_t=D_{i+t}$, $0\le t\le m$. Given the past the
increment is either zero or a fair sign. Let $I_t$ be the
predictable indicator of the latter. For each integer $a$,
$$
 \sum_{t<m}\mathbb E[I_t\mathbf1_{\{Y_t=a\}}]
    =\mathbb E|Y_m-a|-|a|\le\sqrt m
$$
by telescoping and the second moment bound. At fixed
$\delta>0$ use
$H(s,z)=\mathbb E|z+\sqrt{(1+\delta-s)/2}\,G|$
for a standard normal $G$. It has $H_s=-H_{zz}/4$,
$H_{zz}\ge0$ and bounded derivatives of the positive
orders used below on $0\le s\le1$. Taylor expansion gives
$$
 \mathbb E H(1,Y_m/\sqrt m)-H(0,0)
 =\frac1{2m}\sum_{t<m}
     \mathbb E[(I_t-1/2)H_{zz}(t/m,Y_t/\sqrt m)]
     +O_\delta(m^{-1/2}).
$$
Replace $Y_t$ inside the derivative by $Y_{t-w}$ with
$w=\lfloor m^{1/4}\rfloor$, omitting $t<w$ at total
cost $o(1)$. On $|Y_{t-w}|\ge\epsilon\sqrt m$ condition
on the history at that earlier date. The two states are
odd affine in the unread quotient with slope ratio
$3^{Y_{t-w}}$. Modulo $2^{w+1}$ the least absolute
exponent is $|Y_{t-w}|$ since it is at most $m$ and
the order is $2^{w-1}$ for $w\ge2$. The order follows
by successive squaring from $\nu_2(3^2-1)=3$.
By [[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]] the conditional mean of $I_t-1/2$ is
uniformly $o(1)$ since $\epsilon\sqrt{m/w}\to\infty$.
Else $|Y_t|\le2\epsilon\sqrt m$ for large $m$.
Drop the nonpositive term and use the level estimate,
summing over these integers, for an upper bound
$O_\delta(\epsilon)+o(1)$. Let $\epsilon\downarrow0$.
As $H(1,z)\ge|z|$ and $H(0,0)=\sqrt{(1+\delta)/\pi}$,
sending $\delta\downarrow0$ proves (5).

For a singleton $S=\{i\}$ the $\Lambda$ mass of a hit is
$L(2^i)/2+O(1+i^{1/4})$ by (3) of the prescription proof.
Divide by $C_u\sim\sqrt{u/(\pi\gamma)}$ and use (5).
Summing against nonnegative continuous functions with
weight $1/u$ gives
$\mathbb E q(s)\le\tfrac12\sqrt{(1-\gamma)s}$ for almost
every $s$, by the joint comparison to $\Lambda$.
Integrating gives the bound on the expected fraction of
occupied positions.
