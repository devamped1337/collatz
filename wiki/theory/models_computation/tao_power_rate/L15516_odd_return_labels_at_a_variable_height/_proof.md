---
name: theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_proof
desc: |
  Cut at a tilted minimum before cycle entry or on an
  escaping path. Use another cut for observations before
  that minimum. A short interval estimate and concentration
  of the strict arrival count then give the profiles.
tags: []
sources: []
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_proof

***

For [[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|L15516]] we use the strict arrival
estimates underlying [[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]], the component
bound in [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]], and the fixed shift case of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]. Only Section 5 needs the stated
short interval hypothesis. All sums of inputs below use
positive integers and all logarithms without a base are natural.

## 1. Reciprocal mass at a strict arrival

For every positive $z$ let $\mathcal A_z$ consist of starts
arriving at $z$ at a shortcut date $m\ge0$ with
$$
 T^{m-i}x>2^{i/16}z\qquad(1\le i\le m).
$$
This forces a first visit. Write $a_z$ for the natural density
of $\mathcal A_z$ among all starts. Let $q$ count the odd
departures before this visit. The sum $A_q(z)$ of $1/x$
over odd $x\in\mathcal A_z$ at this count satisfies
$$
 A_q(z)\ll1/z,\qquad A_q(z)\longrightarrow\kappa a_z
 \quad(q\to\infty,\ z\text{ fixed}).                         \tag{1}
$$
For fixed $z$ and any $\epsilon>0$, the part with
$|\ln x-2\kappa q|>\epsilon q$ tends to zero.

Here are the inputs and the concentration argument. Use
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof|the strict rows in L14169, (2)–(3)]]
and `strict_bands_measure`, `strict_bands_variation`, and
`strict_size_law` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
For **all** starts at $(m,q)$ put weight $3^q2^{-m}$ at
$v=z-3^q2^{-m}x$ and call this measure $D_m(q)$. Multiplying
the factors $3u/(3u+1)$ over odd departures gives
$$
 0\le-\ln(1-v/z)\le\frac{1}{3z}\sum_{i\ge1}2^{-i/16}<8/z .
$$
The last inequality follows from $25^{16}<2\cdot24^{16}$.
Thus $0\le v\le8$ and $z-v\ge e^{-8}z$. Write
$p_m(i)=2^{-m}\binom mi$, zero outside the count range,
and $E_m=D_m-p_1*D_{m-1}$, with convolution in the count
and $D_{-1}=0$. The inputs give
$$
 \begin{aligned}
 \sum_i\sup_{\|f\|_\infty+\operatorname{var}f\le1}
        \left|\int f\,dE_m(i)\right|&\ll(1+m)^{-2},\\
 \sum_i D_m(i)&\ \Longrightarrow B_z,\\
 \kappa a_z&=\int\frac{dB_z(v)}{z-v},\qquad
 \#(\mathcal A_z\cap[1,U])\ll U/z .
 \end{aligned}                                               \tag{2}
$$
The bounds are uniform in the positive target. The tests
are on $[0,8]$ and the convergence is at fixed $z$.

Test with $f(v)=1/\max(z-v,e^{-8}z)$. Its supremum plus
variation is $O(1/z)$ and the resulting weights are $1/x$.
Expand $D_m(q)$ as
$\sum_{a=0}^m\sum_i p_{m-a}(q-i)E_a(i)$. For $j\ge0$,
$$
 \frac12\sum_{d\ge0}p_d(j)s^d=\frac{s^j}{(2-s)^{j+1}}.
$$
At $s=1$ the right side is one, so the sum over $m$ is
absolutely convergent after testing, by (2). Half the
all-start sum at count $q$ is
$\sum_{a\ge0}\sum_{i\le q}\int f\,dE_a(i)$. As $q$ grows,
including all $i$ telescopes in $a$ to $\int f\,dB_z$.
At $q>0$ the half sum is exactly the odd sum. Removing or
prepending initial halvings preserves strictness, and the
starts $2^d x$ from a given odd $x$ have total weight $2/x$.
At $q=0$ the odd sum is $\mathbf1_{\{z\ {\rm odd}\}}/z$.
This proves (1).

For fixed $a,i$ the probability law in the last generating
function, with $j=q-i$, has mean $2j+1$ and variance
$2(j+1)$. Hence its mass with $|(d+a)/q-2|>\epsilon$
vanishes. In the sum of tested errors restrict the lengths
$m$ first and use the same summable majorant in (2). The
all-start mass outside this length band tends to zero.
Since $\ln x=m\ln2-q\ln3+\ln(z-v)$ and $\ln(z-v)$ is bounded
at fixed $z$, this proves the assertion on log size.

## 2. Cuts for one target and for all components

For a nonperiodic target $y$, minimize $2^{i/16}T^i x$
through the visit to $y$, taking the first minimizing date.
For a periodic target, set aside starts on the shortcut cycle
and minimize through the **last nonperiodic** site before
cycle entry. Call the site at the minimum the cut. The
prefix ending at the cut is strict and the suffix from the cut $z$
satisfies $2^{i/16}T^iz\ge z$ through the end of the
minimization. Any strict prefix can be attached to such a
suffix. A visit to a nonperiodic site cannot have occurred
earlier, and a cycle cannot be left after entry.

The partition and tail `first_visit_minima` in the same file,
also [[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof|L14169 (4)–(5)]], give a disjoint
union of sets $\mathcal A_z$ and the cycle sites set aside.
Over these cuts and cycle sites, uniformly in $y$,
$$
 \sum_{z>R}1/z\ll R^{-\eta}\qquad(R\ge1)                      \tag{3}
$$
for some absolute $\eta>0$. For a prescribed count to the
first visit to $y$, each cut fixes at most one count on the
strict prefix. Thus the odd first-visit mass is $O(1)$ by
(1), and the part from cuts and sites above $R$ is
$O(R^{-\eta})$. The strict rows and the partition hold for
all positive targets, even though L14169 states its final
mark law for targets prime to six.

To partition **all** starts, use this construction on each
cyclic component with its least odd cycle site as target.
On an escaping component use the first global minimum of
$2^{i/16}T^i x$, which exists since the expression tends to
infinity. Again an arbitrary strict prefix attaches to the
weak suffix. Write $\mathcal L_C$ for the distinct cuts in
$C$, excluding the periodic sites set aside. We need
$$
 \sum_C\sum_{z\in\mathcal L_C}1/z<\infty,\qquad
 \sum_{z\in\mathcal L_C}a_z=d_C,\qquad \sum_C d_C=1 .          \tag{4}
$$
These assertions use all components, even if one will be
deleted later.

First, the number of periodic shortcut sites through $U$ is
$O(U^{99/100})$. For $m=\lfloor\log_2 U\rfloor$ each parity
word occurs on one class modulo $2^m$. In fact adding $2^i$
preserves the first $i$ parities and changes $T^i x$ by an
odd integer. With $w_i=T^ix\bmod2$ and $J_i=\sum_{j<i}w_j$,
iteration gives
$$
 T^m x=3^{J_m}2^{-m}
 \left(x+\sum_{i<m}w_i2^i3^{-J_{i+1}}\right).                 \tag{5}
$$
For $J_m>57m/100$ there are at most
$2^{m H_2(57/100)}$ words, by bounding their number with
the reciprocal of the smallest such word probability at
bias $57/100$. Here $H_2(t)=-t\log_2 t-(1-t)\log_2(1-t)$,
and $H_2(57/100)<99/100$ since
$100^{100}<2^{99}57^{57}43^{43}$. Each word supplies at most
two sites. For the remaining words (5) gives
$T^m x\le3\cdot3^{57m/100}$, with $3^{57}<2^{99}$.
The iterate is injective on periodic sites. This proves the
count and summability of the reciprocals of periodic sites.

For cuts $2^s\le z<2^{s+1}$ put $m=\lfloor s/1000\rfloor$.
If the weak inequalities hold through $m$, then by (5)
$$
 2^{-m/16}z\le T^m z\le2\cdot3^{J_m}2^{-m}z .
$$
This forces $J_m\ge(15m/16-1)/\log_2 3>57m/100$ for large $m$,
since $3^5<2^8$.
Counting full residue classes now gives $O(2^{s-m/100})$
possibilities. Otherwise the cut enters a cycle within $m$
shortcuts, at a site at most $2^{s+1+m}$. Each periodic site
has fewer than $2^{m+1}$ ancestors within $m$ steps. This
case costs $O(2^{(99/100)(s+m)+m})$ sites. Both bounds save
a fixed power and give the first assertion of (4). The
uniform size estimate in (2) now allows summation of the
densities over the disjoint partition, within each component
and over all components. Periodic sites have density zero.
This proves (4). Each $d_C>0$ by [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]],
since membership is invariant under $T$.

## 3. Truncations and coordinate bounds

At date $m=n$ or $n+1$ a positive gap list of sum $H$ and
a terminal site $y$ give at most one input by reversing
$Su=(3u+1)/2^{g(u)}$. Since $3u+1\le4u$,
$$
 1/x\le4^m2^{-H}/y,\qquad x\le 2^H y .
$$
Summing over gap lists gives $4^m/y$ as a bound at $y$.
Thus the second norm above $y>2^{5(n+1)}$ is exponentially
small in $n$. At the other endpoints, $x>2^{20(n+1)}$
forces $H>15(n+1)$. Bound $2^{-H}$ by
$2^{-15(n+1)/2}2^{-H/2}$ and sum. The bound there is
$$
 4^m 2^{-15(n+1)/2}(\sqrt2-1)^{-m}/y .
$$
Its second norm is also exponentially small. These arguments
apply to arbitrary sublists and absolute weights.

We give the elementary prime bounds used here and below.
For primes $q$ the divisibility of $\binom{2N}{N}$ by all
$N<q\le2N$ gives $\sum_{q\le U}\ln q\ll U$ by dyadic
summation. This implies $\pi(U)\ll U/\ln U$ by separating
$q\le\sqrt U$, and $\sum_{q^a\le U}\ln q\ll U$ by bounding
the terms $a\ge2$ by $O(\sqrt U\ln U)$. Expand
$\sum_{n\le U}\ln n=\sum_{q^a\le U}\ln q\lfloor U/q^a\rfloor$
and compare the left side with its integral. Removing the
higher powers, since $\sum_q(\ln q)/(q(q-1))<\infty$, yields
$$
 \sum_{q\le U}\frac{\ln q}q=\ln U+O(1),\qquad
 \sum_{q\le U}\frac1q=\ln\ln U+c+O(1/\ln U) .                  \tag{6}
$$
For the second formula use partial summation against
$1/\ln U$. The integral of the bounded remainder against
$dt/(t\ln^2t)$ has a finite limit with tail $O(1/\ln U)$.

It follows by logarithms that
$\prod_{q\le e^\ell}(1-1/q)^{-1}\ll\ell$. For large finite
$\ell$, increasing the exponent from $-1$ to $-1+1/\ell$
in the product changes its logarithm by
$O(\ell^{-1}\sum_{q\le e^\ell}(\ln q)/q)=O(1)$ by (6).
Consequently for $A>0$
$$
 \sum_{\substack{x>e^{A\ell}\\ x\ {\rm smooth}}}1/x
 \le e^{-A}\prod_{q\le e^\ell}(1-q^{-1+1/\ell})^{-1}
 \ll e^{-A}\ell .                                             \tag{7}
$$

On list one each coordinate has bounded positive mass.
In fact a visit at $n$ or $n+1$ is a first visit except
possibly at $n+1$ from the endpoint itself with least period
$n+1$. Use (3) and the first-visit bound. On escaping labels
there is at most one count $q$ per cut and date index $e$,
since $r(x)=r(z)-q$. Equations (1) and (4) give the same
coordinate bound. Thus, on either side for $j=1$, deleting
terms of first norm $E$ costs $O(\sqrt E)$ in second norm.
For $j=2$ we use $E$ directly.

Apply the long cutoff above. The remaining first norm is
$O(h)$ by the harmonic sum, the height restriction, and
the product bound. We may work on both sides with
$\ln x\le A h$ at arbitrarily small cost relative to
$h^{j/2}$ by choosing $A$ large. Indeed if $h=n$ the long
cutoff suffices, if $h=\ln X/(2\kappa)$ the height restriction
suffices, and if $h=\ell$ use (7). These first-norm estimates
are for truncated inputs. The untruncated positive first norm
need not be finite.

## 4. Matching the terms

Actual cycle starts cost bounded total mass. For the rest
strictness bounds the shortcut time $m$ to the global cut by
$16\log_2 x$, so $q\le m=O_A(h)$. Discard global cuts
$z>R$ at first-norm cost
$O_A(h)\sum_C\sum_{z\in\mathcal L_C,\ z>R}1/z$ by (1).
For fixed $A$ its coefficient can be made arbitrarily small
by (4).

Consider a term on the endpoint side observed **before**
its global cut. Its target $y$ is nonperiodic and is on list
one. Use instead the first-visit partition through $y$.
The contribution of these terms from first-visit cuts
$w>R'$ is $O((R')^{-\eta})$ at every target by (3).
Its summed squared norm is $O(h(R')^{-\eta})$ by the first
norm after truncation.

For each $w\le R'$ the weak inequalities must hold through
$y$. If $w$ enters a cycle, the nonperiodic $y$ is in a fixed
finite prefix. On escape, if any weak inequality fails,
$y$ must precede its first failure. If all the inequalities
hold forever, the strict prefix ending at $w$ makes $w$
the global cut, contrary to observation before the cut.
So bounded $w$ allow just finitely many targets, of total
squared mass $O_{R'}(1)$. Taking the depth limit before
$R'\to\infty$ shows that all these pre-cut terms cost
$o(\sqrt h)$ in second norm.

The remaining global cuts belong to a finite set. In each
represented component their odd parts all reach a common
odd point in a bounded number of steps, on the cycle in
the cyclic case. For an even cut, reaching its odd part
uses no further odd departure. Fix $K_R$ larger than these
bounds by at least three. The band $|q-n|\le K_R$ costs
$O_R(1)$ in absolute mass. For $q>n+K_R$ the observations
are before the global cut, already controlled. For
$q<n-K_R$ the observations have passed the common point.
For large $n$ the period test recognizes all the retained
cycles. Deletion of endpoint one is exactly deletion of
its component here. On a cycle $r(x)+e$ specifies the site
up to a common rotation. On escape it specifies the position
on the common path. This gives identical groupings.

Relative durations in each retained group are already
constant under further odd returns. They are $O_{A,R}(h)$.
Indeed each path reaches its common point within $O_{A,R}(h)$
shortcuts. On escape the remaining odd counts in a group
agree. On a cycle the counts can differ by multiples of its
period, but by at most $O_{A,R}(h)$ returns. These extra laps
have bounded shortcut time per lap for the fixed cuts.

It remains to reconcile $q<n-K_R$ with $\ln x\le2\kappa n$
on the truncated inputs. If $n/h\to\infty$ both hold
throughout. Otherwise pass to a subsequence with $n=O(h)$.
For fixed $\epsilon>0$ discard $|q-n|\le\epsilon h+K_R+2$
at first-norm cost $O_R(\epsilon h+1)$. Else disagreement
requires $|\ln x-2\kappa q|\ge2\kappa\epsilon h$. Since
$q=O_A(h)$ this costs $o(1)$ per growing count on each
retained cut by (1) and its concentration assertion. Summing
costs $o(h)$, as bounded counts cost $O_R(1)$ each.
These alternatives exhaust subsequences. Let $\epsilon$
decrease. Intersecting the two restrictions now gives the
common retained terms, since $x\le X$ is already required.
Choosing $A$, then $R$, then the remaining precisions proves
the comparison with any fixed $\delta$. Absolute domination
on both deletion sets proves uniformity for complex weights.

## 5. Smooth inputs among labels

Write $L(x)$ for the basis vector at the label of $x$, zero
on excluded components or the other family. For each fixed
positive integer $u$, $L(x+u)=L(x)$ outside a set of natural
density zero. Indeed [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] at $d=0,I=u$
bounds the proportion in any full block of $2^m$ starts
failing to agree in site and odd count at shortcut date $m$
by $O_u(m^{-1/2})$. This is also `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
Such agreement fixes the label, including for even starts.
Take the density limit first, then let $m$ grow.

For the smooth restriction we assume
[[../library/matomaki_2016_multiplicative_functions_short_intervals/theorem_1|Matomäki and Radziwiłł, Theorem 1]].
For real multiplicative $|f|\le1$, $2\le H\le N$ and
$\epsilon>0$, the short sum over $[x,x+H]$ divided
by $H$ differs from the long sum over $[N,2N]$ divided
by $N$ by at most $\epsilon+C'\ln\ln H/\ln H$ except
at a fraction at most
$$
 C\epsilon^{-2}
 \left((\ln H)^{1/3}H^{-\epsilon/25}+(\ln N)^{-1/50}\right)
$$
of the integers $x\in[N,2N]$, with absolute constants.
Changing both intervals to left-open costs $O(1/H+1/N)$.
It suffices to take integer $H,N$ here. Rounding $N$ in
a long sum changes a bounded number of terms.
With $\bar f_N=N^{-1}\sum_{N<x\le2N}f(x)$, this gives
$$
 \left\|\sum_{N<x\le2N}(f(x)-\bar f_N)L(x)\right\|_1=o(N)       \tag{8}
$$
uniformly over $f$. In fact replace $f(x)$ by the average
of $f(x+u)$ over $1\le u\le H$. Reindexing costs $O(H)$
at the ends and $o_H(N)$ by the translation property.
The remaining first norm is bounded by the sum of absolute
deviations of the short averages. Divide by $N$ and take
$N\to\infty$, then $H\to\infty$, then $\epsilon\downarrow0$.
This controls all labels together.

Put $\lambda=\min(\ell,2\kappa b)$, comparable with $h$.
It does not change smoothness on $x\le Z$ or the integrals
to use $\lambda$ in place of $\ell$. We show that $A$ differs
in first norm by $o(\lambda)$ from
$$
 A^*=\sum_{\substack{x\le Z\\x\ {\rm odd}}}
        \rho(\ln x/\lambda)\frac{L(x)}x .                     \tag{9}
$$
If $\ell\ge2\kappa b$ this is equality without (8).

Here is the ordinary mean needed in the other case. Uniformly
for $u=\ln N/\lambda$ in any compact subinterval of
$(0,\infty)$, the fraction through $N$ with no prime factor
above $e^\lambda$ is $\rho(u)+o(1)$. Expand by
inclusion-exclusion over these larger primes. Only boundedly
many factors can enter. For any positive number of them
the number of products through $N$ is $O(N/\lambda)$,
with constant depending on the compact interval. Indeed
single out the last prime and use the bound for $\pi$ in
Section 3 with the other factors fixed. Their reciprocal
sums are bounded by (6). Thus the integer parts cost $o(1)$
after division by $N$. Repetitions in ordered reciprocal
sums cost $o(1)$ by $\sum_{q>e^\lambda}q^{-2}=o(1)$.
By (6) the measures of prime reciprocals in coordinates
$\ln q/\lambda$ on compact intervals above one converge
weakly to $dt/t$. The resulting expression is
$$
 \sum_{k\ge0}\frac{(-1)^k}{k!}
 \int_{\substack{t_i\ge1\\\sum_i t_i\le u}}\prod_{i=1}^k\frac{dt_i}{t_i},
$$
with empty term one. For $k>0$ the boundary has measure
zero, so this argument works along every convergent sequence
of $u$ in the compact interval. This proves uniformity.
Multiplying the derivative of the $k$th integral by
$u=\sum_i t_i$ on its boundary cancels one denominator
at a time and gives $k$ times the preceding integral at
$u-1$. Hence the expression is $\rho(u)$ by the delay
equation. The same proportion holds on $(N,2N]$ by
subtraction. Restricting to odd smooth inputs halves it,
by removing twice the smooth integers through half the
cutoff.

The proportion proves nonnegativity of $\rho$, which is
then nonincreasing. Integrating its equation gives
$u\rho(u)=\int_{u-1}^u\rho(t)\,dt$ for $u\ge1$. In particular
$\rho(m)\le1/m!$ at positive integers.

Use (8) on the odd smooth indicator and the odd indicator.
Both are real multiplicative. The ordinary mean calculation
and uniform continuity of $\rho$ show that the difference
between (9) and $A$, before weighting by $1/x$,
has first norm $o(N)$ on $(N,2N]$ in the compact range.
This holds on prefixes there as well. For a lower endpoint
$u\ge\epsilon$ sum dyadic intervals down to
$e^{\epsilon\lambda/2}$ using the enlarged compact interval,
then bound the remaining initial segment by its length.
Partial summation gives error $o(\lambda)$ after reciprocal
weighting on each fixed compact range in log size divided by
$\lambda$. Below $\epsilon$ the cost is $O(1+\epsilon\lambda)$.
Above a large constant use (7) for smooth terms and integrate
the decreasing bound $\rho(\ln x/\lambda)/x$ for (9).
This proves (9) with the stated error.

## 6. Summing the profiles

Take $b/\lambda\to v$ along a subsequence, allowing
$v=\infty$. In (9) a cut $z$ at count $q$ contributes
only to $(C,r(z)-q)$. When $q/\lambda\to u>0$, $u\ne v$,
its contribution tends to
$$
 \kappa a_z\rho(2\kappa u)\mathbf1_{\{u<v\}}                   \tag{10}
$$
by (1) and concentration. By strictness, $x\ge2^{q/16}z$,
so the contribution is at most
$O(z^{-1}\rho(q\ln2/(16\lambda)))$. This gives integrable
and square-integrable bounds in $q/\lambda$.

On a cyclic component sum over one residue class of $q$
modulo $k_C$ and divide by $\lambda$. Dominated convergence
on steps of width $k_C/\lambda$ gives
$a_z\int_0^{2\kappa v}\rho(t)\,dt/(2k_C)$ per label.
The scaled first norm per cut is $O(1/z)$ by the bound
above, so (4) permits summation over all components and
cuts, replacing $a_z$ by $d_C$. The periodic starts set
aside have finite reciprocal sum and disappear on this scale.

On an escaping component use the intervals of length
$1/\lambda$ on the card. For fixed $z$ the translation
by $r(z)/\lambda$ vanishes. The same domination on steps
of width $1/\lambda$ gives the limit (10) in $L^2$, with
zero on the negative half-line. The $L^2$ norm of a cut
is $O(1/z)$ independently of translation, so (4) again
permits summation. The embedding divides squared norm by
$\lambda$. Both $A$ and $A^*$ have bounded escaping
coordinates by Section 3. Their first-norm error
$o(\lambda)$ thus gives second-norm error $o(\sqrt\lambda)$.

Shifting by one label leaves both limits unchanged, by
the same argument with $r(z)+1$. On cyclic labels first
norm convergence implies second norm convergence. Squaring
and summing on those labels gives the factor $1/k_C$.
On each escaping line change variable $t=2\kappa u$ in
the squared integral. This gives exactly the two claimed
formulas for $\|A\|_2^2$ and the shift errors by subsequences.
Finally $\rho=1$ through one and is integrable thereafter,
so $R_j(b,\ell)\asymp h^j$ with the stated exact value
when smoothness is inactive.
