---
name: theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip
desc: |
  For every nontrivial cycle the strip measure Omega of L11688 and the
  width of L9680 both exceed log2(X/z), where X is the greatest odd
  element and z the least element, so by L2439 both exceed
  log2(12/5) > 5/4. No nontrivial cycle meets the strip hypotheses of
  L11689 or L9680, whose conclusions hold vacuously for such cycles. This
  is an obstruction for narrow-strip routes; it strengthens no claim.
tags: []
sources: []
id: L14642
statement: |
  Use the shortcut map T(x) = x/2 for even x and T(x) = (3x + 1)/2 for
  odd x on the positive integers, and put theta = log_2 3. Take a cycle
  of T other than {1, 2} with K odd elements, list them in orbit order
  as x_0, ..., x_(K-1) from any one of them, and let a_i >= 1 be the
  number of T-steps from x_i to the next odd element. Put
  P_i = a_0 + ... + a_(i-1), A = P_K, h_i = i theta - P_i,
  eta = A - K theta, Delta = max h_i - min h_i over 0 <= i < K and
  Omega = Delta + eta, as in L11688. Let z and X be the least and the
  greatest odd elements. When x_0 = z, let W = max h_j - min h_j over
  0 <= j <= K, the width of L9680. Then:
  (a) log_2(X/z) < Omega for every choice of x_0;
  (b) log_2(X/z) < W;
  (c) consequently, by L2439, Omega > log_2(12/5) > 5/4 and
  W > log_2(12/5) > 5/4. No such cycle satisfies Omega < 11/10, the
  strip hypothesis of L11689, or W <= 5/4, the strip hypothesis of
  L9680, so the conclusions of both claims hold vacuously for these
  cycles.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L2439
  - L9680
  - L11688
  - L11689
created: 2026-12-24T10:01:13Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/_proof|_proof]]: log2 x_i = log2 x_0 + h_i + sigma_i with sigma_i rising from 0 to below
eta, so the log of any ratio of two odd elements is below Delta + eta,
and the cut at the minimum gives the same for the width. L2439 then
puts both above log2(12/5).

[[theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/evidence/_index|evidence/]]: Exact tests of log2(X/z) < Omega and log2(X/z) < W on integer cycles
of 3x + q and rational cycles of 3x + 1, the constant log2(12/5) > 5/4,
and controls for 3x - 1 and for a rational cycle in a narrow strip.

***

**No nontrivial cycle lies in a strip as narrow as L11689 or L9680
assume: the strip measure of every such cycle exceeds the logarithm of
its spread, which exceeds log2(12/5).**

## Statement

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, and put
$\theta=\log_2 3$. Take a cycle of $T$ other than $\{1,2\}$ with $K$
odd elements $x_0,\dots,x_{K-1}$ in orbit order, starting anywhere, and
let $a_i\ge1$ be the number of $T$-steps from $x_i$ to the next odd
element. Put $P_i=a_0+\dots+a_{i-1}$, $A=P_K$, $h_i=i\theta-P_i$,
$\eta=A-K\theta$,
$$
 \Delta=\max_{0\le i<K}h_i-\min_{0\le i<K}h_i,\qquad \Omega=\Delta+\eta,
$$
as in
[[theory/g0_cycles/L11688_seam_paid_window_separation/_index|L11688]].
Let $z$ and $X$ be the least and greatest odd elements, and, for the
listing with $x_0=z$, let $W=\max_{0\le j\le K}h_j-\min_{0\le j\le K}h_j$
be the width of
[[theory/models_computation/L9680_narrow_strip_eventual_cycle_bound/_index|L9680]].
Then

- (a) $\log_2(X/z)<\Omega$ for every starting element;
- (b) $\log_2(X/z)<W$;
- (c) by [[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|L2439]],
  $\Omega>\log_2(12/5)>5/4$ and $W>\log_2(12/5)>5/4$.

So no such cycle satisfies $\Omega<11/10$, the strip hypothesis of
[[theory/g0_cycles/L11689_conditional_narrow_strip_tail/_index|L11689]],
or $W\le5/4$, the strip hypothesis of L9680. The conclusions of both
claims hold vacuously for these cycles.

## What it says

The strip measures count how far the walk $h_i$ strays from a line of
slope $\theta$, plus the margin $\eta$. The element $x_i$ differs from
$x_0\,2^{h_i}$ by a factor that grows from 1 to $2^\eta$ along the
listing, so the spread $X/z$ of the cycle can be no larger than the
strip allows. Since every nontrivial cycle has spread above $12/5$, the
strip of every such cycle is wider than $\log_2(12/5)$, which is above
$5/4$.

The result is a precise obstruction. A route that bounds cycles in a
narrow strip must work at $\Omega>\log_2(12/5)$ unconditionally, and at
$\Omega>\log_2(5/2)$ through the spread bound of
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (a)]].

## What it does not give

It strengthens no claim and removes no hypothesis. L11689 and L9680
remain true, but they say nothing about any
nontrivial cycle. Clauses (a) and (b)
hold for every positive cycle of $3x+q$ with $q>0$, rational ones
included, but clause (c) needs integrality: a rational cycle of $3x+1$
with denominator 13 has $\Omega<11/10$. For $3x-1$ the cycles
through 5 and 17 have $\Omega<\log_2(X/z)$, contradicting the
analogue of (a). Both still satisfy (b).

## What was on file and what is new

L11688 defines $\Omega$, and its proof bounds every ratio of two
elements by $2^\Delta e^\Lambda=2^\Omega$, with $\Lambda=\eta\ln2$;
its statement records the consequence for the largest element.
[[theory/g0_cycles/L11687_two_sided_integer_anchor_bound/_index|L11687]]
gives the height estimate behind it. L2439 gives $5X>12z$. L9680 and
L11689 assume $W\le5/4$ and $\Omega<11/10$. The
[[research/consequences_of_joined_claims|section on the logarithmic hypothesis of a page of consequences]]
derives that hypothesis of L11689 from L13505 (b), so that
$\Omega\ge11/10$ for every nontrivial cycle with $K\ge2^{7672}$.
Clause (c) contains that conclusion: it needs neither the logarithmic
bound nor a bound on $K$, and its floor is larger. Stronger spread
bounds are on file:
[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713 (d2)]]
gives spread above 2.68179 for every nontrivial integer cycle, and
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714 (c1)]]
above 3.83525 for $2\le K\le2^{16777216}$. With either, the same
argument moves the obstruction to a larger floor.

What is new is the combination: the ratio bound applied to the greatest
and least elements, the matching bound for the width of L9680, and the
conclusion that both strip hypotheses are empty at every odd count.
Clause (a) is the ratio bound of the proof of L11688, stated here as a
clause.

**The search behind "new".** Run on 2026-12-24 over the ledger, the
research pages, the theory pages and the library, by fixed strings:
`Omega<11/10`, `Omega < 11/10`, `Omega<1.1`, `log2(12/5)`,
`log_2(12/5)`, `narrow strip`, `narrow-strip`, `log2(X/z)` and `strip
measure`, and by every page that names L11689 or L9680. The strings on
$\Omega$ lead to L11689 and to the source-selection sketch;
`log2(12/5)` and `log_2(12/5)` occur only in other contexts, on the
pages of L13503, L8711 and L8714 and the research pages on moving-scale
hubs; the strip strings lead to the research pages that use L11689 or
L9680 as routes, which are linked to this card, to the page of
consequences above, and to pages on strips of other walks. No other row
or page compares a strip hypothesis with the spread of a cycle. No
search of the literature was run. This comparison makes no priority
claim.

## Standing

Author-recorded, tier 0. No independent verification record is filed.
The statement and its argument come from a working text written in a
session of Claude Fable 5.2. A second reader, a separate fresh-context
session of Claude Opus charged to refute the text, checked the step,
recast the result as an obstruction rather than a strengthening, and
noted that it follows from claims on file; the statement here follows
that reading. The card's author, a separate session of Claude Opus that
took no part in the working text or its check, derived the
[proof](_proof.md) and wrote the evidence program. A further separate
fresh-context session of Claude Opus rederived each step of the card's
proof and ran its evidence before the card was filed; that reading is
not a review under the verification rules and confers no tier. The
sessions of Claude Opus ran versions 5.5 and 5.6. Every
reader is a language model in its own context, and none is a human
reader. The readers are a different model from the writer of the
working text; the card's author and the readers are one model family,
in separate contexts.

The proof of L2439 was not derived for this card; clause (c) uses it as
stated.

**Dependency roles.**
[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|L2439 gives 5X > 12z]],
used in clause (c). It is tier 0 and rests on the tier 0 claims L2920
and L2921.
[[theory/g0_cycles/L11688_seam_paid_window_separation/_index|L11688 defines Omega]];
the ratio bound of its proof is rederived here, so only the definition
is used.
[[theory/g0_cycles/L11689_conditional_narrow_strip_tail/_index|L11689 states the hypothesis Omega < 11/10]]
and
[[theory/models_computation/L9680_narrow_strip_eventual_cycle_bound/_index|L9680 states the width hypothesis W <= 5/4]]
that clause (c) shows are never met; their conclusions are not used.
All four are tier 0. No published theorem is used.

## How to verify

Check the identity $\log_2x_i=\log_2x_0+h_i+\sigma_i$ and the range of
$\sigma_i$ in the proof, then the two comparisons. The
[[theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/evidence/_index|exact checks]]
test both inequalities on hundreds of integer cycles of $3x+q$ and on
thousands of rational cycles, and run the controls for $3x-1$ and for a
rational cycle.

## Roadmap

The statement is complete. A narrow-strip route needs a new mechanism
that works for strips wider than $\log_2(12/5)$; in the corpus the
strongest floor is the spread bound of L13714 (c1) where it applies.
