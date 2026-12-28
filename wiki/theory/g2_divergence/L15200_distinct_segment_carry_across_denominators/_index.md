---
name: theory/g2_divergence/L15200_distinct_segment_carry_across_denominators
desc: |
  Over all maps 3x+d with d odd, the carry on a segment of distinct
  states is bounded by no polynomial in the log of the height: a
  family of cycles has carry at least 2^(k-1) ln(256/243) at log height
  below 3(k+1)^3. A control on proof methods: d grows along the
  family, and for each fixed d the carry is bounded. It says nothing
  about integer orbits of 3x+1 and leaves a wide gap to the trivial
  upper bound (H/3)(1+(ln H)/2).
tags: []
sources: []
id: L15200
statement: |
  For odd d >= 1 let T_d(z) = z/2 for even z and (3z+d)/2 for odd z,
  on the positive integers. T_1 is the shortcut map T, and z -> z/d
  carries T_d onto T on the positive rationals whose denominator
  divides d, with the parity of the numerator. For pairwise distinct
  positive integers z_0, ..., z_L with z_(i+1) = T_d(z_i) for i < L,
  the carry is C = sum_(i<L, z_i odd) ln(1 + d/(3 z_i)), with ln the
  natural logarithm, and H = max(d, z_0, ..., z_L). For every integer
  k >= 1 put J = k lcm(1, ..., k). There are an odd d prime to 3 with
  d < 2^(4k^2(k+1)) and a cycle of T_d with N = 8J pairwise distinct
  states, K = 5J of them odd, each state prime to d and below
  81(4k+17)d/13. Read from a state whose predecessor on the cycle is
  even, its N states form such a segment with L = N - 1, and its
  carry is C = ln(2^N/3^K) = J ln(256/243) >= 2^(k-1) ln(256/243).
  Hence ln H < 4k^2(k+1) ln 2 + ln(81(4k+17)/13), C > exp((ln H)^(1/3)/3)
  for every k >= 19, and for every r > 0 the ratio C/(ln H)^r is
  unbounded over these segments. So no bound C <= F(ln H) with F a
  polynomial holds on all distinct segments of all T_d.
  [map: shortcut T_d, every odd d >= 1]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g2_divergence/L15200_distinct_segment_carry_across_denominators

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/_proof|_proof]]: Superpose k periodic classes of two eight-letter cells. The cycle
of the word has J = k lcm(1,...,k) cells, a denominator dividing
a product of k numbers 2^(8g) - 3^(5g), and every phase below a
linear function of k. Its lap carry is J ln(256/243), and the
binomial bound on lcm(1,...,k) gives J >= 2^(k-1).

[[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/cited_families|cited_families]]: The carry on the rational cycles of L13061 outgrows every fixed power
of the logarithm of their height, and on the cycles of L725 it is
above (ln H)^2/700. Both readings use results of those claims. They
are comparisons and not part of the proof of the statement.

[[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence/_index|evidence/]]: Build the cycles for k = 1 to 8 exactly and check the word, the
cell starts, the denominator and its bound, every state and the
lap carry. Check the binomial bound on lcm(1,...,k), the rational
certificates behind the constants, samples of the remarks on a
fixed addend, and cycles of the words of L13061 and L725.

***

**For rational starts, taken over all odd denominators at once, the
carry on a segment of distinct states is not bounded by any power of
the logarithm of the height.**

## Statement

For odd $d\ge1$ let $T_d(z)=z/2$ at an even integer $z$ and
$T_d(z)=(3z+d)/2$ at an odd one, on the positive integers. The map
$T_1$ is the shortcut map $T$, and $z\mapsto z/d$ carries $T_d$ onto
$T$ on the positive rationals whose denominator divides $d$, with the
parity of the numerator. For pairwise distinct positive integers
$z_0,\dots,z_L$ with $z_{i+1}=T_d(z_i)$ for $i<L$, put
$$
 C=\sum_{i<L,\ z_i\text{ odd}}\ln\Bigl(1+\frac d{3z_i}\Bigr),
 \qquad H=\max(d,z_0,\dots,z_L),
$$
with $\ln$ the natural logarithm. For every integer $k\ge1$ put
$J=k\operatorname{lcm}(1,\dots,k)$. There are an odd $d$ prime to 3
with $d<2^{4k^2(k+1)}$ and a cycle of $T_d$ with $N=8J$ pairwise
distinct states, $K=5J$ of them odd, each state prime to $d$ and
below $81(4k+17)d/13$. Read from a state whose predecessor on the
cycle is even, its $N$ states form such a segment with $L=N-1$, and
$$
 C=\ln\frac{2^N}{3^K}=J\ln\frac{256}{243}\ge2^{k-1}\ln\frac{256}{243}.
$$
Hence
$$
 \ln H<4k^2(k+1)\ln2+\ln\frac{81(4k+17)}{13},\qquad
 C>\exp\bigl((\ln H)^{1/3}/3\bigr)\quad(k\ge19),
$$
and for every $r>0$ the ratio $C/(\ln H)^r$ is unbounded over these
segments. So no bound $C\le F(\ln H)$ with $F$ a polynomial holds on
all distinct segments of all $T_d$.

Since every state is prime to $d$, the phases $z/d$ are a cycle of
$T$ on positive rationals in lowest terms, and $H$ is the largest of
their heights in the sense of
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553]]
(the larger of numerator and denominator). The carry product $e^C$ is
the product of the factors $1+1/(3x)$ over the odd phases $x$, the
same product as for an integer orbit of $T$.

## What it says

For an integer orbit of $T$ the carry on a segment of distinct states
is bounded by a constant:
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds it by (8/3)/(1-2^(-1/40)), which is below 156]],
and
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 turns that bound into a comparison of the inverse coefficient with u/v]].
The count in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150, at most 10 X^(1-eta) distinct states up to X with 10/eta < 200]],
lowers the bound to $200/3$ by partial summation.
These proofs use that the states are distinct integers. This card
shows that no version of that bound holds for rational starts
uniformly in the denominator, even with the height in place of the
size and any power of $\ln H$ allowed. An argument that uses only
distinctness and the height, and so applies to every $T_d$ at once,
cannot bound the carry by a power of $\ln H$. A proof of such a bound
for $T$ must use that the denominator is 1, or fixed.

The same holds for steps that rest on L3924. On a segment of $T_d$ the
last state is $z_L=e^Cz_0\,3^K/2^L$, with $K$ its number of odd
states among $z_0,\dots,z_{L-1}$. For $T$, L3924 replaces $e^C$ by a
fixed number, and
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 uses this to show that the open price L9002 is the linear floor at the constant c_0]].
On the segments here, for every fixed $p$, $e^C$ exceeds $H^p$ once
$k$ is large. So a form of L3924 that holds for all $T_d$ at once
cannot have a factor polynomial in $H$. This does not show that the
equivalences of L15001 fail for rational starts; it removes this proof
of them.

The cycles are built from two cells of eight letters,
$\mathrm{OOOOEEOE}$ and $\mathrm{OOOOEEEO}$. For each $l\le k$ the
second cell is placed at the cells $j\equiv l-1$ modulo $kl$. The
cycle has $J$ cells, but its denominator divides a product of only
$k$ numbers $2^{8kl}-3^{5kl}$, and every phase stays below a linear
function of $k$. The lap carry is $J\ln(256/243)$ with $J\ge2^{k-1}$,
while $\ln H$ grows at most like $k^3$.

On these segments the carry product $e^C=e^{K\ln(256/243)/5}$ also
grows exponentially in the number $K$ of odd steps. Read as even
steps, $C=\ln3\,(E_N-c_0N)$ with $E_N=N-K$ and $c_0=1-\log_32$: the
laps have many more even steps than the critical count.

## What it does not give

- **Nothing against a bound for a fixed $d$.** The family uses a new
  $d$ for each $k$. For each fixed odd $d$ the carry of $T_d$ on
  distinct segments is bounded: the count behind L6000 carries over
  with the addend $d$, as the proof of L13748 already has it, and
  gives $C<40\,d(d+3)$ ([Section 9 of the proof](_proof.md)). By the
  statement, no constant of size polynomial in $\ln d$ can serve for
  every $d$.

- **No power of $H$.** For $k\ge19$ the family gives
  $C>\exp((\ln H)^{1/3}/3)$. On every distinct segment of every
  $T_d$ with largest state $Y$,
  $C\le(d/3)(1+(\ln Y)/2)\le(H/3)(1+(\ln H)/2)$
  ([Section 9 of the proof](_proof.md)). On the family $C<N\le H$,
  and the proof gives only the lower bound $2^{k-1}\ln(256/243)$ for
  $C$ against an upper bound of order $k^3$ for $\ln H$. A bound
  $C\le A_\varepsilon H^\varepsilon$ for every $\varepsilon>0$ is
  neither proved nor refuted.

- **Nothing about integer orbits of $3x+1$.** Every cycle here has
  $d>1$ (Section 9 of the proof for $k\ge5$, the evidence for
  $k\le8$), so it is a cycle of positive rationals that are not
  integers. It says nothing for or against L526 (no nontrivial cycle)
  or L527 and L528 (which together say that no orbit diverges). It
  removes only proofs that rest on a carry bound uniform in the
  denominator.

- **Nothing that separates $3x+1$ from its controls.** For the maps
  with odd branch $(3x-d)/2$, among them the control $3x-1$, each
  factor $1-d/(3z)$ is below 1 on positive states. So their carry is
  at most 0 and needs no upper bound; how far below 0 it can be is not
  considered. The count for a fixed map holds there as well: the sum
  of $1/z$ over a segment of distinct positive states is below 360 for
  every $d$ ([Section 9 of the proof](_proof.md)). So the bound for a
  fixed $d$ uses nothing special to $3x+1$. For $5x+d$ nothing is
  claimed; the counting argument does not apply at multiplier five, as
  the proof of L6000 notes.

## What was on file and what is new

The
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|report on rational controls]]
has the two cells and the superposition of periodic classes, with
moduli $mp_l$ for distinct primes $p_l$ and $m\ge k$, and uses the
cycles against the rational floor above $c_0$: windows with too few
even steps at small height. The same page notes that on every cycle of
positive rationals the quantity $N\ln2-K\ln3$ is positive and below
the sum of $1/x$ over the heads $x$ of its maximal runs of odd terms.
It does not compare that quantity with the height. Its bounds do give
a period that grows like $3^k$ against a log height of order
$k^2p_k$, and on these cycles the carry is a fixed multiple of the
period, so the growth of the carry is a short step from that page.

That the period of a rational cycle can outgrow every power of the
logarithm of its height is on file as a proved claim:
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061 (tier 0) has, for all C and p, a primitive rational cycle with r > C (log_2 Y)^p, where r counts blocks of one kind and Y = 17a+5d, with a/d its least block state in lowest terms]].
It superposes any number of periodic classes of two macros, as here.
The card of L13061 does not mention the carry. By its proof the lap
carry is a fixed multiple of $r$ and all phases are bounded, so the
carry on its laps outgrows every power of $\ln H$ as well
([the page on cited families](cited_families.md) has the argument).
The last sentence of the statement here is therefore a short
consequence of that claim. L13061 states no rate.

For two periodic classes of comparable periods the carry is at least
of order $(\ln H)^2$. In
[[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143 (tier 0), the binary height of the cycles of 3x+q is at most 2a(p+s)+O(1), against 2bps odd steps]],
for coprime $p,s\ge2$ and a fixed base word with $b$ odd steps and $a$
divisions. The lap carry is $2ps\ln(2^a/3^b)$ by (0.1) of the proof,
which is at least a constant times $(p+s)^2$ while the ratio of $p$ to
$s$ stays bounded in both directions. For the cycles of
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725, whose primitive words have small reduced denominators]],
the [page on cited families](cited_families.md) makes the constant
explicit. With $m$ for the parameter $n$ of that card, the carry is
$2m(m+1)\ln(32/27)$ while $\ln H<7(2m+1)$, so $C>(\ln H)^2/700$.
Neither card mentions the carry.

For a fixed denominator, Step 1 of the proof of clause (a) of
[[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748 (tier 0) has the count of small states and the finite sum of reciprocals on an orbit over a fixed odd q that repeats no state]],
with a constant that depends on $q$ and is not computed. The bound
$40\,d(d+3)$ of Section 9 is that count written out, and nothing in
it is claimed as new. For $d=1$ and either sign, the proof of
[[theory/g0_cycles/L13881_concentration_of_inverse_branch_weights/_index|L13881 (tier 0) bounds the sum of reciprocals on every distinct segment of 3x+1 and of 3x-1]]
by an absolute constant that is not computed. The value 360 for the
maps with $-d$ is the same kind of count written out for every $d$,
and it is not claimed as new either. For divergent orbits over a
fixed odd denominator whose runs of odd terms have bounded length,
clause (b1) of
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (tier 0) has the finite sum of reciprocals over the odd terms]].

L6000, L3924, L14150, and the bounds of the carry product $e^C$ by a
power of the length or of the number of odd states in
[[theory/g2_divergence/L4702_distinct_orbit_good_windows/_index|L4702]],
[[theory/spine_potential/L13350_distinct_prefix_carry_bound/_index|L13350]]
and
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]]
concern integer orbits of $T$ only.

New here: the reading of superposition cycles as segments of distinct
states whose carry outgrows every power of $\ln H$; the moduli $kl$
for $l\le k$, which with the binomial bound on
$\operatorname{lcm}(1,\dots,k)$ make every constant explicit and
elementary; and the explicit rate $C>\exp((\ln H)^{1/3}/3)$ for
$k\ge19$. The construction itself is credited to the report and to
L13061.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, `wiki/theory`, `wiki/research` and the library cards
were searched with `git grep`, without regard to case, for "lap
carry", "lap carries", "carry exponent", "carry bound", "superposition
cycle", "superpos", "uniform in the denominator", "uniformly in d",
"uniformly in q", "fixed denominator", "fixed-denominator", "power of
the height", "logarithm of the height", "log height", "logarithmic
height", "small height", "bounded by no power", "2^N/3^K", "distinct
segment", "reciprocal summability", and by regular expressions for
$3x+d$ or $3x+q$ beside a reciprocal sum, a carry or a height, and for
a period beside a power of a logarithm. The matching lines were
filtered for rational cycles, a fixed denominator, a height or a
reciprocal sum, and the pages so found were read there. L13061 was
found under "superpos" and "logarithmic height", L13748 under
"fixed-denominator". Among the rest were the bounds for integer orbits
named above, the product identity for $2^N/3^K$ on cycles, exponents
and digit carries that other pages call carries, and unrelated uses of
the words. No page found states how large the carry of a segment can
be against its height when the denominator varies. No literature
search was made.

## Standing

Proved at tier 0. The card's author derived the whole argument on the
[proof page](_proof.md), starting from the construction in the report
on rational controls, which has no tier; the choice of moduli, every
bound and the carry reading are derived there. No review under
`docs/verification.md` is filed.

**Dependency roles.** The statement and its proof use no other claim,
so `depends_on` is empty. The remark on a fixed $d$ in Section 9 of the
proof repeats the count of L6000 and L13748 in full. L13553 supplies
the definition of the height, which the statement restates. The
[page on cited families](cited_families.md) is not part of the proof.
It serves only the comparison above, and it uses clauses of two claims
at tier 0. From L13061 it uses the bound $r>C(\log_2Y)^p$ on primitive
cycles and, from the proof there, the counts of the two macros and the
interval for the block states. From L725, under its hypothesis
$n\ge8$, it uses that the word is primitive, that $\Delta>0$ and that
$\log_2q_w<10(2n+1)-\log_2295$. L1143, L3924, L4702, L326, L13350,
L13753, L13881, L14150 and L15001 are cited for comparison only.

## How to verify

Read the [proof](_proof.md). Check the cell maps of Section 1, the
denominator bound of Section 4 and the primitivity argument of
Section 6. Then, from the repository root, run

```sh
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence/main.py
```

It takes a few seconds, builds the cycles for $k\le8$ exactly and
checks the certificates behind the constants; the
[[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence/_index|evidence page]]
says what it covers. The bound for every $k\ge19$ rests on the proof.

## Roadmap

No gap remains in the stated result. One question stays open: whether
$C$ can reach a power of $H$ on distinct segments of the maps $T_d$,
between $\exp((\ln H)^{1/3}/3)$, which this family exceeds for
$k\ge19$, and the upper bound $(H/3)(1+(\ln H)/2)$.
