---
name: theory/g2_divergence/L15558_meetings_across_one_even_step
desc: |
  On one residue class with a prescribed finite first odd run,
  every smaller visitor needs more than D extra odd departures
  through an arbitrarily long second run. Every start of the form
  2^k n-1 needs an absolute odd-count difference greater than D.
  The incoming length is unrestricted. An ordered model realizes
  the corresponding separation at all dates.
tags: []
sources: []
id: L15558
statement: |
  Use T(2z)=z, T(2z+1)=3z+2 and let J_t count odd departures
  before date t. Fix integers J>r>=2 and D>=1. Take an integer n>1
  equal to 1 modulo 3^D with first J departure bits 1^r 0 1^(J-r-1).
  For any positive integer x and integers 0<=j<=J, ell>=0 with
  T^ell x=T^j n put p=J_j(n), q=J_ell(x). If x<n then q-p>D.
  If x=2^k n-1 for any integer k>=0 then abs(q-p)>D. For
  D>=J-1 both conclusions give q-p>D. The prescriptions give
  one class modulo 2^J 3^D. For each r put u=-1-(2/3)^r.
  On positive formal a(M-1)+b ordered lexicographically by (a,b),
  a rational, b dyadic, and a(u-1)+b integral at two, take the
  shortcut branches by the parity of a(u-1)+b. The sites X with
  T^ell X=T^j M for some nonnegative integers ell,j
  form an invariant set with least point M, containing 2^k M
  and omitting 2^k M-1 for all k>=0. The bits of M are r ones,
  one zero, and then only ones. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T11:53:25Z
updated: 2026-12-26T11:55:17Z
---

# theory/g2_divergence/L15558_meetings_across_one_even_step

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15558_meetings_across_one_even_step/_proof|_proof]]: Compare all predecessors in an ordered group of affine forms.
A congruence lifts an ordinary meeting to the group. A bound on
the reduced denominator of a ratio rules out the whole family
of starts one below a doubling.

[[theory/g2_divergence/L15558_meetings_across_one_even_step/evidence/_index|evidence/]]: Compare formal inverse layers with ordinary ones at simultaneous
binary and ternary lifts. Enumerate smaller visitors without a
coprimality filter and follow starts one below each doubling.

***

**When $3^D$ divides $n-1$, every smaller visitor needs more
than $D$ extra odd departures through two runs of odd steps
separated by a single even step, provided the first run has at
least two odds. A visitor of the form $2^k n-1$ needs an odd-count
difference greater than $D$ in absolute value.**

## Statement

Use $T(2z)=z$, $T(2z+1)=3z+2$ on positive integers, continuing at
one. Let $J_t(x)$ count odd sites among $x,Tx,\ldots,T^{t-1}x$,
with $J_0(x)=0$. Fix integers $J>r\ge2$ and $D\ge1$. Prescribe
$$
 n>1,\qquad n\equiv1\pmod{3^D},\qquad
 \text{first }J\text{ departure parities of }n
                  =1^r\,0\,1^{J-r-1}.
$$
The bits are in time order. These conditions on $n$ select one
class modulo $2^J3^D$. The final run may be empty, and the parity
at date $J$ is free.

**Ordinary meetings.** For every positive integer $x$ and integers
$0\le j\le J$, $\ell\ge0$ with $T^\ell x=T^j n$, put
$p=J_j(n)$ and $q=J_\ell(x)$. Then
$$
 \begin{aligned}
 x<n &\implies q-p>D,\\
 x=2^k n-1\quad(k\ge0\text{ integral}) &\implies |q-p|>D .
 \end{aligned}
$$
If $D\ge J-1$, both conclusions give $q-p>D$.

**Ordered model.** Put $u=-1-(2/3)^r$. Order formal expressions
$X=a(M-1)+b$ lexicographically by $(a,b)$, with $a$ rational,
$b$ dyadic, and $a(u-1)+b$ integral at two. On the positive cone
use the shortcut branches according to the parity of $a(u-1)+b$.
Let $c(X)=1$ if $T^\ell X=T^jM$ for some $\ell,j\ge0$, and set
$c(X)=0$ otherwise. Then $c(TX)=c(X)$. The least site of value
one is $M$, whose departure bits are $r$ ones, one zero,
and then only ones. For every integer $k\ge0$,
$$
                       c(2^kM-1)=0,\qquad c(2^kM)=1 .
$$

## What it says

The bounds include all incoming lengths, all multiples of three
among the visitors, and meetings at date zero. They apply in
particular at a first meeting. For $D=J$ a single class modulo
$6^J$ excludes every visitor in either family with $q\le p+J$
simultaneously at all the stated dates.

The smaller-start bound can be attained at $q-p=D+1$. For $n=31$
and $D=1$, the path $27,41,62,31$ reaches $n$ with two odds and
continues through the second run. The absolute value in the second
bound matters. With $n=7$, $D=1$, $r=3$, and $J=4$, the path
$7,11,17,26,13$ gives $T^4 n=2n-1$ with $q-p=-3$ at $\ell=0$.

## What it does not give

The ordered model contains nonordinary points. Its finite systems
of comparisons and edges have ordinary realizations, but the colors
are only guaranteed to agree on those edges. Neither bound shows
that an ordinary start is the minimum of its entire component.
The argument leaves later reference dates and visits outside the
odd-count bounds untreated.

## What was on file and what is new

[[theory/g1_tower/L3914_unbounded_inverse_return_budget/_index|L3914]]
gives the bound for smaller visitors at date zero.
[[theory/models_computation/sparse_transport/L5159_all_clock_ternary_reserve/_index|L5159]],
[[theory/models_computation/L12008_joint_initial_odd_obstruction/_index|L12008]],
and [[theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/_index|L15211 (v)]]
cover an initial run of odd steps. L5159 also treats the next
halving on its stated core. Indeed the site just after that halving
is $1$ modulo three, so its only incoming step is even.
[[theory/g2_divergence/L11812_unit_source_unbounded_excess/_index|L11812]]
gives a stronger asymptotic exclusion at four dates for starts
equal to $3$ modulo $16$.

[[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/_index|L14396 (2)]]
allows long paths with slowly growing multipliers. It requires the
second and fourth odd returns, when included, at dates $3$ and $6$.
For $r\ge3$ the second is at $2$. For $r=2$ and $J\ge6$ the fourth
is at $5$.
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|L14217]]
excludes smaller visitors even without an odd-count bound on
selected starts with a long initial rise. The present bounds hold
for every start in the stated class, including those already
visited at date zero.

[[theory/models_computation/source_elimination/L5484_separated_even_reserve/_index|L5484]]
and [[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/_index|L14403]]
allow more reference words and use divisibility of the start itself
by powers of three.
[[theory/models_computation/L15007_three_adic_anchor_transfer/_index|L15007]]
gives the general transfer of an inverse word to a ternary anchor.
Here the comparison at the anchor $1$ continues through the second
odd run. The extra conclusion concerns all $2^k n-1$, which are
larger than $n$ for $k\ge1$. The ordered model uses the two shortcut
formulas everywhere. The extra ray of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]
is an abstract extension for a different set of axioms.

**The search behind "new".** On 2026-12-26 the ledger, theory and
research pages, and library cards were searched for odd excess,
odd surplus, extra odd departures, one even step, lower ray, lower
family, mixed guard, formal component, the initial-run claims,
and variants of $1^r0\,1^s$, $n\equiv1\bmod 3^D$, and $2^k n-1$.
The comparison concerns these records only. No outside literature
search or priority assessment was made.

## Standing

Proved, tier 0. The writer (Astra) of a working argument on adjacent
changes of a Boolean invariant supplied the ordered model. A separate
reader (Astra) checked the model and derived the ordinary meeting
bounds. A further reader (Astra) checked both source arguments.
Both readings were separate from the original writer and the
card's author.
The card's author read the model and the ordinary argument in full
and derived both proofs, using the extra matching bit in the
constant comparison. No part of the proof rests on a reported
calculation. No independent verification record or formal proof
is filed.

**Dependency roles.** None. The [proof](_proof.md) derives the
comparison, the transfer, and the ratio bound directly. The claims
above serve only for comparison.

## How to verify

Check the two normalizations in (1), the possible equality at slope
one, and the denominator bounds on each side of (4). From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15558_meetings_across_one_even_step/evidence/main.py
~~~

The [finite checks](evidence/_index.md) compare formal and integer
inverse layers and test both ordinary bounds with both signs of
the odd-count difference in the second family.

## Roadmap

The count bounds are complete. The
[[research/models_computation/nonlinear_divisibility_reserves/source_ordered/_index|source-ordered merger argument]]
still needs coverage with growing incoming words and reference dates.
