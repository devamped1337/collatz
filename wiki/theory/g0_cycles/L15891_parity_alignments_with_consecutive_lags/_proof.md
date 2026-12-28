---
name: theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/_proof
desc: |
  Record the gaps for one fixed lag while actual matches
  change lag. An interval calculation bounds the cost.
  A sum over finitely many steps controls small gaps.
tags: []
sources: []
created: 2026-12-27T02:33:04Z
updated: 2026-12-27T02:33:04Z
---

# theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/_proof

***

We prove [L15891](_index.md) by adapting the
[[theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/_proof|clock, cost, and sphere estimates of L15890]]
to variable lags. We use L14700 for the height and local
phase bounds and L15649 for large gaps. Logs without a
base are binary and $\theta=\log 3$.

## 1. Matched runs and a fixed recording lag

Use $J=2$ or $3$ consecutive lags $c+b$ with $0\le b<J$,
and the corresponding spread cap $S_0=4.45$ or $4.10$.
Suppose the sum of the two counts in the statement is
$o(A)$. Pass to subsequences for all bounded parameters
and frequencies below. Use the odd sites $x_i$ and their
shortcut dates $E_i$ from Section 1 of L15890, with
$\omega=A/K$. There $K=o(m)$ and $0<\omega-\theta\ll1/m$.
Applying [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
at $A,K$ gives $m\ll K^{98/19}$.

Here $(A,K)=1$. Indeed order the set of all dyadic
multiples $B x_i$ with $B=2^l$, $l\in\mathbb Z$, and
$0\le i<K$. These have unique representations. Doubling
advances $K$ ranks since every half-open doubling interval
contains one multiple of each odd site. The bijection
$B x_i\mapsto B(3x_i+1)$ advances to the next odd site
and multiplies the mark $B$ by $2^{E_{i+1}-E_i}$.
It preserves order. For $B x_i<D x_j$ only $B>D$
needs checking. Then $B/D<X/m<8$ eventually, so $B-D\le3D$
and the positive gap is at least $D$. Tripling the gap
and adding $D-B$ cannot reverse it, and equality is
impossible by injectivity. Thus the bijection translates
integer ranks by a constant. Its $K$th power doubles $A$
times, so it translates by $A$. It acts transitively on
the $K$ odd parts, proving coprimality.

Cut the shortcut lap at every mismatch and change of lag.
There are $o(K)$ cuts since $A\asymp K$. On each remaining
interval the odd departures match in order with identical
gaps at a fixed lag. One may remove target collisions
at cost $o(K)$ more. Indeed the translate of each interval
differs from its translate by $c$ only at boundedly many
end positions. Before these changes the translates by $c$
were disjoint. Thus we have matched odd runs with $o(K)$
breaks and exceptions.

Choose the integer $r_0$ with $r_0\omega-c\in[0,\omega)$,
and let $\alpha=\lim(r_0\omega-c)\in[0,\theta]$. A match
of type $(l,b)$ satisfies
$$
 E_{i+r}=E_i+c+b,\qquad r=r_0+l,\qquad
 h=rA-(c+b)K,\qquad d_{l,b}=\lim h/K=\alpha+l\theta-b.
$$
Both $b$ and $r$ are constant along a run. There are
boundedly many types by the offset bound in Section 2
of L15890. All $h$ are nonzero by coprimality and the
nonidentity condition on every lag.

Use the clock and marks of L15890 with $k=K$, $a_0=A$,
$j_i=iA\bmod K$, $u_i=j_i/K$, and
$B_i=8\cdot2^{E_i-\lfloor i\omega\rfloor}$. Choose a
fixed recording type $(l_*,b_*)$ with index $r_*$ and
offset $h_*$. Let $F_i$ be the gap, $B'_i$ the unwrapped
target mark, and $G_i=B'_i-B_i$ the forcing in (2) of
L15890 for lag $c+b_*$. They satisfy that recurrence
everywhere, irrespective of the actual match. In particular
$F_i\ne0$ and at a pivot match $G_i=0$.

For a run of type $(l,b)$ write $z=l-l_*$ and $e=b-b_*$.
If $i-z$ lies in this run, the match there gives
$E_{i+r_*}=E_{i-z}+c+b$. Thus
$$
 B'_i=2^{e+(j_i-j_{i-z}-zA)/K}B_{i-z}.                       \tag{1}
$$
Indeed $B'_i=2^{E_{i+r_*}-E_i-c-b_*}B_i$ and the floor
difference in the marks is
$\lfloor(i-z)\omega\rfloor-\lfloor i\omega\rfloor$.
This fixes the sign of both shifts in (1). On nonpivot
runs the source marks recover the forcing by a linear map
once the clock, phase cell, and type are given. All missing
end values cost boundedly many bits per run.

## 2. A uniform cost over the lag choices

Put $L=\log S_0-1=1+\log(S_0/4)$. The width of this pair
in Section 3 of L15890 is $f=L-|d_{l,b}|$. Negative
width forces bounded runs, so only $|d_{l,b}|\le L$
matters. This requires $-2\le l\le2$ since
$0\le\alpha\le\theta$, $0\le b\le2$, and $L<1.154$.
Give the type cost $c_{l,b}=C(f)$, zero for $f\le0$.
For $r=2-\theta$ the formulas (5) and (6) there reduce to
$$
 C(f)=
 \begin{cases}
 f-r(f-\theta+1)_+ & 0<f\le1,\\
 1-r^2+r(f-1) & 1<f\le L,
 \end{cases}
$$
because $L<1+(2\theta-3)$. The letters therefore have
sizes $2,3,8$. The smaller member's mark determines the
source mark by unwrapping, so (1) needs only those same
letters. Changes of lag add bounded choices per run to
the descriptions in L15890. Thus all its window entropy
estimates apply with these costs. With masks and literal
values fixed, the forcing remains affine linear in the
letter vectors, including the coordinates of each triple.

Write $p_{l,b}$ for limiting frequencies among source odd
dates, summing to one. Choose the pivot to maximize
$p_{l,b}c_{l,b}$, so a forcing cost per date is
$$
 C_1=\sum_{l,b}p_{l,b}c_{l,b}-\max_{l,b}p_{l,b}c_{l,b}
 \le.405 .                                                    \tag{2}
$$
To prove this last bound it suffices that
$$
 \sum_{c_{l,b}>0}(1-.405/c_{l,b})_+\le1.                    \tag{3}
$$
Take a probability vector whose entries dominate those
summands. A pivot chosen with those probabilities leaves
expected cost at most $\sum_{l,b}.405p_{l,b}$, so the
best pivot suffices.

Here is the [finite calculation](evidence/_index.md)
for (3). Use $\theta_0=1.58496<\theta<1.58497=\theta_1$.
For the two caps take $L_*=1.154,1.036$ respectively,
both exceeding $L+4(\theta_1-\theta_0)$ and below
$2\theta_0-2$. On a closed interval $I$ for $\alpha$,
bound each width above by
$L_*-\operatorname{dist}(b-l\theta_0,I)$. Use the
increasing cost majorant
$$
 \overline C(f)=
 \begin{cases}
 0 & f\le0,\\
 f-(2-\theta_1)(f-\theta_1+1)_+ & 0<f\le1,\\
 1-(2-\theta_1)^2+(2-\theta_0)(f-1) & 1<f\le L_* .
 \end{cases}
$$
Replacing costs by these upper bounds also increases
the left side of (3). Starting from $[0,\theta_1]$,
bisect intervals until the bound holds throughout
each one. The two covers have 6 and 41 leaves.

The same calculation gives $\max c_{l,b}<.893$. If
$d_{l_*,b_*}=0$, no other displacement has limit zero,
by irrationality. For other types substitute
$d_{l,b}=(l-l_*)\theta-b+b_*$ into the bound. The largest
of their costs is below $.607$ and all but the largest
are below $.452$. The allowance in $L_*$ covers
$|l-l_*|\le4$.

## 3. Gaps above the small scale

Let $\beta=\lim\log_K m$, $M=m|h_*|/K$, and
$\tau=\lim\log_K M$. Because $1\le |h_*|\ll K$, we have
$\beta-1\le\tau\le\beta\le98/19$. For $\tau>1$ we have
$M/K\to\infty$. Directly from (2) of L15890,
$$
 F_i=Z2^{u_i}+O(K),\qquad Z=8m(2^{h_*/K}-1),\qquad
 |Z|\asymp M .
$$
This gives the profile (9) there on the entire lap even
when $|h_*|/K\to0$. The terminal congruence and phase
spacing of (10) there require
$$
 C_1\ge\theta\min(1,\tau-1)/\tau.
$$
For $1.35\le\tau\le3$ this exceeds $.405$ by comparison
at the two endpoints. This contradicts (2).

For $\tau>3$ apply Section 5 of L15890 through its (12).
The windows have $n=\lceil\log_3(CM)\rceil$ odd dates
with $C$ large for terminal differences. After choosing
a common arc of length $1/\ln K$ and fixing the phase
cell, run data, and literal exceptions, the words still
have $K^{1-o(1)}$ distinct starts. Each nonblank record
forces one nonzero initial gap difference by (1) and
the congruence. Use $R=\theta/\tau$ per full window.
For the radius $x$ in each row the bounds are
$$
 \begin{aligned}
 D&\le.405\max_q(1-(H_2(x)+x\log(q-1))/\log q),\\
 E&\le.405\max_q(1+2x-qx^2/(q-1)),\qquad q\in\{2,3,8\}.
 \end{aligned}
$$
Here $H_2$ denotes binary entropy. The centered sphere
estimate in that proof supplies the quadratic term in $E$.
The [rate checks](evidence/_index.md) at the right endpoint
of each interval give $D<R$ and $2-E/R$ greater than the
third column.

| $\tau$ | $x$ | Lower comparison | Upper exponent |
| --- | ---: | ---: | ---: |
| $(3,4.5]$ | .05 | $2/3$ | $2/3$ |
| $(4.5,5.05]$ | .088 | .485 | .380 |
| $(5.05,98/19]$ | .097 | .416 | .260 |

Thus one difference has multiplicity at least
$K^{2-E/R-o(1)}$. On the arc subtract the least rank
$j_0$ from every rank and reverse the sign of the gaps
if needed. The leading coefficient is now
$|Z|2^{j_0/K}=K^{\tau+o(1)}$ and the errors are $O(K)$.
Fill any missing ranks through $K/\ln K$ by model values.
The last column bounds the multiplicity exponent up to
$o(1)$ by
[[theory/g0_cycles/L15649_repeated_differences_above_cubic_height/_index|L15649]]
using its general bound and its $4.2$ and $5.05$ rows.
Every row gives a contradiction.

## 4. Small gaps with changing lag

It remains to treat $\tau<1.35$. The cost of all source
marks is at most $.893$ by Section 2. Hence $\theta/\beta\le.893$
by (7) of L15890. A pivot with nonzero limiting displacement
would have $\tau=\beta$ and is impossible. Thus the pivot
has limiting displacement zero and $\beta<2.35$.

Let $p$ be its limiting frequency. If $p\le1/2$, change
the pivot to the largest-cost other type among those with
positive limiting frequency. The new gap exponent is
$\beta$. The other types left after removing this one
and the zero-displacement type cost at most $.452$ at
positive frequency. Hence the forcing cost is at most
$.893p+.452(1-p)<.673$. But the lower rate in Section 3
is now at least $\min(\theta-.893,\theta/2.35)>.673$.

If $p>1/2$, keep the original pivot. The cost is at most
$.607(1-p)<.3035$. We show that (11) of L15890 still
forces cost at least $.192\theta>.304$. Its small-date
argument needs a modification since the forcing on a
nonpivot run may change sign.

Set $V_i=2^{-u_i}F_i$, $w_i=2^{-u_i}B_i$, and
$\lambda=3\cdot2^{-\omega}<1$. The $w_i$ are bounded
above and away from zero. For $i-z$ in the same run,
(1) gives
$$
 V_{i+1}=\lambda V_i+
 2^{-\omega}(2^{e-z\omega}w_{i-z}-w_i).                     \tag{4}
$$
At any nonpivot type $2^{e-z\omega}-1$ stays bounded
away from zero by the irrationality of $\theta$ and
the finite list of $(e,z)\ne(0,0)$. Over $P$ consecutive
interior dates the sum inside parentheses is
$$
 (2^{e-z\omega}-1)\sum_i w_i+O(1)
$$
by shifting the endpoints. Choose a sufficiently large
fixed $P$ for all types. Weighting the summands by the
powers of $\lambda$ in the $P$-step recurrence changes
their sum by $o(1)$ since $\lambda\to1$. Thus on each
residue class modulo $P$, after a possible sign change,
the additive term in this recurrence has a positive
uniform lower bound. For fixed $T_0$, the adjusted value
in $[-T_0,T_0]$ increases by at least half that bound for
large $m$, and once above it stays above. Including the
bounded end losses there are $O_{T_0}(1)$ small visits
per nonpivot run. Pivot runs have zero forcing, so the
divisibility argument in L15890 applies without change.

There are therefore only $o(K)$ small dates for each
fixed cutoff. The local blocks in Section 4 of L15890
now apply, using
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(b)]]
at denominators up to $\lfloor |V_i|^{.192}\rfloor$
for phase spacing. The fixed lag used for recording gives
bounded increments everywhere and (1) supplies the needed
window descriptions. The resulting lower rate contradicts
$.3035$. This proves the two count bounds.

## 5. The alignment consequence

For a rotation by $c'$ at cyclic distance at least two
from the identity, the three lags $c'-1,c',c'+1$ all
avoid zero modulo $A$. Read both words from left to right.
At each paired column the target index minus the source
index, including the rotation, equals $c'$ plus insertions
minus deletions so far. Thus the permitted displacement
gives one of these lags. On deleted source letters carry
forward the preceding lag, starting with $c'$ if needed.

Each mismatch now uses a substitution or a deleted source
letter. Between successive paired columns a lag change
requires at least one insertion or deletion. Closing the
lap adds at most a constant to the change count. Thus
the sum of both counts is at most twice the edit cost
plus a constant. The three-lag bound proves the stated
linear lower bound.
