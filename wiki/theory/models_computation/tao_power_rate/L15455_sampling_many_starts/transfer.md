---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer
desc: |
  Transfer a real integral across a block of fair bits. Only
  the gaps inside each list enter the relative error. Their
  occupation times allow the errors to be summed.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer

***

For [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]] take the tests and fair
experiment of the [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|proof]]. This page gives
a single comparison, then two ways of choosing its length.

## The comparison

Use one list or two with common time and point. In each list
choose an anchor. With two lists require that both anchors
have the same shift $c_i$. At an even boundary with height
$w$ and exponents $p_i$, on an interval $K$ inside the
original interval, suppose the least slope times $|K|$ is
at least $2^{10n}$, all arguments are at least $2^{9n}$,
and the total spread is at most $(10n)^{.62}$. Here $n$ is
a large even integer chosen before the count word. Write
$L=\ln n$ and let $D_i'$ be the final signed gap between
row $i$ and its own anchor, over all nonanchors of both lists.
Use one common fair block of length $n$.

In the integral over $K$ we may make the block update and
take a fresh uniform point in $K$, multiplying by the phase
in the proof. For any $1\le r\le\sqrt n$ the absolute error is
$$
 \ll L^{-4}
    +\frac1{\sqrt n}\sum_i
       \mathbb E[|D_i'|\mathbf1_{\{|D_i'|\le r\}}]
    +L^{-.30}\Pr(\exists i:\ |D_i'|>r).                 \tag{1}
$$
Without the anchor restrictions, for a fixed number of
rows the absolute error is $O(L^{-.30})$. In that assertion
we may designate a single anchor for the combined rows.
The tests need only have the substitution property in the
proof. In particular a product of two partition tests may
use a separate partition in each list.

## Comparing individual paths

Subdivide the least-slope coordinate into equal intervals
of log length $10n+O(1)$, meaning logarithm to base two.
The update law is common to all of them. Write $y$ for
that coordinate, chosen without a shift, and
$y_i=3^{e_i}y+C_i$ for the arguments, where
$e_i=p_i-\min p_l$ and $C_i=2^w3^{p_i}c_i$.
With $H_i=J_n(\lfloor y_i\rfloor)$, replace a row by
$\lfloor3^{a_i}2^{-n}y_i\rfloor$ and add $a_i$ to its
initial count. Here $0\le a_i\le n$ can depend on the
fractional part of $y$ and the first $n$ bits of its floor,
including **all** row counts. With failure probability
$$
 \ll (1+\mathbb E|H_i-a_i|)/\sqrt n,
$$
the original row after $n+m$ steps and the replacement
after $m$ agree in site and adjusted count, for $m=2n$.
The same bound holds on any retained count event with the
absolute gap in the expectation restricted to that event.

Indeed condition on the given data. The two sites to
compare after $n$ and zero steps have respective slopes
$3^{e_i+H_i}$ and $3^{e_i+a_i}$ in the unread quotient.
It has fair low $m$ bits up to exponentially small endpoint
errors. The lower-count site has odd slope. Order the two
sites by count and put $g=|H_i-a_i|$. In subtracting $3^g$
times the lower from the upper the common real argument
cancels. The integral intercept divided in absolute value
by $1+3^g$ is at most
$1+U_i(n)+3^{H_i}2^{-n}$, with $U_i$ the word offset.
The last two terms have means $n/4$ and one under the
fair word. To see the sharper bound needed here, the
recursion $U'=(3^eU+e)/2$ for a fair bit gives
$\mathbb E\sqrt{U'}\le\rho\mathbb E\sqrt U+1$,
$\rho=(1+\sqrt3)/(2\sqrt2)<1$. Also
$\mathbb E\sqrt{3^{H_i}2^{-n}}=\rho^n$.
The pair upper bound in the proof now gives the assertion.
The low bits together with the fractional part have the
ideal joint law up to exponentially small endpoint errors,
which can be paid directly.

At a fresh point a deterministic change by $h$ in a row
exponent costs $O((1+|h|)/\sqrt n)$ here. The two arguments
differ by a power of three, so after flooring the ordered
intercept lies in $[0,3^{|h|})$. Apply the same comparison
to the lower site. All comparisons stay above the finite
defect set since $T x\ge x/2$. On the whole fixed interval
at heights at least $v$, the same proof with
$m=\lfloor v/2\rfloor$ bounds the mean absolute difference
of the tests under simultaneous exponent changes $h_i$ by
$$
 \ll \sum_i (1+|h_i|)/\sqrt v,                            \tag{2}
$$
provided both sets of row heights are at least $v$.

One other comparison will be used below. Take independent
points of one uniformly selected cell of rank $j$ in the
original interval. For a row of height $v\ge j$ each pair
of floors has probability $O(2^{j-2v})$ and the difference
is $O(2^{v-j})$. At each fixed difference drop the cell
restriction, using the pair bound at gap zero through
$\lfloor j/2\rfloor$ steps on the full interval. Summing
over differences gives failure probability
$$
 \ll\sqrt{(1+v-j)/j}                                      \tag{3}
$$
for large $j$. This also bounds the loss for the row in
any joint test.

## Count events inside bins

Let $l$ be the total number of rows. Use
$D_0=n/L^C$ with $C>10l+20$, and $A>5l+10$ in the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/spectral|Fourier estimate]].
Discard incomplete endpoint bins in $y$ of length
$B_1=2^{\gamma n+2D_0}$ at exponentially small cost.
For any event $E$ in the tuple of exact counts, of
probability $p_E$ in the fair experiment, and any function
$W$ bounded by two and constant on the bins,
$$
 |\mathbb E[\mathbf1_E W]-p_E\mathbb E W|
       \ll L^{-.30}(p_E+L^{-A}).                          \tag{4}
$$
Fix $\phi=\{y\}$. The count test on $\lfloor y\rfloor$
has period $2^n$ and the indicated Fourier estimate applies
since $e_i\le n^{.65}$ for large $n$. Subtract the period
mean $p_E(\phi)$ and average over shifts
$0,\ldots,M-1$ with $M=\lfloor2^{\gamma n+1.5D_0}\rfloor$.
Against $W$ this costs $O((1+M)/B_1)$ by changing variables.
Outside the frequency window the multiplier is
$O(2^{-D_0/2})$ by the geometric sum. Parseval therefore
bounds the second norm on a period by
$O(L^{-.30}(p_E(\phi)+L^{-A}))$. The sampled range contains
exponentially many periods. Use Cauchy–Schwarz, then average
over $\phi$, since the discrete mean of $W$ differs from
its real mean by $O(1/B_1)$ and $\phi$ is uniform up to
exponentially small error. This proves (4).

Retain counts $|H_i-n/2|\le\sqrt n L$ and round to the
nearest multiple of $\lceil\sqrt n L^{-4}\rceil$. There
are $O(L^5)$ choices per row and the discarded probability
is $O(\exp(-cL^2))$ in either law. The marginal count
tuples on the full localized interval agree with their fair
law up to exponentially small error by complete periods.
For each fixed tuple of replacement exponents in this
range enlarged by $O(n^{.62})$, the rescaled bin in each
row has log length $2D_0+O(n^{.62})$. Replace the resulting
joint test by its mean on the bin. This costs
$O(L^{-C/2})$ in first mean over the whole interval. Indeed
sample two independent points in a uniformly chosen bin.
For row bin length $B'$ and total rescaled length $Y'$ each
pair of floors has probability $O(1/(B'Y'))$. For each
of $O(B')$ differences drop the bin restriction and apply
the pair bound at gap zero on the full interval for $2n$
steps. The fraction of failures is
$O(\sqrt{(1+\ln B')/n})$ as required. Union over rows
suffices. Even summing over $O(L^{5l})$ tuples thus costs
$O(L^{-4})$. This bound applies when the tuple is selected
from the data, by dropping the selection restriction in
each absolute error.

Using separate rounded counts everywhere, the individual
path comparisons cost $O(L^{-4})$. Apply (4) on each
retained tuple against the bin average, then restore the
exact exponents at the independent point by the same
rounding estimate. This proves the ordinary $O(L^{-.30})$
bound. Notice that only the comparison point is drawn
independently of the counts.

## One count per list

To obtain (1), when every $|D_i'|\le r$ use in each row
of a list the rounded anchor count minus the **initial**
signed gap from its anchor. Otherwise round separately as
before. On retained tuples all these exponents lie in
$[0,n]$. In the old path comparison and in restoration
at the independent point the additional cost is bounded
by the truncated term of (1), because the discrepancy is at
most the mesh plus the final absolute gap. The phase in
the adjusted test is independent of the rounding choice.

For bin averages take the common adjusted count in each
list as the baseline on all outcomes. Modify it boundedly
on outlying anchor counts. The correction, on the retained
event of some $|D_i'|>r$, is determined by the rounded tuple
and the bin. Use (4) for each such restricted event. The
sum of their probabilities is the last probability of (1)
or less, and $O(L^{5l})$ times the floor in (4) is negligible.
The baseline alone can drop the nonanchor restrictions,
paying the marginal tails on the full localized interval.

The one or two anchor counts in a full bin have their fair
joint law to $O_P(n^{-P})$ in total variation for every
fixed $P$. For two anchors condition on the fractional
part $\psi$ of the smaller anchor argument, whose interval
has log length at least $\gamma n+2D_0$. The other floor is
$3^g$ times its floor plus $\lfloor3^g\psi\rfloor$, for
the exponent gap $g$, since the shifts coincide. The lower
integer is uniform on an interval with endpoint losses of
exponentially small relative size. Use `tracks_restart` in
`paper/parts/p02_two_starts/pair_law.tex` with delay
$m_0=\lceil n^{.95}\rceil$ over the first $n-m_0$ steps.
The final counts are permitted observations at every step,
including the last where $m_0+1$ dates remain.

In this comparison the log length at date $t$ is the
initial log length minus $t$ plus $\theta$ times the smaller
adjusted count with initial offsets $0,g$. By marginal
binomial tails these lengths stay above $D_0$ and the
gaps are $O(n^{.62})$ outside an error smaller than every
inverse power. The square root of the normalized intercept
starts at most one. By `two_paths_common_bits_drift` of
`paper/parts/p07_machinery/two_paths_common_bits.tex`
its conditional mean after one step is at most $\rho$ times
its value plus one. Hence the normalized intercept stays
below $n^{O_P(1)}$ except at cost $O_P(n^{-P})$ by Markov
and a union bound. Thus at retained states $2m_0$ is less
than the log length minus one, and
$g_t+\log_2(2+|I_t|)\le m_0^{.7}$ for the ordered gap
and intercept, including both possible children by the
one-step formulas. Indeed $m_0^{.7}\gg n^{.62}+\log n$.
The interval displacement cost is at most
$2^{-D_0+O_P(n^{.62})}$ per step. Sum the restart errors
with sufficiently high power, then use fair bits for the
remaining $m_0$ dates by the interval length. Averaging
over $\psi$ gives the anchor marginal of the common
experiment by sublist consistency. One anchor can simply
be duplicated. This transfers the baseline and proves (1).

## Selecting a length from the laws of the histories

Here and on the [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/ranks|projection page]] $L$ may
be the logarithm of a larger height with $\ln n\asymp L$.
Consider a collection of active comparisons of bounded
total mass, before their next blocks are drawn. For a
temporary single block let $M_j$ denote the sum of the
expected distances from the respective anchors after
$j$ steps, integrated over this mass. Suppose the candidate
even lengths lie in $[a v,a'v]$ for fixed $0<a<a'$ with
$\ln v\asymp L$. Assume the ratio of maximum to minimum of
$$
 A_j=M_j+\sqrt v L^{-5},\qquad 0\le j\le\lfloor a'v\rfloor,
$$
is $O(L^6)$. These numbers are nondecreasing by the
martingale property.

For any internal signed gap $D_j$ through this one block,
$$
 \sum_{j<T}\mathbb E[|D_j|\mathbf1_{\{|D_j|\le r\}}]
             \ll r^2\mathbb E|D_T|.                     \tag{5}
$$
Indeed, with move indicator $B_j$, the sum of expected
moves from level $u$ is
$\mathbb E|D_T-u|-|D_0-u|$. At $u\ne0$ this is at most
$2\mathbb E|D_T|$ by the triangle inequality and the
submartingale property. On entry to a nonzero level the
conditional mean wait through a move is at most
$4+\nu_2(|u|)$ by `eng_pair_chain` in the same machinery
file. Equivalently holding for $h$ steps requires
$(3^{|u|}-1)x+I=0\bmod 2^h$ at a fair lower row, and
$\nu_2(3^{|u|}-1)\le2+\nu_2(|u|)$. To count the possible
unfinished wait, the chance of even reaching $u$ is at
most $\mathbb E|D_T|/|u|$ by the maximal inequality.
Sum over levels with weights $|u|$, using
$\sum_{1\le u\le r}u(4+\nu_2(u))\ll r^2$, to obtain (5).

Divide the candidate interval into $\lceil20\ln L\rceil$
pieces with comparable lengths and even endpoints. One
piece $[a_0,T]$ has $A_T/A_{a_0}\le2$. For
$r=\sqrt v L^{-.1}$, average (5) on the even dates there
before $T$. Some such $n$ has total truncated expectation
$\ll (\ln L)r^2 M_T/v\ll L^{-.1} A_n$. The large-gap
probabilities sum to at most $M_n/r$. Thus (1) allows
a common deterministic choice costing at most
$$
 C\left(L^{-4}+L^{-.08} M_n/\sqrt v\right).             \tag{6}
$$
One can choose the first qualifying piece and minimize
the truncated expectation there, resolving ties by the
earlier date. Use the last even endpoint below the upper
bound. No choice uses the sampled future.

## Descent for one list

Reanchor the first row at zero at height $w$, and let
$S$ be the sum of the distances to this anchor. Start
with $S\le\sqrt w(\ln w)^{.03}$. Take $v=w$, $L=\ln w$
and length fractions $.04,.06$ in (6). The ratio condition
holds by $\mathbb E S_j\le S+O(\sqrt w)$, using the
martingale second moments. Discard a step if any count
deviates from $n/2$ by more than $\sqrt w L^{.03}$.
Reanchor at row one with new height
$w'=w-n+\theta J_n(x_1)$ in the experiment. On retained
steps $w'/w=1-\gamma n/w+o(1)$, bounded away from zero and
one. Stop on the first violation of the bound on $S$ at a
boundary or on reaching a target height band.

Set $V=L^{-.08}S/\sqrt w$ and give a discard value zero.
Before discarding, $\mathbb E S_n\ge S$. The discard
probability and the lost mean of $S_n/\sqrt w$ are
$O(\exp(-cL^{.06}))$ by binomial tails and Cauchy–Schwarz.
Consequently
$$
 \mathbb E V'-V\ge c L^{-.08}\mathbb E S_n/\sqrt w
                -O(\exp(-c'L^{.06})).
$$
On stopping, including the last possible overshoot,
$V'=O((\ln W)^{-.05})$ if each step starts above $W$.
There are boundedly many steps per dyadic height band.
Telescope and sum (6), including the $L^{-4}$ terms and
discard costs, to obtain $o_W(1)$ total error uniformly in
the starting height. The bound holds also for any earlier
stop chosen from the revealed data. For any fixed rank
of leading cells the same choices work on every cell for
large $W$, since the fixed log length loss does not affect
the hypotheses.
