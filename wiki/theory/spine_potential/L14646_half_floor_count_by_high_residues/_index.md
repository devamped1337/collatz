---
name: theory/spine_potential/L14646_half_floor_count_by_high_residues
desc: |
  Under the finite-place rational Subspace Theorem, the odd starts
  of H bits whose first 16H odd terms stay above half their bit
  length number at most C H^3 2^(0.9628 H). The local count is the
  high residue estimate of L14538 at a horizon chosen for each
  height. The constant is not effective, and this join cannot
  reach the exponent 0.9624556.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L14646
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  T is the shortcut map on the positive integers: T(x) = x/2 for
  even x and (3x + 1)/2 for odd x. For odd x >= 1, y_0 = x, y_1,
  ... are the odd terms of its orbit in order, with repeats. N(H)
  is the number of odd x with 2^(H-1) <= x < 2^H and
  y_i >= 2^(floor(H/2)) for every 0 <= i < 16 H. There is a
  constant C, not effective, with
  N(H) <= C H^3 2^((2407/2500) H) for every integer H >= 1, and
  2407/2500 = 0.9628.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13528, L14538]
created: 2026-12-24T09:52:30Z
updated: 2026-12-25T05:24:58Z
---

# theory/spine_potential/L14646_half_floor_count_by_high_residues

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L14646_half_floor_count_by_high_residues/_proof|_proof]]: Bound the integers up to 2^m with many odd letters by the mass
of one cell of high bits. Test each new minimum of an orbit at
a horizon and a threshold that depend on its height, find a
first failure within 28 tests, and count the starts behind it.

[[theory/spine_potential/L14646_half_floor_count_by_high_residues/evidence/_index|evidence/]]: The table of the clock, with 10,000 cells, and its check with
outward rounding: the saving in every cell, the contraction, at
most 28 heads and fewer than 15.6101 H odd terms. The number nu
is enclosed, and two finite steps are tested on small starts.
The bound of the claim is asymptotic and is not tested.

***

**Few starts keep their first $16H$ odd terms above half of their
bit length $H$: the exponent of the count is at most $0.9628$.**

## Statement

$T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. For an
odd $x\ge1$ let $y_0=x,y_1,\ldots$ be the odd terms of its orbit in
order, with repeats. An odd start of $H$ bits is an odd $x$ with
$2^{H-1}\le x<2^H$, and
$$
 N(H)=\#\{x\text{ odd of }H\text{ bits}:\
   y_i\ge2^{\lfloor H/2\rfloor}\text{ for every }0\le i<16H\}.
$$
Assume the finite-place rational Subspace Theorem at the places
$\infty,2,3$.

**Claim.** There is a constant $C$, not effective, with
$$
 N(H)\le C\,H^3\,2^{(2407/2500)H}\qquad\text{for every }H\ge1,
 \qquad \tfrac{2407}{2500}=0.9628 .
$$

## What it says

The starts counted are those that stay above the *half floor*
$2^{\lfloor H/2\rfloor}$ for 16 odd terms per bit. Such a start has
a term, a new minimum of its orbit, whose parity word has too many
odd letters for its height. Those terms are rare, and few starts
lie behind one of them.

The local count of the rare terms is new to this argument. For a
term of $h$ bits it reads the first $\lfloor h/(1-b)\rfloor$
parities, with $b$ near $1/3$, so about $1.5h$ letters. Clause (2)
of L14538 bounds the mass of the words that belong to the integers
up to $2^h$. The ratio $b$ and the threshold for the odd letters
are chosen for each value of $h/H$ from a table of 10,000 cells.

## What it does not give

* **No start is excluded.** The claim is a count.
* **No effective constant.** The threshold comes from L14538.
* **Nothing for L527 or for a slope above $16/7$.** An exponent below
  $1/2$ is enough for both, by
  [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0)]].
  Clause (b) of L13529 asks for one below $21/64$.
* **This join cannot reach $1-\nu/2$.** Here $\nu$ is the number of
  L14538 (3), and $0.962455655<1-\nu/2<0.96245566$. A term just
  above half the bits saves less than $\nu$ per bit, so less than
  $\nu H/2$ bits in all, whatever the table. Section 4 of the
  [proof](_proof.md) shows this. A finer table can lower the
  exponent by less than $0.00035$.
* **The power saving for descent in L13886 does not replace the
  local count.** At the height $x^{1/2}$ its exponent is $0.9534$,
  and $0.9531555$ with L14098. It needs a horizon of $A\log_2 x$
  steps with $A$ not effective, and here the starts are followed
  for $16H$ odd terms only. [[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]] also gives the exponent
  $0.9531555$, for the starts whose whole orbit stays at or above
  $2^{\lfloor H/2\rfloor}$. These are among the starts counted by
  $N(H)$, so it does not bound $N(H)$.

## What was on file and what is new

[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 has the exponent `0.96446` for the same count]].
The exponents before it are those of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
($0.9654$) and
[[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532]]
($0.96928$). The scheme of heads and cells is that of L13533 and
L13537. It is written out again on the proof page because here the
horizon changes from cell to cell. Clause (b) of
[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708]]
has the exponent $0.958748$ for this count under a local head bound
that is not proved.

New here is the use of L14538 (2) as the local count, which gains
$0.00166$, and the limit $1-\nu/2$ of the join.

**Beside L15000.** The count $D_{1/2}(H)$ of
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000]]
is at most $N(H)$, so the claim gives $d_{1/2}\le0.9628$, while L15000
bounds $d_{1/2}$ from below by $1/2$ when a slope above $16/7$ fails;
neither statement contains the other.
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001]]
and
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002]]
relate open bounds on the coefficients of single orbits and count no
starts.

**The search behind "new".** On 2026-12-24 the claim ledger
`wiki/lemmas.md`, the pages under `wiki/research/`, `wiki/theory/` and
`wiki/problems/`, the library's cards and the parts of the paper were
searched for the fixed strings `half floor`, `half-floor`,
`floor(H/2)`, `0.96446`, `48223`, `0.9654`, `0.958748`, `0.9628`,
`2407/2500`, `0.9624`, `0.07508`, `d_(1/2)` and `d_{1/2}`, and every
page that cites L14538 was read. Apart from this claim and the pages
that cite it, no page joins L14538 to this count, and no page has an
exponent below $0.96446$ for it without an unproved hypothesis. The
smaller values on file are conditional: that of clause (b) of L13708,
those of its clauses (c) and (d) for restricted classes of paths, and
[[research/g1_tower/mixed_mass_past_bit_length/_index|the value $0.94685$ from a bound for the whole mass at three bit lengths]].
The comparison with the ledger covers the claims through L15093
(2026-12-25). No search of the literature outside the repository was
made.

## Standing

Proved, tier 0: author-recorded. No independent verification record
is filed.

**Where the statement and the argument come from.** The statement and
its argument come from a working text written by Claude Fable 5.2. A
second reader, a separate fresh-context session of Claude Opus charged
to refute that text, checked it. A third reader, also Claude Opus,
reviewed the exponent. The author of this card, a separate session of
Claude Opus that took no part in the working text or its check,
derived the proof on the proof page. A further separate fresh-context
session of Claude Opus derived each step of that proof again and ran
the evidence before the card was filed. Here Claude Opus means
versions 5.5 and 5.6 of that model. The last reading is not a
review under the verification rules and confers no tier.

**Independence.** Every reader named here is a language model in its
own context, and none is a human reader. The readers of the working
text are a different model from its writer. The author of this card
and the reader of its proof belong to one model family and worked in
separate contexts.

**Read once and not derived.** The proof of L14538 (2), with the paper
lemmas that it cites, is not derived for this card. The clause is
stated for a bias from $1/2$ up to $1/\log_2 3$, and it is used here
inside that range: the densities $p_c$ of the table lie between
$0.59258$ and $0.63058$, and $1/\log_2 3=0.6309297\ldots$ That proof
is the first place to look for a gap.

**Dependency roles.**

* [[theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_index|L14538, clause (2), bounds the mass of the words that start in one cell of high bits]].
  It is used by its statement, with $x_0=1$, $K=0$, one free
  interval that is the whole word, and finitely many pairs of a
  bias and a ratio. It is at tier 0. The limit in section 4 also
  uses the number $\nu$ of its clause (3).
* [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528, clause (a), counts the starts behind one odd term at one clock above a floor]].
  It is used by its statement, once. It is at tier 0.
* [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace Theorem]]
  enters through L14538 only. The library holds its statement at
  read status *claims checked*. Its proof is not verified in the
  corpus.

## How to verify

Read the [proof](_proof.md). Check that L14538 (2) is applied with
$\ell=q-m\le bq$, that the weight of a word does not decrease in
its number of ones, and that the height step of Lemma 2.1 works
with a horizon that depends on the cell. Then run the
[[theory/spine_potential/L14646_half_floor_count_by_high_residues/evidence/_index|evidence program]],
which checks the table with outward rounding:

~~~sh
uv run --no-sync python wiki/theory/spine_potential/L14646_half_floor_count_by_high_residues/evidence/main.py
~~~

## Roadmap

An independent review of L14538 (2) at a bias between $0.5925$ and
$0.6306$, with every letter free and $b$ just above $47/142$, would
support the whole gain here. To pass $1-\nu/2$ the local count must
improve at terms of about $H/2$ bits, or a start must be charged at
more than one term. The count works towards
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
which L15000 derives from any exponent below $1/2$; $0.9628$ is not
close to that. The open statement that no start has a long core above
the half floor is
[[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530]].
