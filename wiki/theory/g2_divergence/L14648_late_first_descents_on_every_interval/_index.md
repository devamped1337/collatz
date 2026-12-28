---
name: theory/g2_divergence/L14648_late_first_descents_on_every_interval
desc: |
  On every set of 2^h consecutive integers, at most
  2^(0.92183557 h) starts first fall below themselves after more
  than (44/25) h steps, for every large h. A late first descent
  forces a high count of odd terms, and the certificate of L13632
  bounds such starts on every interval. The threshold is not
  effective.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L14648
statement: |
  Let T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x on the
  positive integers. Let D(x) be the least j>=1 with T^j(x)<x,
  and D(x)=infinity if there is none. Use the finite-place rational
  Subspace Theorem with the places infinity, 2 and 3, on which
  L13533 (a) rests. There is h_0, not effective, such that for
  every integer h>=h_0 every set of 2^h consecutive positive
  integers has at most 2^(0.92183557 h) members x with
  D(x)>(44/25) h. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13533, L13609, L13632]
created: 2026-12-24T09:58:48Z
updated: 2026-12-25T05:24:58Z
---

# theory/g2_divergence/L14648_late_first_descents_on_every_interval

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14648_late_first_descents_on_every_interval/_proof|_proof]]: A start that does not fall below itself in q steps gains at
least its start in size, so it has many odd terms. L13533 (c)
with L13609 (e) and the certificate of L13632 counts those starts
on every interval of 2^h integers.

[[theory/g2_divergence/L14648_late_first_descents_on_every_interval/evidence/_index|evidence/]]: Exact checks of the constants of the proof and of the step from
a late first descent to a high count of odd terms, on every
start below 2^20. Counts of late starts in small blocks are
printed as observations only.

***

**On every interval of $2^h$ integers, few starts wait more than
$1.76\,h$ steps before they first fall below themselves.**

## Statement

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$ on the
positive integers. Let $D(x)$ be the least $j\ge1$ with $T^jx<x$, and
$D(x)=\infty$ if there is none. Use the finite-place rational
Subspace Theorem with the places $\infty$, $2$ and $3$, on which
L13533 (a) rests.

There is $h_0$, not effective, such that for every integer $h\ge h_0$
and every set $I$ of $2^h$ consecutive positive integers
$$
 \#\{x\in I:\ D(x)>\tfrac{44}{25}h\}\le2^{0.92183557\,h}.
$$

## What it says

A start of $h$ bits has about $2^h$ neighbours. The claim says that
all but a power-saving share of them have fallen below their start
within $1.76\,h$ steps. The saving holds on every interval of $2^h$
integers, not only on $[0,2^h)$, and at the explicit deadline
$\tfrac{44}{25}h$.

The proof has two steps. A start $x$ that stays at or above $x$ for
$q=\lfloor\tfrac{44}{25}h\rfloor$ steps has at least
$\tfrac{15773}{25000}q$ odd terms among its first $q$, once $q$ is
large and $x\ge q$. The certificate of L13632 bounds the number of
such starts on every interval by $2^{\nu h}$ with
$\nu=0.92183556099184$.

## What it does not give

* **No start is excluded.** The bound allows starts with
  $D(x)=\infty$.
* **No explicit size.** The threshold $h_0$ comes from the Subspace
  Theorem and cannot be computed from it.
* **Not the best exponent for starts that never fall.**
  [[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]]
  gives every exponent above $0.90679804$ for those starts on
  translated intervals, so also exponents below the one here. Its
  deadline $\lceil A\log_2V\rceil$ has an unknown constant $A$.
  [[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]] bounds the number of distinct images of any interval of
  $2^h$ consecutive integers after $kh$ steps. The proof of [[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]]
  draws from it the exponent $0.906311$ for a set of starts that
  contains, up to a bounded number, those that stay at or above
  themselves through $kh$ steps. The integer $k$ is not computed
  there, so no bound at the deadline $\tfrac{44}{25}h$ follows from
  either.
* **Nothing at other deadlines.** The exponent is for the deadline
  $\tfrac{44}{25}h$ only. No other deadline is treated.

## What was on file and what is new

The count of the starts with at least $\tfrac{15773}{25000}q$ odd
terms is on file.
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
states it in Step 3 of its proof on $[0,2^h)$ only. The proof of
[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708 (a)(iii)]]
uses it on every set of $2^h$ consecutive integers, for tilted heads.
Clause (3) of
[[theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_index|L14538]]
bounds late first descents on translated intervals at deadlines up to
$\tfrac53m$. Its least exponent there is $0.9249113\ldots$, at a
deadline of about $1.506\,m$. Since $D(x)>\tfrac{44}{25}h$ implies
$D(x)>1.506\,h$, that clause also gives the exponent $0.9249113\ldots$
at the deadline here, and the exponent $0.92183557$ of this claim is
lower. The step from a late descent to many odd terms is on file too,
in the proofs of L14538 (3) and L13708 (a)(ii); Lemma 1 of the
[proof](_proof.md) gives it with explicit constants. New here is the
statement for the first descent at the deadline $\tfrac{44}{25}h$, on
every interval, with the exponent $0.92183557$.

The proof of
[[theory/models_computation/tao_power_rate/L15031_delays_and_smaller_starts/_index|L15031]]
counts the starts of $[2^m,2^{m+1})$ that meet no smaller start
within $\lceil\log_2(2x)\rceil^2$ steps, by the bound for distinct
images of L13799, with every exponent above a number below $0.9083$.
That set is smaller than the set of late first descents, its
deadline is later, and the count is for dyadic blocks only, so
neither count gives the other.

**Beside L15000 to L15002.**
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000]]
concerns a different count, that of odd starts of $h$ bits with a long
core whose terms all keep a fixed fraction of the $h$ bits, and
neither claim gives the other.
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001]]
and
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002]]
relate open bounds on the coefficients of single orbits and count no
starts.
[[research/consequences_of_joined_claims|The comparison of $D(x)$ with the first time the coefficient falls below one]]
holds for coefficient times up to $1538$ and gives no count.

**The search behind "new".** On 2026-12-24 the claim ledger
`wiki/lemmas.md`, the pages under `wiki/research/`, `wiki/theory/` and
`wiki/problems/`, the library's cards and the parts of the paper were
searched for the fixed strings `first descent`, `44/25`, `0.92183`,
`0.9219`, `0.92491`, `15773` and `translated interval`, and for the
patterns `D(x) >` and `stopping time`, and every page that cites
L13632 or L14538 was read. No other page states a bound on late first
descents at this deadline. The comparison with the ledger covers the
claims through L15093 (2026-12-25). No search of the literature outside
the repository was made.

## Standing

Proved, tier 0: author-recorded. No independent verification record
is filed.

**Where the statement and the argument come from.** The statement and
its argument come from a working text written by Claude Fable 5.2. A
second reader, a separate fresh-context session of Claude Opus charged
to refute that text, checked it. The author of this card, a separate
session of Claude Opus that took no part in the working text or its
check, derived the proof on the proof page. A further separate
fresh-context session of Claude Opus derived each step of that proof
again and ran the evidence before the card was filed. Here Claude Opus
means versions 5.5 and 5.6 of that model. The last reading is not a
review under the verification rules and confers no tier.

**Independence.** Every reader named here is a language model in its
own context, and none is a human reader. The readers of the working
text are a different model from its writer. The author of this card
and the reader of its proof belong to one model family and worked in
separate contexts.

**Read once and not derived.** Lemmas 1.1 and 1.2 and the certificate
of Proposition 2.1 in the proof of L13632 are used as that proof
states them, and the program that checks the certificate was not run
again for this card. Clause (c) of L13533 and clause (e) of L13609 are
used by their statements.

**Dependency roles.**

* [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533, clause (c), bounds the starts rich in odd terms on every interval of $2^h$ integers]].
  It is used by its statement, with the menus of L13632. It is at
  tier 0. Its clause (a) rests on the finite-place rational Subspace
  Theorem.
* [[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609, clause (e), adds the base-3 branches to the rate of L13533 (c)]].
  It is used by its statement. It is at tier 0.
* [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632 supplies the finite block lengths and the certified rate]].
  It is used through its proof: Lemmas 1.1 and 1.2 and the
  certificate of Proposition 2.1, which bounds the rate by
  $\overline R=0.523769205109$ at the horizon $\tfrac{44}{25}$. Its
  clauses are not used. It is at tier 0. Lemmas 1.1 and 1.2 rest on
  [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]]
  and
  [[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631]],
  both at tier 0.
* [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace Theorem]]
  enters through L13533 (a). The library holds its statement at read
  status *claims checked*. Its proof is not verified in the corpus.

## How to verify

Read the [proof](_proof.md). Check the bound on the product of the
factors $1+1/(3u)$, the rational enclosures of $\log_32$ and
$\log_3(7/5)$, and that L13533 (c) is stated for every set of $2^h$
consecutive integers. Then run the
[[theory/g2_divergence/L14648_late_first_descents_on_every_interval/evidence/_index|evidence program]]:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14648_late_first_descents_on_every_interval/evidence/main.py
~~~

## Roadmap

A smaller certified rate in L13632 at the same horizon lowers the
exponent by the same proof. A certificate at a longer horizon would
give a bound at a later deadline. An explicit threshold would follow
from an effective form of L13533 (c) with these menus.
