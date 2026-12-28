---
name: theory/g0_cycles/L16073_closure_of_rational_cycles/evidence
desc: |
  Construct exact cycles with specified floor, parities, and
  residues. Replay the reduced numerator and test least
  period, including cancellation at five.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16073_closure_of_rational_cycles/evidence

[[theory/g0_cycles/L16073_closure_of_rational_cycles/_index|..]]

[[theory/g0_cycles/L16073_closure_of_rational_cycles/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/g0_cycles/L16073_closure_of_rational_cycles/evidence/main.py
```
or add `--quick`. Both modes use integers and rational
arithmetic and take a few seconds or less.

The program constructs a word by the [proof](../_proof.md),
requiring $0<x-r<1/256$ and $x\equiv v\bmod 81$. It tries
powers of two through $16384$ for the number of reverse
blocks and fails if none qualifies. It recomputes the
intercept, reduces the fraction, and steps the actual
numerator with its fixed odd denominator. It checks every
parity and floor, every return time up to the word length,
and in the guarded cases (1) at every site.

Both modes use $(X,r,u,n,v)=(1,1,-1,5,5)$ without the
valuation bound and $(3,3,3,3,7)$ with it. The second
requires $N,K\equiv4\bmod20$, determinant divisible by
five, and reduced point $2\bmod5$. The full run adds
$(3,6,6,4,8)$ with $x\equiv12\bmod35$ and
$(3,22/7,0,0,1)$ with an empty prefix and prescribed
intercept modulo seven, both guarded. Each case tests
length, weight, and intercept congruences.

These finite examples test the construction. The closure
and unbounded periods follow from the proof alone.
