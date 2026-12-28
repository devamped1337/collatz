---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/means
desc: |
  Establish one-row phase means, average separated products
  over the entry height, and reduce general shifts to fixed
  limiting shifts.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/means

***

This proves the fixed-rank steps in
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|the two inductions]] for
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]]. We also need the estimate
on labels within the same block.

## One row

For the base law use `tracks_label_densities` in
`paper/parts/p02_two_starts/several_tracks.tex`.
A centered base indicator has mean tending to zero on
every fixed interval scaled to infinity. For a character
test $g$ with a nontrivial root write
$A(w)=\int_1^2g(\lfloor2^wz\rfloor)\,dz$. The one-track
case of `tracks_restart` in
`paper/parts/p02_two_starts/pair_law.tex` with delay
$\lfloor w/4\rfloor$ gives
$$
 A(w)=\tfrac\alpha2(A(w-1)+\beta A(w-1+\theta))+o(1).
$$
The observed site and count recover the test with its
character factor since no visit to $F$ is possible through
the delay. The delay satisfies the log length condition,
and the single row can be duplicated at zero gap.

By changing variables $A$ is uniformly Lipschitz. Any
locally uniform subsequential limit $a(u)$ of $A(w+u)$
satisfies the exact equation. Its iterates give
$a(u)=\alpha^n\mathbb E[\beta^J a(u-n+\theta J)]$ with
$J$ binomial $(n,1/2)$. The variation distance between
$J$ and $J+1$ tends to zero, yielding $a(u)=\beta a(u+\theta)$.
The equation gives $a(u)=\alpha a(u-1)$. Multiplying
$1,\theta$ by a common order gives incommensurable
periods. Continuity gives constancy, and the nontrivial
root forces zero. Compactness on bounded intervals now
gives $A(w)\to0$. Summing octaves and subtracting initial
segments proves the mean assertion. Moving shifts in a
compact set are allowed by an endpoint grid. Apply this
to every fixed cell. This starts the one-row case of the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/ranks|rank comparison]].

## Averaging the scale for separated products

We first use the completed one-row estimate to show, on
any fixed compact positive interval, for
$G_b(z)=g(\lfloor2^bz\rfloor)$,
$$
 \sup_{j\ge0}\|(P_{j+1}-P_j)G_b\|_2=o(1).                 \tag{1}
$$
For $j=o(b)$ this is the one-row result. For
$j/b\to u\in(0,1)$ use the same deterministic even
blocks at both ranks, of lengths between $b/L^\zeta$
and $3b/L^\zeta$ up to rounding, with
$L=\ln b$, $\zeta=.002$. Stop after the even time nearest
to $(b-j-R)/\gamma$, $R=b/L^{\zeta/2}$.
The remaining height is $j+R+O(1)$ with exponent of
modulus at most $b^{.56}$ apart from negligible tails.
The least log length at either rank dominates the block
length. The [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer|ordinary transfer]] error
summed over $O(L^\zeta)$ blocks tends to zero. By its
point comparison (3) both ranks give, in second norm up
to $o(1)$, the same scalar times the unprojected average
terminal function. If $j/b$ tends to one or any larger
limit, possibly infinity, first project at
$\min(j,\lfloor b\rfloor)$. Equation (3) makes its
distance from $G_b$ tend to zero. This proves (1).

On $[0,1)$ discard the first cell of any fixed large
dyadic rank and use the argument on the others, using
the one-row mean at earlier ranks. Let that fixed rank
increase to get (1) there as well. For $b=n$ integral
and either real or imaginary part, the function is
constant on cells of length $2^{-n}$. Put
$D_0=P_0G_n$, $D_i=(P_i-P_{i-1})G_n$ on that part.
Then $\sum_{i=0}^n\|D_i\|_2^4=o(1)$ by (1), the
one-row mean and orthogonality.

Use `cube_cells` and `cube_four_frequencies` in
`paper/parts/p02_two_starts/uniformity.tex`. For a real
dyadic step function bounded by one, they bound the
$2^k$-th power of the order-$k$ cube norm on the circle
of **any interval restriction** by a constant times
this sum, for fixed $k\ge2$. Hence the real cube norm
of $g(\lfloor2^W v\rfloor)$ on each interval restriction
in a fixed $[0,K]$ tends to zero for either part. Indeed
choose $2^n\asymp2^W$ with $2^n>(k+1)K2^W$. After
rescaling by $2^W/2^n$ each supported cube lifts uniquely
from the circle since the base and its $k$ neighbors
fix the increments and the support length is below
$1/(k+1)$. The bounded rescaling costs a fixed factor.
Here the real cube norm to power $2^k$ integrates the
product on the $2^k$ vertices over the base and all $k$
increments with Lebesgue measure.

Order the separated shifts, translating the interval
to put $c_1=0$, and reanchor at $d_1=0$. A moving
translated interval can be replaced along subsequences
by its limit with vanishing endpoint error. We obtain
$$
 \int_{-1}^0|\mathbb E_z H_{W+s,d,c}(z)|\,ds=o(1)          \tag{2}
$$
uniformly in the exponents and separated shifts.
Here $H$ is the unrestricted product. Indeed expand
complex factors into real parts and imaginary parts.
Put $r=2^s$, $v=rz$, absorbing the sign of the inner
average and the bounded Jacobian into a function of
$r\in[1/2,1]$. On pieces of $r$-length at most
$\epsilon$ fix $rI$ at the left endpoint at total cost
$O(\epsilon)$. Each of $O(1/\epsilon)$ integrals has
the form
$$
 \iint u(v)p_1(r)\prod_{i=2}^k p_i(v+c_i r)\,dv\,dr.
$$
The function $u$ is the indicated interval restriction
of the first row. The other rows are bounded by one
and can be restricted to a common compact interval.
By `cube_weighted_forms` in the same file this is
$O(\|p_1\|_2\|u\|_{U^k(\mathbb R)})$ with uniform
constant since all gaps are bounded below. First send
$W$ to infinity, then $\epsilon$ to zero. This argument
uses only the dyadic function and weighted integral
inequalities, so also covers the nontrivial phase factors.

## Entering a fixed band

In the first induction, after the large-spread case,
it suffices by subsequences to take spread $O(\sqrt b)$
and $d_1=0$ after reanchoring. Use the one-list descent
in the transfer argument to height at most $1.02W$, for
large fixed $W$. A spread stop costs $o_W(1)$ by the
large-spread case, since the normalized spread then
diverges as $W$ grows and all reanchored exponents are
$O(\sqrt w(\ln w)^{.03})$ at a height $w\ge W$.
The total transfer and discard error is $o_W(1)$.
Upon reaching the band, $1.006W\le w\le1.02W$ for
large $W$ by the step size and $.2<\gamma<.22$.
Choose one more even length nearest to
$(w-W-W^{.75})/\gamma$. It lies between $.02w$ and
$.099w$ for large $W$, so the ordinary transfer applies.
Use the same count and spread checks. This leaves height
$W+W^{.75}+O(W^{.51})$.


Continue the first row's **height walk** with fresh
independent fair bits until it first reaches $W$ or below.
The number $l$ of steps is $O(W^{.75})$ with count $r$
satisfying $|r-l/2|\le W^{.43}$ outside a vanishing
exception by the maximal inequality. Fix these values
independently of the fresh real point. Multiply all real
arguments by $3^r2^{-l}$, leaving their relative exponents
unchanged. In the individual path comparison take prefix
length $l$, further comparison duration $\lfloor W/4\rfloor$
and deterministic rescaling count $r$. All row heights
are $W+o(W)$, so the low bits are available with
exponentially small error. Each marginal count has mean
absolute deviation from $r$ at most
$O(\sqrt l+W^{.43})$, hence the total cost is
$O(W^{-.07})$. The scalar has modulus one.

The first-row fair words followed by the continuation
form a fair sequence since each block length was chosen
in advance of its draws. Extend after discards as needed.
An earlier crossing can only occur in regular blocks
starting below $2W$ or in the extra block. There are
boundedly many such regular blocks with mean heights
always above $1.006W$. Their crossing probability is
$O(W^{-1})$ by the maximal inequality, and the extra
block costs $O(W^{-1/2})$ since its mean heights are
at least $W+W^{.75}+O(1)$. Hence the retained
unnormalized terminal measure at $W+s$ is dominated by
the law of the first entry of this fair walk.

For fixed $W$ the upper limit as initial height grows
of the mass on any subinterval of $[-1,0]$ in $s$ is at
most a constant times its length. This is
`lem_phase_first_entry` of
`paper/parts/p02_two_starts/shifts_and_residues.tex`.
Indeed at entry with $j$ ones the date is
$\lceil b-W+\theta j\rceil$. The binomial point estimate
is $O(b^{-1/2}\exp(-c(j-(b-W)/(2\gamma))^2/b))$ for
$j\le10b$, with an exponentially small total beyond.
Group into intervals of $\lfloor\sqrt b\rfloor$ indices.
The phases in each are asymptotically uniform by the
geometric sum for each fixed nonzero harmonic and the
irrationality of $\theta$. Summing the Gaussian majorant
gives the bound.

Terminal spreads exceeding $M\sqrt W$ can be suppressed
with error tending to zero as $W$ and then $M$ grow by
the large-spread case, since exponents are $o(W^{.61})$.
Round the remaining exponents to a grid of mesh at most
$\epsilon\sqrt W+1$ keeping the first zero. This costs
$O_k(\epsilon)+o(1)$ by (2) of the transfer argument.
There are boundedly many grid points at fixed $M,\epsilon$.
For fixed $W$ the absolute integral at each is continuous
in $s$ and the shifts by bounded convergence, since floors
are locally constant for almost every $z$. Compactness
permits limiting shifts at this step. Apply the entry
bound by upper sums separately to each grid point, then
(2) here as $W\to\infty$. Finally increase $M$ and refine
the grid. This proves vanishing of the initial mean, and
of each fixed cell mean by using that cell as interval.

## What happens at equal shifts

For the second induction we use a terminal experiment also
needed for the [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/simulation|finite comparisons]].
Start at height $b$ with exponents $O(b^{.6})$. Use
deterministic even blocks of lengths between $b/L^\zeta$
and $3b/L^\zeta$ up to rounding through the even time
$n$ nearest to $(b-R)/\gamma$, where
$b/L^{\zeta/2}\le R=o(b)$. For a pair with identical
shifts or with
$|c_i-c_j|\le2^{-2b}$, let $D_t$ denote its signed gap.
For every fixed $M$,
$$
              \Pr(0<|D_n|\le M\sqrt R)=o(1).             \tag{3}
$$
The exponents stay $O(b^{.6})$ throughout except with
negligible probability. The ordered intercept at a
fresh block has normalized size at most two, since
the shift contribution is at most $2^{-b+O(b^{.6})}$.
At equal exponents the floors in a fresh block coincide
except with this exponentially small probability by
the common uniform fractional part. Thus a boundary
tie persists with high probability.

Let $\tau$ be first entrance to $|D_t|\le b^{.45}$.
If $\tau\le n-\delta b$ for fixed small $\delta>0$,
at least one complete fresh block follows the block of
entrance. By the square-root drift used on the transfer
page the normalized intercept stays below $b^{20}$
except at vanishing cost. Use only the bound at $\tau$
in applying the absolute gap bound for the rest of that
block. The conditional expected absolute gap at the
next boundary is at most $b^{.45}+O(\sqrt{\ln b})$.
At a boundary entrance take the remainder to be zero.
The next fresh block then fails to give equality of
sites and counts with probability
$O((1+b^{.45}+\sqrt{\ln b})/\sqrt{b/L^\zeta})=o(1)$
after averaging.

At $t=\lfloor n-\delta b\rfloor$, on $\tau>t$, the number
of moves satisfies $|Q_t-t/2|\ll b^{.96}$ apart from
a set of probability $o(1)$. Indeed subdivide the
blocks into pieces of lengths comparable to $b^{.8}$ as
in the [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/covariance|covariance estimate]]. Apply
its (2) at eligible starts including the piece containing
$t$. The lower cutoff is of order $b^{.432}$ and the
upper one of order $b^{.624}$. The union bound is on
failures at these starts before restricting to $\tau>t$.
The discrepancy sums to $O(b^{.2+.8\cdot.95})$.

Write $D_t=D_0+S_{Q_t}$ using a simple symmetric walk,
supplying independent fair signs on moves and fresh bits
on holds. The decision to move is known before the
next bit. The maximum difference of $S$ from its value
at $\lfloor t/2\rfloor$ in the deterministic window of
radius $O(b^{.96})$ is at most $b^{.49}$ except with
probability $o(1)$ by the maximal inequality in both
directions. Also
$\Pr(|D_n-D_t|>\delta^{1/3}\sqrt b)\ll\delta^{1/3}$.
The maximal atom $O(b^{-1/2})$ of the walk at
$\lfloor t/2\rfloor$ bounds the remaining probability
in (3) by $O(\delta^{1/3})+o(1)$ since $R=o(b)$.
Let $\delta$ decrease to zero.

## Arbitrary shifts and tests of agreement

For the second induction take any convergent subsequence
of the shift vectors, allowing coincident limits. Use the
large-spread assertion for marked projections or for
$P_j-P_0$ on unmarked tests. At bounded normalized spread
reanchor and use the regular one-list descent to the first
height at most $1.02W$, now without the last extra block.
Use the same laws on every cell of any fixed rank $j$.
On a spread stop the projected norm in question tends
to zero uniformly as $W$ increases. Otherwise the terminal
height is in $[W,1.02W]$ and the exponents are at most
$2W^{.6}$ in modulus. For fixed $W$ there are finitely many
exponent vectors, and the cell means are continuous in
the shifts and height by bounded convergence, including
for the partition indicator, which depends only on the
floors and exponents. Compactness allows the replacement
by the limiting shifts before $W$ increases. Thus only
fixed shifts need be treated.

Use $b$ again for the growing height. Apply the ordinary
transfer through the terminal experiment of (3) at
$R=b/L^{\zeta/2}$. The accumulated error is $o(1)$ since
$R$ dominates the block lengths. By (3), for every pair
of equal shifts the terminal exponents either agree or
differ by at least $M_b\sqrt R$ for a common $M_b\to\infty$
chosen sufficiently slowly, except with probability
$o(1)$. In the latter case the required norm tends to
zero by the large-spread case since $b^{.6}=o(R^{.61})$.
Otherwise every equal-shift class has identical floors
and counts, and between distinct classes the probability
of a meeting is $o(1)$ by the exclusion in the main proof.
The partition test is thus within $o(1)$ in second norm
of a constant. If that constant is one, the remaining
marked factors are a nonempty product at distinct shifts,
handled by the completed first induction. This proves
both fixed-rank assertions.

Finally for two rows test the indicator of adjusted
meeting **and unequal adjusted labels**. It is preserved
under each successful path substitution because prefixes
avoid $F$ and a common change of clock vector preserves
equality within each base label. No phase scalar is
needed. At a separating gap or a fixed positive shift
separation its mean tends to zero by the meeting
exclusion. Apply the same reduction to limiting shifts
at fixed $W$. For equal fixed shifts (3) leaves either a
separating gap or identical sites with identical adjusted
counts and labels. Thus this test too has vanishing
mean. A union bound over pairs proves the within-block
assertion.
