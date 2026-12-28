---
name: theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap
desc: |
  A lower cutoff d on the absolute logarithmic gap leaves
  O(phi(q) d^(-s)) cycles of reduced denominator q, counting
  both signs and multiplicities, with s below 0.905947.
  This bounds exceptional rows over all repetitions. The
  four-bit crossing test has a coprime ceiling counterexample.
  Exclusion of individual rows remains open.
tags: []
sources: []
id: L15441
statement: |
  On nonzero rational cycles of the shortcut map with parity
  from the numerator in lowest terms of odd denominator q,
  write P,K for the least period and its odd count. Put
  A=P ln 2-K ln 3, h=H_2(log_3 2) and take s<0.905947
  from L15440. For q>=1 and 0<d<=1 the number N_q(d) with
  |A|>=d is O(phi(q) d^(-s)) and <=70q+400(q/d)^h, including
  multiplicities and both signs. For coprime n,k>0 count
  rows with (P,K)=(an,ak) for some integer a>=1 and q<=Q.
  With |n ln 2-k ln 3|>=d the count is O(Q^2 d^(-s)) and
  <=70Q^2+400Q^(1+h)d^(-h). With n<=H or k<=H, H>=Q^2>=1,
  it is O(Q^(2/(1+s)) H^(s/(1+s))) without a gap cutoff.
  For integer m>=100000 and Q=2^floor(m/100), fewer than
  2^(0.4946m) rows with 2^n/3^k-1>=2^(-floor(m/2)) occur,
  and the count is o(2^(0.4729735m)).
  If |j-p log_3 2|>>|p|^(-w) for integer j,p with p nonzero
  and w>=2, for H>=1 cycles at q with K<=H number
  O(phi(q) H^(sw)), and distinct pairs at q=1 with either
  specified coordinate
  in any interval of length H number O(H^(w/(w+1+1/s))).
  At q=1 for positive cycles the count through K<=H is
  <2^57 H^3.95 for H>1 and <2^20 H^h for 1<=H<=2^8192
  with the logarithm inputs of L14700(a) and L13505. The
  four-bit test of open lead 6 fails on the coprime ceiling
  row (67,42). Its survivors (P,K,y) on all ceiling rows
  with 3^K<2^P<4^K, 2<=K<1636, are (10,6,8), (12,7,5),
  (64,40,47), (67,42,47), (67,42,62). This holds to K<10781274
  assuming at most 507 odd terms to 1 for odd starts below 2^40,
  or K<6586818670 assuming ordinary delay to 1 at most 2480 for
  positive starts below 46645791847966786687.
  Estimates with s use L15440. The explicit
  bound at q uses L15326(c). [map: shortcut T on rationals]
status: proved
tier: 0
depends_on: [L13505, L14700, L15015, L15326, L15440]
created: 2026-12-26T08:17:22Z
updated: 2026-12-26T08:37:50Z
---

# theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_proof|_proof]]: Integrate a truncated reciprocal over disjoint periodic sites.
Class translation gives a uniform exponent. Parity words give
explicit constants and a finite repetition bound. Lattice
triangles and one direction estimate handle short intervals.

[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence/_index|evidence/]]: Exact return-word and truncation examples, checks of the
powers and constants, and the four-bit crossing test on
ceiling rows. Three finite ranges use shortcut delays and
two further ranges require separate delay hypotheses.

***

**For some $s<0.905947$, at most $O(\varphi(q)d^{-s})$
cycles of reduced denominator $q$ have absolute logarithmic
gap at least $d$. The bound holds over all periods together,
counting different cycles even when their period and odd
count agree.**

## Statement

Use the shortcut map $T$ on rationals of odd denominator.
In lowest terms halve on an even numerator and take $(3x+1)/2$
on an odd numerator. Count each nonzero cycle $C$ once with
its least period $P$, the number $K$ of odd departures on
that lap, and denominator $q>0$. Take both signs. Define
$$
 A(C)=P\ln2-K\ln3,\qquad
 N_q(d)=\#\{C:\ {\rm den}(C)=q,\ |A(C)|\ge d\}.
$$
Let $h=H_2(\log_3 2)$ with $H_2$ binary entropy, and take
$s$ from L15440, so $1/2<s<0.905947$.

**(a) Cycles.** Uniformly for integers $q\ge1$ and $0<d\le1$,
$$
      N_q(d)\ll\varphi(q)d^{-s},\qquad
      N_q(d)\le70q+400(q/d)^h .
$$
Here $\varphi(1)=1$. The first constant is ineffective.
The second bound uses only elementary inputs. There are
no cycles counted when $\gcd(q,6)>1$.

**(b) Rows.** For $Q\ge1$ count coprime positive pairs $(n,k)$
for which some least pair $(P,K)=(an,ak)$, $a\ge1$ integral,
occurs through denominator $Q$. Equivalently, at some multiple
$(cn,ck)$ a binary word of that length and weight has a
rational return of denominator at most $Q$. If
$|n\ln2-k\ln3|\ge d$, the row count is bounded by
$$
                 O(Q^2 d^{-s})\quad\text{and}\quad
                 70Q^2+400Q^{1+h}d^{-h}.
$$
A finite search suffices on any finite range of these rows.
Without a gap cutoff the count with $n\le H$, or with
$k\le H$, is
$$
                    O(Q^{2/(1+s)}H^{s/(1+s)})\qquad(H\ge Q^2).
$$
In particular this is $o(H^{905947/1905947})$ at $Q=1$
and $o(H^{925947/1905947})$ when $Q\le H^{1/100}$.

At integer scales $m\ge100000$, set $Q=2^{\lfloor m/100\rfloor}$.
Among all rows with $2^n/3^k-1\ge2^{-\lfloor m/2\rfloor}$,
fewer than $2^{0.4946m}$ occur through denominator $Q$, and
their count is $o(2^{0.4729735m})$. Thus outside that many
exceptional lengths, for **every** multiple $c$ and word
$v$ of length $cn$ and weight $ck$,
$$
 \frac{2^{cn}-3^{ck}}{\gcd(2^{cn}-3^{ck},S(v))}>Q,\qquad
 S(v)=\sum_{i:\ v_i=1}2^i3^{\sum_{j>i}v_j}
$$
with indices starting at zero. Even without the ratio
restriction the range $2^m\le n<512m\,2^m$ has only
$o(2^{(925947/1905947)m})$ occurring rows.

**(c) With a logarithm estimate.** Assume for some $w\ge2$
that $|j-p\log_3 2|\gg |p|^{-w}$ for all integers $j,p$
with $p\ne0$. For $H\ge1$ the count of cycles of denominator
$q$ with $K\le H$ is $O(\varphi(q)H^{sw})$. For integer
cycles the number of **distinct pairs** $(P,K)$ with either
specified coordinate in an arbitrary interval of length $H$
is $O(H^{w/(w+1+1/s)})$. The constants may depend on the
hypothesis. At $w=731707/177750$ these bounds give
$o(\varphi(q)H^{3.729327})$ and $o(H^{0.661783})$ respectively.

**(d) Explicit positive integer estimates.** Let $C^+(H)$
count positive integer cycles with $K\le H$, including
$\{1,2\}$. With the respective logarithm inputs of L14700(a)
and L13505, Corollary 6.2, we have
$$
 \begin{aligned}
 C^+(H)&<2^{57}H^{79h/19}<2^{57}H^{3.95} &&(H>1),\\
 C^+(H)&<2^{20}H^h &&(1\le H\le2^{8192}).
 \end{aligned}
$$

**(e) The four-bit crossing test.** In
[[research/kills_and_linear_floor/open_leads|open lead 6]]
the proposed conclusion fails for the coprime ceiling row
$(P,K)=(67,42)$. Both $31\to47$ and $41\to62$ survive.
Section 6 gives all five survivors on the stated ceiling rows
for $2\le K<1636$, including noncoprime rows. Two separate
hypotheses on delays extend this list to the exclusive
endpoints $10781274$ and $6586818670$ respectively.

## What it says

Multiply the odd step ratios around a cycle. Its absolute gap
is bounded by a sum of reciprocal heights. Truncate the
contribution of each site at one after dividing by the gap
cutoff. Each counted cycle still contributes at least one.
For any fixed fractional part, periodic sites in an interval
of length $Y$ form a set of size $O(1+Y^s)$ by the class
bound of L15440. Integrating this count gives (a).
Alternatively, parity words give explicit constants.

A cycle determines one slope even when repeated words are
allowed. Combining a cutoff on the slopes with a count of
integer points in a narrow strip gives (b). In (c) a line
of integer points can have many representatives at a common
slope. The estimate on its direction uses the additional
logarithm hypothesis.

## What it does not give

The row bounds leave a specified exceptional row open.
They give neither the prescribed interval labels of open
lead 6 nor a practical algorithm at those scales. The
counterexample concerns the ceiling formulation. It leaves
the restriction to record upper approximants open. Counts
of distinct pairs alone do not bound the multiplicity at a
pair. The offset-five cycles through 187 and 347, divided
by five, already give two different cycles at $(27,17)$.

## What was on file and what is new

[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628(2)]]
bounds the union of nontrivial positive integer cycle sites
by a power $0.9273$. The same truncation there gives the
positive integer gap estimate at that power.
[[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751(d)]]
counts positive integer cycles by the minimum margin at odd
counts in an octave, giving a power above $3.86$ with its
logarithm input.
[[theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/_index|L14641]]
gives an explicit power $25/6$ and finite-range linear
bounds, with smaller constants at small heights. L15015
gives $o(\sqrt H)$ distinct integer ratios and a moving
interval exponent $w/(w+2)$.

Part (a) counts cycles of either sign uniformly by denominator
and gap with the translated exponent, and separately with
explicit constants. Parts (b) to (d) apply these bounds to
repetitions, short intervals and multiplicities. In particular
the explicit list size in (b) is below the reported
$2^{0.496m}$ in open lead 6. Part (e) gives the failed ceiling
test independently of the list estimate.

**The search behind "new".** On 2026-12-26 the ledger and the
Markdown in theory, research and the library were searched
for L13628, L13751, L14641, L15015, L15326, logarithmic gap,
periods in short intervals, number of cycles, distinct ratios,
distinct odd counts, 0.4946, 0.496m, 0.4729735, 67 paired
with 42, four-bit test and 79335. No external literature
search or claim of priority is made.

## Standing

Proved at tier 0 relative to the indicated inputs. An Astra
author developed the gap and row estimates and the crossing
example in working notes. An Astra reader independent of
that writer and of this card's author read the arguments
and checked the substitution from the translated bound.
The Astra author of this card read the source, rederived
the estimates and wrote the proof and finite checks, using
direct shortcut delays for the finite ranges in Section 6.
The logarithm estimates and the two delay hypotheses are
used as stated below. There is no independent verification
tier or Lean declaration.

**Dependency roles.**
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440(b)]]
gives the class bound on all periodic sites with the
finite-place rational Subspace Theorem and the integer
vector inequalities of L14098. Its record cell estimates
are not used here.
[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326(c)]]
bounds the small positive minima in the explicit argument.
[[theory/g0_cycles/L15015_periods_in_short_intervals/_index|L15015]]
supplies the geometry for the moving interval, restated in
the proof. The exponent $731707/177750$ is read before
rounding in the proof of `lem_irrationality_log3_2` in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`.
The precise lower bound used in (c) is a hypothesis.

[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]]
and [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
supply the two logarithm bounds in (d). Their published
estimates, continued fraction inputs and finite certificates
are taken at their stated standing. The larger ranges of
(e) are implications from the two hypotheses in Section 6,
based on the
[[research/g1_tower/power_saving_count_l13523/evidence/_index|retained census and delay figures]].
The census and record status are not certified here.

## How to verify

In the [[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_proof|proof]]
check the signs in (1), the truncation before (2), the
recursion for both signs, and the distinction between a
least lap and a repeated word in (7). For the moving interval
check the primitive direction separately. From the repository
root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence/main.py
~~~

The [[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence/_index|evidence]]
checks the scalar comparisons, small words, truncation,
the two cycles at one pair and the finite crossing bounds.

## Roadmap

The four-bit obstruction for record upper approximants and
the exclusion of any one additional positive integer cycle
remain open.
