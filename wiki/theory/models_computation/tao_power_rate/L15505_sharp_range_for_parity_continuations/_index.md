---
name: theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations
desc: |
  Each parity continuation has the fair count to rapid relative
  accuracy at any fixed fraction below log_2(3/2) of the free
  length. The peak on an octave moves the transition half a
  logarithm later. The precise maxima assume signed history bounds.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
  - "B. Bobčík, Uniform exact-depth limits and sharp parity laws in pruned 3x+1 trees, review draft 1.0.0, Lemma 3.1"
id: L15505
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Take T(2v)=v, T(2v+1)=3v+2 on positive integers. Use binary
  logs, b=log(3/2), A_L=(4/3)^L. At integer L tending to infinity
  let J_L count odd departures before L. Prescribe any m>=0
  further departure parities, equivalently T^L x=a mod 2^m.
  Let N(a) count successes and N_k(a) those with J_L=k.
  All estimates are uniform, P>0 is arbitrary, and K=o(L) uses
  any fixed sublinear bound. For integer x0>=1, K>=0 take
  x=x0+3^K u, 0<=u<2^L integral. For fixed 0<=beta<b and m<=beta L,
  2^(m-L) N(a)=1+O_P(L^-P) and
  2^(m-L) N_k(a)=2^-L binom(L,k)+O_P(L^-P) for all k.
  The latter holds through m<=bL for k>=.41L. Through m<=bL
  log N(a)=L-m+o(L), also for N_k(a) when k=L/2+o(L).
  For all m, log max_a N(a)=L-min(m,bL)+o(L).
  On [1,2^L] at m=bL+O(1), max_a N(a)-2^(L-m)>=(3/2-o(1)) A_L.
  Now assume also Bobčík's signed history estimate (Lemma 3.1,
  block size 2^60) and take m>=bL-C log L for any fixed C>0.
  Let F(y) on Z_3 be the uniform limit of (3/4)^n times
  the full number of legal n-step inverse words from y. Put
  F_*=max F and h_L=sqrt(8/(3 pi L)). For fixed K>=0 take
  any one class mod 3^K in (D 2^L,(D+3^K)2^L], D integral.
  If D=0 then (max_a N(a)-2^(L-m))/A_L=3^-K F_*+O_P(L^-P).
  For 1<=D<=2^(.1L) it is
  3^-K ceil(log_3(1+3^K/D)) F_* h_L (1+O(1/L)).
  On the M integers of [X,2X), L=floor(log X),
  max_a N(a)=M 2^-m+A_L F_* h_L (1+O(1/L)),
  and every N(a)>=M 2^-m-O_P(A_L L^-P).
  Thus for all m uniform relative convergence to the fair
  counts holds iff bL-m tends to +infinity on [1,2^L], and
  iff bL+(log L)/2-m tends to +infinity on [X,2X).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L14504, L15025, L15075]
created: 2026-12-26T09:56:16Z
updated: 2026-12-26T09:56:16Z
---

# theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_proof|_proof]]: Lift one block at a time while the remaining parities control
every translate of the test interval. Count the low odd totals
at each image and force a short prefix for the central slices.

[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/atypical|atypical]]: A test of low binary digits of a numerator saves a further
entropy factor. Nine later blocks supply the missing width
when bounding the two-norm of the sum.

[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/evidence/_index|evidence/]]: Certify the eight entropy tangents with rational bounds.
Check conditional trit laws by exact geometric sums and
compare forward and inverse counts at the interval boundaries.

[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/windows|windows]]: The counts near one quarter can share an image in an
initial interval. In an octave the possible image intervals
are disjoint and the largest binomial mass enters the answer.

***

**The largest excess comes from paths with about one odd step in
four. In an octave only one such count can contribute to a given
continuation at leading order.**

## Statement

Assume the rational Subspace Theorem at infinity, two, and three.
Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$ on positive
integers. Use binary logs and put
$$
 b=\log(3/2),\qquad A_L=(4/3)^L,\qquad h_L=\sqrt{8/(3\pi L)}.
$$
After $L$ free steps prescribe the next $m$ departure parities
in order. This is equivalent to prescribing $T^Lx\equiv a\bmod
2^m$. Write $N(a)$ for the number of starts satisfying the
prescription, and $N_k(a)$ when we also require exactly $k$ odd
departures before time $L$. The lengths are nonnegative integers.

All estimates as $L\to\infty$ are uniform in the prescription
and the indicated parameters. A rapid error is $O_P(L^{-P})$
for every $P>0$. Constants may depend on all fixed parameters.
Sublinear ranges use any fixed sublinear upper bounds.

### Progressions

Take integers $x_0\ge1$, $K\ge0$ with $K=o(L)$ and all
$x=x_0+3^Ku$ for integers $0\le u<2^L$. For every fixed
$0\le\beta<b$, uniformly through $m\le\beta L$,
$$
 \begin{aligned}
      2^{m-L}N(a)&=1+O_P(L^{-P}),\\
      2^{m-L}N_k(a)&=2^{-L}\binom Lk+O_P(L^{-P})
                                         \qquad(0\le k\le L).
 \end{aligned}
$$
The second estimate holds up to $m\le bL$ for $k\ge .41L$.
The error there is additive. Thus conditioning on any count
of at least inverse polynomial fair probability gives rapid
relative accuracy through $bL$, by increasing $P$.

For $m\le bL$ we have $\log N(a)=L-m+o(L)$, also for $N_k(a)$
when $k=L/2+o(L)$. At all lengths,
$$
                 \log\max_a N(a)=L-\min(m,bL)+o(L).
$$
Already on $[1,2^L]$ at $m=bL+O(1)$,
$$
                  \max_a N(a)-2^{L-m}\ge(3/2-o(1))A_L.
$$

### Exact scale of the excess

Assume in addition Bobčík's signed history estimate, Lemma 3.1
at block size $2^{60}$. On $\mathbb Z_3$ take all inverse words
from $y$ using $z\mapsto2z$ and, for $z\equiv2\bmod3$,
$z\mapsto(2z-1)/3$. Let $F(y)$ be the uniform limit of
$(3/4)^n$ times the number of legal words of length $n$
and $F_*=\max F$. This is the full inverse tree. The integral
is one for additive Haar probability and $F_*\ge3/2$.

For any fixed $C>0$ take $m\ge bL-C\log L$. Fix $K\ge0$ and
take one class modulo $3^K$ in $(D2^L,(D+3^K)2^L]$ with $D$
a nonnegative integer. For $D>0$ put
$d=\lceil\log_3(1+3^K/D)\rceil$. Then
$$
 \frac{\max_a N(a)-2^{L-m}}{A_L}
  =\begin{cases}
     3^{-K}F_*+O_P(L^{-P}) & D=0,\\
     3^{-K}dF_*h_L(1+O(1/L)) & 1\le D\le2^{.1L}.
    \end{cases}
$$
In an arbitrary octave of the $M$ integers in $[X,2X)$,
with $X$ real and $L=\lfloor\log X\rfloor$,
$$
 \max_a N(a)=M2^{-m}+A_L F_* h_L(1+O(1/L)),\qquad
          N(a)\ge M2^{-m}-O_P(A_LL^{-P})\quad\text{for all }a.
$$
For arbitrary $m$, uniform relative convergence to the fair
count holds precisely when $bL-m\to+\infty$ on $[1,2^L]$,
and precisely when $bL+\tfrac12\log L-m\to+\infty$ on
$[X,2X)$ under these hypotheses.

## What it says

The continuation can be the least frequent word of its length.
The typical free prefixes alone supply almost the full fair
count even beyond $bL$. On $[1,2^L]$ many different low odd
counts add at one image. On $[X,2X)$ their image intervals
are disjoint near the peak, costing a factor of order $L^{-1/2}$.
The [pointwise formula](windows.md) also gives the excess at
a specified residue on the aligned intervals.

## What it does not give

The additive estimate for a fixed count gives no relative
control when that count has exponentially small mass. The
precise maxima use the signed history input. No estimate here
controls a single starting orbit at all later times or decides
the density of the basin of one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|L14501 (c)]]
gives a log count through $47L/142$ on a range of count slices
with bounded $K$. L14504 gives relative accuracy on a short
linear range, including biases and restrictions absent here.
[[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076]]
gives the inverse density and
[[theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_index|L15077]]
short leaf records at a fixed root. Here the fair continuation
has a sharp linear range and the initial interval and octave
have different transition centers.

**The search behind "new".** On 2026-12-26 the search covered
the ledger `wiki/lemmas.md` and Markdown under `wiki/theory`,
`wiki/research`, and `library` for largest, individual, fair,
linear, and parity continuations, $w_\ell(T^m)$, $w_m(T^L)$,
$47m/142$, $28m/87$, and the scales $\log_2(3/2)$ and
$(4/3)^L$ near continuation or residue tests. This is a
corpus comparison only. There was no outside literature search.

## Standing

Author-recorded, tier 0. Astra working arguments supplied the
width choices, the lift over typical blocks, and the interval
and octave formulas. Other Astra readers examined the relative
comparison and the interval arguments assuming the width and
inverse estimates. The Astra card author read those arguments
and derived the proof here, including the width estimates,
direct bounds at low counts, the forced prefix on central
slices, and the interval test giving the factor $3/2$.
No independence of the readers from the writers or card
author is assumed. No verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]]
and its iteration supply the joint lift with sublinear excess.
[[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|L15025]]
bounds the number of preimages at a prescribed count.
[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504 (1)]]
at zero continuation length supplies the small initial interval
count for the endpoint obstruction. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at infinity, two, and three enters there and separates the
block sums in fixed dimension. The library checked the statement
and imports the theorem.

For the precise excess formulas only,
[[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075]]
controls inverse leaf residues jointly with the odd count,
using [[../library/bobcik_2026_uniform_exact_depth_limits/histories|Bobčík's signed estimate]]
at block size $2^{60}$. The library records claims checked.
The corpus inputs are at tier 0. The card author read the
arguments for (E2), the inverse bound, and the leaf bound
and used L14504 at statement level. These results are
inputs here. The external proofs are assumed.

## How to verify

Read the [lift and counts](_proof.md), the
[two uses of separation](atypical.md), and the
[inverse count calculation](windows.md).
Run the [exact checks](evidence/_index.md) from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/evidence/main.py
```

## Roadmap

The conclusion concerns the maximum over continuations with
the free parities sampled fairly. The cutoff for relative
accuracy after fixing an exponentially rare count is a
separate question.
