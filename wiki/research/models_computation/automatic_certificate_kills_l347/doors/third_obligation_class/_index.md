---
name: research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class
desc: |
  Closed door: the obligations an impossibility proof uniform in the
  threshold needs. They are neither threshold-straddling (a
  16-state machine satisfies the whole instrumented family; verdicts
  encode one structural bit) nor shared-suffix fooling (empty where
  enumerated at high thresholds). The forced orbit pairs of L15203,
  sharing high digits at two positions, supply them, and L15204
  excludes P1 certificates of any size. Carries the corrected
  scoping of the refuted 16-state saturation claim.
tags: []
sources: []
status: complete
created: 2026-07-23T21:23:11Z
updated: 2026-12-24T23:38:08Z
---

# research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class

[[research/models_computation/automatic_certificate_kills_l347/doors/_index|..]]

***

**Status: complete.** The obligation class that a uniform-in-threshold
impossibility proof needs is exhibited by
[[theory/models_computation/L15204_no_p1_certificate_of_any_size/_index|L15204]]
(tier 0): for all N and N0 some set of at most N(N+3)/2 forced
verdicts at N0 is met in full by no complete automaton with at most N
states. So no P1 certificate exists with any number of states at any
threshold.

**The obligations.** They come from a chain y_0 < y_1 < ... of integers
prime to 3 with y_0 >= N0, built in Sections 3 and 4 of the
[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_proof|proof of L15203]]
(tier 0). Each y_l climbs to 2^j y_{l-1} for some j and has at most j
binary digits. Write |y| for the number of binary digits of y. The orbit
of 2^|y_i| y_{l-1} reaches y_i for i < l, and the orbit of y_l passes
through 2^|y_l| y_{l-1}. The verdicts are NEG for the first kind of
pair and POS for the second. If y_i and y_l lead to the same state after
their digits, i < l, these two verdicts contradict each other, because
the high digits of y_{l-1} follow in both. They stand above low blocks
of different lengths, so the pairs belong to neither web below.

**Both known enemy webs collapse as wall material at high
thresholds.**

1. *The threshold-straddling family web is 16-state satisfiable.* An
   explicit machine — state = (verdict bit, saturating 0-run counter
   0..7); letter 0 increments the counter; a nonzero letter after a
   full counter sets the verdict by its x-bit (letter 1 accepts,
   letters 2 and 3 reject) and resets — satisfies all 5174 family
   obligations of this claim at every large threshold, is
   padding-stable, and avoids EQ. The reason is structural: every POS
   obligation's top block begins with letter 1 and every NEG's with
   letter 2 (the descendant's top block starts strictly lower than
   the ancestor's, and 3^{a_j} is odd), so the family's verdicts
   encode ONLY the depth difference j - i >= 1 — one structural bit.
   Maximum internal (0,0)-runs are 6 inside u and 5 inside v, so a
   width-8 saturating counter reads the straddling run unambiguously.
2. *The shared-suffix fooling web is empty where enumerated at high thresholds*
   — see the
   [[research/models_computation/automatic_certificate_kills_l347/doors/register_avoidance/_index|register_avoidance]]
   door.

**Corrected scoping (a refuted saturation claim, kept as a
warning).** The bare reading "the straddling web saturates at <= 16
states" is FALSE beyond the instrument that produced it. The
saturation holds for the family AS INSTRUMENTED — depth 25, offsets
up to 79. Extending the same instrument to depth <= 63 produces 3,985
POS obligations the 16-state machine REJECTS: deep-shell chains with
pure 3^a top patterns whose anchor zero-run falls below the counter
budget (descendant shells with j + L inside (m-7, m]); at m = 100,
wider offsets regenerate the failing shell. The one-bit reading of
the family is a truncation artifact; the honest statement is the
bracket N* in [5, 16] for the depth-25 family, nothing more.

**Where the machine really fails.** The 16-state machine fails the
EXACT certificate checks, not the family: seed (a) already fails on
plain halving pairs whose tops carry the pattern 11... (witness at
threshold 2^64: the pair (y/2, y) with y about 1.502 x 2^64 puts
letter 2 after the long zero run), and (b) fails similarly. General
descent pairs have ARBITRARY tops; the forced-word instruments
sample only the threshold-straddling shell. The single-step seed —
one regular inclusion — is what any candidate must also swallow.

**Inductivity chains are not needed.** These are (b)-closure
obligations whose antecedents are themselves conditional — word
implications acc(x, T(z)) -> acc(x, z) rather than unconditional
verdicts. Empirically the hardness of the N >= 5 instances lives in
these implication webs (the near-boundary instances with 100-300
active obligations where solvers stall, models existing but hard to
find). The verdicts above are unconditional.

**The sign plays no role.** By
[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_index|L15203]]
pairs of the same two kinds exist for 3x-1 and 5x+1, and L15204 excludes
certificates for these maps too, in every base 2^m. The gate of
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]] refutes
termination proofs that survive a change of sign. An argument that
excludes certificates proves no termination, so the gate does not
apply to it.
