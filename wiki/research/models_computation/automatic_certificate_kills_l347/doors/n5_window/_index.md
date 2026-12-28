---
name: research/models_computation/automatic_certificate_kills_l347/doors/n5_window
desc: |
  Closed door: no P1 certificate with five states exists, since L15204
  excludes every number of states at every threshold. The window
  [40, 100) that Theorem P fixes for N = 5 (sixty residues,
  Lambda = lcm(1..5) = 60) stays undecided as a finite system; its
  words sit in a hard-SAT regime and partial windows prove nothing.
  The depth-25 family's frontier is bracketed in [5, 16].
tags: []
sources: []
status: complete
created: 2026-07-23T21:23:11Z
updated: 2026-12-24T23:38:08Z
---

# research/models_computation/automatic_certificate_kills_l347/doors/n5_window

[[research/models_computation/automatic_certificate_kills_l347/doors/_index|..]]

***

**Status: complete.** No P1 certificate exists with five states, or
with any number of states, at any threshold:
[[theory/models_computation/L15204_no_p1_certificate_of_any_size/_index|L15204]]
(tier 0) proves it, and part 2 of
[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_index|L15203]]
(tier 0) also gives it, both without this window. The sixty finite
systems below remain undecided. They bear only on how large a machine
the depth-25 family alone needs.

Theorem P fixes everything except the compute: for N = 5 the window
is [m1, m1 + Lambda) = [40, 100) — sixty exponents, since
Lambda = lcm(1..5) = 60 and m1 = 5 + 35. UNSAT at all sixty kills
five states at every threshold, exactly as K3/K4 did below. The
residue subtlety (Remark 2.1 of [L347's proof page](../../../../../theory/models_computation/L347_automatic_certificate_kills/_proof.md))
makes partial windows worthless: cores are residue-specific mod the
machines' cycle structure, and a kill at fifty-nine residues says
nothing about the sixtieth.

**The obstruction is solver hardness, not mathematics.** In the
construction record of this claim, single 5-state solver calls on
full-family preloads exceeded 30 minutes at m = 64, and grow-style
runs stalled on near-boundary instances with active sets of 100-300
obligations (models exist there but are hard to find); 6-state and
12-state probes sat inside single solver calls for over an hour. The
window words at N = 5 run 50-105 letters.

**Ways in, in order of expected leverage.**

1. A SAT portfolio: modern solvers with preprocessing, parallel
   seeds, and per-point warm-started cores (the per-point UNSAT
   cores of the N = 4 window, from the accumulated-core seeding that
   closed it, are pinned among the assets of this claim's evidence).
2. Symmetry-broken direct enumeration with pruning, extending the
   solver-free K3 instrument: 5^20 transition tables times 2^5
   acceptance sets is far beyond flat enumeration, but the obligation
   filter kills early and a backtracking search over lazily assigned
   transitions may traverse a tiny live fraction. Exhaustive search
   with sound pruning inherits the K3 warrant grade (no solver in the
   loop).
3. A Lambda-reduction lemma: any structural argument bounding the
   realized 0-run periods below lcm(1..5) = 60 (e.g. excluding period
   5 or forcing period | 12 for machines surviving the base
   constraints) shrinks the window proportionally.

**Bracketing fact worth keeping in view.** The obligation family itself is
satisfiable at 16 states (an explicit verdict-bit x saturating-counter machine
meets all 5174 family obligations at every large threshold while failing the
exact certificate checks — see the
[[research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class/_index|third_obligation_class]]
door), so the frontier N* of the depth-25 family lies in [5, 16] (that door
records why the 16-state bound does not extend beyond depth 25): the N = 5
window is the next rung of a ladder that terminates by 16 for this instrument.
Success at N = 5 narrows the bracket. A FAMILY-SAT survivor at any N fails the
exact (a)/(b)/(c) automaton checks, since no P1 certificate exists.
