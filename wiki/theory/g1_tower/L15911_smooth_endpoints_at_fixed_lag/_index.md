---
name: theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag
desc: |
  A fixed prime set at two odd-run starts a fixed number
  of runs apart gives an explicit finite search for the
  first start. On a divergent orbit such starts have
  upper Banach density zero in run order. There is no
  bound here on the date of the last such pair.
tags: []
sources:
  - "K. Yu, P-adic logarithmic forms and group varieties III, Forum Math. 19 (2007), 187-280, first consequence on pp. 190-191, (1.18)"
  - "J.-H. Evertse, H. P. Schlickewei, W. M. Schmidt, Linear equations in variables which lie in a multiplicative group, Ann. Math. 155 (2002), 807-836, Theorem 1.1"
id: L15911
statement: |
  For positive shortcut T, take all successive maximal odd-run
  starts x_i in order. Write x_i+1=2^k_i t_i with t_i odd.
  Fix integer h>=1 and a finite set S of odd primes, P=S union {3},
  n=2h+1, m=|P|+1. Mark i if all prime factors of t_i lie
  in S. For a pair of marks at distance h reindex from 0.
  (a) Assuming Yu (2007), first consequence with (1.18),
  put A=3^k_0 t_0, b=bit length, H=max(3,b(A)), L=ceil(log2 H),
  Y=8 m^4 48^(2m+2) max(P) prod(P),
  C=(2+3 sum_(p in P) b(p)) (Y(n+3))^(n-1).
  Then x_0<A<2^H, H<=C L^(n-1), and L<L_0 whenever L_0
  is an integer >=2(n-1) with 2^(L_0-1)>C L_0^(n-1).
  Thus all such starts can be found by finite search.
  (b) Assuming the count of L611 (Evertse, Schlickewei
  and Schmidt, Theorem 1.1), at most exp((6n)^(3n)(r+1))
  distinct terminal sites x_h occur for r=2h+|P|+|S|.
  This also bounds cycles up to rotation with such a pair
  and pairs on any one divergent orbit. For cycles with
  h runs per least lap and one mark, r=2h+|S| suffices.
  (c) Under either input the marks on a divergent orbit
  have upper Banach density zero in all-run order. They
  are finite or their consecutive gaps tend to infinity.
  If runs on that divergent orbit have bounded length,
  infinitely many primes occur in the t_i on runs of
  length at least two.
  (d) Unconditionally t_0=t_1=1 occurs just for x_0=1,3.
  [map: shortcut T on positive integers]
status: proved
tier: 0
depends_on: [L611]
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/_proof|_proof]]: Read the alternating runs from the valuations of a
unit equation. Apply Yu first at two to its successive
tails and then at odd primes to its last term.
A separate group count uses two endpoint coordinates.

[[theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/evidence/_index|evidence/]]: Check the ordered rational terms against shortcut
trajectories, extract the two sets of rank pivots
and bracket the search cutoff at lag one.

***

**Fix the prime divisors allowed in the odd parts of two
shifted starts and the number of runs separating them.
One can bound the first start without bounding any prime
exponent in advance.**

## Statement

Use $T(x)=x/2$ at even positive integers and $(3x+1)/2$
at odd ones. List the starts $x_i$ of maximal runs of odd
sites in forward order, including a run at the beginning
of the orbit. Write
$$
 x_i+1=2^{k_i}t_i,\qquad t_i\ \text{odd}.
$$
Here $k_i$ is the length of the odd run. Include even
the runs of length one. Mark $i$ when all primes dividing
$t_i$ belong to a fixed finite set $S$ of odd primes.
The value $1$ qualifies even for $S=\varnothing$.

Fix an integer $h\ge1$. Reindex a marked pair at distance
$h$ to start at zero. No condition is imposed between the
marks, and a run start on a cycle may recur. Put
$P=S\cup\{3\}$, $n=2h+1$, $m=|P|+1$.

**(a) Search bound.** Assume Yu's first consequence as
specified in Standing. Write $b(a)=1+\lfloor\log_2 a\rfloor$
for positive integers $a$. Put
$$
\begin{aligned}
 A&=3^{k_0}t_0,\qquad H=\max(3,b(A)),\qquad L=\lceil\log_2 H\rceil,\\
 Y&=8m^4\,48^{2m+2}\max(P)\prod_{p\in P}p,\\
 C&=\left(2+3\sum_{p\in P}b(p)\right)[Y(n+3)]^{n-1}.
\end{aligned}
$$
Then $x_0<A<2^H$ and
$$
 H\le C L^{n-1}.
$$
For any integer $L_0\ge2(n-1)$ with $2^{L_0-1}>C L_0^{n-1}$
we have $L<L_0$. This gives a finite search for all
$x_0$. At $h=1$, $P=\{3\}$ the first such cutoff is $111$.

**(b) Count.** Assume the multiplicative group bound in
L611. With $r=2h+|P|+|S|$, at most
$$
 N(h,r)=\exp\big((6n)^{3n}(r+1)\big)
$$
distinct $x_h$ occur over all such pairs. This bounds both
the number of cycles up to rotation admitting a pair and
the number of pairs on any one divergent orbit. For cycles
with exactly $h$ runs per least lap and at least one mark,
use $r=2h+|S|$ instead.

**(c) Spacing.** Under either input, on a divergent orbit
the mark set $I$ is finite or its successive gaps tend to
infinity. In both cases
$$
 \limsup_{D\to\infty}\ \sup_{a\ge0}
 \frac{|I\cap[a,a+D)|}{D}=0
$$
for integer $a,D$. If the run lengths on that divergent orbit
are bounded then infinitely many distinct primes divide the
$t_i$ at indices with $k_i\ge2$.

**(d) Unit endpoints.** Without either input, $t_0=t_1=1$
holds exactly for $x_0=1$ and $x_0=3$.

## What it says

The two endpoints alone control the search. A power of
three in $t_0$ can be absorbed into $A$, so counting
terminal sites and bounding starting heights are different
tasks. The [proof](_proof.md) uses successive valuations
at two to bound the run lengths, then odd places to recover
the last odd part.

## What it does not give

The height bound depends on the actual primes and the lag.
It does not locate the last occurrence of a pair on an
orbit, bound a return time after the pair or force marks
to recur. The density is in run order. Excluding all
nontrivial cycles and all divergent orbits remains open.

## What was on file and what is new

[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580(b)]]
gives the endpoint equation and recovery for several runs.
[[theory/g1_tower/L612_low_low_hop_census/_index|L612]]
counts pairs with bounded odd parts, and
[[theory/g1_tower/L613_pair_uniform_census_rate/_index|L613]]
gives counts uniform in a specified pair. The
[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/smooth_support_exclusion/_index|smooth support argument]]
already treats adjacent starts, including the count for
$3\in S$ at $h=1$. Here one group covers all powers at
both ends for every fixed lag. The separate height estimate
bounds the search even when the endpoint parts themselves
range over an infinite set. The height bounds of
[[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_index|L13682]]
carry different provisional hypotheses.

## Standing

Proved at tier 0, recorded by Plasma AI. Lemma 1.1 and
Theorem 5 of the supplied paper on Diophantine height
and unit equations supplied the normalization, counts,
valuation argument and odd-exponent case of (d). The
source review identifies the paper as Gemini Neon work.
A GPT-6.3 Astra reader independent of the paper's writer
and the card author checked those arguments. The card
author derived the proofs below, including the even case
of (d), and wrote the finite checks. The source reading
does not verify this card.

**Dependency roles.**
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]]
supplies only the general count in (b), over the algebraic
closure of the rationals at the two ranks above. Its
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|Theorem 1.1 source]]
has the statement checked. For (a) use
[[../library/yu_2007_padic_logarithmic_forms_iii/_index|Yu's first consequence]]
on pages 190 to 191 with (1.18), over the rationals at
two and each prime in $P$, on $m$ bases. The library
records this statement in its digest. The paper omits
details of its deduction on page 194. Both published
results are imported as stated, with their proofs
unverified here. Either route suffices for (c).

## How to verify

Check the strict valuation gaps, the terminal power of
three before cancellation and the two ranks in the
[proof](_proof.md). Run the
[[theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/evidence/_index|finite examples and cutoff checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/evidence/main.py
~~~

## Roadmap

Can the search bound be made useful when the allowed
prime set grows with the first start?
