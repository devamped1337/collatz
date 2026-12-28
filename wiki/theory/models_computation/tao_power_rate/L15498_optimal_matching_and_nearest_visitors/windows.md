---
name: theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/windows
desc: |
  Stopping each path at first contraction controls all offsets.
  Repeated blocks with prescribed count give the reverse bound on
  frequency. A finite set of dilations then tests the window.
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/windows

***

We prove [[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index|parts (b) and (c)]] when $L/\sqrt b\to c>0$
is finite, and part (b) for wider windows. The
[relative estimates](relative.md) treat smaller $L$.

Write S for `paper/parts/p02_two_starts/short_intervals.tex`.
Choose a fixed $0<\alpha_0<1$, also less than $\alpha$ for (c),
and $s_0=\lfloor\alpha_0b\rfloor$. For an integer $h$ use
$$
 y_h=\lfloor3^h x\rfloor,\qquad
 M_u(h)=(T^u y_h,h+J_u(y_h))
$$
when $y_h>0$. Evolve each pair by applying $T$ and adding the
odd departure to the count. Equal pairs stay equal. Up to $s_0$,
every original start and each comparison start with $|h|=O(\sqrt b)$
stays above all defects for large $b$, since $Ty\ge y/2$.

The function $z(q)$ increases. The numerator in the derivative
of $I(z(q))$ is
$$
 -H'(q)(1-\theta q)+\theta(1-H(q)).
$$
Its derivative is $-H''(q)(1-\theta q)>0$ and it vanishes at $1/2$.
Here $I(-1/2)=1$, $I(0)=0$ and $I$ diverges at the right end of
its domain. Thus $K_v$ is an interval with continuous endpoints,
including if we extend the definition slightly above one. At
level one the right endpoint corresponds to $H(q_*)=\theta q_*$.
We use $H(q)>\theta q$ for $0<q<q_*$.

## 1. Representative states

Suppose $L\to\infty$, $L=O(\sqrt b)$. At an even date $t=O(L)$
and integer $h=O(L)$ with $j=t/2+h\ge0$, form the pair
$$
 (\lfloor3^j2^{-t}x\rfloor,j).                                 \tag{7}
$$
With probability $1-o(1)$ its continuation at $s_0$ equals
$M_{s_0}(h)$. This holds simultaneously for any fixed number of
deterministic choices.

Indeed, put $a=\max(0,-h)$ and condition on $x\bmod 2^t3^a$.
In the unread integer, (7) and $M_t(h)$ have odd slopes
$3^{j+a},3^{J_t(y_h)+h+a}$ and intercepts bounded by $2^{O(L)}$.
The $s_0-t$ low bits are fair up to exponentially small error
because $s_0<b-\Omega(b)$ and $a=O(\sqrt b)$. In the fair model
L14135 gives mismatch probability
$$
 \ll (1+\sqrt L+|J_t(y_h)-t/2|)/\sqrt b .
$$
The unconditional count is binomial up to exponentially small
error, by the odd slope for $h\ge0$ or by conditioning just on
$x\bmod3^a$ otherwise. Averaging proves the estimate.

Take all exponents $h_-\le h\le h_+$ in (7), where
$t/2+h_-\ge0$ and $h_\pm/\sqrt b$ converge. Allow every integer
site shift of absolute size at most $B$ with
$\ln(2+B)=o(\sqrt b)$. In the limit $b\to\infty$ followed by
$k\to\infty$, with probability tending to one every resulting
state at $s_0$ occurs on the unshifted grid
$$
 h_i=h_-+\lfloor i(h_+-h_-)/k\rfloor,\qquad 0\le i\le k .
$$
Indeed the low $t$ bits fix the fractional part $\zeta$ of
$3^{t/2+h_-}2^{-t}x$. Its integer part $u$ has $s_0-t$ fair bits.
Subtract the common count $t/2+h_-$ and apply S,
`short_intervals_grid`, to the starts
$3^i u+\lfloor3^i\zeta\rfloor+w$ for $0\le i\le h_+-h_-$,
$|w|\le B$. The span divided by $\sqrt{s_0-t}$ converges.
This includes span zero. By the first estimate the grid states
can be replaced by $M_{s_0}(h_i)$.

## 2. Upper bound for the possible exponents

Choose $C$ large with $q_C=(1-1/C)/\theta>1/2$ and
$C(1-H(q_C))>1$. We may increase $C$ to accommodate any fixed
bounded ranges of dates divided by $L$ below. Take
$n=2\lceil CL/2\rceil$. For each $y\in W$ stop at the first $t$
with $t-\theta J_t(y)\ge L$. The first $n$ parities at each
fixed translate of $x$ are fair by the parity bijection, since
$n<b$. Failure to stop by $n$ requires $J_n(y)>(n-L)/\theta$.
The binomial tail and a union bound over $2^L$ shifts show that
all paths stop with probability $1-o(1)$.

At a stop write $j=J_t(y)$. We have
$$
 L\le t-\theta j<L+1,\qquad
 |T^t y-3^j2^{-t}x|\le1+t/2.                                    \tag{8}
$$
Indeed $3^j2^{-t}(y-x)\le1$. Each odd step adds $1/2$ and the
remaining slope after that step is at most one because the
terminal value of $t-\theta J_t$ is a running maximum.

The expected fraction stopping at a specified $(t,j)$ is at most
$$
 2^{-t}\binom tj\le 2^{-t(1-H(j/t))}
                   \le 2^{-L I(z(j/t))}.
$$
For small fixed $\delta>0$ discard stops with $z(j/t)$ outside
$K_{v+\delta}$. Summing over $O(n^2)$ pairs and using Markov's
inequality, with probability $1-o(1)$ the discarded fraction
is strictly less than $2^{-(v+\delta/2)L}$. At $v=1$ it is zero.

Advance the remaining states to $n$. For each $(t,j)$, (8) gives
only $O(n)$ candidate integer shifts from $\lfloor3^j2^{-t}x\rfloor$.
Conditional on the low $t$ bits each fixed candidate separately
has $n-t$ fair low bits by its odd slope. Test all candidates,
without conditioning on the one used. With probability $1-o(1)$
all their additional counts differ from $(n-t)/2$ by at most
$n^{2/3}$ and all additional affine offsets are at most $n^8$.
This follows by a binomial deviation bound and Markov's inequality.
The mean offset after $u$ fair steps is $u/4$ since the mean
slope of one fresh step is one and the mean addition is $1/4$.
There are $O(n^3)$ tests.

Thus every retained state at $n$ has form (7) with $t$ there
replaced by $n$, plus an integer site shift $2^{O(n^{2/3})}$
in absolute value. The continuing slope is at most
$2^{\theta n^{2/3}}$. Its new exponent satisfies uniformly
$$
 h/L=(j-t/2)/L+o(1)=z(j/t)+o(1).
$$
The tests through $n$ are measurable in the low $n$ bits of $x$.
Apply §1 to the interval $K_{v+\delta}$ expanded by $\delta$ on
both sides, multiplied by $L$ and rounded outwards. We have
$n^{2/3}=o(\sqrt b)$. In the stated order of limits, a fraction
at least $2^{-vL}$ in **any** set of states at $s_0$ thus forces
a grid representative in that set, except with vanishing probability.

## 3. Lower bound on the frequency of an interior exponent

Fix rational $0<q<q_*$ and $\varepsilon>0$. We exhibit
deterministic $h_L/L\to z(q)$ such that, with probability
$1-o(1)$, at least a fraction
$2^{-L(I(z(q))+\varepsilon)}$ of $W$ agrees at $s_0$ with
$M_{s_0}(h_L)$. A fixed finite list follows by a union bound.

Choose a fixed even $d$ large enough that $k=qd$ is integral,
$\binom dk>3^k$ and
$$
 \frac{1-d^{-1}\log_2\binom dk}{1-\theta q}
       <I(z(q))+\varepsilon/2 .
$$
These follow from $H(q)>\theta q$ and Stirling's formula.
Use $B$ consecutive blocks of length $d$ each with $k$ ones in
its parity word, where
$$
 B=\left\lfloor\frac{L-\sqrt L}{d-\theta k}\right\rfloor,\quad
 t=Bd,\quad j=Bk,\quad h_L=j-t/2 .
$$
The probability of these blocks in a fair word is
$\beta=2^{-t}\binom dk^B$. Their real offset $U$ in
$T^t y=3^j2^{-t}y+U$ is $O_d(1)$ by the common slope
$3^k2^{-d}<1$ per block.

For odd positions $r_1<\cdots<r_j$ numbered from one, the offset is
$$
 U=\sum_{i=1}^j 3^{j-i}2^{-(t+1-r_i)}.
$$
This is the ternary series read on the reversed word through its
first $j$ odd positions. Reversal preserves the uniform conditional
law of the blocks. Appending further independent such blocks in
the reversed order changes nothing modulo $3^j$. By L15032, or
`ph_exact_counts` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`, the
infinite series has a square-integrable density with respect to
uniform ternary digits. Here the independent block counts are all
the constant $k$, with $\binom dk>3^k$ as required.

Put $u=\lfloor L^{1/4}\rfloor$. The conditional averages of the
density on the first $u$ trits converge to it in first norm.
Consequently refreshing the remaining trits through $j$ with
independent fair digits costs $o(1)$ in total variation, by
projecting onto the first $j$ trits. This estimate holds under
the conditional law of the rare words.

Let $w\in[0,2^t)$ be the residue for the word. The affine image
of $w$ is integral and congruent to $U$ modulo $3^j$ since two is
invertible there. Thus, with $[U]_{3^j}$ the least residue,
$$
 w/2^t\equiv [U]_{3^j}/3^j-U/3^j\pmod1 .
$$
After refreshing the trits the first term is a mixture of uniform
grids of mesh $3^{u-j}$. Couple to a uniform circle point within
that mesh. The correction is $O_d(3^{-j})$. Since $t>L$ eventually,
the index of the aligned block of length $2^{L-1}$ containing
$w$ is uniform up to total variation
$$
 o(1)+O_d(2^{t-L}(3^{u-j}+3^{-j}))=o(1)
$$
by counting block boundaries and using $t-\theta j\le L-\sqrt L$.

The first aligned block of that length starting at or above $x$
lies in $W$. Its index modulo $2^{t-L+1}$ is uniform since
$t<b$, including across wraparound. By Bayes' formula the
frequency of the words in that block divided by $\beta$ tends
to one in first mean over the index. Indeed the mean absolute
error is twice the preceding total variation. With probability
$1-o(1)$ the fraction in $W$ is therefore at least $\beta/4$.

All these sites at $t$ have count $j$ and differ from the
central site of (7) by $O_d(2^{\sqrt L})$, using the real offset
bound and $t-\theta j=L-\sqrt L+O_d(1)$. Apply the zero-span
estimate of §1. Finally $h_L/L\to z(q)$ and
$-\log_2(\beta/4)/L<I(z(q))+\varepsilon$ eventually.

## 4. Marks at a finite list of moving dilations

Suppose $h_i/\sqrt b\to a_i$ on a fixed list. The joint marks
of $y_{h_i}$ converge to the colors at $2\sqrt\gamma\,a_i$ in
[the time-one partition](profile.md). The multipliers move with
$b$. We give the specialization of the
[[theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles/_proof|proof of L15313]]
from “Insert particles at the sampled heights” onwards. It uses
the intermediate estimates of P and R, respectively
`paper/parts/p02_two_starts/polynomial_samples.tex` and
`paper/parts/p02_two_starts/several_tracks.tex`.

Add the same independent uniform $u\in[0,1)$ to $x$ throughout.
For $h_i<0$ the floor stays unchanged. Otherwise, for fixed $u$
this gives a shift at most $3^{h_i}$ on an odd multiple of $x$.
The fair low $s_0$ bits and L14135 at equal count bound the
probability of any change in mark by $O(b^{-1/4})$.

Put $r_0=4/3$, $k=\lfloor b/\log_2 r_0\rfloor$ and
$U=(x+u)r_0^{-k}$. This is uniform on $[A_b,2A_b)$ with
$1\le A_b=2^br_0^{-k}<r_0$. Pass to a subsequence with a
limiting endpoint and use the fixed limiting uniform law at
$o(1)$ cost in total variation. We need the labels at
$\lfloor r_0^k3^{h_i}U\rfloor$.

In the cited proof take $N=k$, all $s_i=C_i=1$, integer $M>2$,
$H=2\gamma Mk$ and $m=\lfloor2^H U\rfloor$. The anchors are
$\lfloor3^j2^{-\gamma t}m\rfloor$ at even dates $t$. Enter at
$t=2(M-1)k$ with deterministic input $j=h_i$. The scaled time
$\gamma t/H$ is $1-1/M$. The error inside the floor is at most
$3^{h_i}r_0^{k-Mk}=o(1)$ and the fractional part of the desired
argument has bounded density, so all entrance floors match with
probability $1-o(1)$.

Here are the parameter checks for the subsequent comparisons.

- All entrance inputs are $O(\sqrt H)$, inside the $H^{2/3}$
  allowance of the compositions. Each coordinate still has
  only one possible input at entrance. In the individual interval
  estimates use $\xi=1/3$, margin $\delta$ with $0<\delta<1/(4M)$
  and the same subdivision and delays as in L15313. On compact
  scaled ranges the heights at cuts are at least
  $\delta H-O(\sqrt H)$. Allow the bounded initial displacement
  in the first grid radius. The tail and delay estimates then
  apply over the same finite grids. In particular the delay loss
  at mesh $a$ and delay $l'$ is
  $O((1+a q_H)/\sqrt{l'})+o(1)$ with $q_H=\sqrt{H/\gamma}/2$.
  Choose meshes successively, then the final hold of length
  $\epsilon H+O(1)$, to make the sum of errors arbitrarily small.
  The estimates are summed over deterministic preceding points
  without conditioning on the observations.
- At the terminal scaled time $1-\delta$ each fixed retained
  history uses $j=O(\sqrt H)$. The bin exponent
  $\delta+\gamma\epsilon/4$ still gives variation
  $O(2^{-\gamma\epsilon H/4+O(\sqrt H)})$ inside each terminal
  floor. Thus the terminal product can be used as a bin weight.
  The last observation is at $1-\delta-\gamma\epsilon+O(1/H)$,
  so the joint margin $\gamma\epsilon$ in P,
  `prop_transfer_composed_maps`, is unchanged. With the
  refinement in that proof each comparison cell uses a fresh
  fair word shared by all rows, independent of $U$.
- R, `tracks_coalescing_rows_supplements`, allows convergent
  deterministic scaled inputs, including ties. Insert each
  particle at $h_i/q_H$ in both rounded and unrounded copies.
  All rows coalesce within one group because $C_i=1$.
  Each rounding follows a positive duration and the normal
  marginals put zero mass on its boundaries. The coupling of
  the two copies preserves expected absolute separation between
  roundings by order and the martingale property. The total
  expected error in position is at most the sum of meshes plus
  $\sqrt{\gamma\epsilon}$. As in L15313, these can be made
  arbitrarily small relative to $\sqrt\delta$ before applying
  the terminal modulus estimate.
- Stop the limiting motions at scaled time $1-d$ for
  $0<d<1/(4M)$ and $\delta<d/2$. Reflection bounds the density
  of a pair meeting at elapsed time $u$ by $O(1/u)$ uniformly
  in its initial distance. Thus the cost of ignoring new mergers
  before time one is $O_{\rm list}(Md)$. Thereafter average a
  fresh normal increment for each distinct stopped block.
  The normal averages of R, `tracks_normal_averages`, are
  uniform on compact stopped positions with base log height
  $\delta H+O(1)$, and the positions are tight. As in L15313,
  the increment variance in exponent units divided by $H$ can
  be changed from $(d-\delta)/(4\gamma)$ to $d/(4\gamma)$ at
  vanishing cost as $\delta\downarrow0$. For each block the
  averaged terminal test tends in second mean over $U$ to its
  natural probability, taking $H\to\infty$ then $\delta\downarrow0$.
  Boundedness gives the product limit despite the common $U$.
  Let $d\downarrow0$ to obtain one independent mark per cell.

Finally the time from entrance to the end is $1/M$. Scaling it
to one multiplies positions by $\sqrt M$, giving
$\sqrt M h_i/q_H=2\sqrt\gamma\,h_i/\sqrt b+o(1)$. The limit is
independent of the chosen subsequence.

## 5. The critical window and the nearest start

Now $L/\sqrt b\to c\in(0,\infty)$. Select at $s_0$ the states
whose site has mark one. By §2 the upper limit on the probability
of $D\ge2^{-vL}$ is bounded by the chance of a positive cell in
the expanded interval scaled by $2\sqrt\gamma\,c$, using §4
for each fixed grid and then increasing the grid size. Send
$\delta\downarrow0$. Local finiteness and the absence of a cut
at either fixed endpoint give the interval $E_v$ of the card.

For the lower bound use any finite list of rational $q$ with
$0<q<q_*$ and $I(z(q))<v$. In §3 take the slack small enough
for all of them. By §4 a positive color at any of the scaled
positions suffices in the limit. Exhausting a dense subset of
the interior detects every positive cell meeting $E_v$ almost
surely. Include exponent zero to intersect either bound with
either central color. By independent coloring the probability
of absence tends to $\mathbb E(1-p)^{N(E_v)}$. Equivalently the
limiting cost $-L^{-1}\log_2 D$ has the law of the infimum of
$I(z)$ for $z\in K_1$ of color one at $2\sqrt\gamma\,c z$,
with empty infimum infinity. Its atom at zero has mass $p$.

At $v=1$ strict inequality $D<2^{-L}$ means no visitor. Adding
the two disjoint absence probabilities gives the two-color
formula by complementation. Absence implies central color zero,
so dividing by $1-p$ in the limit gives the conditional tail
$\mathbb E(1-p)^{N(E_1)-1}$. Rounding the distance threshold to
a power of two is justified by squeezing $c$ from either side.
Continuity follows again from absence of fixed cuts.

In the resulting conditional law as $p\downarrow0$,
$p\log_2(1+h)/\sqrt b$ tends to an exponential of rate
$$
 2\sqrt{\gamma/\pi}\,(z_*+1/2).
$$
Indeed evaluate the limiting tail at $c=u/p$ for $u>0$.
By the [spatial averaging estimate](profile.md), the number
of cuts divided by interval length tends to $1/\sqrt\pi$ in
probability. It equals $N(E_1)-1$ before division. Use
$\ln(1-p)\sim-p$ and bounded convergence in probability.

For part (c) instead select states at $s_0$ whose continuation
differs at $s$ from $Z_s(x)$. Both frequency bounds hold even
for this path-dependent test. Include exponent zero. For a
fixed list of exponents use S, `short_intervals_late`, at
$$
 \min(s,n_*(b)),\qquad n_*(b)=\lfloor (b-b^{0.90})/\gamma\rfloor .
$$
Except with probability $o(1)$, distinct states have counts
in the strict order of their exponents, and no new agreement
in the list occurs after the cutoff. Thus if the two extremes
agree then every exponent agrees with zero, up to this error.
By the pair formula there the probability of disagreement tends
to the error function of the limiting extreme span divided by
$\sqrt{\alpha_* b}$, taking the ratio before the limit. Use
the expanded grid for the upper bound and approach the endpoints
from inside for the lower bound. This gives
$\operatorname{erf}(c|K_v|/\sqrt{\alpha_*})$.

## 6. Wider windows

Let $\sqrt b=o(L)$ and $L=o(b)$. In S,
`short_intervals_comparison`, take the auxiliary block width
parameter $u=1$ and use the states of color one at $s_0$.
Write $r_A$ for the smallest $|h|/\sqrt b$ with $y_h>0$ and
$M_{s_0}(h)$ of that color, using infinity for an empty set.
For every fixed cap the costs $-(L/b)\ln D$ and $2\gamma r_A^2$
differ by $o(1)$ in probability after capping. To test
$r_A\le K$ for fixed $K>0$, the bounded range of exponents
avoids the defects up to $s_0$. Equation `short_intervals_cover`
of S reduces the search to a fixed grid, with error vanishing
as the grid size grows after the integer limit. By §4 and the
same endpoint argument,
$$
 \Pr(r_A>K)\longrightarrow
 \mathbb E(1-p)^{N([-2\sqrt\gamma K,2\sqrt\gamma K])}
 =\Pr(R>2\sqrt\gamma K).
$$
There are infinitely many cells of both colors almost surely.
Remove the cap to obtain $R^2/2$ as the limit of the cost.
In particular, each color occurs with probability tending to
one by applying this to both marks.

For part (c) at $v=1$ the event is increasing in window length.
If $L/\sqrt b\to\infty$, even without $L=o(b)$, a critical
subwindow with arbitrarily large fixed $c$ gives limiting
probability one. The remaining small-window regime is in
[the relative argument](relative.md).
