---
name: theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/evidence
desc: |
  Compare both carries to endpoint divisibility on both
  maps. Enumerate common residues with coincident and
  distinct roots. Check repeated words, one edited lap,
  and the truncation of a finite subset expansion.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/evidence

[[theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/_index|..]]

[[theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/evidence/main.py
```
or add `--quick`. Allow a few seconds with exact Python
integers, fractions, and the shared evidence tools.

For [[theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/_index|L16126]] check both carries for every
nonempty subblock of the first 20 steps from each start
through 128
and from $1201,2402,4804$ under both rules. Quick mode
uses ten steps and starts through 16 plus the three
extra starts. This covers 55,020 or 2,090 blocks.
On the edited lap at $1201$ check that the 65-step
return has 41 odd departures, actual carry $1201D$,
and ordinary carry coprime to $D$. The lap starts at
the edited site, illustrating the limitation on blocks
after entry. Test the geometric factor on two and three
copies of every binary word of lengths one through seven,
or through four in quick mode.

For the edited rule take starts $x,x+1$ through
$x=64$ or through 16 in quick mode, and also
$x=1201,2401,2402,4803,4804$. Use blocks starting
at date zero, one, or two of length five or six, keeping
pairs with no prefix edit and both block counts positive.
Compare the ordinary carries with the affine roots at the
actual start and the product formula for coprimality with
an enumeration of the entire common modulus. Shared roots
count prime incidences. Prime powers count primes whose
square divides the modulus, summed over pairs.

| Mode | Pairs | Equal roots | Distinct roots | Edited blocks on at least one row | Prime powers |
| --- | ---: | ---: | ---: | ---: | ---: |
| Quick | 118 | 7 | 33 | 22 | 15 |
| Full | 394 | 18 | 101 | 22 | 60 |

Check the subset expansion for a signed test on up to
seven marks at all truncation levels through the exact
expansion. The checks cover finite identities and sample
comparisons only. They do not test the entry probabilities,
the total variation error, or the assumed Subspace Theorem.
