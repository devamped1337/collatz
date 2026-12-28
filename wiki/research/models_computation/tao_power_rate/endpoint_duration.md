---
name: research/models_computation/tao_power_rate/endpoint_duration
title: Endpoints and durations of fast odd returns
desc: |
  At a fixed number of odd returns, a cutoff on their duration
  selects components missing one in reciprocal weight. A product
  separates cycles from escape. Counting endpoints by their peak
  weight recovers the escaping component densities with multiplicity.
tags: []
sources: []
created: 2026-12-24T04:33:15Z
updated: 2026-12-24T05:34:15Z
---

# Endpoints and durations of fast odd returns

***

After $n$ odd returns, keep the paths that took at most
$2n-\lceil n^{2/3}\rceil$ shortcut steps. Record the endpoint
and the exact duration, giving each start its reciprocal weight.
At each endpoint take the largest weight over durations.
Counting how often these peaks exceed a threshold recovers
the densities of the escaping components without knowing
which endpoints belong together.

## Two finite arrays

Use $T(2x)=x$ and $T(2x+1)=3x+2$ on positive integers. For odd
$x$ put $g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$. Write
$$
 \begin{aligned}
 G_n(x)&=\sum_{j=0}^{n-1}g(S^j x),\qquad D_n(x)=2n-G_n(x),\\
 Q_n(x)&=\frac{2^{G_n(x)}S^nx}{3^n x}
        =\prod_{j=0}^{n-1}\left(1+\frac1{3S^jx}\right).
 \end{aligned}
$$
For integers $n\ge1$ set $m=\lceil n^{2/3}\rceil$. At each
positive odd $y$ and integer $h$, sum $1/x$ over
$$
 0<x<4^n,\quad x\text{ odd},\quad S^nx=y,\quad G_n(x)=h,
 \quad D_n(x)\ge m .
$$
Call the sum $A_n(y,h)$. Write $A_n^+$ for the part with
$Q_n(x)>n+1$ and $A_n^-$ for the part with $Q_n(x)\le n+1$.
A path in the first part has repeated an odd departure. Indeed
the $j$th smallest of $n$ distinct positive integers is at least
$j$, so their product of correction factors is at most
$\prod_{j=1}^n(1+1/j)=n+1$. The second part can include
visitors to cycles at finite $n$.

Two starts belong to the same component if their forward paths
meet at possibly different times. On odd starts the definitions
using $S$ and $T$ agree by following a meeting to the next odd
site. Write $d_E$ for the natural density of a component $E$
among all positive integers. Every component either enters a
cycle or escapes, meaning it leaves every finite set. Let
$\mathcal E_+$ consist of the cyclic components other than that
of one, and $\mathcal E_-$ of the escaping components.

Choose any fixed odd $z_E$ in each component. Let $H_r$ sum $r$
independent gaps of law $\Pr(g=a)=2^{-a}$ for integers $a\ge1$,
with $H_0=0$, and write $p_r(h)=\Pr(H_r=h)$. Put
$$
 \begin{aligned}
 K_{n,z}(y,h)&=\sum_{t=0}^{n-1}[S^t z=y]\,
                         p_{n-t}(h-G_t(z)),\\
 W_n^\pm(y,h)&=c\sum_{E\in\mathcal E_\pm}d_E K_{n,z_E}(y,h),
                   \qquad c=\tfrac12\ln(4/3).
 \end{aligned}
$$
The kernel uses $t$ actual returns from $z$ and the duration of
$n-t$ independent gaps. It has total mass $n$. For each sign
the approximation as $n\to\infty$ is
$$
 \mathcal N_n(A_n^\pm-W_n^\pm)=o(1),\qquad
 \mathcal N_n(B)=\sum_y\left(
    \frac{\|B(y,\cdot)\|_1}{n}
   +\frac{\|B(y,\cdot)\|_\infty}{\sqrt n}\right).
 \tag{1}
$$
The derivation below uses the arguments for the signed
source expansion, first passage and cycle densities. It places
no restriction on the earlier values of $D_j$.

## Independent durations

For $r\ge1$ and $h\ge r$,
$p_r(h)=2^{-h}\binom{h-1}{r-1}$, with zero below $r$.
It has mean $2r$ and variance $2r$. Uniformly in integer $h$,
$$
 \sqrt r\,p_r(h)=\frac1{\sqrt{4\pi}}
       \exp\left(-\frac{(h-2r)^2}{4r}\right)+o(1).
 \tag{2}
$$
Indeed $p_r(h)=q_{r-1}(h-1)$ for the columns in
[[theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums/_proof|L14521, Approximation of the columns]],
where Stirling's formula and monotonicity on the tails give the
uniform estimate. In particular $\|p_r\|_\infty\ll(r+1)^{-1/2}$,
including $r=0$. For any fixed integers $a,b$,
$p_{r+a}(\cdot-b)-p_r$ has maximum norm $o(r^{-1/2})$ by (2).
Its $\ell^1$ norm is $o(1)$ by summing on $|h-2r|\le L\sqrt r$
and then letting $L$ grow using the two variance bounds.

It follows that $\mathcal N_n(K_{n,z})\ll1$ uniformly in $z$,
since $\sum_{r=0}^n(r+1)^{-1/2}\ll\sqrt n$. Fixed shifts of
the gap count and the duration in each summand cost $o(1)$ in
$\mathcal N_n$, by summing the two shift estimates over $r$.
A bounded number of end terms may also be dropped at cost
$o(1)$. If $S^u z=S^w z'$, pair $t\ge u$ with $t-u+w$.
The endpoints agree and the two actual durations differ by
$G_u(z)-G_w(z')$. Hence replacing $z$ by $z'$ in its component
costs $o(1)$ for each fixed pair.

## The duration cutoff

Let $M_n$ retain $h\le2n-m$ and set other entries to zero.
For each fixed $z$,
$$
 \mathcal N_n\big(M_n K_{n,z}
                -[z\text{ misses one}]K_{n,z}\big)=o(1).
 \tag{3}
$$
In the term at $t$ write $r=n-t$. The excess $2n-h$ has law
$D_t(z)+2r-H_r$. If $z$ visits one then $D_t(z)$ is eventually
constant. On a miss,
[[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_proof|L13800 (4)]] gives
$$
 D_t(z)\ge\beta t+\log_2(S^t z/z),\qquad
 \beta=2-\log_2(22/7)>0 .
 \tag{4}
$$
For fixed $0<\epsilon<1$, $t\ge\epsilon n$ and large $n$,
an error in (3) therefore requires $|2r-H_r|\ge m/2$.
Its probability is $O(\exp(-a m^2/n))$ for an absolute $a>0$,
uniformly in $0\le r\le n$. Apply exponential Markov with
parameter a small constant times $\pm m/n$, using the quadratic
bound near zero for the log moment generating function of a
centered gap. Even the sum of these probabilities tends to zero.
For $t<\epsilon n$ use mass one and the peak bound from (2).
The cost in $\mathcal N_n$ is $O(\epsilon+1/n)$ for
$\epsilon<1/2$. Let $\epsilon$ decrease to zero.

## Summing over all starts

Allow all positive odd starts. Apply $M_n$ and restrict $y$ to
either $y<2\cdot3^n$ or $y\le2^{3n}$. We show that both arrays
are within $o(1)$ of $W_n^++W_n^-$ in $\mathcal N_n$.

On pairs $(z,v)$ of an odd site and a nonnegative duration let
$P$ move mass to $(Sz,v+g(z))$, $A$ make the same move with
factor $3z/(3z+1)$, and $C$ add an independent gap to the
duration alone. Put
$$
 \begin{aligned}
 U_0(z,v)&=[v=0]/z,\qquad U_i=A^iU_0,\qquad B_0=U_0,\\
 B_i(z,v)&=[z>3^{i-1}]\,(U_i-CU_{i-1})(z,v)\quad(i\ge1),\\
 \sigma_i&=PB_i-B_{i+1}-[i=0]CU_0 .
 \end{aligned}
$$
Before the restrictions the array is, by
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_proof|L14365 (6) and (7)]],
$$
 P^nU_0=F_n+\sum_{i+t+r=n-1}C^rP^t\sigma_i,\qquad
 F_n=\sum_{i=0}^n C^{n-i}B_i ,
 \tag{5}
$$
with nonnegative indices and $\sum_{i,z,v}|\sigma_i(z,v)|<\infty$.
By [[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_proof|L13800 (5) and (8)]],
$$
 \sum_{i,z,v}[z\in E]\sigma_i(z,v)=c d_E,\qquad
 \sum_{y\le2^{4n}}|F_n(y,h)|\ll n(n+1)p_n(h).
$$
The first identity holds for every union of components.
The full density exists by
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133 for invariant sets]].
It equals the relative density among odds since the even starts
in the union through $X$ are the doubles of its starts through
$X/2$.
Absolute convergence gives $\sum_E d_E=1$ over all components.
The second estimate bounds the entire absolute mass of the
restricted $F_n$ by $O(n^2\exp(-a m^2/n))=o(1)$ after summing
over $h\le2n-m$.

One unit of $\sigma_i$ at $(z,v)$ contributes before restriction
$$
 \sum_{t=0}^{n-1-i}[S^t z=y]\,
       p_{n-1-i-t}(h-v-G_t(z)).
$$
For fixed $i,z,v$ this differs from $K_{n,z}$ by fixed shifts
and omitted end terms. Either endpoint restriction eventually
keeps every term since $S^t z\le2^n z$. By (3) and the meeting
comparison, the restricted unit contributes $K_{n,z_E}$ up to
$o(1)$ in $\mathcal N_n$ if $z\in E$ misses one, and $o(1)$
otherwise. Uniformly in $i,z,v$, the unit costs $O(1)$ by the
same peak sum as for $K_{n,z}$. Thus truncating to finitely many
sources costs at most a constant times the omitted absolute
mass in both the array and its approximation. Summing (5)
proves the assertion for both endpoint restrictions.

On the smaller range, $Q_n(x)\ge1$ gives
$x\le 2^h y/3^n<2^{2n-m+1}\le4^n$. Conversely $x<4^n$
implies $S^nx\le2^n x<2^{3n}$. Hence $A_n$ lies entrywise
between the two arrays. Their difference costs $o(1)$ in
$\mathcal N_n$, so the same approximation holds for $A_n$.

## Separating the cyclic part

On the smaller endpoint range the part with $Q_n(x)>n+1$ is
exactly $M_n V$ in
[[theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums/_proof|L14521, Reading the exponents and (2)]].
The inverse strings there give one term per odd start with
the prescribed endpoint and duration. Extending to $A_n^+$
costs at most the difference of the two arrays just bounded.

Equation (2) of that proof approximates $V$ in $\mathcal N_n$
by the sum over all cyclic components of
$$
 c d_E\sum_{t=0}^n[S^t b_E=y]\,
                 q_{n-t}(h-G_t(b_E)),
$$
where $b_E$ is an odd site on the cycle. Drop $t=n$ and use
$q_r(h)=p_{r+1}(h+1)$. The fixed shifts and the change from
$b_E$ to $z_E$ cost $o(1)$ for each fixed component. Applying
$M_n$ costs no increase in the errors, and (3) removes the
component of one. The omitted components outside any finite
list cost $O(\sum d_E)$ over that tail by the uniform kernel
bounds. This proves (1) for $A_n^+$. Subtraction from the
approximation for $A_n$ proves it for $A_n^-$.

## Which starts the arrays select

Write $X_n^\pm$ for the starts counted in $A_n^\pm$ and
$B^\pm$ for the union of the components in $\mathcal E_\pm$.
For either sign,
$$
 \sum_{\substack{x<4^n\\x>0\text{ odd}}}\frac1x
 \left|[x\in X_n^\pm]-[x<(4/3)^n][x\in B^\pm]\right|=o(n).
$$
Indeed $W_n^\pm$ is supported on endpoints in $B^\pm$. Also
its mass where $2n-h\le\log_2 y$ is $o(n)$. For a fixed
representative $z$ and $t\ge\epsilon n$, (4) puts the mean
$D_t(z)$ above $\log_2 y$ by at least
$\beta\epsilon n-\log_2 z$. Use the variance bound $2n$,
discard the first $\epsilon n$ terms and let $\epsilon$
decrease. Sum over components by the bound $n$ on each
kernel's mass. By (1) the same two restrictions together
lose only $o(n)$ in $A_n^\pm$. A retained endpoint puts
the start in the same component, and
$x\le 2^h y/3^n<(4/3)^n$. This bounds the weight selected
outside the proposed set. By (1) the mass selected
is $cn\sum_{E\in\mathcal E_\pm} d_E+o(n)$. Partial summation
of the odd density gives the same expression for the mass
in $B^\pm$ below $(4/3)^n$. This bounds the omitted mass too.

## Counting endpoints by peak weight

For each $u>0$,
$$
 \frac1n\#\{y:\sqrt n\,\max_h A_n^-(y,h)>u\}
 \longrightarrow
 F(u)=\sum_{E\in\mathcal E_-}
       \min\left(1,\frac{c^2d_E^2}{4\pi u^2}\right).
 \tag{6}
$$
Indeed, all sites $S^t z_E$ in $W_n^-$ are distinct, both
within a component and across components. For fixed $E$ the
scaled peaks there are $c d_E\sqrt n\,\|p_r\|_\infty$ for
$r=1,\ldots,n$. At $r/n\to s>0$ they tend by (2) to
$c d_E/\sqrt{4\pi s}$. Integration over $0<s<1$ gives the
term in (6), since equality to $u$ occurs on a null set.
By the peak bound a term above $u$ requires
$r\ll n d_E^2/u^2$. The resulting bound on the normalized
count is summable over $E$ locally uniformly in $u>0$.
Thus the limit for $W_n^-$ is continuous there. By (1) the
scaled peaks of $A_n^-$ and $W_n^-$ differ by more than any
fixed $\eta>0$ at only $o(n)$ sites. Comparing counts at
$u\pm\eta$ and then letting $\eta$ decrease proves (6).

The full curve determines the multiset of escaping component
densities. For $v>0$ put $a_E=c^2d_E^2/(4\pi)$. Then
$$
 v F(\sqrt v)=\sum_{E\in\mathcal E_-}\min(v,a_E).
$$
Its right derivative counts $a_E>v$ and its left derivative
counts $a_E\ge v$. Only finitely many terms can vary near
each $v>0$. A drop in slope of size $k$ gives $k$ components
of density $\sqrt{4\pi v}/c$. This recovers multiplicities
without assigning a particular start to a component.

## Measuring escape without the product cutoff

One may use $A_n$ itself in (6). Moreover
$$
 \frac1{\sqrt n}\sum_y\max_h A_n(y,h)
 \longrightarrow\frac c{\sqrt\pi}\sum_{E\in\mathcal E_-}d_E .
$$
To see this, first consider a single component in $\mathcal E_+$.
Choose its representative $z$ on the cycle. At any one of its
finitely many endpoints the times $t$ in the kernel form an
arithmetic progression. On successive visits $D_t(z)$ increases
by a fixed positive integer, by applying (4) to one full period
from that endpoint. Thus the means $2n-D_t(z)$ are distinct
integers at this endpoint.

Fix $0<\epsilon<1$. The terms with $r=n-t<\epsilon n$ cost
$O(\sqrt{\epsilon n})$ in the sum of peaks, by (2).
For $r\ge\epsilon n$ fix any $h$. At most $2n^{5/6}+1$ means
at the endpoint are within $n^{5/6}$ of $h$. Each corresponding
probability is $O_\epsilon(1/\sqrt n)$. For every other mean
the variance bound gives probability at most $2n/n^{5/3}$.
Thus these two groups together cost $O_\epsilon(n^{1/3})$
at each endpoint, uniformly in $h$. Divide by $\sqrt n$ and
let $\epsilon$ decrease to zero. This proves that the sum of
peaks for this kernel is $o(\sqrt n)$. By the uniform kernel
bound and summability of the densities the same holds for
$W_n^+$, hence for $A_n^+$ by (1).

Consequently adding $A_n^+$ changes the scaled peaks in (6)
by more than any fixed $\eta>0$ at only $o(n)$ endpoints.
Continuity gives (6) for the full array. For the sum of peaks
we may now replace $A_n$ by $W_n^-$ with error $o(\sqrt n)$
by (1). Distinctness of the escaping sites gives exactly
$$
 \sum_y\max_h W_n^-(y,h)
 =c\left(\sum_{E\in\mathcal E_-}d_E\right)
       \sum_{r=1}^n\|p_r\|_\infty .
$$
By (2) the last sum is asymptotic to $\sqrt{n/\pi}$, proving
the limit. The duration cutoff is still in force.

## Grouping the paths by their least odd site

One can localize the missing estimate to a single integer at a time.
For odd $x$ let
$$
 m_n(x)=\min_{0\le j\le n}S^j x,\qquad m_*(x)=\min_{j\ge0}S^j x.
$$
Write $t(x)$ for the first date minimizing $2^{t/16}T^tx$ and
$\Lambda(x)=T^{t(x)}x$. The minimum exists since $T^t x\ge1$.
The minimizing site is odd, since a halving would reduce the
tilted value. Let $\varpi$ be the limiting law of $\Lambda$ in
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
For either sign we have convergence in $\ell^1$ over the odd sites,
$$
 \mu_n^\pm=\frac1n\sum_{x\in X_n^\pm}\frac{\delta_{m_n(x)}}x
 \ \longrightarrow\
 \mu^\pm=c\sum_{\substack{a\in B^\pm\\a\ {\rm odd}}}
                \varpi(\{a\})\,\delta_{m_*(a)} .
 \tag{7}
$$
Here $\delta_z$ denotes unit mass at $z$.

Use the indicator estimate above to replace $X_n^\pm$ by
the odd $x<(4/3)^n$ in $B^\pm$. This costs $o(1)$ in $\ell^1$.
Every site before $t(x)$ exceeds $\Lambda(x)$, so
$m_*(x)=m_*(\Lambda(x))$. We show that the available $n$
returns suffice to see this minimum up to negligible weight.

Put $\theta=\log_2 3$ and $\gamma=1-\theta/2$. Consider odd
starts uniform in $[2^{b-1},2^b)$ with $b\to\infty$ and
$b\le(2\gamma-\epsilon)n$, for fixed $0<\epsilon<2\gamma$.
By [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|the joint landing law of L14131]],
$t(x)=b/\gamma+O_{\Pr}(\sqrt b)$ and $\Lambda(x)$ is tight.
These bounds in probability pass to the indicated odd interval
because it contains a fixed positive fraction of the starts
through $2^b$. If $r$ is the number of odd departures before
$t(x)$, then $S^r x=\Lambda(x)$ and $3^r x\le2^{t(x)}\Lambda(x)$.
Hence
$$
 r\le \frac{t(x)+\log_2\Lambda(x)-\log_2 x}{\theta}
 \le\frac b{2\gamma}+O_{\Pr}(\sqrt b).
$$
Thus $n-r$ tends to infinity in probability. On any fixed finite
set of possible $\Lambda(x)$ the number of further odd returns
needed to attain $m_*(\Lambda(x))$ is bounded. Tightness now gives
$m_n(x)=m_*(\Lambda(x))$ with probability tending to one.

In each such interval the sum of $1/x$ on the exceptional starts
is $o(1)$, since each weight is at most $2^{1-b}$. The bound
holds along every sequence of allowed $b,n$ with $b\to\infty$.
The remaining intervals up to $(4/3)^n=2^{2\gamma n}$ contribute
$O(\epsilon n+1)$ in total, apart from any fixed initial segment
of bounded weight. Moving an atom costs at most twice its mass.
After division by $n$, let $\epsilon$ tend to zero.

Finally $\Lambda(2x)=\Lambda(x)$ because the first step from $2x$
lowers the tilted value and multiplies the later tilted values
from $x$ by the same constant. Subtracting the even starts thus
gives the same limiting law on odd starts. By partial summation,
for each fixed $a$ its reciprocal weight on the odd starts below
$(4/3)^n$, divided by $n$, tends to $c\varpi(\{a\})$. This is
$\ell^1$ convergence since the total weights tend to $c$ and
$\varpi$ is a probability. Membership in $B^\pm$ is the same
for $x$ and $\Lambda(x)$. Restricting to these labels and mapping
$a$ to $m_*(a)$ gives (7).

A row at $z$ in (7) has positive limiting mass precisely if
$z\in B^\pm$ is odd, prime to three and $m_*(z)=z$. Indeed
$\varpi$ is supported on odd sites prime to three and $S$
preserves that condition. Conversely such a $z$ is itself a
tilted minimum. Every intervening even value is at least the
next odd site. Thus $\Lambda(z)=z$ and L14130 gives
$\mu^\pm(\{z\})\ge c\varpi(\{z\})\gg1/z$.

## What remains for convergence to one

By (1) the total mass of $A_n^\pm$ divided by $n$ tends to
$c\sum_{E\in\mathcal E_\pm}d_E$. By
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]],
every nonempty component has density at least an absolute
positive constant divided by its least member. Thus every
positive start reaches one exactly when both masses are $o(n)$.
For the escaping part one may equivalently ask for the count
in (6) to be $o(n)$ at any one fixed $u>0$, or for the sum
of peaks of $A_n$ to be $o(\sqrt n)$. The argument
leaves both sublinear bounds to be proved.

By (7) it also suffices to prove, for each fixed odd $z>1$ prime
to three and each sign, that $\mu_n^\pm(\{z\})$ tends to zero
along some subsequence. The subsequence may depend on $z$ and
the sign. Any path missing one would give a positive limiting
row by taking the smallest odd value from its first odd return
onward. A bound controlling only paths whose minimum grows with
$n$ would leave precisely those fixed rows untreated.

## Bounds on the two sums

The [[research/models_computation/tao_power_rate/finite_survival|finite survival bounds]]
give a power saving for the total weight above a growing minimum.
At a [[research/models_computation/tao_power_rate/fixed_minimum|fixed minimum]],
take $z>1$ odd and prime to three. If the path from $z$ ever
falls below $z$, the weight tends to zero even before division
by $n$. Otherwise it grows linearly.

One can also [[research/models_computation/tao_power_rate/consecutive_depths|compare consecutive depths]]
using the same excess threshold. It suffices to bound the
difference from above along the orbit of each fixed start in
one prescribed residue class modulo a power of three.
For escape alone, [[research/models_computation/tao_power_rate/balanced_targets|counts of first visits]]
at duration $2n$ give a test on a short interval of targets.
For both signs together, the [[research/models_computation/tao_power_rate/neighboring_fast_returns|changes at neighboring starts]]
in the duration test recover the variance of the visitor indicator.
