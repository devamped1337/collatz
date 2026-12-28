---
name: theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/_proof
desc: |
  Multiply the one-step bounds above a given floor and
  count starts there by density. Find the least positive
  starts in two basins by checking through 171.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/_proof

***

Use the notation of [L16141](_index.md).

## 1. The cost of staying above the minimum

Fix $x\in B$ with $x<2^h$. Every iterate belongs to $B$
and is at least $b$. For an odd site $y$ along the path
we have $2T_d y\le(3+d/b)y$, and for an even one
$2T_d y=y$. Hence
$$
 2^q b\le 2^q T_d^q x
 \le x(3+d/b)^{J_q(x)}
 <2^h (3+d/b)^{J_q(x)}.
$$
Since $q\ge Lh-1$,
$$
 J_q(x)>\frac{(L-1)h-1+\log_2 b}{\beta}.                 \tag{1}
$$
Positive upper natural density gives some $\delta>0$ and
arbitrarily large integers $N$ with at least $\delta N$
members in $1,\ldots,N$. Take $2^h$ the least power of two
strictly greater than $N$, so $2^h\le2N$. This gives at
least $(\delta/2)2^h$ starts satisfying (1) for infinitely
many $h$. For positive lower natural density take $N=2^h-1$
for every large $h$. In either case sum the contribution of
these starts, using $z>1$ and $\lambda^q\le\lambda^{Lh}$.
This proves (a) with
$a=(\delta/2)z^{(\log_2 b-1)/\beta}$.

Suppose $3\nmid d$ and membership in $B$ is unchanged by
$T_d$ on positive integers. Extend $T_d$ by the same rules
to all nonzero integers. It cannot reach zero since $3\nmid d$.
Let $\widetilde B$ consist of all nonzero starts reaching $B$
at some time $j\ge0$. Membership is unchanged under one step,
including for $j=0$ by forward closure. Its positive part is
exactly $B$, by invariance and preservation of positivity.
For positive odd $d$ prime to three,
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710(c)]]
says that every such invariant set of nonzero integers with
a positive member has positive natural density on the positive
integers. This gives the last assertion of (a).

## 2. The cutoff

Compare the bounds along the unbounded sequence in (a).
After taking binary logarithms and dividing by $h$, the
constant and polynomial factors contribute terms tending
to zero. Thus $\varepsilon\ge\Delta$, or $\beta\ge F$.
When $2^F>3$ this gives $b\le d/(2^F-3)$.

At the parameters in (b), the exact integer comparisons
$$
 17^{96512}2^{550790}>33^{187392},\qquad
 221^{377}<2^{610}72^{377}
$$
give
$$
 \frac{377}{122}\log_2(17/16)>
 6\log_2(33/32)+\frac1{256},\qquad
 \frac{610}{377}>\log_2(221/72).
$$
For the first inequality clear denominators by $256\cdot122$.
Hence $F>610/377$ and $2^F-3>5/72$. This proves (b).

## 3. Two basins at offset five

For each cycle, the positive starts reaching it form an
invariant set. The following finite computation checks every
positive start up to and including $171$. The first column is
the least site of the eventual cycle. The last two columns
give the least start and the number of starts in this range.

| Least site | Period | Odd sites | Least start | Count |
|---:|---:|---:|---:|---:|
| 1 | 3 | 1 | 1 | 26 |
| 5 | 2 | 1 | 5 | 34 |
| 19 | 5 | 3 | 3 | 91 |
| 23 | 5 | 3 | 23 | 18 |
| 187 | 27 | 17 | 123 | 1 |
| 347 | 27 | 17 | 171 | 1 |

Here is full pseudocode. Use zero-based positions in the
list. The largest number of steps to a first repeat is $71$.

~~~text
for start from 1 through 171:
    y = start
    path = empty list
    while y is absent from path:
        if length(path) == 71: fail
        append y to path
        if y is odd: y = (3*y+5)/2
        else:        y = y/2
    cycle = suffix of path beginning with y
    record start under (min(cycle), length(cycle), count of odd terms in cycle)
~~~

The repeated value starts a periodic suffix with no earlier
repetition inside it, so its length is the least period. The
exhaustive lower range certifies both minima. For instance,
$T_5(123)=187$, and the path from $171$ first meets the cycle
of $347$ at $667$.

Either of the last two rows contradicts the cutoff in (b).
For the quantitative lower bound take the basin with $b=171$.
Then $\beta=\log_2(518/171)<8/5$ by $518^5<2^8 171^5$. Thus
$$
 \Delta>\frac{25}{8}\log_2(17/16)-6\log_2(33/32)
 >\frac1{144}.
$$
The last comparison is $17^{450}2^{2519}>33^{864}$.
Apply the invariant case of (a) to conclude (c).
