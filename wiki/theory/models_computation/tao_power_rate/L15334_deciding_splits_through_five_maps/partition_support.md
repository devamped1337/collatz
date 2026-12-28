---
name: theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/partition_support
desc: |
  A finite prefix certifies positive mass in the partition law
  at any arity. In the zero case the probability of avoiding
  a crossing decays exponentially. The scaled probability limit
  extends to the affine group.
tags: []
sources: []
created: 2026-12-26T06:14:10Z
updated: 2026-12-26T06:14:10Z
---

# theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/partition_support

***

Use the maps of
[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_index|L15334]]
and the bound $N=N(s)$ of the [uniform horizon](forcing_horizon.md).
Take at most $s$ distinct rows and a partition $Q$ of their
labels into $j\ge3$ nonempty blocks. Put $p=\binom j2$.
A crossing is a merger of rows in different blocks of $Q$.
On fair low bits let $\pi_n$ be the partition by equality of
remaining maps, and let $D_n$ be the event of no crossing by
date $n$. Equivalently $\pi_n$ refines $Q$, allowing equality.

The two limits
$$
 C(Q)=\lim_{n\to\infty}n^{p/2}\Pr(\pi_n=Q)
     =\lim_{n\to\infty}n^{p/2}\Pr(D_n)
$$
exist and are finite. For nonnegative exponents and integer
intercepts this is $c_j\Lambda(Q)$ in
[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|L14676]].
The following are equivalent.

1. $C(Q)>0$.
2. Some finite prefix admits no crossing on any continuation of
   length at most $N$, including length zero.
3. For each order of the blocks and each integer $d\ge1$, some
   finite prefix gives $\pi_n=Q$ with the counts in that order
   and consecutive gaps at least $d$.

If $C(Q)=0$, after every uncrossed prefix of length $t$ the
conditional probability of $D_{t+n}$ is at most
$(1-2^{-N})^{\lfloor n/N\rfloor}$. The criterion gives a
finite witness of positivity. It gives no bound on the search
for that witness.

## The two alternatives

If condition 2 fails, every uncrossed prefix has a continuation
of length at most $N$ giving a crossing. Since mergers persist,
at least one of the $2^N$ words of length $N$ gives a crossing.
Iteration proves the stated exponential estimate. Both scaled
probabilities therefore tend to zero.

Suppose condition 2 holds. Apply the horizon lemma to the
remaining rows with blocks $Q$, collapsing equal rows within a
block. Its construction attains exactly $Q$ in any chosen count
order with gaps at least $2G_0$. In the notation of the horizon
proof, take an arbitrarily large integer $r\ge3G_0$ as the target
for every consecutive gap of the $j$ representatives. The
adjacent operations bring all these gaps within $2L$ of $r$.
Balance for long enough that every relative intercept in
increasing count order is integral and the intercept bound in
that proof holds. The extra change of each gap is at most $R$.
Thus for large $r$ each consecutive gap is between $r/2$ and
$2r$. This proves condition 3. Conversely, condition 3 with
$d=N+1$ implies condition 2 since one step changes each signed
gap by at most one.

Fix such a prefix of length $t$. Given it, take the remaining
site of the least-count row as the new input $v$. This is an
affine bijection of the fresh Haar variable with odd slope.
The $j$ sites now have the form $3^{h_i}v+B_i$, with
$$
 0=h_1<h_2<\cdots<h_j\le 2(s-1)r,\qquad
 |B_i|\le 1+K(1+3^{h_i}),\qquad B_i\in\mathbb Z.
$$
Subtracting the least count from every count preserves all
differences, hence all future mergers and the absolute
Vandermonde product in
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]].

Indeed at subsequent date $m$ the original vector of doubled
counts minus time is the new one plus the common shift
$2H-t$, where $H$ is the least count at date $t$.

Use the sufficient condition in the
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_proof|positive mass argument of L14181]],
also given under “A sufficient separation” in
`paper/parts/p02_two_starts/several_tracks.tex`.
For fixed $j,C$ and sufficiently large integer $r$, the
first-merger constant is positive if the initial exponents
lie in $[0,Cr]$, the integer intercepts have modulus at most
$2^{Cr}$, and every count gap is at least $r/(\ln r)^3$.
The displayed bounds meet these hypotheses with a fixed
$C$ depending only on $s$, since $K$ depends only on $s$.
Choose one such $r$ and keep the prefix fixed as $n$ grows.

Write $L_*$ for the positive constant of these $j$ maps.
From the fixed prefix, $\pi_n=Q$ holds exactly when the $j$
representatives have no merger in the next $n-t$ bits.
By L14181 their survival probability multiplied by
$(n-t)^{p/2}$ tends to $c_jL_*>0$. Hence
$$
 \liminf_{n\to\infty} n^{p/2}\Pr(\pi_n=Q)
       \ge 2^{-t}c_jL_*>0.
$$
Here $c_j$ is the positive Gaussian integral of L14676.
This proves the equivalences once the limits exist.

## The limits

For nonnegative exponents and integer intercepts, L14676(b)
with test function one gives the first limit. Each strict
refinement has more than $j$ blocks, so its probability tends
to zero after the same scaling. Summing over the finitely many
refinements gives the second limit.

For the full group, let $\tau$ be the first date at which all
remaining maps have integral coefficients. As in the
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_proof|denominator argument of L14563]],
$\Pr(\tau>m)\ll(1+m)^A2^{-m}$ for a fixed $A$. Indeed a fixed
number of odd departures suffices for each row and its parity
word is fair. At $\tau=t$ the exponents are nonnegative and
$O(1+t)$, and the intercepts have modulus $2^{O(1+t)}$ by
the remaining map formula. Constants here may depend on the
original list.

Condition on a stopped prefix. A crossing there makes the
later event $\pi_n=Q$ impossible. Otherwise collapse duplicate
rows within blocks and apply the integer limit to the induced
partition on the remaining maps. For fixed $t$ the change
from $n-t$ to $n$ in the scaling costs a factor tending to one.
To pass to the average, choose one label per block. On
$\pi_n=Q$ those $j$ representatives have no merger in the
$n-t$ remaining steps. For $t\le n/2$ the
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|uniform family estimate (3) in the proof of L14552]]
therefore gives
$$
 n^{p/2}\Pr(\pi_n=Q\mid\text{stopped prefix})
    \ll n^{p/2}\left(\frac{1+t}{\sqrt{n-t}}\right)^p
    \ll (1+t)^p .
$$
For $t>n/2$, even when $t>n$, bound the scaled
conditional probability by $n^{p/2}\le (2t)^{p/2}$.
Thus a constant times $(1+\tau)^p$ is an integrable majorant.
Dominated convergence proves the first limit. Applying it to every strict refinement gives
the second as before.

## Why exact attainment alone does not suffice

The three rows $x,3x+1,9x+4$ already attain the partition into
singletons at the empty prefix. For odd $x$ the first two merge
at the next step, and for even $x$ the last two merge there.
Thus this partition has zero mass. This is the first triple of
[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_index|L14659]].
