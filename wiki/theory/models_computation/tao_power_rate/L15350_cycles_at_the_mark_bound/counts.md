---
name: theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/counts
desc: |
  Extract a common gain profile from paths with few
  costly steps. A logarithmic window bound suffices for
  a linear penalty in the total cost.
tags: []
sources: []
created: 2026-12-26T08:04:25Z
updated: 2026-12-26T08:54:43Z
---

# theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/counts

***

Here we prove the counting assertions of the [claim](_index.md).
The numerical minimum and period exclusions are independent of
this part. The proof uses a fourth additive energy estimate and
the separation argument of [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]] with eight observations.

## Reduction to small cost in a forward window

Use binary logarithms throughout. For an integer $m\ge1$, positive
integer $K$ and $\delta>0$, consider two counts separately.

1. Count the distinct permanent winners $x_0\le2^m$ in components
   missing one with total $D_j$ at most $\delta m$ on the next
   $Km$ steps between levels. The cost at the initial departure
   uses its actual incoming step. On a circle continue periodically.
2. Count the integers $w$ with $x_0=48w-5\le2^m$, $w\ge1$, admitting
   the next $Km$ pair steps. No cost constraint is needed in this
   count. A pair step here ends at another integer coordinate.

Denote either count by $N(K,\delta,m)$ and put
$$
 \alpha=\inf_{K,\delta}\limsup_{m\to\infty}
        \frac1m\log\max(1,N(K,\delta,m)).
$$
We will show $\alpha\le 4c/7<0.073074$ with $c$ as in the
[energy estimate](energy.md). Then a fixed $K,\delta$ works at
exponent $\sigma=0.073074$ in both counts by increasing $K$
and decreasing $\delta$ as needed. In the second count one can
take $m=\lceil\log(48Y)\rceil$ for $w\le Y$.

For the first count take $m=\lceil\log Y\rceil$ for $Y\ge2$.
Take each complete circle once, and $I$ finite segments
of levels disjoint from one another and from those circles.
Let $B$ be the sum of $D_j$ over the departures included.
The number of starts through $Y$ is
$$
                 O(Y^\sigma+B+I\log(2Y)).
$$
Indeed at most $Km$ starts per segment can have their window
extend beyond the specified departures. Each cost contributes
to at most $Km$ complete windows, with multiplicity even on
a short circle. At most $KB/\delta$ windows exceed the budget.
The same argument works on two-sided sequences with finite total
cost, without paying for an end. All constants in these estimates are ineffective.

In a sequence of finite collections of cyclic components let
$R$ count levels in total, with $R\to\infty$ and $B=o(R)$.
Then for each fixed $0<b<1/\sigma$ only $o(R)$ of the winners
are at most $R^b$. Also $M>(2\theta-3)r/5$ in each component
by [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|L15335]], so the exceptional fraction among marked levels
tends to zero too. Independently of winners, the pair count
bounds the number of odd sites through $Y$ on all tiled cycles
by $O(Y^\sigma)$. Each lies in a pair block whose start is no
larger, because both the first odd return and the two returns
$12$ increase the source. Each block contains at most three
odd departures.

## Extracting paths with no deep drop

Assume $\alpha>0$. In the first count the next winner is an
injective function of the present winner by the levels of
[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|L15335]]. In the second count one pair step is injective by
the two image classes in the [first part](_proof.md).

Fix $H\ge1$ integral and $0<\nu<1$. For the relevant clock,
level steps or pair steps respectively, discard starts with
a visit through date $Hm$ at or below $2^{(1-\nu)m}$ in
the $x$ coordinate. To bound the loss let
$m'=\lceil(1-\nu/2)m\rceil$. Choose $K',\delta'$ so the upper
exponent for these parameters times $1-\nu/2$ is strictly
below $\alpha$. For $K>H+K'+1$ and
$\delta<(1-\nu/2)\delta'$, the low visit is counted by
$N(K',\delta',m')$. Thus the loss is at most
$(Hm+1)N(K',\delta',m')$ by injectivity at each fixed date.
Its upper exponent is strictly below $\alpha$. In the second
count all intermediate odd sites within these pairs are
at least as large as their pair starts.

Let $H\to\infty$ and $\nu\downarrow0$. At each stage impose
these constraints on $K,\delta$, take $K$ increasing and
$\delta$ decreasing to zero, and also make their upper exponent
tend to $\alpha$. This is possible by monotonicity. Choose
arbitrarily large $m$ at this stage attaining the upper exponent
to an error tending to zero, small enough to keep the loss
exponent strictly smaller. Along this diagonal the remaining
number is $2^{\alpha m+o(m)}$. On every fixed multiple of $m$
odd or level steps all values are at least $2^{m-o(m)}$ and
the total cost in the first count is $o(m)$.

## Decomposing the words

Use one index per level in the first count and per odd step in
the second. The [cost table](_proof.md) gives the relations
$$
     2^{\ell_i}x_{i+1}=3x_i+c_i,\qquad 0<c_i\le1.
$$
A direct step has $c_i=1$ and $\ell_i\in\{1,2,3,4\}$. A switch
has $\ell_i=-t<0$ with $2^t c_i$ an odd integer below $2^t$.
The second count has only direct steps.

On a prefix the sum of the $t$ at switches is at most the
total cost plus one. Each switch pays at least $t$, except for
$t=1$ after an even arrival. Then $x_{i+1}=6x_i+1$ is three
modulo four. The next step is direct with gap one, or a
switch. Both have at least one spare unit in the last row of
the table, after paying for any new switch. Only the last
step can lack this payment from its successor.

In the first count set aside switches and positive-cost steps,
then trim a bounded number of steps from each remaining run
to leave pairs $P=12$ and $R=124$. To see the bounded loss,
ignore the first step so each following arrival is direct.
Each one is followed by a two if there is another step, and
each two has to follow a one. Two consecutive fours in the
interior are impossible by the same fourth-return argument as
in the [equality case](_proof.md) once two previous steps
are in the run. Thus one can start at the first complete $12$
after the possible initial fours and stop after the last
complete block, losing only a bounded number at either end.
In the second count the pairing is already given.

The number and sum of absolute durations of all steps set aside
on any fixed multiple of $m$ steps are $o(m)$. Group them into
consecutive stretches. Whenever a stretch has negative total
duration, include following whole pairs or further exceptional
steps until the total is nonnegative. Each absorbed pair uses at
least one unit of a negative deficit. Hence the new stretches,
called connectors below, still have $o(m)$ total length and
absolute duration. A final unfinished connector can be dropped.
One may take a longer fixed multiple of $m$ before this trimming,
so every fixed compact interval of scaled time remains available.

## Common clocks and gains

Write
$$
 h_j=\sum_{i<j}\ell_i,\qquad L_j=3^j2^{-h_j},\qquad W_j=x_j/L_j.
$$
Between pair and connector boundaries the net duration is
nonnegative. For interpolation replace each switch duration
by one to get a strictly increasing clock $\widehat h_j$ with
increments between one and four and
$\widehat h_j-h_j=o(m)$ uniformly on every fixed multiple of
$m$ steps. The linear interpolants through
$$
       (\widehat h_j/m,(\theta j-\widehat h_j)/m)
$$
are uniformly Lipschitz and bounded on compact intervals.
At each stage select one class in a finite uniform cover on
a fixed compact interval with tolerance tending to zero.
The size of this cover is independent of $m$ at that stage.
Take $m$ large enough for the selection to cost $o(m)$ bits,
enlarge the intervals along the diagonal, and pass to a
subsequence by compactness. This gives one common limiting
profile $F$, uniform on compact intervals over retained paths.
In particular $\log L_j/m=F(\widehat h_j/m)+o(1)$ there.

We have
$$
 \frac{x_j}{x_0}=L_j\prod_{i<j}\left(1+\frac{c_i}{3x_i}\right),
 \qquad W_j=x_0+\sum_{i<j}\frac{c_i}{3L_i}.
$$
The product is $1+o(1)$ by the lower bound on all visits.
Hence $F(0)=0$, $F\ge0$ and $|W_j|\le2^{m+o(m)}$.
On an interval count the complete pairs, allowing at most two
partial pairs and $o(m)$ total exceptional length and duration.
A short pair has gain $2\theta-3$, a long one has negative
gain. Thus for $v\ge t$,
$$
      F(v)-F(t)\le\beta(v-t),\qquad
      \beta=(2\theta-3)/3<1/10.
$$

## Fixing finitely many observations

For a finite ordered list of nonoverlapping time intervals
$[t_i,t_i+u]$ of fixed scaled width $u>0$, round each endpoint
up to the first pair or connector boundary of signed duration
at least the prescribed time times $m$. At time zero use the
initial site. Rounding costs $o(m)$ in absolute duration by
the connector bound. All resulting indices are $O(m)$.
Freeze the indices $j_i,j_i'$ and signed durations $h_{j_i},h_{j_i'}$
at all these dates, by retaining one largest class. This costs
$O(\log m)$ bits. Write $B_i=h_{j_i'}-h_{j_i}=um+o(m)$.

Within the windows freeze the positions and contents of all
connectors and the counts of both pairs in every intervening
pure piece, splitting at observation boundaries. Also freeze
the last two pairs of each piece, or the whole piece if shorter.
This costs $o(m)$ bits. Indeed there are $o(m)$ distinguished
positions in $O(m)$ slots. The binomial bound gives logarithmic
cost $o(m)$ for choosing them and also for weak compositions
of $O(m)$ into $o(m)$ parts. This includes switch sizes. Their
odd numerators use at most the sum of those sizes in bits.
The selection leaves $2^{\alpha m+o(m)}$ distinct starts.

The symbol at window $i$ is just $x_{j_i}\bmod2^{B_i}$. Its
alphabet $\mathcal S_i$ is the set realized by the retained
paths. The [next part](energy.md) bounds the additive energy of
each alphabet. The [last part](projection.md) chooses the windows
and combines their bounds.
