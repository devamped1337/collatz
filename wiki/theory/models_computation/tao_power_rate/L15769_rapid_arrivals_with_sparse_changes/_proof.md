---
name: theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/_proof
desc: |
  Two inverse steps give many seeds uniformly in the
  starting unit. Count short blocks on residue classes
  and pay for deleted paths only over the range of
  possible heights at each generation.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/_index|notation of the statement]].
First work entirely with $S$ and exclude every departure
in $E$. A gap $g\ge1$ from a target $x$ gives the
predecessor $(2^g x-c)/a$ whenever that number is a
positive integer. It is then odd and its gap is exactly
$g$. Fix one cover of $E$ as in the statement.

## 1. A uniform supply of starting points

For any fixed cutoff $Y_0$, every unit $x$ has at
least $V/(2a)$ unit predecessors outside $E$ above
$\max(x,Y_0)$ using gaps at most $V$, once the integer
$V$ is sufficiently large independently of $x$.

In fact two generates the units modulo $a^2$ for
both choices of $a$, as its order there is six or
twenty by direct calculation. Exactly $a-1$ classes
of $g$ in each period make $2^g x-c$ divisible by
$a$ but not $a^2$. Dropping a fixed initial range of
gaps ensures positivity and the stated height cut.

To count losses to one covering sequence, write
$$
 \log_2 u_i=i\log_2(3/2)+b+o(1).
$$
The errors in the increments are $O(1/u_i)$ and hence
summable. Also
$$
 \log_2((2^g x-c)/a)=g+\log_2(x/a)+O_c(2^{-g})
$$
uniformly for $x\ge1$ at large gaps. For any integer
$H\ge2$ the first $H$ multiples of $\log_2(3/2)$ have
positive minimum circular separation by irrationality.
Discard finitely many initial indices and gaps so that
each error is below one fifth of that separation. Then
at most one index per $H$ consecutive indices can give
a match to the same target, regardless of its phase
$\log_2(x/a)$. The possible indices lie in an interval
of length $O(V+1)$ independent of $x$, since the
predecessors lie between $x$ and $K_0 2^V x$ and
the sequence grows at least geometrically. Here and
below $K_0\ge1$ depends only on $a,c$. Each discarded
index or finite exception costs at most one gap.
Letting $H$ grow after $V$ proves a uniform $o(V)$
loss. This proves the supply estimate.

Apply it first to $y$, then to each selected predecessor.
We obtain $N_0\ge V^2/(4a^2)$ different units at depth
two, all in $[y,Y]$ with $Y=K_0^2 2^{2V} y$, all
above $Y_0$. Determinism keeps the second sets disjoint.
Neither of the two departures lies in $E$.

## 2. Counting one block

Use the parameters in the table. Let $p=a^d$ and
label a unit $x$ by $u=x/c\bmod p$. Let $C_0(u,b)=1$
for each unit class and integer budget $b\ge0$.
For $i\ge1$ compute
$$
 C_i(u,b)=
 \sum_{\substack{1\le g\le b\\
                 a\mid 2^g u-1,\ a^2\nmid 2^g u-1}}
 \min_{v\equiv (2^g u-1)/a\bmod (p/a)}
                   C_{i-1}(v,b-g),                             \tag{2}
$$
where $v$ ranges over classes modulo $p$.

| $a$ | $d$ | $h$ | $B$ | $\min_u C_h(u,B)$ | $l$ | $e$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 4 | 32 | 113 | 286961330835 | 63 | 38 |
| 5 | 3 | 16 | 142 | 135078377 | 105 | 27 |

The [[theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence/_index|finite calculation]]
verifies the table from row zero. For each possible
first gap the new class is one of the lifts in (2).
Taking the minimum separately for each gap proves by
induction that the count bounds from below the number
of integral unit paths of length $i$ and total gap
at most $b$, before any sign or exclusion test.

Set $D=2^e$. The rows give at least $D$ words
and $2^B/a^h<2^l$. Choose $Y_0$ large enough that
from any root $x\ge Y_0$ all the intermediate sites
of the block are positive, every inverse step has
output at least its input divided by $a$, and each
final site is at most $2^l x$. Indeed there are
finitely many words, each partial composition is
affine with positive slope, each step has slope at
least $2/a$, and the full slope is at most
$2^B/a^h$. By the same argument all intermediate
sites are at most $K_1 x$ with fixed $K_1\ge1$.

## 3. Removing forbidden paths

Fix $V$ large, to be chosen independently of $y$.
At generation $i$ the retained roots are above or
at $Y_0$ and between $a^{-hi}y$ and $2^{li}Y$.
From each take exactly $D$ block paths supplied in
Section 2. Their final sites are all distinct. Each
such site determines all $h$ forward steps, including
the gaps and the initial root of the inverse block.

Remove endpoints below $Y_0$, losing at most $Y_0$
paths. Throughout every candidate block all sites
lie in
$$
 [a^{-h(i+1)}y,\ K_1 2^{li}Y].
$$
There are $O(1+V+i)$ members of $E$ here by the
growth of each covering sequence and $Y/y=K_0^2 2^{2V}$.
In particular the bound is independent of $y$.
A forbidden site at one of the $h$ possible departures
determines the block root by iterating $S$ the
remaining number of steps. Even if every chosen path
for that root is lost, this costs at most $D$ paths
per site and position. Thus, writing $N_i$ for the
number retained,
$$
 D^{-i}N_i\ge N_0-K_2\sum_{j=0}^{i-1}(1+V+j)D^{-j-1}
           \ge V^2/(4a^2)-K_3(1+V).
$$
The constants are fixed before $V$. Fix it large
enough for the last expression to be positive.

Take $i=\lfloor\log_2(X/Y)/l\rfloor$ for $X\ge Y$.
The resulting starts are at most $X$ and agree with
the unaltered path up to $y$. Their count is
$\gg D^i\gg(X/y)^{e/l}$ at depth
$2+hi=(h/l)\log_2(X/y)+O(1)$. This proves (a).

## 4. Pairing and time

For (b) take the two groups in (1). For each fixed
target $y_i$ reached at depth $k_i$, the observed
value is $b_{64m-k_i}(y_i)$ and the remaining time
tends to infinity. For large $m$ the groups are
therefore disjoint. Pair as many starts across
groups as possible without reuse. For any center
each pair costs at least half the squared separation.
This proves (b).

For (c) use
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
with ternary exponent zero. Whenever $X/y$ is
sufficiently large, at least a constant times $X/y$
odd starts through $X$ reach a unit $y$ within
$\ln(X/y)/\ln(4/3)<3m$ odd returns. At $y=1$ all
these starts give value one. Let $J(y)$ be the
number of odd returns to first hit one, infinite
on a miss. If $J(y)>64m$, every start in the group
for $y$ has site at least three at observation.
Indeed any earlier hit of one prevents reaching
$y\ne1$, and the available time after reaching $y$
is at most $64m$. The discounted value is then at
most $1/6+1/2=2/3$. Pairing gives
$$
 J(y)>64m,\quad 2^m/y\text{ sufficiently large}
             \quad\Longrightarrow\quad V_m\gg 2^m/y            \tag{3}
$$
with absolute constants. Any miss gives a fixed
missed unit by stripping initial powers of two and
taking one odd return. Conversely if all starts
hit one, [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives a first visit to one within $5m$ shortcut
steps for all but $o(X)$ starts. Thus all but
$o(X)$ of the odd starts have $b_{64m}=1$. Taking
center one gives $V_m=o(X)$.

Finally assume the power saving, decreasing $\epsilon$
to at most one if necessary. Choose
$m=\lceil(2/\epsilon)\log_2(2y)\rceil+K_4$.
With a sufficiently large absolute shift for the given
bound, $2^{\epsilon m}/y$ exceeds the constant allowed
by (3), uniformly in $y$. Thus $J(y)\le64m$.
An odd return from $n$ gives a unit at most $2n$.
After also removing any initial powers of two,
the total number of odd departures to one is
$O(\log(2n))$. Each shortcut divides by two and
at an odd departure first multiplies the state
by a factor at most four. Hence its hitting time
is at most $\log_2 n$ plus twice the odd departure
count, as required.
