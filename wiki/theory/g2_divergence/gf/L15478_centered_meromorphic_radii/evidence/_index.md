---
name: theory/g2_divergence/gf/L15478_centered_meromorphic_radii/evidence
desc: |
  Exact checks of affine periods on all three clocks, prescribed
  runs from integer starts, and valuations of powers over six primes.
tags: []
sources: []
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/gf/L15478_centered_meromorphic_radii/evidence

[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/_index|..]]

[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g2_divergence/gf/L15478_centered_meromorphic_radii/evidence/main.py
```

or add `--quick`. Both modes take about a second or less.

The program checks integer identities used in the [proof](../_proof.md)
and in [the separation bound](../interpolation.md). It takes
$(a,k)$ equal to $(3,1),(5,1),(3,-1),(5,-3),(9,9)$ and all
words of lengths one through four, through two in quick mode.
For each full clock it takes binary words. For odd returns it
takes gaps in $\{1,2,4\}$. It checks that each period moves the
common intersection input strictly in the direction of $k$.

For each period map $(ux+d)/v$ with an admissible cyclic word,
the program solves $(v-u)x=d$ modulo $2v^3$ and avoids equality
as integers. It checks that the actual orbit follows the word
three times. On the unshortened clock the cyclic words without
adjacent odd bits number $1,3,4,7$ at lengths one through four.
They test the divisibility in §2 with one spare parity bit.
The remaining two clocks use every word.

For the distinct slopes $u/v$ so obtained the program compares
direct valuations of $u^i-v^i$ against order lifting for
$1\le i\le48$ at $2,3,5,7,11,13$. In all cases $u,v$ are coprime.
The grid includes odd units at 2 requiring order modulo 4.

These are finite mechanism checks. No test assumes a known
nonrepeating positive shortcut orbit, proves nonrepetition for
any starting site, checks the analytic arguments, or certifies
an infinite sequence of large window values.
