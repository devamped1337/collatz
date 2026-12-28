---
name: theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/products
desc: |
  Keep the starting integers fixed and sample the multipliers
  from two octaves of integers or primes. Control independent
  weights and an interval chosen by the first factor. Partial
  summation gives the signed bound and the square profiles.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/products

***

Here we prove the [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_index|prescribed-start assertions of L15444]].
We assume the finite-place rational Subspace Theorem.
The [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/affine_labels|comparison of affine labels]]
uses it to erase ternary classes. We also use the Fourier
approximation in
[[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_proof|L14379, proof §3]]
on binary cubes under the same hypothesis.
Prime estimates are in the [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/sieve|sieve bounds]].

## 1. The weighted assertion

Let $q,j$ be independent uniform samples in $[M,2M)$,
$[W,2W)$ respectively, choosing all integers or all primes
in each interval. Put $X=MW$. Fix the finite defect set
and a tuple of labels. Write
$$
 G(n)=1_{\{(\Lambda(a_i+D_i n))_i\ \text{is the tuple}\}}
                  -\nu_X(\text{tuple}),
$$
where $D_i+a_i=X^{o(1)}$, and $\nu_X$ is the Brownian law
of the labels on the card. We will show
$$
      \mathbb E_{q,j} u_q v_j 1_{\{j\in I_q\}}G(qj)=o(1)        \tag{1}
$$
uniformly in unit-bounded complex weights and intervals
$I_q$. This suffices for all unit-bounded tests, even
varying ones. On each fixed finite list of tuples we may
sum the errors. Outside that list use (1) without weights
or cuts to bound the actual mass by the target mass plus
$o(1)$. Both tails can be made arbitrarily small since
the marginal target laws are fixed and countable.

Write $D_i=2^{h_i}3^{k_i}c_i$ with $(c_i,6)=1$. At any
$n\asymp X$ the label can be read after $h_i$ actual steps,
giving the argument
$$
 A_i n+b_i,\qquad
 A_i=c_i3^{k_i+J_{h_i}(a_i)},\qquad b_i=T^{h_i} a_i.             \tag{2}
$$
Indeed the first $h_i$ parities are fixed by $a_i$, and
all sites up to this time are at least $n$. The slopes
are odd, $A_i+b_i=X^{o(1)}$. The one-variable comparison
therefore gives average $o(1)$ for $G$ on any fixed
positive interval scaled by $X$, even with a unit-bounded
mask constant on $X^{o(1)}$ intervals.

Pass to a subsequence where $\ln M/\ln X$ converges.
The endpoint limits and interior limits require different
estimates. In all cases the estimates tend to zero along
every such subsequence.

## 2. One smaller factor

At an endpoint limit write $R$ for the larger scale,
$S=R^{o(1)}$ for the smaller, and $r,s$ for their variables.
First allow an interval $J_s$ of the large variable to be
chosen by the smaller. For any $|w_s|\le1$ it suffices to
prove
$$
 \mathbb E_r|P(r)|=o(1),\qquad
        P(r)=\mathbb E_s w_s 1_{\{r\in J_s\}}G(sr).             \tag{3}
$$

Take integer $r$ first. Omit $v_2(s)>K$ for fixed $K$ at
cost $O(2^{-K})+o(1)$ by counting, with zero loss for large
primes. Expand the second moment of the remaining sum.
For each $s$ remove the binary prefix of $D_i s$ as in (2).
Writing $c(s)=s/(2^{v_2(s)}3^{v_3(s)})$, the new odd slopes
have parts $c_i c(s)$ prime to six. Their exponents at three
gain $v_3(s)$ in common and extra counts between zero and
$K$. The within-group scaled differences thus have the same
finite limits or diverge with the same signs as in $\nu_X$,
since $\ln R\sim\ln X$. The continuity and separation
argument in [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/affine_labels|the comparison, §1]]
gives an $o(1)$ change in partition probabilities.

Omit pairs $s,s'$ for which $c_i c(s)=c_{i'}c(s')$ for
any $i,i'$. For fixed $s$ there are boundedly many possible
$c(s')$ and $O((1+\ln S)^2)$ such $s'$, a negligible
fraction in either family since $S\to\infty$. For all
remaining pairs the two systems in the comparison are
independent. Use (1) of that comparison with one variable,
scale $R$, and the cut $J_s\cap J_{s'}$. The centered cross
term tends uniformly to zero by the sequential form of the
comparison. Increase $K$ to get $\mathbb E_r|P(r)|^2=o(1)$
on integers.

For prime $r$ add $u$ uniform on $0\le u<H=\lceil(\ln R)^3\rceil$.
For fixed $s$, replacing $r$ by $r+u$ costs $o(1)$ in first
mean uniformly. The two interval endpoints and the octave
endpoints cost $O(H\ln R/R)$, extending $P$ by zero.
After removing the prefix of $D_i s$, the shifts of the
sites are $R^{o(1)}$. The post-prefix slopes are odd.
At $m=\lfloor(\log_2 R)/2\rfloor$ bits, each residue of
$r$ has probability $O(2^{-m})$ by the one-form prime
bound of [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/sieve|§1 of the sieve estimates]]
with $d=2^m$, $N\asymp R/2^m$. Even residues do not occur.
Thus [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives agreement by $m$ except with probability $o(1)$,
before reaching the defect set. By (4) of the sieve
estimates and Cauchy–Schwarz the first mean of $|P(r+u)|$
tends to zero by the integer second moment. This proves (3).

When the larger variable chooses an interval of the
smaller one, split the smaller sample in order into a fixed
number $K'$ of consecutive pieces of sizes differing by
at most one. Retaining just whole pieces costs at most
$2/K'+o(1)$. On each piece absorb its indicator in $w_s$.
The decision to include it depends only on $r$, so (3)
applies with no cut on $r$. Then increase $K'$.
This handles both orientations in (1).

## 3. Two factors of power size

Suppose $M,W\ge X^\epsilon$ for fixed $\epsilon>0$.
Write $A_H G(n)=H^{-1}\sum_{u=0}^{H-1}G(n+u)$.
First replace $G$ by $A_H G$ in (1), where
$H=\lfloor X^\tau\rfloor$, $0<\tau<\epsilon/10$.

Condition on the smaller factor, omitting its valuations
at two greater than $K$ at cost $O(2^{-K})+o(1)$.
At $m=\lfloor(\log_2\max(M,W))/2\rfloor$ bits, the larger
factor has mass $O(2^{-m})$ per residue as above. By (2)
each post-prefix argument has mass $O(2^K 2^{-m})$ per
residue. For each shift $u$ the change is $A_i u$ of
size at most $X^{\tau+o(1)}$. By L14135 the total error
of the replacement is
$$
                O(2^{-K}+2^K\sqrt\tau)+o_K(1).                 \tag{4}
$$
This uses the original positive sample to bound the error
in the weighted sum. Again all inspected sites remain above
the finite defects. For any further error $E(n)$ inside
$A_H$, (6) of the sieve estimates and Cauchy–Schwarz give
$$
 \mathbb E_{q,j} A_H |E|(qj)
  \ll_{\tau,\epsilon}
        \left(X^{-1}\sum_{X/2\le n\le6X}|E(n)|^2\right)^{1/2}.    \tag{5}
$$

For $L=\lfloor X^{1-\sigma}\rfloor$ we have
$$
 \lim_{\sigma\downarrow0}\limsup_{X\to\infty}
              X^{-1}\sum_{X/2\le n\le6X}|A_L G(n)|^2=0.         \tag{6}
$$
Indeed take any sequence $\sigma\to0$ from above and
partition $[X/2,8X]$ into intervals of length
$\lfloor L/\ln X\rfloor$ and a possible remainder.
Their number is $X^{o(1)}$. By §1 with the signs of
the cell totals, the sum of absolute totals is $o(X)$.
Each whole cell occurs in at most $L$ moving windows and
the two partial cells cost $O(1/\ln X)$ per average.
This gives the first norm bound, hence the second since
$|G|\le1$. The sequential conclusion implies (6).

For any fixed $\zeta,\kappa>0$ there is a trigonometric sum
$P(n)=\sum_\xi b_\xi e(\xi n)$, $e(v)=\exp(2\pi i v)$, with
$$
 \sum_\xi |b_\xi|\le X^\kappa,\qquad
 \left(X^{-1}\sum_{X/2\le n\le8X}|G(n)-P(n)|^2\right)^{1/2}
                    \le\zeta .                                 \tag{7}
$$
Here we need the **second** norm in L14379's approximation.
We detail why its construction supplies this. For one fixed
label indicator on $[0,2^b)$, use 'A rounded terminal mark'
and 'Expansion of the rounded mark' in
`paper/parts/p02_two_starts/erased_digits.tex`,
with auxiliary erased interval $[0,1/2)$ and fixed
$0<\delta<1/4$. The first error has arbitrarily small
probability and bounded size. At fixed grids and strips
the second has second norm $O(m^{-1/8})+o_m(1)$ for $m$
cells per retained interval. The number of summands and
their supremum bounds are fixed at these choices.

As in L14379 §3, each terminal factor is constant on at most
$2^{\delta b+o(b)}$ intervals. The selected words in any
one summand have total bit length $O(m^{-1/4}b)+O_m(1)$.
Each word assignment tests an interval after integer
multiplication modulo a power of two with log size $O(b)$.
Indeed a length $l$ word at even date $t$ is the residue
of $\lfloor 3^{t/2-\lceil b^{2/3}\rceil}x/2^t\rfloor$
modulo $2^l$, where the retained dates start a positive
fraction of $b$ from zero. The Fourier coefficient sum of
an interval on a cycle of order $D$ is $O(1+\ln D)$ by
the geometric sum, and composition with multiplication
cannot increase it. Expanding over word assignments and
terminal intervals therefore costs at most
$2^{(\delta+O(m^{-1/4}))b+o(b)}$ in coefficient sum.
Take $\delta$ small, then the grids and strips, then
$m$ sufficiently large. This gives any desired positive
exponent and second norm tolerance, with a supremum bound
independent of $b$.

For argument (2) use a cube of size comparable to $A_i X$
covering all $A_i n+b_i+v$, $0\le v<A_i$, in (7).
Average both the approximation and indicator over $v$.
The filled intervals are disjoint, so Jensen bounds the
second norm error by a constant times the cube error.
Returning from the averaged indicator to the actual
one costs $o(1)$ in second norm by L14135 with
$\lfloor(\log_2 X)/2\rfloor$ bits, since $A_i$ is odd
and subpower. Substitution and averaging do not increase
the coefficient sum. Multiply the approximations, choosing
each tolerance to pay for the fixed supremum bounds of the
previous factors in the telescoping error. Divide the
exponent budget among the factors with slack since each
cube has size $X^{1+o(1)}$. Subtract the constant to get (7).

## 4. The bilinear exponential sums

Take $0<\sigma<\tau$ and $\kappa=\sigma/16$. Replace
$A_H G$ by $A_H(P-A_L P)$. By (5) the error in upper
limit is bounded by
$$
 C_{\tau,\epsilon}\big(o_{\sigma\downarrow0}(1)+O(\zeta)\big),
$$
using (6) and (7) on $A_L G+(1-A_L)(G-P)$.
Here $1$ denotes the identity operator. This is why
$\sigma,\zeta$ must be decreased at fixed $\tau$.

For $|\xi|\le1/2$ the multiplier of $A_H(1-A_L)$
is $O(X^{-\sigma/2})$ outside
$$
                   X^{-1+\sigma/2}\le|\xi|\le X^{-\tau/2}.
$$
Indeed use $O(L|\xi|)$ for the long difference near zero
and $O(1/(H|\xi|))$ for the short average away from zero.
Inside the band let $D=\lfloor1/|\xi|\rfloor$ and $S$
be the unnormalized sum in (1) with $e(\xi qj)$ in place
of $G(qj)$. Cauchy–Schwarz in $j$ removes $v_j$ and
allows enlarging the outer sum of squares to all integers.
The intersection of the two cuts is still an interval.
Counting at most $O(M)$ pairs at each difference gives
$$
 \frac{|S|^2}{(MW)^2}\ll
   \frac1M+\frac1{MW}\sum_{r\le 2M,\ r\ge1}
                         \min(W,1/\|r\xi\|)
 \ll \frac1M+\frac1D+\frac{\ln(2D)}W+\frac{D\ln(2D)}{MW}.
$$
The norm denotes distance to an integer and a zero
distance uses $W$. In each block of $\lfloor D/3\rfloor$
differences the phases are separated by $\gg1/D$ on
the circle, giving $O(W+D\ln(2D))$ per block. Since
$X^{\tau/2}/2\le D\le X^{1-\sigma/2}$ this absorbs both
the $O((\ln X)^2)$ cost in normalizing the unsquared sum
for prime samples and the coefficient sum in (7).
The outer band bound absorbs (7) too. Thus the replacement
gives $o(1)$ at fixed parameters. Take the upper limit
in $X$, decrease $\zeta,\sigma$ and then $\tau$, and
finally increase $K$ in (4). This proves (1).

## 5. The exact representatives

In (1) take $v_j=1$ and choose each interval and the
phase $u_q$ to realize the maximum absolute sum. This
puts the interval supremum inside the $q$ average, with
the full size of the $j$ sample as denominator. With
the full interval, summing over finite sets of tuples
and controlling the tails as in §1 gives convergence in
mean total variation of the conditional label laws.
Continuous tests on the compact box of $f$ values follow
by uniform approximation as in the [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_proof|main proof, §1]].
One may insert the two restriction indicators into the
weights before choosing signs. Normalizing on the retained
sets costs only the reciprocal of the product of the two
retained fractions. This includes the square difference
test, whose expectation under $\nu_X$ equals $2V\rho_X$
by independence on distinct clusters.

Take $D+a=M^{o(1)}$, $Q=Dq$. Eventually $a\le Q$.
The constant mark contributes $O(1)$ to $L_Q(a)$ by
integral comparison. For $g=f-b$, truncate the defining
sum at $M^C$ for sufficiently large fixed $C$. The
remaining tail and the ordinary centered sum above $Q$
cost $o(1)$ uniformly by §1 of the main proof.
The restricted sum at the specified integer is
$$
         \sum_{1\le j\le(M^C-a)/Q}\frac{g(a+Qj)}{j+a/Q}.
$$
On a dyadic block $W\le j<2W$, including a partial last
one, the expected absolute contribution is $o(1)$ as
$M,W\to\infty$ by (1) and partial summation. This is
uniform once both parameters are large by the sequential
assertion. The bounded initial blocks cost $O(1)$ at any
fixed initial cutoff. The $O_C(\ln M)$ blocks thus cost
$o(\ln M)$ in first mean and $O(\ln M)$ pointwise,
giving every fixed finite power after normalization.

For $D=1$ the maximum over $1\le a\le2^l$ may be taken
inside this mean for $l=o(\sqrt{\ln M})$.
On each growing block the whole interval of offsets agrees
in both site and count by
$m=\lfloor(\log_2\max(M,W))/2\rfloor$ except with probability
$o(1)$. Indeed use 'Coalescence of the whole interval'
(`short_intervals_window`) in
`paper/parts/p02_two_starts/short_intervals.tex`
at $X=2^m$. Its finite-time upper bound on the fraction
of bad low words is $O((1+l)/\sqrt m)$. Apply the residue
mass bound used for (4) to $qj+1$ and let $K$ increase.
On agreement the discrepancy in $f$ between any two
starts is $O(2^m/(MW))$ by the defect bound. Thus in
the interval averages used above one can compare all
$a$ to one at once, before partial summation. The cutoff
estimate was uniform in $a$.

For two prescribed starts with common $D$, reflection gives
the target mean squared mark difference on the block
$$
       2V\operatorname{erf}
       \left(\Delta\sqrt{\gamma/\log_2(MW)}\right),              \tag{8}
$$
where $\Delta=|J_{v_2(D)}(a)-J_{v_2(D)}(a')|$.
In the weighted sums through $M^\lambda$, (1) and partial
summation again give $o(1)$ error per growing block for
weights $1/j$ on integers or $\ln j/j$ on primes, and
$o(1/\ln W)$ for $1/j$ on primes. The same estimates
apply with an interval cut. Replacing $W$ in (8) by $j$
costs $O(1/\ln M)$ in the target value by boundedness of
$u\exp(-u^2)$ on $u\ge0$.

By (1) of the sieve estimates, cumulative weights to $y$
in the first two cases are $\ln y+O(1)$. Integration
against the bounded monotone profile (8) therefore changes
by $O(1)$ on replacing these weights by $dy/y$.
Set $s=\ln y/\ln M$ and divide by $\ln M$ to get the
integral on the card. In the last case the total weight is
$\ln\ln M+O_\lambda(1)$. Above $M^\delta$ it is
$O_{\delta,\lambda}(1)$ for fixed $0<\delta<\lambda$.
Below that point the profile differs from its value
at $s=0$ by $O(\delta)$, uniformly in $\Delta$.
Divide by $\ln\ln M$ and decrease $\delta$. This gives
the last profile with exactly the stated normalization.
