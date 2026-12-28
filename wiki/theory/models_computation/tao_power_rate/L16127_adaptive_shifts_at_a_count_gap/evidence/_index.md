---
name: theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/evidence
desc: |
  Check shifts with a prescribed parity bias and the flag
  correction on full blocks. Compare joint and separate
  searches at an early count gap.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/evidence

[[theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/_index|..]]

[[theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/evidence/main.py
~~~
or append `--quick`. Each mode takes a few seconds or less,
using the standard library, integer arithmetic, and the
repository evidence harness.

For $x=2^d z-1$, the first gap $d$ occurs after $d$ steps
with lower site $z$, upper site $3^d z-1$, and lower count
zero. Check this directly. In full mode take every
$1\le d$, $2d\le u\le m\le7$. In quick mode use $m\le5$.
Enumerate every $m$-bit residue of $z$ and every allowed
upper shift. Test the fixed initial parities and suffix
permutation. The prescribed suffix has bit probability
$(u-2d)/(2u)$, so every suffix bit is zero when $u=2d$.
With integer weights of denominator $(2u)^u$, check that
the marginal is uniform and the signed final gap has mean
zero. Read another three bits for the flag. Compare the
complement distribution computed by subtraction with a
direct sum over the continuations on which records agree.

Separately use $z=3^{8l}v$ for every $2^l\le v<2^{l+1}$,
$l=10$ in full mode and $7$ in quick mode. This choice covers
each low $l$-bit residue and keeps sites large through $8l$
further steps. At each gap in the chosen mode order the
shifts from $-2$ to $2$ of each site by adjusted count after
$l$ steps, breaking ties by tag and shift. Compare records
after $8l$ steps. On mismatches with one change in that
order, test mixed search against the two individual searches
for all nine pairs of radii from zero through two.

The counts of such radius pairs and of successful searches
at successive $d$ are $(405,303),(414,224),(261,126)$
in full mode and $(27,20),(9,8)$ in quick mode.
These are finite checks of steps of the
[[theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/_proof|argument]].
They do not test permanence, the distribution of cuts, or
the asymptotic information bounds.
