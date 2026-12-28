---
name: theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/affine_labels
desc: |
  Compare labels on moving multiples of fixed linear forms with
  coalescing Brownian motions. The comparison can retain a
  partition into intervals in the one-variable case. It also
  applies to two samples sharing the same modulus.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/affine_labels

***

This gives the finite lists used for the
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_proof|joint harmonic law]] and the
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/products|prescribed starts in L15444]].
Assume the finite-place rational Subspace Theorem as in
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]].
Use $T,J,\gamma$ and the labels of [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_index|the statement]].
Write $\theta=\log_2 3$, $N=\log_2 X$. The number of rows
and the dimension are fixed throughout.

## 1. The comparison

Let $y$ be a uniform integer vector in $X I$ for a fixed
box $I$ with nonempty interior compactly contained in the
positive orthant. Let $l_i$ be fixed nonzero linear forms
with nonnegative integer coefficients of gcd one. Take
$$
    c_i3^{e_i}l_i(y)+b_i,\qquad
    (c_i,6)=1,\quad c_i\ge1,\quad e_i\ge0,\quad b_i\ge0,
    \qquad c_i+3^{e_i}+b_i=X^{o(1)} ,                         \tag{1}
$$
with integer parameters. The joint law of the labels at
these arguments is within $o(1)$ in total variation of
the following law. Within each group of identical $(l_i,c_i)$,
start standard coalescing Brownian motions at
$2\sqrt{\gamma/N}\,e_i$. Use independent systems in different
groups and give each cluster at time one an independent
natural label. In dimension one we may also report the cell
of $y$ in any partition of $X I$ into $X^{o(1)}$ intervals.
Compare with the product of its actual marginal and that
label law.

First remove $b_i$ by
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135, the fair pair bound]].
Indeed when two positive starts differ by $b$, equal
sites and equal counts after $m$ steps is an event on the
low $m$ bits alone. Each lift by $2^m$ adds $3^{J_m}$
to its endpoint. On uniform low bits the failure probability
is $O(\sqrt{\ln(2+|b|)/m})$, zero for $b=0$. In (1) take
$m=\lfloor N/2\rfloor$, using an odd coefficient of $l_i$.
The incomplete periods cost $O(2^m/X)$. Neither path
reaches a fixed finite defect set in those steps since
$T^v x\ge2^{-v}x$. This comparison on the full sample
also bounds the cost of retaining the cell observation.

Pass to subsequences on which equality among the $c_i$
is fixed and each signed difference $(e_i-e_j)/\sqrt N$
has an extended limit. Split each group further by finite
limiting difference. For each resulting group $G$ let $d_G$
be the exponent of one member and put
$z_i=\lim 2\sqrt{\gamma/N}\,(e_i-d_G)$.
It suffices to run independent systems for these smaller
groups from $z_i$. Indeed two motions at distance $a$ fail
to meet by time one with probability
$\operatorname{erf}(a/2)$ by reflection at variance rate two.
The chance of any contact across a divergent gap tends
to zero. Couple nearby starts by putting both lists in one
system, in which matched pairs meet by time one except with
probability $o(1)$. Each sublist has its own law by the
martingale characterization below.

## 2. The fair counts

Fix $0<\delta<1/4$ and let $n$ be even nearest to
$(1-\delta)N/\gamma$. Give each coordinate of $y$ independent
fair low bits through $n$. We show that
$$
 Y_i=2\sqrt{\gamma/N}\,
       (e_i-d_G+J_n(c_i3^{e_i}l_i(y))-n/2)                    \tag{2}
$$
converge jointly to the indicated motions at $1-\delta$.
We give the varying-slope argument, using the method of
'Coalescing rows' and 'Disagreement at a large slope ratio'
in `paper/parts/p02_two_starts/several_tracks.tex`.

Reveal one bit of every coordinate at a time. The next
parity on each row is fair conditionally on the past, by an
odd coefficient and the odd multiplier of the unread bits.
Thus each centered count is a martingale. Write $\xi_i$ for
its increments, each $\pm1/2$. We determine the partial sums
of the conditional products of two increments.
For distinct $l_i,l_j$ a two-column minor has fixed nonzero
determinant $D$, by primitivity. The two input words have
density at most $2^{2v_2(D)}$ relative to independent words.
Indeed after fixing the other columns, invert the odd
multipliers and use the adjugate of the minor to bound
the size of each fiber. Parity words are a permutation of
input words by the same fresh-bit rule. For independent
words the maximum absolute partial sum of $\xi_i\xi_j$
is $o_{\Pr}(N)$ by the second moment maximal inequality.
The density bound transfers this, and the conditional
products have the same estimate since subtracting them
leaves bounded martingale differences.

For a common form use the fair word $l_i(y)$. Its unread
quotient has uniform remaining bits even given the full
past, including at stopping times. Put
$D_v=e_i+J_v(i)-e_j-J_v(j)$, using row indices for the
arguments of $J_v$. At time $v$ the slopes in this quotient
are $c_i3^{e_i+J_v(i)}$ and $c_j3^{e_j+J_v(j)}$.
The next parities either agree or disagree for both choices
of the next bit. Therefore $\xi_i\xi_j$ is predictable,
and $D_v$ stays fixed on agreement and moves by a fair sign
on disagreement. Call the reduced slopes in descending
order $L,M$, using $a,b$ for the ordered row indices. Then
$\log_2 L\ge\theta|D_v|$ because neither $c$ is a multiple
of three.

**Large reduced slopes.** Start blocks of length
$k=\lceil N^{3/20}\rceil$ after
$$
 v_0=\left\lceil N^{7/10}+4\theta\max_i e_i
                       +4\max_i\log_2 c_i\right\rceil=o(N).
$$
Except with probability $o(1)$ every full block starting
with $\log_2 L>N^{1/5}$ has proportion of disagreements
within $N^{-1/20}$ of $1/2$.

To see this, write $U_v(x)=T^v x-3^{J_v(x)}2^{-v}x$.
Each fair row has $\mathbb E U_v=v/4$ by the recurrence
with multipliers $1/2,3/2$ and increments $0,1/2$.
With probability $1-o(1)$ all offsets through $n$ are at
most $N^{10}$, and all counts deviate from $v/2$ by at
most $N^{27/50}$, by Markov's inequality, binomial tails,
and a union bound. Hence at each block start $v$,
$$
       \log_2 L\le\theta(\max_i e_i+2N^{27/50})
                       +\max_i\log_2 c_i<v .
$$
For current sites $x_a',x_b'$ the integer
$P=M x_a'-L x_b'=M U_v(a)-L U_v(b)$
depends only on the past. At a single date fix the counts,
the order, and $\lfloor P/L\rfloor$, imposing the bounds
at that date only. There are polynomially many choices.
A residue of $P\bmod L$ determines $2^v U_v(a)\bmod L$
since $M$ is invertible there. The numerator is between
zero and $2^v N^{10}$. Each possible numerator at that
count determines the input word of row $a$, by reducing
the affine identity modulo $2^v$. Thus the joint probability
of the fixed data and any one residue is at most
$N^{10}/L+2^{-v}$, without dividing by the probability of
the data.

Given this past, $x_b'$ is uniform modulo $2^k$.
The conditional probability of a bad next block depends
on the past only through the fixed slopes and $P$.
Average it over the $L$ possible consecutive integers $P$.
Since $M$ is odd, $M x_a'=L x_b'+P$ gives independent
uniform residues up to $O(2^k/L)$ in total variation.
The average bad probability is at most
$2\exp(-2kN^{-1/10})+O(2^k/L)$ by the parity bijection and
the binomial bound. Multiplying by $N^{10}+1$ pays for
the joint residue bound. Summation over the data and
blocks proves the assertion.

**Small reduced slopes.** If $c_i\ne c_j$, then $L>M$.
For any level $h$ the expected number of moves from $h$
is $\mathbb E|D_n-h|-|D_0-h|\le\sqrt n$ by conditional
drift and the martingale variance bound. Entries including
time zero number at most one more. At entry, staying for
$u$ further steps requires equal parity words, hence
congruent sites modulo $2^u$. Their difference has slope
an odd multiple of $L-M$. The conditional probability
is at most $\min(1,2^{v_2(L-M)-u})$. At levels with
$\log_2 L\le2N^{1/5}$ this gives an expected duration
$O(N^{1/5})$ per entry. There are $O(N^{1/5})$ such
levels. Their expected total time is $O(N^{9/10})$.
This includes every block starting with
$\log_2 L\le N^{1/5}$ since a step changes $\log_2 L$
by at most $\theta$. For the same $c$ in groups at
diverging separation, the martingale maximal inequality
gives probability $o(1)$ of approaching even to
$|D_v|\le N^{3/10}$. In both cases the conditional product
sums are uniformly $o_{\Pr}(N)$ by the large-block estimate,
allowing $v_0$ initial steps and one incomplete block.

Within one group let $\tau$ be first approach to
$|D_v|\le N^{3/10}$ capped at $n$. The same estimate holds
up to $\tau$. At an earlier approach the two sites are
in ratio $3^d$ up to an integer intercept $P$ with
$d=|D_\tau|$ and $|P|/(1+3^d)\le N^{10}$ outside the
offset exception. Impose this bound only at approach.
The smaller slope is odd in the fair unread word.
With $m=\lceil N^{4/5}\rceil$ fresh bits, extending the
word if necessary, L14135 gives failure of equal sites
and adjusted counts with probability
$O((1+N^{3/10}+\sqrt{\ln N})/\sqrt m)=o(1)$.
Identical arguments and counts require no estimate.
Thereafter the products equal $1/4$. Their partial sums
are therefore $(v-\tau)_+/4+o_{\Pr}(N)$ uniformly.

**Limit.** Use linear time on $[0,1-\delta]$ and spatial
factor $2\sqrt{\gamma/N}$. The bounded-increment limit,
stopping, and Brownian characterization in
`paper/parts/p07_machinery/probability_and_analysis.tex`
(`lem_probability_limits`, `lem_probability_stopping`,
and `lem_probability_brownian`) apply. The list is fixed,
the increments are $O(n^{-1/2})$, and the stopped time
coordinates record only the minimum of the current time
and each scaled approach time. These are adapted and
uniformly Lipschitz. On any convergent subsequence of the
tight paths and capped times, the limiting continuous
martingales have diagonal brackets $t$, zero cross brackets
across groups, and cross brackets $(t-\tau_*)_+$ within
each group, with $\tau_*$ the limiting capped time for that
pair. The stopped time coordinate makes $\tau_*$ a stopping
time in the right-continuous filtration.

For that pair the difference has bracket $2(t\wedge\tau_*)$.
It vanishes at an approach before the end by continuity,
and stays fixed thereafter by optional sampling. Up to the
approach its sign is fixed, taking a subsequence with fixed
initial order, since the discrete gap moves by at most one.
Continue the stopped difference by independent Brownian
increments of variance rate two. The continuation is
Brownian from the initial difference and takes both signs
immediately after its first zero. Thus contact cannot precede
the capped approach. Up to the first contact of distinct
positions in a group, representatives have identity bracket
rate, hence independent Brownian increments stopped there.
Retain one per merged cluster and repeat with the past in
the initial filtration. This identifies (2), including ties
at time zero.

## 3. Transfer to the box

In dimension one with cell observation, discard cells
shorter than $X/((K+1)\ln X)$ for $K$ cuts, at cost
$O(1/\ln X+K/X)$. Do the transfer on each retained cell,
otherwise on the full box. Write $I'$ for its scaled box
in the coordinates of $I$. Each side of $X I'$ has
log length $N+o(N)$.

For a fair prefix through $v$ set
$$
 m_v=\min_i(e_i+J_v(i)),\qquad
 z=3^{m_v}2^{-v}y+\alpha_v
$$
where each coordinate of $\alpha_v$ lies in $[0,1)$ and
makes $z$ integral on the prefix. In this coordinate the
current sites are
$$
 S_i l_i(z)+b_i',\qquad S_i=c_i3^{e_i+J_v(i)-m_v},
 \qquad b_i'=U_v(i)-S_i l_i(\alpha_v).                            \tag{3}
$$
Each intercept is integral by evaluating on a lift. On
the count event above the log lengths of the transformed
box are $w_v+o(N)$, $w_v=N-\gamma v\ge\delta N+O(1)$.
The slopes are $2^{o(N)}$ and all sites throughout the
box are at least $2^{w_v-o(N)}$ by nonnegative offsets
and the lower bounds on the original forms.

At the root erase the classes modulo $3^{m_0}$ in each
coordinate of $z$. Use blocks of length
$\lfloor\gamma\delta N/(16\theta)\rfloor$, shortening the
last. From independent uniform integer coordinates on the
transformed box, the low block bits are uniform up to
exponentially small errors. They give the same branches
as the original unread coordinates, since $3^{m_v}$ is odd.
For block length $\ell$, $v'=v+\ell$, the child coordinate
$$
          z'=3^{m_{v'}-m_v}2^{-\ell}(z-\alpha_v)+\alpha_{v'}
$$
ranges on one residue class in each coordinate modulo
$3^{m_{v'}-m_v}$ in the child box. Indeed the branch fixes
$z$ modulo $2^\ell$, and the formula maps that progression
onto the indicated progression. The child identities (3)
are the actual iterates on this branch, since the affine
identities hold on all lifts of the original prefix.
No site reaches the fixed finite set during the block,
by the starting lower bound. Discard atypical counts in
the fair experiment at total cost $o(1)$.

At the child erase the classes again, one coordinate at
a time, holding the others fixed. Indeed
$0\le m_{v'}-m_v\le\ell$ and the modulus has binary log
at most $\gamma w_{v'}/4$ for large $N$, as does the root
modulus relative to $w_0$. Apply L14125 to the rows with
positive slope in that coordinate. The others are constant.
The interval has log size $w_{v'}+o(N)$, the log slopes
are $o(w_{v'})$, and the labels are read from the endpoints
at $\lfloor w_{v'}/2\rfloor$, before any visit to the fixed
set is possible. This delay exceeds the log modulus divided
by $\gamma$ by a fixed fraction of the log length.
For example take the modulus exponent bound $1/2$ and
the delay margin $1/8$. The error is uniform in the
shifts, with only the prime three in the modulus.
There are boundedly many blocks at fixed $\delta$.
At each comparison the test is the eventual label tuple
on the current sites. Erasing a class compares its
expectation, without claiming preservation of the next
block bits. Iterating these bounds in expectation gives
the terminal comparison with a fair history followed by
uniform integers in its box.

At $v=n$ use a common real vector $u$ uniform on $I'$,
taking floors of $3^{m_n}2^{-n}X u+\alpha_n$ for the
terminal integers. Boundary errors are exponentially small.
The sites in (3) may be replaced by
$$
  \left\lfloor c_i2^{N-\gamma n}
           3^{e_i+J_n(i)-n/2} l_i(u)\right\rfloor .             \tag{4}
$$
For fixed fractional parts the two expressions differ by
a fixed integer of size $O(N^{10}+S_i)=2^{o(N)}$ on the
offset event. Conditional integer parts have only a
bounded number of boundary points to adjust per coordinate.
An odd coefficient and $\lfloor w_n/3\rfloor$ bits give
the replacement by L14135 before a possible defect.
The real vector and the fair history in (4) are independent.

## 4. The terminal labels

Multiply any fixed product of label indicators by any mask
of modulus at most one on the observed cells. Sum over cells
with their sampling weights. Rounding to their volume
weights costs $O((1+K)/X)$ in dimension one, and $O_I(1/X)$
on an uncut box. The fair law is common to all cells.

In (4) write the exponent as
$d_G+\lfloor Y_i\sqrt N/(2\sqrt\gamma)\rfloor$, exact on (2).
At fixed $\delta$ the integrated test has oscillation
$O_{\delta,I}(\|Y-Y'\|+N^{-1/2})$ on compact sets. Indeed
the two log heights are $\delta N+o(N)$, and each $l_i(u)$
has bounded density on a fixed compact positive interval
on the full box. Drop the mask when bounding absolute
differences. The first estimate of 'Shifted rows' in
`paper/parts/p02_two_starts/several_tracks.tex`
bounds the first norm for an exponent shift $j$ by
$O((1+|j|)/\sqrt{\delta N})$, rescaling the interval to
start at zero and end at one for an upper bound. Thus
coupling on a large compact set permits replacing (2)
by its Brownian limit even for these varying tests.

On each terminal partition, the distinct positions have
an integrable subprobability density, using one coordinate
per cluster. In a construction by priority among independent
Brownian drivers, the winner of each cluster follows its
own driver. Restricting their joint law to the partition
preserves absolute continuity. These densities at time
$1-\delta$ converge in first norm to the time-one densities
as $\delta\downarrow0$. Indeed suppress new contacts after
$1-\delta_0$ at a cost tending to zero with $\delta_0$,
by the finitely many pair hitting laws. With the partition
frozen, the last increments have independent normal densities
of variance $\delta_0-\delta$ continuous in first norm at
$\delta=0$. Then decrease $\delta_0$.

Within each cluster the forms, $c_i$, $d_G$, and positions
agree. Combine the tests there. Approximate each time-one
density in first norm by a finite sum of products of normal
densities of positive variance with constant weights, by
Gaussian convolution followed by discretization on a compact
set. For a product density the position averages separate
at fixed $u$. Use 'Normal averages of rows'
(`tracks_normal_averages`) in the same paper file.
For any fixed normal density $\psi$ of positive variance
and fixed mark $F$, it gives
$$
 \int\psi(z)F\big(\lfloor2^w3^{\lfloor z\sqrt N\rfloor}v\rfloor\big)\,dz
                      \longrightarrow d(F)
$$
in second norm on bounded positive intervals in $v$, taking
$N\to\infty$ then $\delta\downarrow0$ when $w/N\to\delta$
at fixed $\delta$. Here $d(F)$ is the natural mean,
$w=N-\gamma n+\theta d_G+\log_2 c_i$ satisfies that
condition, and the factor $1/(2\sqrt\gamma)$ is absorbed
into the normal variable. Pull back along $l_i$ by the
bounded density bound. The factors are bounded. Thus the
integral tends to the product of the cluster means times
the integral of the mask, with vanishing error uniformly
in the mask. First take the two limits for each fixed
normal mixture and then let its approximation error vanish.

This proves the assertion for every fixed label tuple,
using as mask the signs of the discrepancies on the cells.
The target marginals are fixed probabilities on a countable
set. Taking a finite set of labels carrying arbitrarily high
mass controls the joint complement for both laws by the
marginals. This proves the total variation comparison,
and the subsequence argument removes all extra limit
assumptions.
