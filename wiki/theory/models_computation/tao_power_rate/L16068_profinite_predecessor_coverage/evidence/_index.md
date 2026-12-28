---
name: theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/evidence
desc: |
  Enumerate first and second odd preimages at multiplier
  21 and test the power-of-two bound on failures. Find
  and replay integer witnesses for joint clock and residue
  classes, including shared offset factors.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/evidence

[[theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/_index|..]]

[[theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/evidence/main.py
~~~

Both modes take a few seconds or less with exact integers, the
standard library, and the repository evidence helpers.

With the clock reduced separately modulo $s,t$, the examples
$(q,d,y,M,s,t)$ are
$(3,-5,1,30,4,4)$, $(7,3,3,21,2,2)$, $(21,1,11,21,2,2)$,
$(3,5,1,60,4,4)$, $(7,1,2,14,2,2)$, $(9,5,1,15,4,2)$,
$(25,3,1,12,2,2)$, and $(15,1,1,15,2,2)$.
Use `--quick` for the first three. Enumerate the predicted
labels over joint periods of the powers and clocks. Search the
actual backward tree, rejecting any forbidden label and replaying
the first witness for each allowed label by forward integer
iteration. The run fails if any required label remains after
$8000$ examined nodes per case.

At $q=21$, where $\kappa=1$, test all $441$ target residues
modulo $21^2$ for $d=1$ and, in full mode, $d=-5$. Compare the
first odd preimages that permit another odd step with the images
of two blocks calculated forward. Test the failure bound modulo
$2^n$ for $n=1,3,6$. For a failed target the only words have
zero or one odd step. After the first $n$ doublings the starting
term of the odd inverse formula vanishes modulo $2^n$, so one
further period modulo $21$ suffices for these tests.

At $p=1093$ check equality of the orders modulo $p$ and $p^2$
and divisibility by $p$ after a legal first block from one for
exponents through $p-1$. This tests the loss of a unit, without
assuming that two generates the units modulo this prime.

These are checks of finite examples of the
[proof](../_proof.md). They establish no universal coverage
or Haar measure claim.
