---
name: theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end
desc: |
  Exact deterministic reading from the high end of a
  binary word needs exponentially many states for every
  Boolean mark of positive natural variance. The reader can
  change with the length and the digit position.
tags: []
sources: []
id: L15550
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers.
  Fix f with values in {0,1}, f(Tx)=f(x) except at finitely
  many x, and natural mean in (0,1). There are constants
  c>0 and N_0 such that for all N>=N_0, any deterministic
  reader giving f exactly on every integer in [2^(N-1),2^N)
  in one pass from most to least significant binary digit
  needs at least 2^(cN) states. It retains only the state,
  updates it using the next digit, and outputs from the final
  state. Initial state, transitions and output rule may depend
  on N, and transitions also on position. This includes the
  indicator of visiting 5 and, given a start missing 1, the
  indicator of its fixed meeting component. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L15549]
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_proof|_proof]]: Pad binary and ternary continuations to one length. A
repeated pair of states forces short periods on a long
word. The mark has positive variance there while all
shifts through one period have small mismatch.

[[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/evidence/_index|evidence/]]: Enumerate binary prefixes, choose separated scales by
integer arithmetic, and check the strip and period steps
independently of any mark.

***

**For an exact answer, a binary reader starting at the high
end must retain a positive fraction of the input length in
bits.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Fix a Boolean mark $f$, meaning $f(Tx)=f(x)$ off a finite
set, with natural mean $0<p<1$.

A deterministic reader sees the canonical $N$-bit word once
from the most significant bit to the least. It starts in a
fixed state and updates the state using the next digit.
Only this state is retained. The answer is a function of
the final state. All rules may depend on $N$, and transitions
may also depend on position.

There are $c>0$ and $N_0$ depending on $f$ such that for
every $N\ge N_0$, exactness on all
$x\in[2^{N-1},2^N)$ requires at least $2^{cN}$ states.

## What it says

The examples of [[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|L15549]]
apply. Visiting $5$ has positive natural variance. Given any
fixed start missing $1$, so does membership in its component
under meeting at possibly different dates.

A repeated state forces equality for every continuation.
Binary suffixes can also realize a whole family of ternary
continuations. At one choice of their relative sizes these
equalities force short periods in a region where both bits
occur with positive frequency.

## What it does not give

This argument needs exact answers on all continuations.
It gives no error bound for approximate reading from the
high end and no conclusion about the existence of a miss.
The [[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|mean error estimate for low digits]]
uses the opposite reading order.

## What was on file and what is new

[[theory/models_computation/L14629_binary_automatic_invariants_are_constant/_index|L14629]]
and
[[theory/models_computation/L15207_one_kernel_rigidity_in_base_m/_index|L15207]]
use Cobham's theorem to constrain finite kernels of
invariants. A different machine at each length and different
transitions at each position need not give such a kernel.
[[theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_index|L14510]]
treats fixed state and pass counts under the finite-place
rational Subspace Theorem. The
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|finite rank test]]
gives a square root bound on bits for a fixed number of
passes. The exact one-pass bound here is linear in bits
and uses neither arithmetic theorem.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for
one pass, digit reader, reading from the high end, binary
kernel, state complexity, exponentially many states,
leading digits, and states and passes. The comparison is
local. No outside literature search was made.

## Standing

Author-recorded at tier 0. An Astra writer gave the scale
choice and the period argument. Two Astra readers independent
of that writer and the card author read the working text.
They identified the short-prefix estimate used here. The card
author derived the proof, including the use of just one
triangle and one selected half of a row. The manuscript and
claim estimates are taken as inputs. No independent verification
record is filed.

**Dependency roles.** Only the inverse suffix in §4 of the
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof|proof of L15549]]
and the examples on [[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|its card]]
are used from that claim.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the chance of unequal sites or counts after a short shift
on fair low bits. Both are tier 0. The lemma
`tracks_short_prefixes` in
`paper/parts/p02_two_starts/several_tracks.tex` controls
the variance of the means on short leading prefixes.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_proof|proof]]
check the sizes of both continuations, the common unit
strands, the two uses of coprimality, and the number of
digits available before a defect. The
[[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/evidence/_index|finite tests]]
check scale separation, containment, determinant divisibility,
and the period argument.

## Roadmap

The exact high-first binary assertion has no remaining step.
