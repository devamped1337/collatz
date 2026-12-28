---
name: theory/g0_cycles/L15530_three_halvings_between_odd_sites
desc: |
  On positive integer cycles with minimum at most K^(3+o(1)),
  limiting upper odd spread four forces the frequency of three
  halvings strictly between 0.0082 and 0.174 even on intervals
  of K^0.999999 odd dates. The bounds extend through spread
  4.77. They leave intermediate frequencies possible.
tags: []
sources:
- Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), Subspace Theorem on p. 741
id: L15530
statement: |
  Assume the finite-place rational Subspace Theorem. On positive
  odd integer cycles 2^(e_i) x_(i+1)=3x_i+1 take least period K
  tending to infinity, M=min x_i <= K^(3+o(1)), S=max x_i/M,
  t=log_3 M. For consecutive odd dates I, allowing repeated laps,
  let p(I) be the frequency of e_i=3. For each row (S0,low,high)
  below assume limsup S<=S0. Use chi=.000001 for low and
  chi=.0001 for high. The rows are
  (4,.0082,.174), (4.05,.0064,.1785), (4.1,.0064,.1804),
  (4.2,.00485,.1865), (4.3,.00353,.1925), (4.4,.00242,.1984),
  (4.5,.00148,.2042), (4.6,.00082,.2085), (4.7,.00026,.2127),
  (4.73,.00012,.2147), (4.74,.000074,.2147), (4.75,.000047,.2147),
  (4.76,.00002,.2156), (4.768,.000002,.2156), (4.77,.0000001,.2157).
  Additional (S0,low,chi) are (4.1,.0054,.0001), (4.3,.0024,.0001),
  (4.1,0,.049), (4.3,0,.0255). For each endpoint some eps>0
  gives eventually fewer than K^(1-chi-eps) starts per lap
  admitting a window I of any integer length from ceil(3t/2)
  to ceil(2t) with p(I)<=low+eps or, for an upper endpoint,
  p(I)>=high-eps. On all intervals of length at least K^(1-chi)
  the liminf of the infimum exceeds low or the limsup of the
  supremum is below high, respectively. Without a spread
  assumption, p(lap) tending to zero implies liminf S>4.77.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L15528, L15529]
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15530_three_halvings_between_odd_sites

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15530_three_halvings_between_odd_sites/_proof|_proof]]: A frequent exceptional window gives a large set of words.
Project their signed carry differences onto a fixed number
of pieces. Two bounds on the entropy of a pair give a
differential inequality for the mean projection entropy.

[[theory/g0_cycles/L15530_three_halvings_between_odd_sites/evidence/_index|evidence/]]: Rational checks of both growth rates and the entropy
inequalities for each frequency endpoint. Direct counts
of short words test the signed residue transfer.

[[theory/g0_cycles/L15530_three_halvings_between_odd_sites/transfer|transfer]]: Count one word and four words with a signed carry condition.
A translated inner product bounds the residues omitted at
each step. Short products give certified growth rates.

***

**Under the minimum bound, if the odd spread has upper
limit at most four, then eventually three halvings occur
on more than $0.82\%$ and fewer than $17.4\%$ of the odd
departures in every sufficiently long interval.**

## Statement

Assume the finite-place rational Subspace Theorem. Take a
sequence of cycles of the odd Syracuse map on positive odd
integers,
$$
        e_i=v_2(3x_i+1),\qquad 2^{e_i}x_{i+1}=3x_i+1 .
$$
Let their least periods $K$ tend to infinity and put
$$
     M=\min_i x_i,\qquad S=\frac{\max_i x_i}{M},\qquad
     t=\log_3 M .
$$
Assume **$M\le K^{3+o(1)}$**, meaning $\limsup\log_K M\le3$.
For an interval $I$ of consecutive odd dates, allowing
wraps and repeated laps, let
$$
             p(I)=\frac{\#\{i\in I:e_i=3\}}{|I|}.
$$

Use any row with $\limsup S\le S_0$. For each lower endpoint
$p_-$ take $\chi=0.000001$. For each upper endpoint $p_+$
take $\chi=0.0001$. Then
$$
 \begin{aligned}
 \liminf\ \inf_{|I|\ge K^{1-\chi}}p(I)&>p_- &&\text{for the lower endpoint},\\
 \limsup\ \sup_{|I|\ge K^{1-\chi}}p(I)&<p_+ &&\text{for the upper endpoint}.
 \end{aligned}                                                     \tag{1}
$$

| $S_0$ | $p_-$ | $p_+$ |
| ---: | ---: | ---: |
| 4 | .0082 | .174 |
| 4.05 | .0064 | .1785 |
| 4.1 | .0064 | .1804 |
| 4.2 | .00485 | .1865 |
| 4.3 | .00353 | .1925 |
| 4.4 | .00242 | .1984 |
| 4.5 | .00148 | .2042 |
| 4.6 | .00082 | .2085 |
| 4.7 | .00026 | .2127 |
| 4.73 | .00012 | .2147 |
| 4.74 | .000074 | .2147 |
| 4.75 | .000047 | .2147 |
| 4.76 | .00002 | .2156 |
| 4.768 | .000002 | .2156 |
| 4.77 | .0000001 | .2157 |

The following lower endpoints also satisfy (1) with their
own values of $\chi$.

| $S_0$ | $p_-$ | $\chi$ |
| ---: | ---: | ---: |
| 4.1 | .0054 | .0001 |
| 4.3 | .0024 | .0001 |
| 4.1 | 0 | .049 |
| 4.3 | 0 | .0255 |

For each endpoint there is an $\epsilon>0$ such that
eventually fewer than $K^{1-\chi-\epsilon}$ starts per
lap admit **any** window $I$ starting there with
$\lceil3t/2\rceil\le |I|\le\lceil2t\rceil$ and
$$
 \begin{aligned}
 p(I)&\le p_-+\epsilon &&\text{for a lower endpoint},\\
 p(I)&\ge p_+-\epsilon &&\text{for an upper endpoint}.
 \end{aligned}
$$
Each direction is a separate assertion.

Without an upper bound on $S$, if the whole-lap frequency
tends to zero then $\liminf S>4.77$. This includes cycles
using only exponents one and two.

## What it says

At $\limsup S\le4$ both bounds hold on all intervals of
length at least $K^{0.999999}$, including a whole lap.
Even at $\limsup S\le4.1$, every interval of
$\lceil K^{0.951}\rceil$ odd dates eventually contains a
three. The zero threshold in the second table actually gives
a positive lower limit for the smallest frequency there.
There is no assumption about how the threes are spaced.

## What it does not give

The minimum bound is a hypothesis. To see its strength,
write $A=\sum_{i=0}^{K-1}e_i$. The cycle identity gives
$$
 0<A\ln2-K\ln3
    =\sum_i\ln(1+1/(3x_i))\le K/(3M).
$$
Thus $A\asymp K$. A lower bound $\gg_\epsilon K^{-2-\epsilon}$
for every fixed $\epsilon>0$ would suffice. Using just
exponent $2.0001$ in this comparison gives only
$M\ll K^{3.0001}$. The [proof](_proof.md) gives no numerical
first period, does not exclude intermediate frequencies,
and makes no assertion about escape.

## What was on file and what is new

[[theory/g0_cycles/L2643_bounded_lift_rank_rotation/_index|L2643]]
gives the rank rotation below spread eight.
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542]]
bounds counts of long gaps from crossings. Each such
crossing would force spread above nine in this range.
[[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_index|L13716(a2)]]
counts periodic sites with a binary reverse window at
spread at most four.
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(d)]]
gives larger spread bounds for binary cycles on specified
finite period ranges. Here the period tends to infinity,
the minimum has an upper growth bound, and the estimates
control both tails of the frequency on one cycle.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, library, and pending changes were searched
for odd spread, halving exponent, three halvings, $e_i=3$,
$r_3/K$, $v_2(3x+1)=3$, gaps one or two, binary cycles,
and $K^{0.999999}$. I found no matching two-sided interval
bounds. No outside literature search was made.

## Standing

Author-recorded at tier 0. Astra writers developed a
two-list estimate for shorter windows and a weighted
residue count with an entropy argument for windows of
length $\lceil2t\rceil$. A separate Astra reader,
independent of those writers and the card author, read
both source arguments, checked the projection and
multiplicity inputs, and repeated the numerical tests.
The Astra card author derived the argument here, applied
the entropy estimate to a variable number of pieces to
cover both window ranges, and recomputed the thresholds,
including the larger savings for the upper bounds and
the additional rows. No independent verification record
is filed.

**Dependency roles.**
[[theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/_index|L15529]]
at tier 0 supplies the rank normalization, projection of
integer carry differences, and grouping of fibers.
[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|L15528]]
at tier 0 bounds the multiplicity of a nonzero terminal
difference at minimum exponent $\beta>2$ with $\delta=3-\beta$.
For fixed-dimensional separation L15529 uses
[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712, proof Lemma 2]],
in turn using the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two, and three. The library records **claims
checked**. The author read the result page and the separation
argument and takes that classical theorem as given.

For context, the lower bound with every $\epsilon>0$ is
the specialization of
[[../library/chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5|Chudnovsky, Corollary 11.5]]
to the multiplicatively independent rationals two and three.
The author read the result page. The library records claims
checked for this preprint. Its proof and reported formalization
remain unchecked here. The frequency bounds use the explicit
hypothesis on $M$ directly.

## How to verify

Check the backward residue requests and the orientation
of the product comparison in the [transfer](transfer.md).
In the [proof](_proof.md) check the fixed guards in Section 2,
the conditional copy in Section 4, and the sign of the
integrating factor in Section 5. Run the
[finite checks](evidence/_index.md) for all phase cells
and both strict tests.

## Roadmap

To exclude the remaining frequencies at spread four by the
same argument would require stronger estimates on the
number or multiplicity of possible words. Removing the
height hypothesis would also require a bound on the
minimum or an argument allowing larger minima.
