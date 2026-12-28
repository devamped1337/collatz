---
name: theory/g0_cycles/L15821_cost_of_periodic_pieces/_proof
desc: |
  Project the reference alignment onto two overlapping
  pieces and apply the path comparison inside long
  intervals. Use a window of short periods on the
  remaining dates and bound the maximum height.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T00:43:37Z
---

# theory/g0_cycles/L15821_cost_of_periodic_pieces/_proof

***

We prove (1) of the [statement](_index.md) by using long
comparisons twice. If a comparison period is long on
the scale of the height, compare two copies inside
that interval. On what remains use a window with only
short periods.

## Two local bounds

First fix a bound on the edit cost. Suppose two integer
shortcut paths have an alignment with $n\to\infty$
matches, that bounded cost and distinct starting states
at every match. Their starting logs cannot both be at
most $n/8$. Indeed the nonempty runs of matches are
bounded in number. The intervening lengths differ by
$O(1)$ and there are $n+O(1)$ letters on either path.
Use [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]] with $c=0$ and $Q=1$, a letter per step.
Each suffix gain is bounded by $\gamma=\theta-1$ per
letter. The matches are charged once and the other
letters have bounded total, so
$$
                      n\le n/4+\gamma n+o(n),
$$
impossible since $1/4+\gamma<1$. This uses no condition
on the states in an unmatched column. Consequently a
comparison of $n$ matches with these starting logs and
distinctness at matches costs at least $w(n)$, with
$w(n)\to\infty$. Take the minimum such cost capped at
$n$, using $n$ if the comparison is impossible.

Second, a binary sequence of period $p$ has a separate
rational reference in every phase by the fixed point
formula of [[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index|L15819]]. Its denominator divides $2^p-3^k$
in absolute value, with $k$ the period weight, and is
odd. Its next state is the corresponding rotated fixed
point. Since that state also has odd denominator, reduction
of the affine step modulo two forces the prescribed
parity. In particular if this reference agrees with a
positive integer state at a single date, the actual path
returns after $p$ steps. Thus for a path with distinct
departures the two starts differ whenever this return
would lie among the departures. For a least cycle lap
they differ at every date for $p<A$.

When $n$ letters are cut into boundedly many exact
periodic fragments of periods $o(n)$ and all the cited
starts differ from their references, [[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index|L15819]] gives
$$
               n\le\log(\text{starting state})+o(n).             \tag{3}
$$
Indeed the gaps are empty, all constants are integral
and $Q=1$. The same reasoning with $o(n)$ uncovered
dates costs only $o(n)$ more.

## Paths of comparable height and length

Suppose (1) fails along a sequence with $R=o(A)$ and
$(m+E)H/A=O(1)$. In particular $H=O(A)$.
For use below split intervals into exact periodic
fragments at the edits. Every actual letter consumed
by an edit becomes a constant fragment of length one.
An edit consuming no actual letter gives a cut. This
produces at most $m+2E$ fragments with periods at most
$\max_j p_j$.

If $H/A$ is bounded below on a subsequence, the number
of fragments is bounded and all periods are $o(A)$.
On paths discard the final $\max_j p_j$ dates to ensure
that equality with a reference would force a return
within the distinct departures. Now (3) contradicts
$\log x_0\le(1-\delta)A$. For a least lap no discard is
needed. Repeat the fragments for any fixed number $t$
of laps. The references differ at their starts because
$\max_j p_j<A$. Thus $tA\le H+o(A)$ for each fixed $t$,
contradicting $H=O(A)$. This proves the claimed case.

## Comparing the long intervals

We may now take $H=o(A)$. Put $n=\lceil8H\rceil$.
Then $n\to\infty$ by distinctness, $n=o(A)$ and
$E=O(A/n)=o(A)$. Denote the actual interval lengths
by $L_j$.

Each interval gives a comparison of two actual subpaths
with at most $2e_j$ edits and at least $L_j-p_j-3e_j$
matches, all at distinct pairs of dates. To see this,
pair position $v$ in the reference substring with
$v+p_j$ whenever both occur. There are at least
$L_j-e_j-p_j$ such pairs. If both positions were
matched to actual letters, these two letters agree.
At most $2e_j$ pairs fail this test.

For a full alignment use the two projections of the
original alignment onto the paired reference ranges.
Where both actual letters are present match or substitute
them. With one present use a single edit, and with
neither present do nothing. Any resulting edit can be
charged to an original error at one of the paired
positions. Actual letters inserted between consecutive
reference positions on either projected side are taken
individually as edits. Discard end material outside
the two ranges. Each projection consumes a contiguous
actual subword and each original error is charged at
most twice, once in each projection. Every match pairs
distinct actual dates in the original interval, since
the reference positions differ and the original order
is strict. If no pair exists take an empty comparison.

Write $a_j$ for the number of matches. Split at each
$n$th match and apply the first local bound to the
complete groups. Their starts have logs at most $n/8$.
This gives
$$
                  2e_j\ge w(n)\lfloor a_j/n\rfloor.              \tag{4}
$$
Intervals with $p_j+3e_j>L_j/2$ have total length at
most $2R+6E=o(A)$. Among the rest, those with
$L_j\ge4n$ have $a_j\ge L_j/2$, so (4) bounds their
total length by $8n E/w(n)=o(A)$.

## A window clear of long periods

Set $\alpha=\sqrt{R/A}$. The number of intervals with
$p_j>\alpha H$ is at most $R/(\alpha H)=o(A/n)$.
Their total length is $o(A)$ by the two preceding
estimates and the bound $4n$ for each remaining one.
Only these intervals with $p_j>\alpha H$ need be
avoided.

A uniform window of $n$ consecutive dates among the
$A$ dates meets them with probability $o(1)$, since
each such interval rules out at most $L_j+n$ starts
and $A-n+1\sim A$. The probability it touches the
last $\max_j p_j$ dates is also $o(1)$. Meanwhile
its expected number of fragment starts is at most
$n(m+2E)/(A-n+1)=O(1)$. Thus some window avoids both
excluded sets and meets only boundedly many fragments,
including a possible initial partial fragment. Their
periods are at most $\max(1,\alpha H)=o(n)$, and
reference equality would force a repeated departure.
Equation (3) gives $n\le H+o(n)$, impossible. This
finishes (1).

## A sharp restriction at the start

Take any positive integer $b=o(A)$. Put $N=A-b$ and
$x_0=2^N-1$. Then
$$
                     x_i=3^i 2^{N-i}-1\qquad(0\le i\le N).
$$
In particular the first $N$ departures are odd.
Use the constant period one there and the actual last
$b$ letters as a period for the second interval. This
gives $R=1+b=o(A)$ and $E=0$. We have $H=O(A)$ and
$\log x_0<A-b$.

To check distinctness, every state in the segment
is at least $2^{A-2b-1}$ since at most $b$ departures
are even and the odd steps increase. A repetition
would yield a positive return word of some length
$l>0$ with at least $l-b$ odd departures. Thus
$2^l>3^{l-b}$, forcing $l<\theta b/(\theta-1)$.
Expanding the affine return, the numerator before
reduction is at most $3^l-2^l$ and the denominator
is a positive integer. The numerator bound follows
by replacing every step by its odd branch in the
composition evaluated at zero. This would give a
site below $3^l=2^{o(A)}$, impossible.

## Removing the maximum

A substring of a binary sequence of period $p$ and
density $u$ differs from its expected count $u$ times
its length by at most $p/4$. Remove complete periods.
For remaining length $s<p$ the excess is at most
$\min(s(1-u),(p-s)u)\le p/4$, and complementing the
bits handles deficits. Restricting an alignment to a
subinterval gives a contiguous reference part, including
or dropping unpaired terminal reference letters at the
cuts. Each edit changes the centered count by at most
one. Summing over pieces gives, for any ordinary interval,
$$
         \left|\sum_{l\le i<v}(b_i-K/A)\right|
                \le B+R/4+E,\qquad b_i=x_i\bmod2 .
$$
On a lap a wrapping interval obeys the same bound by
complementation of actual dates. If all $u_i$ are equal
to $u$, application to the full comparison centered at
$u$ gives $B=A|u-K/A|\le R/4+E$.

The sum of log corrections at odd departures is
$O(\log A)$ by distinctness. Apply the interval bound
from the start to a maximum. The gain at mean density
is at most $(\theta K-A)^+$, so
$$
               H\ll \log A+F+B+R+E .
$$
On a least cycle lap start instead at the minimum $z$.
Then $\eta=A-\theta K>0$ and
$$
  \eta=\sum_{x_i\ {\rm odd}}\log(1+1/(3x_i))
                  \le K/(3z\ln 2).
$$
By [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]], Section 8 of its proof, (3), with
$d=K$ and $h=A$, we have $\eta\gg K^{-91/20}$. Thus
$z\ll K^{111/20}$ and $\log z=O(\log A)$.
The gain at mean density is nonpositive and the last
upper bound for $H$ holds with $F=0$. This proves (2).

If $m+E\to\infty$, boundedness along a subsequence
of either expression in (1) and (2) would imply
$\log x_0=o(A)$ there for general paths, since
$\log x_0$ is bounded by each of $H,F$. The starting
height restriction then holds automatically.
If $F+B+R+E=O(\sqrt A)$ on a subsequence, then
$R=o(A)$, $m\le R$ and the starting log on a general
path is at most $F=O(\sqrt A)$. The expression in (2)
is bounded there, a contradiction. For one periodic
comparison $B$ can be omitted. A period at most
$C\sqrt A$ then requires $E/\sqrt A\to\infty$.
