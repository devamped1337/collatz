---
name: theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/_proof
desc: |
  Transfer one terminal and then the total separately to a walk
  killed at minus one. Its last steps give an overshoot factor.
  A product on each component fixes the phase of a moving record.
tags: []
sources: []
created: 2026-12-26T23:00:50Z
updated: 2026-12-26T23:00:50Z
---

# theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/_index|L15634]].
The three inputs are
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1) for one ternary digit]],
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 for the first tilted minimum]]
and
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316 for the product law]].
Logs are binary except $\ln$.

## Records

Take $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Let $J_i$ count odd departures before date $i$, let
$D_i=2J_i-i$ and $M_i=\max_{0\le t\le i}D_t$. Two starts
are in the same component if their paths meet at possibly
different dates. Write $d_C$ for the natural density of $C$.
By L13778 it equals $\pi(C)$ for the limiting law $\pi$ of
the site at the first minimum of $2^{i/128}T^i x$. The
densities sum to one. Each is positive. Indeed after one odd
step all sites are prime to three. The least site on that
tail is odd, prime to three and its own first minimum, so
has positive $\pi$ mass by L13778.

The map $P$ fixes odd $x$ and sends even $x$ to
$(3x+2^{v_2(x)})/4$. It fixes powers of two and is at most
$5x/6$ at every other even $x$. Write $p(x)$ for its eventual
fixed point and $F(v)=p(2v)$ on fixed points. Since
$P(2x)=2P(x)$ for even $x$, iteration until fixation gives
$p(2x)=F(p(x))$ for all $x$.

Start with allowance $h\ge0$. At date $i$ before $D$ exceeds
$h$, the represented integer is $2^{h-D_i}T^i x$. A halving
preserves it. An odd departure with positive remaining allowance
applies $P$ once. Hence
$$
       p(2^h x)=p(2^{h-D_i}T^i x) \qquad(M_i\le h).          \tag{1}
$$
Just before the first step exceeding $h$ the represented
integer is odd and equals $p(2^h x)$. If no such step occurs,
the infinitely many odd departures must eventually have a
fixed representation. It is then a power $2^k$ with $k\ge1$,
since an odd representation forces a forbidden departure.

Let $o_C$ be a fixed representative, taking $o_C=1$ in the
component of one and the least odd cycle site in any other
periodic component. Put $r_C(j)=p(2^j o_C)$ for $j\ge0$.
For one the list is $2^j$, including one. On escape $T^i x$
tends to infinity since its sites are distinct. The upper
bound $T^i x\le 2^{D_i}x$ gives $D_i\to\infty$. Thus the
list consists of distinct odd sites just before the strict
records $1,2,\ldots$ of $D$. In an extra cycle of length
$P_C$ with $q_C$ odd sites the increase per lap is
$\ell_C=2q_C-P_C>0$. Indeed each odd multiplier is strictly
less than two and the product over the lap is one. After
the first lap both $D$ and its maximum increase by $\ell_C$
on shifting by a lap. The list is eventually periodic with
$\ell_C$ distinct record sites per period, forming a set
$\mathcal A_C$. The periodic points of $F$ are precisely
these sets. Powers never return, and a return of an odd
point gives a return on its shortcut path by (1) at positive
time. A periodic odd point must then belong to the eventual
list of its cycle, independent of the starting phase.

## Transfer at a variable size

Put $B=\log X$, $\theta=\log 3$, $\gamma=1-\theta/2$,
$d=2\gamma$, $N=B/\gamma$. Write $E_w g$ for
$2^{-w}\sum_{1\le x\le2^w}g(x)$. For a set $S$ of terminals
let $V_h(x)=[p(2^h x)\in S]$. Use $S=\{v\}$ for an arbitrary
terminal or $S=\{v:v\le Y\}$ for $\log Y=o(B)$, $Y\ge1$.
Take respectively
$$
                    L=N^{1/5},\qquad L=N^{1/5}+4\log(2Y).
$$
Use a fair walk $h_i$ started at zero with steps $+1,-1$
for even, odd and define
$$
 w_i=B-\gamma i-\theta h_i/2,\qquad
 \tau=\inf\{i:h_i=-1\},\qquad \sigma=\inf\{i:w_i\le L\}.
$$
In both cases uniformly, for every $A>0$,
$$
 E_B V_0=\mathbb E\big[\mathbf 1_{\sigma<\tau}E_{w_\sigma}V_{h_\sigma}\big]
                  +O_A(N^{-A}).                               \tag{2}
$$

Indeed at $w>L$ even starts give exactly
$\tfrac12 E_{w-1}V_{h+1}$. At $h=0$ killing discards at most
$|S|2^{-w}$ from odd starts. Otherwise set $w'=w+\theta-1$.
The odd images run over the class two modulo three up to
$2^{w'}+1/2$. Dropping the possible final point costs
$O(2^{-w})$, leaving
$\tfrac12 E_{w'}(3[x\equiv2\bmod3] V_{h-1}(x))$.

For $k=\lfloor w'/2\rfloor$ the test that first requires
$M_k\le h-1$ then uses (1) is a function of $(D_k,M_k,T^k x)$.
The removed positive tests all visit some member of $S$ before
date $k$. Since each target has at most two parents under $T$,
there are fewer than $|S|2^k$ such starts. The cost with or
without the residue factor is $O(|S|2^{k-w'})$. L13856 (1)
therefore removes the residue factor with error
$O_H((w')^{-H}+|S|2^{-w'/2})$ for any fixed $H>0$.
This argument for a singleton is independent of its size.
The live recursion takes at most $\lceil N\rceil$ steps
since $h_i\ge0$ until killing. The sum of errors, weighted
at each step by a subprobability, gives (2).

## The distribution at the stop

Set $c_0=\sqrt{2/\pi}$ and $f(u)=c_0 u e^{-u^2/2}$ for $u\ge0$.
For either $L$ above we have
$$
           \sqrt N\,\Pr(\sigma<\tau)\longrightarrow c_0.       \tag{3}
$$
To see this put $n'=(B-L)/\gamma\sim N$. Every live stop
is by $\lceil n'\rceil$. A stop before $n'-(n')^{7/10}$
requires a maximum height at least a constant times $(n')^{7/10}$
through $\lceil n'\rceil$, with exponentially small probability
in $(n')^{2/5}$ by the binomial tail and a union bound.
Survival probabilities at the two bounding dates give (3)
by reflection. In fact survival through $t$ has probability
$2^{-t}\binom{t}{\lfloor t/2\rfloor}$ and at a compatible
height $h\ge0$ the probability of survival and that height is
$$
 P_t(h)=2^{-t}\left(\binom{t}{j}-\binom{t}{j-1}\right),
             \qquad j=(t-h)/2 .
$$
Reflection through $-1$ counts the subtracted paths.
In particular (2) for $S$ through $Y$ gives a total upper
bound $c_0+o(1)$ in units of $\sqrt N/X$.

At a live stop at date $t$ write $z=L-w_t\in[0,1)$ for
the overshoot and $h=h_t$. Since $t\equiv h\bmod2$,
$$
                   z\equiv L-B+h\pmod d.                       \tag{4}
$$
There are at most three possible $z$ for each $h$, each fixing
$t$. Conversely for $h/\sqrt N$ in a fixed compact subinterval
of $(0,\infty)$ each admissible $z$ gives a compatible date
$t\sim N$. The probability $p_N(h,z)$ of this live stop satisfies
$$
 \begin{aligned}
 p_N(h,z)&\ll (h+1)N^{-3/2}e^{-c h^2/N} &&(h\ge0),\\
 p_N(h,z)&=\frac{2}{N}f(h/\sqrt N)k(z)+o(N^{-1})
                              &&\text{on those compact intervals},\\
 k(z)&=\Pr\left(\gamma j+\theta S_j/2>z\text{ for all }j\ge1\right),
 \end{aligned}                                                  \tag{5}
$$
where $S_j$ is an unrestricted fair walk from zero. For the
first bound $B-L\le t\le\lceil n'\rceil$ since each step
reduces $w$ by at most one. Use $P_t(h)$ with the binomial
point bound and $(h+1)/(t-j+1)$ for the reflection factor.
On compact intervals Stirling's formula in $P_t(h)$ gives
$2 f(h/\sqrt N)/N+o(N^{-1})$ uniformly.

To impose first passage, each previous scale $w_{t-j}$ must
exceed $L$. This means
$\gamma j+\theta(h_t-h_{t-j})/2>z$ for $1\le j\le t$.
Given survival at $h$, the last $m=\lceil C\ln N\rceil$
steps reversed have probability relative to fair steps
$P_{t-m}(h-S_m)/P_t(h)=1+o(1)$ uniformly, since $h>m$ and
all the scaled endpoints stay in a compact positive range.
Failures of the tests with $j>m$ have unconditioned probability
$O(e^{-c' m})$ by summing exponential binomial tails. Take $C$
large so this is $o(N^{-1})$ before conditioning. This gives
(5) uniformly including ties, with the strict inequality shown.

We detail the averaging used below. Along each fixed integer
progression of heights of step $a>0$, $L-B+h$ is uniformly
distributed modulo $d$, uniformly in the starting phase,
since $a/d$ is irrational. A geometric sum gives convergence
for each nonconstant character. Trigonometric approximation
and continuous upper and lower bounds give it for fixed
intervals. A finite grid then makes the interval error uniform,
including endpoints. By summation against the variation
measure this holds also for varying periodic tests of uniformly
bounded variation and supremum norm. A continuous weight in
$h/\sqrt N$ on a compact interval is allowed by subdivision.
In particular apply this to $k$ extended by zero off $[0,1)$
and summed over translates by $d$. It has bounded variation
since $k$ is nonincreasing. Sum (5) over $h,z$, discarding
both height tails by the first bound. Comparing with (3) and
$\int_0^\infty f=c_0$ gives
$$
                         \int_0^1 k(z)\,dz=d/2=\gamma.         \tag{6}
$$

## Alignment with a fixed component

Use the singleton transfer in (2) with $L=N^{1/5}$. Fix a
finite set of tilted minima $A$ with $\pi(A)>1-\epsilon$.
For a residual start $y\le2^L$ the minimum occurs by date
$128L$ since all sites are at least one. Retain only $y$
whose minimizing site lies in $A$. By L13778 the removed
$E_L$ mass is at most $\epsilon+o(1)$. For each retained
site choose a meeting with its representative. For a periodic
component choose the first arrival at $o_C$ instead. Thus the
paths of $y$ and $o_C$ agree from dates $i$ and $b$ respectively,
with $i\le128L+O_A(1)$ and $b=O_A(1)$. For all sufficiently
large $N$ and central heights $h/\sqrt N$ in any fixed compact
positive range, (1) gives
$$
 F^h(p(y))=r_C(h+e(y)),\qquad
 e(y)=D_b(o_C)-D_i(y),\qquad |e(y)|\le128L+O_A(1).             \tag{7}
$$
The shift is fixed for this $y$, independent of $h$ and $z$.

For a nonperiodic terminal $v$ under $F$, each fixed $y$
can have $F^h(p(y))=v$ for at most one $h$. Since
$E_{L-z}\le2 E_L$ on nonnegative functions, (5) bounds the
cost of deleting any set of residual starts, in units of
$N/X$, by a constant times its $E_L$ mass. In the same units
the error from heights outside $[\eta\sqrt N,R\sqrt N]$
is $O(\eta+e^{-c'R^2})+o(1)$ for small $\eta$ and large $R$.
These bounds hold uniformly in $v$. For a periodic terminal
use the units $\sqrt N/X$ instead. Summing (5) over all
heights now gives the same deletion and tail bounds.

Thus nonperiodic terminals off the lists of one and escape
receive $o(1)$ in units of $N/X$ uniformly. On the retained
components the periodic lists are already past their transient
parts and all other lists are injective. Sending $\eta$ and
$\epsilon$ to zero and $R$ to infinity justifies this conclusion.

For $v\in\mathcal A_C$, a fixed extra cycle, group retained
$y$ in $C$ by $e(y)\bmod\ell_C$. For one such class let
$a(z)$ be its $E_{L-z}$ mass. This function of $0\le z<1$
has uniformly bounded variation, being $2^{z-L}$ times a
nonincreasing count at most $2^L$. For this class (7) requires
one progression of heights modulo $\ell_C$. Periodize $k(z)a(z)$
as for (6) and sum (5) on the progression. In units of
$\sqrt N/X$ the result on the central range is
$$
 \frac{2}{d\ell_C}\int_\eta^R f(u)\,du\int_0^1 k(z)a(z)\,dz+o(1).
$$
Sum over the classes. Their masses add to
$\pi(C\cap A)+o(1)$ uniformly in $z$ by L13778. Using (6)
and removing the restrictions gives the limit $c_0d_C/\ell_C$.

## One moving terminal

For one or an escaping component let $q(y)$ be the product of
$3u/(3u+1)$ over odd departures up to but excluding the first
visit to one, or indefinitely on escape. By L14316 the
unnormalized law on $C$ tends weakly to $\mu_C$ of mass $d_C$.
It has no atoms since it is bounded by a constant times a
Hausdorff measure with gauge tending to zero. On escape a
vanishing product at one start would propagate to the entire
component by the shared tails, contradicting this conclusion.
Hence $Q(y)=y/q(y)$ is well defined. Along the paths used in
(7) the product telescopes to
$$
 Q(T^i y)=3^{J_i(y)}2^{-i}Q(y),\qquad
 \theta J_i-i=D_i-dJ_i .
$$
For the component of one this identity is used only through
the first arrival. It gives
$e(y)\equiv\log Q(y)-\log Q(o_C)\pmod d$.

Let $v=r_C(j)$ on an injective list. At central $j/\sqrt N$
the only contributing height for each retained $y\in C$ is
$h=j-e(y)$. It is central on a slightly enlarged interval.
Put $s=B-j$ and $t=L-\log y$. By (4) the overshoot condition
and the cutoff $y\le2^{L-z}$ are
$$
 t-z\equiv s-\log(Q(o_C)q(y))\pmod d,\qquad t-z\ge0.           \tag{8}
$$
Use (5), with $f(h/\sqrt N)=f(j/\sqrt N)+o(1)$. For each
retained $y$ its contribution in units of $N/X$ is
$$
       2 f(j/\sqrt N)2^{-L}
          \sum_{\substack{0\le z<1\\\text{(8) holds}}}
                2^z k(z)+o(2^{-L}).                           \tag{9}
$$
In (9) one can restore all omitted $y\in C$ at cost
$O(\epsilon)+o(1)$ in total, since there are at most three terms
per input. The errors are uniform on each retained compact
range and finite set of components.

Under $E_L$ restricted to $C$, $(t,q(y))$ tends in law to
$(\ln2)2^{-t}\,dt\,d\mu_C(q)$ on $t\ge0$. Indeed the part
$t\ge t_0$ has product law tending to $2^{-t_0}\mu_C$ by
the same convergence at $L-t_0$. Subtracting such tails gives
the joint law. In the limiting measure the test in (9) is
continuous almost everywhere even with the phase as an extra
variable tending to any fixed $s\bmod d$. The cutoff $t-z=0$
is null by atomlessness in $q$, as is $q=0$. For fixed $q>0$
the overshoot endpoints and the countably many jumps of $k$
give a null set in $t$. Thus the limiting evaluation is uniform
in $s$, by taking a convergent subsequence of phases in the
circle and applying weak convergence with that phase adjoined.

Write $\{u\}_d=u-d\lfloor u/d\rfloor$. For fixed $q$ the
values of $t-z$ are
$v'=\{s-\log(Q(o_C)q)\}_d+ld$ for integers $l\ge0$.
Integration in $t=v'+z$ supplies
$(\ln2)2^{-v'}\int_0^1 k(z)\,dz$ for each. Geometric summation
and (6) therefore give
$$
 \begin{aligned}
 \Psi_C(s)&=\frac{d\ln2}{1-2^{-d}}
       \int 2^{-\{s-\log(Q(o_C)q)\}_d}\,d\mu_C(q),\\
 \frac{N}{X}\#\{x\le X:p(x)=r_C(j)\}
    &=f(j/\sqrt N)\Psi_C(B-j)+o(1).                            \tag{10}
 \end{aligned}
$$
The coefficient is continuous by atomlessness, has period
$d$, mean $d_C$ and lies between $3d\ln2\,d_C$ and
$4d\ln2\,d_C$. The last two assertions follow by integration
over a period and $2^{-d}=3/4$.

The error in (10) is uniform over all these lists and indices.
Indeed the estimates after (7) discard the height tails uniformly,
and the shift on the retained starts is $o(\sqrt N)$. Indices
outside slightly enlarged compact intervals thus have uniformly
small contributions. Components outside the finite selection have
$d_C\le\epsilon$, and their actual contributions are bounded by
the same deletion estimate. Let the compact intervals exhaust
$(0,\infty)$ and then let $\epsilon$ tend to zero.

## First norm and the logarithmic average

Use weights $\Psi_C(B-j)$ on the injective lists and constant
weights $d_C$ for the extra cycles. The proposed measure on a
list places the corresponding weight times $f(j/\sqrt N)/\sqrt N$
at $r_C(j)$. Its total tends to $c_0 d_C$ by the rotation
argument following (5), using continuity and the mean of $\Psi_C$
for the injective lists. For the cycles each recurring site
receives $c_0 d_C/\ell_C+o(1)$ by a Riemann sum. The list
totals are dominated by a fixed constant times $d_C$.

Enlarge $Y$ to at least $2^{N^{2/3}}$ for this comparison.
A fixed finite family of components and compact ranges of
$j/\sqrt N$ have all their list sites below that cutoff
eventually, since $r_C(j)\le 2^j o_C$. On those parts the
difference in first norm tends to zero by (10) over
$O(\sqrt N)$ sites per injective list and by the periodic
site limits. Include all recurring sites of the chosen cycles.
These disjoint sets exhaust the limiting reference mass $c_0$
as the family and intervals increase. The total upper bound
after (3) leaves arbitrarily little actual mass outside them.
This proves convergence in first norm, also after restriction
back to the original $Y$ or any subset of it.

Finally apply this conclusion at each $b\in[B,B+d]$ with
the same cutoff $Y$. The error tends uniformly to zero since
the result holds along every sequence with $\log Y=o(b)$.
Replacing $b/\gamma$ by $N$ in the normalizations and the
arguments of $f$ costs $o(1)$ in first norm by compact
subdivision and the Gaussian tail. Integration over the
interval replaces $\Psi_C$ by $d_C$.

For $Y=2^{N^{2/3}}$ all the limiting mass is retained.
On escaping lists at most $N^\alpha$ distinct sites can
be at most $N^\alpha$. Their combined mass is
$O(N^{\alpha-1/2})$ by the uniform bound on $\Psi_C$ and
summability of the densities. Each fixed extra cycle has
all its recurring sites in $(1,N^\alpha]$ eventually.
The ordinary list has no odd member greater than one.
These facts give the claimed separation both before
and after averaging.
