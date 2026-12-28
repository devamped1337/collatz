---
name: theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/_proof
desc: |
  Separate early endpoint laws by counting possible inputs. After
  the transition, use selected observations, fair pair estimates
  and finite grids to compare late and first entrance records.
tags: []
sources: []
created: 2026-12-26T09:56:41Z
updated: 2026-12-26T09:56:41Z
---

# theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/_proof

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/_index|statement]].
Write $\log=\log_2$, $\theta=\log 3$. In the proof, fixed
constants and positive margins can use rational bounds
with strict slack. The notation $o(1)$ always has a
computable modulus after the indicated choices.

For $Z=X$ or $Y$ we have $Z\asymp W^d$.
On $(aW,bW]$ the derivative of $P$ is eventually increasing
and comparable to $W^{d-1}$, by bounding the lower terms
against the leading one. Thus each atom of $Y$ has mass
$O(W^{-d})$. These estimates are effective from outward
bounds for $a,b$ and positive lower bounds for $a,b-a$.

Write
$$
 T^l z=3^{J_l(z)}2^{-l}z+U_l(z).
$$
The parity word, count and nonnegative additive term $U_l$
depend only on $z\bmod 2^l$. Indeed adding $2^l v$ to $z$
preserves the word and adds $3^{J_l(z)}v$ to the endpoint.
Thus the two lifts of a class have opposite next parities.
A uniform residue gives independent fair parities. Under
this law $\mathbb E U_l=l/4$ since the next bit multiplies
by $1/2$ or $3/2$ and adds zero or $1/2$, respectively.
Also $\mathbb E\sqrt{U_l}=O(1)$ by subadditivity with
ratio $(1+\sqrt3)/(2\sqrt2)<1$.

## 1. Before the transition

We bound the probability that $T^tY$ lies in any set of
at most $C W$ sites for fixed $C$. Dominate the law of $Y$
by a constant times that of an integer $Z$ uniform in
a fixed proportional interval of length comparable to
$W^d$ containing its support. For $t\le(d-1)K/2$ at most
$2^t$ predecessors per site give cost $O_C(W^{-(d-1)/2})$.

For larger $t\le((d-1)/\gamma-\eta)K$ split the first
$t$ steps into $m=40d$ nearly equal blocks. The lengths
$l$ lie in $[a_0K,K/4]$ for large $K$, where
$a_0=(d-1)/(4m)$, since $\gamma>1/5$. Choose $e,\beta>0$
with
$$
 \theta m e<\min(\gamma a_0/4,\gamma\eta/8,1/8),
$$
$$
 (m+1)\beta<\min(e^2,\gamma a_0/8,\gamma\eta/8).
$$
At date $s$ after block $i$ maintain
$$
 |J_s-s/2|\le i e K,\qquad 0\le U_s\le 2^{i\beta K}.
$$
For $i>0$ this puts the next input on a list of
$O_d(K2^{i\beta K})$ functions
$\lfloor\lambda Z\rfloor+v$ with $\lambda=3^j2^{-s}$,
$|j-s/2|\le i e K$ and $0\le v\le2^{i\beta K}+1$
integral. We have
$$
 \lambda\le2^{-3\gamma a_0 K/4},\qquad
 W^d\lambda\ge2^{(1+\gamma\eta-\theta m e)K}\ge2^K .
$$
Each list entry has its low $l$ bits within
$O(\lambda+2^l/(W^d\lambda))$ of uniform in total
variation. Each full unit cell of the image contains
$1/\lambda+O(1)$ inputs and at most two partial periods
remain. For $i=0$ use $Z$ directly with error $O(2^l/W^d)$.

Ask that the next block count differ from $l/2$ by at
most $eK$ and its additive term be at most
$2^{(i+1)\beta K}/2$. On uniform low bits failure costs
at most
$$
 2\exp(-2e^2K^2/l)+l\,2^{-(i+1)\beta K}
$$
by the binomial bound and first moment. For the former
apply the exponential moment bound
$\cosh(u/2)^l\le\exp(lu^2/8)$ with $u=4eK/l$ to
both signs. The multiplier on success is at most one,
so both maintained bounds propagate for large $K$.
Take a union over the **whole** deterministic list,
without conditioning on any earlier successes. Including
the residue errors costs $O_d(K^2 2^{-\beta K})$ per
block, with constants also depending on the interval.

At a retained final count each endpoint allows at most
$O(2^{m\beta K+\gamma t+\theta m e K})$ possible $Z$ by
the affine formula. Summing over the sites and $O_d(K)$
counts gives probability at most
$$
 O_C\left(K2^{(-\gamma\eta+m\beta+\theta m e)K}\right)
$$
besides the failure cost. Thus $\kappa=\beta/2$ works.
Apply this to the support of $T^tX$, of size $O(W)$.
The endpoint alone separates the laws.

## 2. Reading selected words

For the later comparison fix $0<\delta<1$, small
$\sigma>0$ and sufficiently small $\epsilon>0$.
Use even times
$$
 s=\sigma K+O(1),\qquad
 \gamma t_*=(d-\delta)K+O(1),\qquad
 t_0=t_*-\epsilon K+O(1),
$$
rounding $s$ up. Put $R=\lceil K^{2/3}\rceil$ and
$$
 x(v,j)=\lfloor3^{v/2+j}2^{-v}Z\rfloor,\qquad
 W_{v,l}=x(v,-R)\bmod 2^l .
$$
At even $v\ge s$ the exponent $v/2-R$ is eventually
nonnegative. Use the following choices.

* With the bin, record the interval of length $W^\ell$
  containing the sampled argument $n$ or $u$, clipping
  only the two outer bins. Use $\omega=\gamma\epsilon$,
  $\ell=1-\delta-\omega/4>0$, $U=d-\delta-\omega$.
  Select cells of even endpoints in $[s,t_0)$, joining
  touching ones into runs $[s_i,s_i+l_i)$. Require the
  light windows and gaps in Section 2 of the
  [[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/scales|finite scale bound]].
* Without the bin use a single run starting in $[s,t_*]$,
  possibly ending later. Set $\omega=\delta$, $\ell=1$,
  $U=d-\delta$. There is no light window condition.

In each case take
$$
 0<\Delta<\min(\ell,\omega,\gamma\sigma)/100,\qquad
 0<c<\Delta/2^{d+10},\qquad \sum_i l_i\le cK.
$$
Write $c_0$ for this allowance without the bin, independent
of $\epsilon$. The numbers of cells and runs are bounded
in advance. After fixing them choose $0<\lambda<c$
satisfying the scale conditions when applicable and
$\sum_i(l_i+\lambda K)\le2cK$.

We can compare run words and fractions with independent
uniform words and independent uniform fractions, retaining
the sample's own bin independently when used. The
fraction is the fractional part in $x(s_i,-R)$, observed
through a partition into at most $2^{C R}$ intervals
depending on the word for any fixed $C$. The total
variation error is $o(1)$.

To prove this, for nonzero integer vectors with
$|h_i|\le2^{l_i+\lambda K}$ use
$$
 \alpha=\sum_i h_i3^{s_i/2-R}2^{-s_i-l_i}.
$$
We have
$$
 W^{-(d-1+\ell)+10\Delta}<W^{-U-\omega/4}
             <|\alpha|<W^{-50\Delta}.                         \tag{1}
$$
Indeed $\gamma s_i\le UK+O(1)$ and
$U\le d-1+\ell-3\omega/4$. The middle bound is (2)
of the scale argument, or for the single run follows
directly from $|h_1|\ge1$ and $l_1\le cK$. The upper
bound follows termwise from $s_i\ge\sigma K$.

**From frequencies to words.** Apply the elementary
difference and smoothing steps of
[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof|L13861, Section 3]]
to (1). We give the bounds to make effectivity clear.
Writing $e(z)=\exp(2\pi i z)$, we need
$$
 \sum_{\text{bins }I}
    |\mathbb E[\mathbf1_I e(\alpha Z)]|\ll W^{-\Delta/2^d}.
                                                               \tag{2}
$$
Without a bin the sum has one term. For $Y$ erase the
floor at cost $O(|\alpha|)$ and integrate by parts on
each bin, costing $O(W^{-(d-1+\ell)}/|\alpha|)$ in all
by monotonicity of $P'$.

For $X$ put the compensating unit phase on each bin.
Average the unweighted phase $e(\alpha P(n))$ over
shifts $1,\ldots,H$ of $n$, $H=\lfloor W^{\ell-3\Delta}\rfloor$,
keeping the bin weight at $n$. This costs $O(W^{-3\Delta})$
by counting near boundaries. Write $M\asymp W$ for the
number of integers. For the shifted mean $S$ the bound
from the first short difference and $d-2$ full differences
is
$$
 |S|^{2^{d-1}}\ll H^{-1}+M^{-1}
   +\frac{W^{\Delta/10}}{D}
      \sum_{v=1}^D \min(1,(W\|\xi v\|)^{-1}),
$$
where $D=HM^{d-2}$, $\xi=d!\alpha$ times the leading
coefficient of $P$, and $\|\cdot\|$ is distance to an
integer. Indeed Cauchy-Schwarz removes the bin weight,
giving differences of shifts with multiplicity at most
$H$. Repeated squaring and averaging differences on the
intersected intervals with denominator $M$ gives the
linear phase with coefficient $\xi$ times the product
of all shifts. Zero shifts give the first two terms.
For the rest use geometric summation and count ordered
factorizations into $d-1$ factors, allowing both signs.
To see the effective loss, take $\xi_0=\Delta/(10d)$.
The factor for $p^u$ is
$\binom{u+d-2}{d-2}\le(d-1)^u\le p^{u\xi_0}$
for large primes. For smaller primes the ratio of the
binomial to $p^{u\xi_0}$ decreases once
$1+(d-2)/(u+1)<p^{\xi_0}$, giving computable constants.
Here $D=O(W^d)$.

For $Q=DW^{1-3\Delta}$ take a reduced approximant $p/q$
with $q\le Q$, $|q\xi-p|\le2/Q$ by pigeonholing. By
(1), $Q|\xi|\gg W^{4\Delta}$, so $p\ne0$ and
$q\ge W^{40\Delta}$ for large $W$. In blocks of
$\lfloor q/4\rfloor$ terms the phases are separated by
at least $1/(2q)$ modulo one. Summing by distance from
zero bounds the average by
$$
 O((1/q+1/D)(1+q\log(2q)/W))\ll W^{-3\Delta}\log W.
$$
This proves (2).

Smooth the circle coordinates
$3^{s_i/2-R}2^{-s_i-l_i}Z\bmod1$ using independent
Fejér kernels of orders $m_i=\lfloor2^{l_i+\lambda K}\rfloor$.
These densities $m_i^{-1}|\sum_{j<m_i,\ j\ge0}e(jv)|^2$
have coefficients of modulus at most one. The nonconstant
terms cost $O(W^{2c-\Delta/2^d})$ in first norm over bins
and coordinates by (2). A shift beyond $2^{-l_i-\lambda K/2}$
has probability $O(2^{-\lambda K/2})$ by the bound
$1/(4m_i\|v\|^2)$. Under the uniform law the neighborhoods
of this radius around the word and fraction boundaries
have mass $O(2^{CR-\lambda K/2})$. Use the same estimate
plus the first norm error on the smoothed sample. Outside
these errors removing the shifts leaves all observations
unchanged. This handles atoms on boundaries too.

A run word $w$ and fraction $\phi$ also give its cell
words after a finite refinement. At offset $u$ multiply
$w+\phi$ by $3^{u/2}2^{-u}$ before flooring. The omitted
multiple of $2^{l_i}$ has no effect on the needed bits,
and there is at most one further cut in $\phi$ per cell.
Conditional on the fraction and preceding bits of the run
word, the next cell word permutes the next bits by an
affine map with odd slope. Thus in the fair law all
selected cell words are independent and uniform.

## 3. Local agreement

We use only the uniform pair bounds in
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]].
For two integral affine starts $z_1,z_2$ of a common
variable with positive odd slopes in ratio $3^h$,
where $h\in\mathbb Z$, put
$$
 B_*=\frac{|z_1-3^h z_2|}{1+3^h}.
$$
With the variable uniform modulo $2^r$, $r\ge1$, the
probability of failing either equality
$$
 T^r z_1=T^r z_2,\qquad h+J_r(z_1)=J_r(z_2)
$$
is at most $C(1+|h|+\sqrt{B_*})/\sqrt r$. For $h=0$
it is also at most
$C\sqrt{(1+\log(1+|z_1-z_2|))/r}$.
Use positive lifts. The first path gives fair bits and
the initial intercept of the pair process is
$3^{(-h)_+}z_1-3^{h_+}z_2$. When the counts agree with
the adjustment the slopes on the unused quotient agree,
so the joint test uses only those $r$ bits.

The absolute constant can be computed from the
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|strip and holding-time proof of L13744(b1)]]
and the
[[theory/models_computation/L1000_fair_pair_absorption/_proof|explicit drift inequalities of L1000]].
In particular the small set in (SMALL) has $|h|\le1$
and intercept magnitude below $2^{66}$. At $|h|=1$
halve a nonzero even intercept $I$ until it is odd,
or take bit one at $I=0$ to get $|I'|=1$. One inward
step then reaches level zero with intercept magnitude
at most $(|I|+1)/2$ from the odd intercept. At level
zero an even intercept halves in one step. For odd
$|I|>1$ the two-step return has magnitude at most
$(3|I|+1)/4\le5|I|/6$. Four such reductions more than
halve the magnitude, and the last unit takes three
steps. This gives a computable common length bound
$J_0$ and success probability at least $2^{-J_0}$.
Hence expected pre-absorption occupation there is at
most $J_0 2^{J_0}$. In (ODD-NEAR) the drift saving
outside this set at level zero is at least
$2^{32}/(1024\cdot26214\cdot128)-1>0$, and (EVEN)
has a fixed strict saving there as well. The positive
part inside is bounded directly by the same formulas.
This makes the zero-level occupation constant effective.
Step 2 of the strip argument only sums
$4+\nu_2(i)$ up to $\lceil\sqrt r\rceil$ on each side.
Step 3 can use the moment ratio $31/32$ and an initial
length $\lceil32\ln(2+|z_1-z_2|)\rceil$. Thus no
asymptotic absorption threshold enters these bounds.

**The initial segment.** For $r\le K/2$ an event on
$r$ low bits of probability $p$ on fair bits has probability
at most
$$
                    C_\xi p+\xi+O(W^{-1/2})                 \tag{3}
$$
on either sample, for any fixed $\xi>0$. For $Y$ count
points using its atom bound. For $X$ the low bits of
$n$ may be replaced by uniform ones at cost $O(2^r/W)$.
Find $h_0$ by increasing it until the fraction of roots
of $P'$ modulo $2^{h_0}$ is below $\xi$. This terminates
since the nested events on infinite fair strings limit
to the finitely many roots in the integral domain of
$2$-adic integers, each of probability zero. On every
other class $v+2^{h_0}z$ put $h=\nu_2(P'(v))<h_0$.
Then
$$
        (P(v+2^{h_0}z)-P(v))/2^{h_0+h}
$$
has odd linear term and even integral higher coefficients.
It preserves the valuation of differences and permutes
all binary residue sets at fixed depth. The density cost
is at most $2^{2h_0}$, giving (3).

At $s$ compare the true state and count from $Z$ with
$x(s,0)$ and count $s/2$, allowing another $r_0$ steps
for agreement, where $s+r_0\le K/2$. Fixing the first
$s$ bits makes both states affine in the remaining
quotient with slope ratio $3^{J_s(Z)-s/2}$ and
$B_*\le U_s(Z)+1$. On fair bits the failure probability
is at most $C'(1+\sqrt s)/\sqrt{r_0}$ by the pair and
moment bounds. Apply (3) to this one event on $s+r_0$
bits. After choosing $r_0/K$ positive and small, choose
$\xi$ small and then $\sigma$ small to get any prescribed
failure tolerance.

## 4. Passing between later dates

Take even $v\ge s$, even $l,r$ proportional to $K$,
$v+l\le t_*$ and $l+r\le c_0 K$. Fix an integer
$j=O(\sqrt K)$.
Use the map
$$
 F_l(j,w)=j+J_l(3^{j+R}w\bmod2^l)-l/2,\qquad w=W_{v,l}
$$
with positive representatives. Use a fixed rounding rule
on the output with integer grid values $j'=O(\sqrt K)$
and error at most $a_0$ on its covered range $E$. Both
$j'$ and membership in $E$ are determined by $w$.
Alternatively keep
$j'=j$ and take $E$ to be certain. Put $z=x(v,j)$,
$z'=x(v+l,j')$. The desired agreement is
$$
 \begin{aligned}
 T^{l+r}z&=T^r z',\\
 j+J_{l+r}(z)&=l/2+j'+J_r(z').
 \end{aligned}                                                \tag{4}
$$
The probability of $E$ and failure is at most
$$
 C'\frac{1+A}{\sqrt r}+o(1),\qquad
 A=a_0\ \text{for rounding},\quad A=\sqrt l\ \text{for keeping }j.
                                                               \tag{5}
$$

Write $x(v,-R)=w+2^l q$ with discarded fraction $\phi$.
Then $z=3^{j+R}(w+2^l q)+\lfloor3^{j+R}\phi\rfloor$.
First work on the fair comparison law of a single run
of length $l+r$. Given $\phi$ the $l$ low bits of $z$
are uniform. The equal-slope estimate gives
$F_l(j,w)=j+J_l(z)-l/2$ except at cost
$O(\sqrt{(1+R)/l})$ by comparing with the start without
the last floor term.

Given $w,\phi$, let $p=J_l(z)$, set
$D=3^{l/2+j'-j}2^{-l}$ and let $\psi$ be the fraction
discarded in $z$. Then $T^l z$ and
$z'=\lfloor D(z+\psi)\rfloor$ are affine in $q$ with
odd slopes $3^{p+j+R}$ and $3^{l/2+j'+R}$. Their
slope ratio is $3^h$ for $h=p-l/2+j-j'$, and
$B_*\le U_l(z)+1$ since $D<1$ eventually. The next
$r$ bits of $q$ are fresh. On $E$ with correct count
we have $|h|\le a_0$ for rounding. In the other case
$\mathbb E|h|\le\sqrt l/2$ without imposing a count
condition. The pair and moment bounds give (5).

Transfer only the bounded failure event. For fixed $w$
the floor term in $z$ uses at most $3^{2R}$ fractional
intervals. In $z'$ the coefficient of $\phi$ before
flooring is $3^{l/2+j'+R}2^{-l}<1$ eventually, so
one further cut suffices. Agreement is determined by
these cuts and the run word since after adjusted counts
match the high slopes agree. Section 2 therefore gives
(5) on both samples.

## 5. A common record after agreement

Take $\tau<\delta<1$ with $(1-\delta)/\gamma<\eta/3$.
All $t\ge((d-1)/\gamma+\eta)K$ then exceed $t_*$
with room for a delay of $\eta K/3$ for large $K$.

For a test of modulus at most one of the joint record,
form its value at a proposed date $v$ and exponent $j$
by starting at $x(v,j)$ with elapsed time $v$ and
accumulated count $v/2+j$. Search for the first entrance
from this date inclusive, adding both elapsed quantities
to later entrance clocks. Use the miss symbol if the
continuation never enters. Use the invariant label at
this starting site, the actual parameter cell, and
continue for $t-v$ steps for the late pair. At $(0,0)$
this is the requested test.

Only $j=O(\sqrt K)$ at positive dates up to $t_*$
will be used. Every proposed site then has log size at
least $\delta K-O(\sqrt K+1)$. Each comparison, including
the initial one, will have length including delay less
than $(\delta-\tau)K/2$. Since each step loses at most
one bit of log size, **both** paths remain above $W^\tau$
through agreement. Thus no entrance was passed over on
either piece. On success the paths have the same state
and both clocks at the same absolute date, at most $t$.
The two test values agree, including on a permanent miss.
A delay can overlap the next comparison. Each comparison
asserts equality of labels from its own two starts.

Fix a rational tolerance $0<e<1$ and put $\zeta=e/100$.
Choose the initial delay and $\sigma$ as in Section 3
for failure at most $\zeta$, respecting the length bounds
and $s+r_0<t_*$. Fix $c_0$ now. Choose a later even delay
$r$ of positive proportional length smaller than
$c_0 K/4$, $\eta K/3$ and $(\delta-\tau)K/4$. Take
$m$ large enough to divide $[s,t_0)$ into $m$ nearly
equal even intervals shorter than $c_0 K/4$ and
$(\delta-\tau)K/4$. These lengths have a uniform positive
proportional lower bound for all sufficiently small
$\epsilon$. Impose the same upper bounds on $t_*-t_0$.

Start at $s$ with exponent zero. In each interval round
its map output to the nearest point of a finite grid
$\lfloor q\sqrt K\rfloor$ with rational $q$, using
fixed tie breaking. Use the nearest extreme also on
overflow. Given the preceding grid, choose the next
range so the sum of overflow probabilities over every
deterministic preceding input is at most $\zeta/m+o(1)$
by binomial variance and the single-run comparison.
Then take grid spacing so small that the sum of (5)
over these inputs is at most $\zeta/m+o(1)$ on the
covered range. A spacing $b$ in $q$ permits
$a_0=b\sqrt K+1$. These finite choices can all use
bounds independent of sufficiently small $\epsilon$.

Across $[t_0,t_*)$ keep the last exponent. Only now
choose $\epsilon>0$ small enough that $\ell>0$ and
the sum of (5) over the last grid costs at most
$\zeta+o(1)$, using $\sqrt{\epsilon K/r}$.
The original and selected terminal tests agree outside
probability at most $4\zeta+o(1)$ on each sample. We
never condition on the input selected by an earlier
comparison.

## 6. Terminal bins and the cutoff

For each last exponent $j$ the function
$A(v)=3^{t_*/2+j}2^{-t_*}P(v)$ on the argument
interval has range length at most $W^\delta2^{O(\sqrt K)}$
and derivative $W^{\delta-1}2^{O(\sqrt K)}$ with both
upper and lower estimates. Flooring $P$ before scaling
changes $A$ by at most $W^{\delta-d}2^{O(\sqrt K)}$.
Thus the outer floor can change only within
$W^{1-d}2^{O(\sqrt K)}$ of an integer crossing or an
outer endpoint. Discard bins containing any such crossing
or endpoint, and their neighbors. Also discard bins
containing a parameter partition boundary and their
neighbors, counting either side of a shared boundary.
Since there are $O(W^\tau)$ partition boundaries, the
total cost for the fixed grids on either sample is at most
$$
 O\left(W^{\ell-1}(W^\tau+W^\delta2^{O(\sqrt K)})\right)
       =o(1).
$$
This uses $\tau<\delta$ and $\ell-1+\delta=-\omega/4$.
On the other bins each terminal floor, hence the terminal
test for each $j$, is common and constant. Set the test to
zero on discarded bins. The two bin laws differ in total
variation by $O(W^{-\ell})$ by integer counting.

There are at most $P_0$ lists of rounded choices, bounded
by the product of the grid sizes. For each list its
selection is a product of interval tests at deterministic
inputs. Apply
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/projections|the interval comparison (P)]]
with its terminal bin test, on each sample with accuracy
$\zeta/P_0$. The fair factors agree between experiments.
Since $P_0$ is fixed, the bin discrepancy costs $o(1)$
after summation. Including the two costs of changing
tests on failure gives absolute expectation difference
at most $18\zeta+o(1)$, allowing a cost two per failure.

This specifies an algorithm for a cutoff. First choose
the macroscopic durations and the finite grids with the
given slack, then the subdivision in (P), then a common
lower bound on $K$ for the remaining finite errors.
The elementary estimates use integer counts, monomial
bounds on $P$ and its derivatives, and geometric sums.
All constants can be rounded outwards. The remaining
terms are bounded by finite sums of negative powers of
$K$ and terms of the form
$$
 C K^b 2^{-a'K+c'K^{2/3}},\qquad a'>0,
$$
or their positive fixed powers. Take $K>(2c'/a')^3$
to retain half the exponential saving and enlarge the
bound until each decreasing majorant fits its assigned
share. Rounding dates or mesh sizes only uses bounded
errors. For fixed computable parameters all strict
inequalities can be certified with rational intervals.
The algorithm need not determine exact bin membership,
evaluate a terminal test or decide any eventual hit.
It bounds the error uniformly for every real $W$ past
the resulting integer cutoff.
