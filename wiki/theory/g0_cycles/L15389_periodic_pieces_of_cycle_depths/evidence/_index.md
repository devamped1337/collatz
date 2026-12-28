---
name: theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/evidence
desc: |
  Test signed lifts, the cost of selecting phases, and recurrence
  extension across a seam. Compare every lag of two prime masks
  with the overlap of their exponent sets.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/evidence

[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_index|..]]

[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/evidence/main.py --quick
~~~

Allow a few seconds per mode. The program uses Python integers and
the shared tools package, including a rational enclosure of the
binary logarithm.

## Signed rational laps

Use the notation of the
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof|proof]].
Take four pieces of periods $2,3,1,1$, with depth one at residues
not divisible by their piece period and zero elsewhere. The internal
cuts are at $\lfloor p'/4\rfloor$, $\lfloor p'/2\rfloor$, and
$\min(p',\lfloor 3p/4\rfloor)$. Thus $R=7$, $w=6$, and $W=27$.
The checker recovers the gaps, closes the signed lap, and tests the
height and numerator bounds and $p\le4mLW$ with the actual $L$.

To exercise the phase selection it separately uses a horizon of
two in place of $L$, so $N=15$. It minimizes the absolute return
displacement over all fifteen lags and counts excluded starts
directly on all sixteen rows. Quick mode uses the first two cases.

| $p$ | $S$ | $a$ | $\lambda$ | $n$ | $r$ | Retained |
| --- | --- | --- | --- | --- | --- | --- |
| 3001 | 4805 | 4805 | 0 | 5 | 17 | 2543 |
| 3002 | 4714 | -645 | -2 | 14 | -24 | 2508 |
| 3001 | 4712 | -4291 | -3 | 7 | -27 | 2463 |
| 3002 | 4806 | 5405 | 2 | 5 | 7 | 2633 |

At every phase it propagates the numerator by the source equation
and compares the result with the shifted row scaled by
$2^{bg-n\lambda}$. Multiplying the rows by $2^g$ clears the
denominators. At each retained phase it checks strict growth over
a common period of each adjacent pair and checks the weight seam
at negative arguments. Each lap includes overlaps of periods two
and three. Successive differences at the first stencil in $J$
test the filtered transition and both size bounds. Every such
stencil is nonzero at this short horizon.

For $F=P(E)V$, write $u-a=jp+v$ with $0\le v<p$.
The checker tests $F(v)\equiv 3\cdot2^{\lambda+gj}F(u)\pmod Q$
at every phase and counts modular zeros. The four long examples
have none. On the lap from $2773/5$ with $p=17$, $S=27$, $a=S$,
and periods $4,4,4,4,1$, precisely one filtered value is zero
and all seventeen vanish modulo five.

## Extrapolation

For a separate five-step block use weight rows repeating
$(1,2)$, $(4,8,8)$, $(16)$, $(32)$, and $(64)$. Shift by
$-r$ and scale by $2^{b'}$ per block, with $r=\pm1$ and
$b'\in\{7,8\}$. Six blocks close the phase. Use the odd source
coefficient $|2^{6b'}-3^{30}|$ and solve for the first numerator
row by direct iteration over those blocks.

The order-six recurrence extends six values in both directions.
For $-18\le t<18$ the checker compares this extension with direct
closure, tests odd integral quotients and the valuation of each
next gap, and checks the numerator at the join. A quadratic plus
periods two and three tests a nonperiodic solution as well.

## Prime masks

Take $p=257$ and, in full mode, $p=1021$. The first $K$ primes
from five give the masks, with $K=22,25$ respectively. The checker
certifies the ceiling defining $K$, counts character products at
every nonzero shift, and counts disagreements over each distinct
prime pair's product period with shift one.

For both roundings of $p\log 3$, the gaps use exactly 1 and 2.
At every nonzero lag the checker compares direct counts with the
number of common bits in the exponent set and its translate.
For $b$ outside the four integers from $\lfloor\ell S/p\rfloor-1$
to $\lfloor\ell S/p\rfloor+2$, the exponent sets cannot overlap
since their span is below $2p$. The direct counts must vanish
there too. The minimum disagreement counts are 15 and 64,
respectively. The excess also equals the number of pairs with
an unraised residue preceding a raised one.

The checks do not realize the forbidden long interval or a
nontrivial positive integer cycle. The contradiction, the
asymptotic denominator estimates, and the uniform large-prime
argument rely on the proof.
