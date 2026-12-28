---
name: theory/g0_cycles/L16110_equal_digit_counts_in_any_order/evidence
desc: |
  Test cut identities at unrelated and nested multipliers,
  realize complementary fields, and check genuine odd paths
  in all six orders of three samples.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16110_equal_digit_counts_in_any_order/evidence

[[theory/g0_cycles/L16110_equal_digit_counts_in_any_order/_index|..]]

[[theory/g0_cycles/L16110_equal_digit_counts_in_any_order/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16110_equal_digit_counts_in_any_order/evidence/main.py
```

Allow a few seconds. Both modes use exact Python integers and
the shared evidence tools. For
[[theory/g0_cycles/L16110_equal_digit_counts_in_any_order/_index|L16110]] compare the four fields at the cut
$2^{12}$ with the predicted first differences at multipliers
$1,3,5,9,15,25,45$. Test every threshold multiplier above one
on this list against every row, periods one to three, and
$u=0,3,7$ with $u'=u+2^W$. Use widths one to four or one
to two with `--quick`.

Subtract a closed walk from copies of the full graph and read
the complementary integer $Z$ by a circuit traversal. Directly
count the padded windows for each divisor of $Q$ on both fields.
Their sums must be uniform. Both modes test the field $4$ at
$(Q,W,b)=(9,2,1)$ and insert it and its complement above the
low integer $889$. Iterate two actual odd steps and check the
end fields, exponents, size order, spread, ends, and counts.
Full mode also tests fields $19,27$ at $(45,3,2),(15,1,3)$,
respectively.

Recompute six paths from the listed odd starts and sample
dates in the program. All sites must be distinct with spread
below three, exponents one or two, and the three sampled
lengths, numbers of ones, and exponents equal. This checks
all six orders at $w=b=m=R=k=1$ on the identity probe.

These tests cover finite instances of the construction.
They do not certify the unbounded widths, the simultaneous
affine probes, or the two-lap approximation.
