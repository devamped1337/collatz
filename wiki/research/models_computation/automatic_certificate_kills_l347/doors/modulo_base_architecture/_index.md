---
name: research/models_computation/automatic_certificate_kills_l347/doors/modulo_base_architecture
desc: |
  Walled by L15204. The certificate-direction search for
  U_total = B u U with B = D u D^2 u ... u D^r an exact regular base
  (seed holds by construction) and U a small searched tail. Such a
  union would be a P1 certificate, and none exists with any number of
  states, so the search has no solution. Recorded (no run record
  retained): N = 3 and N = 4 tails UNSAT at threshold 2^16 with r = 1.
tags: []
sources: []
status: walled
created: 2026-07-23T21:23:11Z
updated: 2026-12-24T23:38:08Z
---

# research/models_computation/automatic_certificate_kills_l347/doors/modulo_base_architecture

[[research/models_computation/automatic_certificate_kills_l347/doors/_index|..]]

***

**Walled** (by
[[theory/models_computation/L15204_no_p1_certificate_of_any_size/_index|L15204]],
tier 0, which proves that no P1 certificate exists with any number of
states at any threshold, as part 2 of
[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_index|L15203]],
tier 0, also gives; a union B u U that passes (a), (b) and (c) would be
one).

**The architecture.** Search certificates of the form
U_total = B u U, where B = D u D^2 u ... u D^r is a FIXED,
exactly-computed regular base (D = D_{>=N0} the descent step; powers
by synchronized composition, minimized) and U is an N-state searched
tail. Then (a) holds by construction; (c) is checked exactly for B
once and structurally for U; (b)-counterexamples fold B-membership in
as constants. All constraints on U remain necessary given the
architecture, so UNSAT at tail size N is a theorem: no N-state tail
makes B u U a P1 certificate.

**Soundness upgrade (both directions).** Any P1 certificate U_c
contains D by (a) and hence D^k for every k by (b)-closure
(induction), so U_c contains B — and U := U_c itself witnesses the
modulo-B system. Consequently modulo-B UNSAT at size N kills the
PLAIN N-state certificate class too: the architecture only enlarges
the search side, never weakens the kill side. The B-discharge pattern
on the obligation family of this claim is m-uniform (exactly the
chains with j - i <= r), so Theorem P applies to discharged windows
verbatim.

**Recorded results (construction record of this claim).** At threshold 2^16 with
r = 1: tail size N = 3 UNSAT in a single solver call (about 8 s; the base
discharges 322 of 2421 POS obligations), N = 4 UNSAT (about 115 s). N = 5 sat
unresolved in the hard-SAT regime — consistent with the
[[research/models_computation/automatic_certificate_kills_l347/doors/n5_window/_index|n5_window]]
wall. No record of these runs is retained in this repository and the claim's
evidence does not re-run them, so they are author-recorded observations that
warrant nothing; they are not part of L347's statement.

**The search has no solution.** This covers N = 6..16 tails with r = 2..4, at
thresholds 2^16 and 2^64, and every other size, r and threshold. A tail would
have to swallow the single-step
seed D itself with ARBITRARY tops (the 16-state family machine fails exactly
there — see
[[research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class/_index|third_obligation_class]])
plus the deep-shell obligation words; the family shell alone is 16-state cheap.
A FAMILY-SAT survivor may exist, but it fails one of the exact automaton checks
of (a), (b), (c).
