---
name: theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/evidence
desc: |
  Direct prefix averages at the third split and signed geometric
  sums for targets with a prescribed close difference.
created: 2026-12-26T05:30:34Z
updated: 2026-12-26T05:30:34Z
---

# theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/evidence

[[theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/_index|..]]

[[theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/evidence/main.py --quick
```

Both modes check the same examples. Allow about one second of CPU
time per mode. The arithmetic uses integers for the words and modular
powers, and python-flint balls at 50 decimal digits for the strict
comparisons.

At $n=6,7$ the checker inverts every word and lifts its logarithm by
modular powering. It uses both the zero offsets and the even parts
of the successive octal digits along $x\mapsto x+\lfloor x/8\rfloor$
from 9. For each prefix at $m=\lceil n/3\rceil$ it evaluates the
mean over every reduced frequency in class 3. It also encloses the
exponent in the statement.

For the full chart take $R=16$ and one target at a time. Choose
the target so the zero word has difference 0 or 1, or the all-ones
word has difference $-1$. The program sums the 16 phases directly,
checks the pole approximation per pair and in vector norm, and
checks both class lower bounds. For each nonzero shift it requires
a second difference of the opposite sign in the same class.
These are constructed targets. The test does not estimate the
signed sum for the small integers in item 10. The induction,
deletion estimate, and uniform count of adverse terms are proved
on the [[theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/_proof|proof page]].
