---
name: theory/g2_divergence/L16172_two_windows_for_escape/evidence
desc: |
  Check two forced bits below the correction cap, seven
  control families and chains of congruence-preserving edits.
tags: []
sources: []
created: 2026-12-27T10:46:49Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16172_two_windows_for_escape/evidence

[[theory/g2_divergence/L16172_two_windows_for_escape/_index|..]]

[[theory/g2_divergence/L16172_two_windows_for_escape/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16172_two_windows_for_escape/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers and
fractions, the repository checker and the arithmetic helper in
[[theory/g2_divergence/L16170_excess_over_all_components/evidence/_index|the excess certificate]].

**Windows.** For the first 21 odd departures from each positive
odd start below 8192, check the clock increments and the carry
threshold from site 9 onward. Test the strict correction cap
$193/500$ through the next odd arrival by raising a rational
ratio to power 500. Below the cap, normalize $x3^j/9$ to the
interval $[1,2)$ and take its 64th power. Comparisons with
powers of two select the two half-open windows. The required
probe counts are 1,160 zero bits and 1,146 one bits.

**Controls.** The program checks odd returns for offsets $-1,5,7$
with multiplier three, the rational starts $1/17$ and $19/5$,
and the map with odd numerator $5x+1$. It also checks the
first 513 distinct sites of the latter map from 7, three
27-step returns through 445 and the fixed edge at $10^{12}+3$
against its native 162-step trajectory. The ratio test is
separate from integer membership. The native lap at 1 serves
as a reference.

**Edited steps.** For $Q=-1$ or $Q=2^s w$ with
$0\le s\le8$ and $w\in\{3,9,15,75\}$, the program tests the
edit on 37 chains of 128 steps, checking readiness, growth,
the discrepancy and the coarse clock. It requires 2,267 edits
and checks the unique congruence link for 216 positive cases.

With `--quick` the window sample takes odd starts below 512 and
all controls remain. These computations cannot establish the
rotation limit or rule out an integer orbit passing the tests
at every date.
