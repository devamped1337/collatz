---
name: theory/g0_cycles/L16004_dislocation_and_clearing
desc: |
  Test for an integer in a prescribed class and interval at each
  cut of a cyclic parity word. The minimum positive failure count
  has lower limit two on ceiling dates, but is at least three at
  large upper convergents. A larger clearing permits at most 20
  failures on every large ceiling date.
tags: []
sources: []
id: L16004
statement: |
  Let lg=log_2, lambda=lg 3. For a binary lap of length S with p>0
  ones and lambda<s=S/p<=2 set eta=S-lambda p, D=2^S-3^p,
  delta=D/3^p. Let j_i count ones before i, H_i=s j_i-i shifted
  to minimum zero, Z=sum_(w_i=1) 2^(-H_i). Let x be the periodic
  solution 2x_(i+1)=3^w_i x_i+w_i with reduced denominator q.
  For integer c>=1 use the least M=2^(v_2(c)) 6^t>56cZ, integer
  t>=1. For one split a in [0,1], a cut i passes if an integer
  congruent to c x_i modulo M 2^floor(aH_i)
  3^floor(floor((1-a)H_i)/lambda) lies in
  (c 2^H_i Z/3)(1/delta+I), I=[-1,2] or [0,1] for plain.
  All pass iff q divides c. Let F_C(S,p) be the minimum positive
  failure count over words including powers, splits and c<=C,
  infinity if empty. Use enlarged I unless specified.
  (a) For 0<eta<1 (ceiling) and s<=5/3 one failure is impossible.
  For p>=1000, delta<=1/10000 the plain minimum is at least four.
  If also abs(A-lambda B)>eta for all integers A and 0<B<p
  integral, the enlarged minimum is at least three. Three requires
  1<5*2^A/3^B<1+delta for integers 0<A<S and 0<B<p.
  The small excess and approximation hypotheses hold at all large
  upper principal convergents.
  (b) For each integer m=2,...,18, along k tending to infinity with
  0<n-lambda k tending to zero, at S=mn,p=mk eventually
  F_(2^(S/m))=2 via a primitive word at c=2^n-3^k. Thus the
  ceiling liminf of F_(2^(S/18)) as p grows is two. At
  (S,p)=m(24727,15601) for m=1,3,12 the values of F_infinity
  and F_(2^(S/m)) are respectively 4,2,2 with primitive witnesses.
  (c) For every sufficiently large ceiling date primitive words
  with q=D and odd c<740D attain positive counts at most 48
  enlarged and 72 plain, separately. With L15339 proof section 8
  these bounds become 20 and 30.
  (d) At fixed S,p for any two distinct necklaces cleared by c
  (both q divide c), any alignment of any rotations with d unit
  insertions, deletions and substitutions in total satisfies
  S+1<=(Y+sd/2+1)(lambda^(d+1)-1)/(lambda-1),
  Y=lg(c(1+p 2^S/(3D))). Drop sd/2 if height minima align.
  Includes Hamming comparisons of distinct marked words from the
  same necklace. For c<=S^B this gives
  d>=(lg S-lg lg S)/lg lambda-O_B(1).
  (e) Set h=H_2(1/lambda) in bits. For 0<u<=1, R=max(1,q/(3u)),
  primitive necklaces with denominator q and u/2<delta<=u across
  all periods number at most 2^36 R^h/sqrt(max(1,ceil(lg R))).
  For coprime A,n>0 with e=A-lambda n in (0,1), summing q^(-2)
  over primitive necklaces with totals m(A,n), 1<=m<1/e, gives
  at most 2^52 e^(-h)/sqrt(1+lg(1/e)).
  [map: shortcut T on rationals of odd denominator]
status: proved
tier: 0
depends_on: [L15339]
created: 2026-12-27T06:35:39Z
updated: 2026-12-27T06:38:41Z
---

# theory/g0_cycles/L16004_dislocation_and_clearing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16004_dislocation_and_clearing/_proof|_proof]]: Solve the label equations at prescribed passing cuts.
Balance two jumps by moving one bit in a repeated word,
then use a sieve and cancellation for arbitrary ceiling
dates. Compare exactly cleared laps by common segments.

[[theory/g0_cycles/L16004_dislocation_and_clearing/evidence/_index|evidence/]]: Check the three cyclic words, the small clearing and distance
censuses, the descent range and the arithmetic bounds.

***

**A rational return can miss just two local integer tests, even
when its reduced denominator exceeds the clearing by an exponential
factor.** A single displacement in one copy of a repeated word gives
this behavior. At large upper convergents the same count is impossible.

## Statement

Write $\lg=\log_2$, $\lambda=\lg 3$. On rationals of odd denominator,
halve at an even reduced numerator and take $(3x+1)/2$ at an odd one.
For a binary word $w$ of length $S$ and weight $p>0$, set
$$
 s=S/p\in(\lambda,2],\quad \eta=S-\lambda p,\quad
 D=2^S-3^p,\quad \delta=D/3^p.
$$
Call $(S,p)$ a ceiling date if $0<\eta<1$. Count ones before $i$
by $j_i$, starting at zero. Define
$$
 H_i=sj_i-i-\min_{0\le b<S}(sj_b-b),\qquad
 Z=\sum_{w_i=1}2^{-H_i}.
$$
Use the unique periodic solution $2x_{i+1}=3^{w_i}x_i+w_i$ with
common reduced denominator $q$. For an integer clearing $c\ge1$ use
the least $M=2^{v_2(c)}6^t>56cZ$ with integral $t\ge1$.
Pick one split $a\in[0,1]$. Put
$$
 M_i=M2^{\lfloor aH_i\rfloor}
       3^{\lfloor\lfloor(1-a)H_i\rfloor/\lambda\rfloor}.
$$
Cut $i$ passes when some integer congruent to $cx_i$ modulo $M_i$
lies in
$$
 \frac{c2^{H_i}Z}{3}\big(\delta^{-1}+I\big).
$$
Use $I=[-1,2]$ for the enlarged test and $I=[0,1]$ for plain.
The enlarged interval is the union over outward extensions of the
plain interval to at most twice its length, chosen independently at
each cut. A cut fails only if no allowed extension works.

All cuts pass exactly when $q\mid c$. Let $F_C(S,p)$ be the minimum
**positive** count of failing cuts over all such words, including
powers, all splits and all $c\le C$. Take an empty minimum to be
infinite and use $C=\infty$ for unrestricted clearing. Unless
specified, use enlarged intervals.

**(a) Lower bounds.** At ceiling dates with $s\le5/3$ one failure is
impossible. For $p\ge1000$ and $\delta\le10^{-4}$, even unlimited
clearing needs at least four failures on the plain test if any occur.
Assume in addition that $|A-\lambda B|>\eta$ for all integers $A,B$
with $0<B<p$. Then $F_\infty\ge3$ and equality requires
$$
 1<5\cdot 2^A/3^B<1+\delta,\qquad 0<A<S,\quad 0<B<p
$$
for some integers $A,B$. The small excess and approximation hypotheses
hold at all sufficiently large upper principal convergents of $\lambda$.

**(b) Sharp counts.** Fix $2\le m\le18$ integral. As positive integers
$k\to\infty$ with $0<n-\lambda k\to0$ for integers $n$, eventually
$F_{2^{S/m}}(S,p)=2$ at $(S,p)=m(n,k)$. A primitive word works at
$c=2^n-3^k$. Hence the lower limit over ceiling dates of
$F_{2^{S/18}}$ is two as $p\to\infty$. The following finite values
hold at both the indicated cap and unlimited clearing. The witnesses
have least period $S$ and use zero-based cuts.

| $(S,p)$ | Cap | Minimum positive | Failed cuts |
|---|---|---|---|
| $(24727,15601)$ | $2^S$ | 4 | 19654, 19655, 20708, 20709 |
| $(74181,46803)$ | $2^{S/3}$ | 2 | 100, 24827 |
| $(296724,187212)$ | $2^{S/12}$ | 2 | 5162, 29889 |

**(c) All large ceiling dates.** There is a primitive witness with
$q=D$, odd $c<740D$ and one to 48 failures. For plain intervals a
separate witness gives one to 72. With the logarithm estimate in
L15339 these upper bounds are 20 and 30.

**(d) Exactly cleared words.** Identify rotations to form necklaces.
At fixed $S,p$, for two distinct necklaces with both denominators
dividing $c$, take any alignment of any rotations. Count $d$
insertions, deletions and substitutions at unit cost. Then
$$
 S+1\le(Y+sd/2+1)\frac{\lambda^{d+1}-1}{\lambda-1},
 \qquad Y=\lg\big(c(1+p2^S/(3D))\big).
$$
Drop $sd/2$ when height minima align. The bound also holds for Hamming
comparisons of different marked words from one necklace. In particular
$d\ge(\lg S-\lg\lg S)/\lg\lambda-O_B(1)$ for $c\le S^B$.

**(e) Counts.** Write $h$ for the binary entropy in bits at
$1/\lambda$. For $0<u\le1$ put $R=\max(1,q/(3u))$. Across all
periods the number of primitive necklaces of denominator $q$ with
$u/2<\delta\le u$ is at most
$$
 2^{36}R^h/\sqrt{\max(1,\lceil\lg R\rceil)} .
$$
For coprime positive integers $A,n$ with $\epsilon=A-\lambda n\in(0,1)$,
the sum of $q^{-2}$ over primitive necklaces at all totals $m(A,n)$,
$1\le m<1/\epsilon$, is at most
$2^{52}\epsilon^{-h}/\sqrt{1+\lg(1/\epsilon)}$.
The proof gives a divisor sum for powers at a fixed clearing in (15).

## What it says

One gap in the passing list must carry a large error if all other
gaps transmit their errors exactly. Two short gaps can instead
cancel. The construction moves a single one in the first copy of
a repeated word. This changes its return numerator by a monomial
in two and three and gives the exact congruence needed for two
opposite jumps. At a good upper approximation, the spacing of
those jumps introduces a further obstruction, the factor five in (a).

## What it does not give

The all-date allowance $740D$ can far exceed $2^{S/18}$. Part (b)
only gives the latter allowance on a subsequence. It remains open
here whether bounded positive counts occur for arbitrarily large
ceiling dates with $c=1$, or whether every sufficiently large principal
upper convergent has minimum four. Exact clearing by $c$ permits
denominators dividing $c$. It need not imply integrality.

## What was on file and what is new

The comparison uses the claim register entries for parity alignments,
cycle counts by gap and denominator series, and the linked statements.
The cut test minimizes positive counts of failed integer fits on
one word.

- [[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026]]
  gives stronger asymptotic distance growth for least laps. Part (d)
  gives an explicit finite inequality at fixed totals, including powers
  and the saving when minima align.
- [[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]]
  covers both signs and has a better gap exponent at fixed denominator
  using its image estimates. Its explicit elementary bound includes a
  term linear in $q$. Part (e) saves a square root of a logarithm in a
  positive band and gives a summable bound after weighting by $q^{-2}$.
- [[theory/g0_cycles/L15416_cycle_gaps_across_denominators/_index|L15416(b)]]
  treats weighted moments up to a denominator cutoff under analytic
  hypotheses. Part (e) sums the inverse squares without that cutoff
  on a single positive ray.
- [[theory/g0_cycles/L15889_denominator_series_for_positive_cycles/_index|L15889]]
  treats fixed odd fractions away from $1/\lambda$ in its upper range.
  The fractions on the rays here can approach that endpoint.
- [[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
  excludes nontrivial positive cycles over a larger finite range.
  The descent in the evidence checks the minimum bound locally.

## Standing

Proved at tier 0. Only the improvement to 20 and 30 uses
[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|the rotation bound in L15339]]
(proof, Section 8, (3)),
which makes the error from sorting five weights
smaller than the logarithmic gap. The proof supplies its own
separation estimate for twelve weights and for (b) and (d).
The other links are comparisons or open targets.

Two independent GPT-6.3 Astra readers reviewed the source arguments.
One checked the cut equations, exclusions and constructions. The
other checked the controls, finite scope, distances and counts.
Both checked the five-interval refinement and its input in L15339.
These readings cover the source arguments only and confer no higher
tier on this presentation.

## How to verify

Read the [proof](_proof.md). From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16004_dislocation_and_clearing/evidence/main.py
```

The [evidence](evidence/_index.md) describes the exact arithmetic,
the smaller quick run and the finite witnesses. Only the full run
certifies the three large examples.

## Roadmap

At $c=1$ a zero count gives a positive integer return. Excluding
all such returns except repetitions of the trivial lap would address
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The positive minima omit that case, and a spacing estimate still
allows a single survivor. Open trajectories have no periodic error
equation here. Both L526 and
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
remain open.
