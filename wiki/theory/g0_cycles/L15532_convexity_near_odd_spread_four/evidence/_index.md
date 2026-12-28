---
name: theory/g0_cycles/L15532_convexity_near_odd_spread_four/evidence
desc: |
  Exact checks of the local sign cases, recovery of a difference
  on short integral paths, and a rational enclosure of the
  exponent for the minimum.
tags: []
sources: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15532_convexity_near_odd_spread_four/evidence

[[theory/g0_cycles/L15532_convexity_near_odd_spread_four/_index|..]]

[[theory/g0_cycles/L15532_convexity_near_odd_spread_four/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15532_convexity_near_odd_spread_four/evidence/main.py
```

Add `--quick` for shorter paths. Both modes take a few seconds
or less. The program uses integers, rational numbers, and the
repository checker. It needs no data files.

For a negative difference $D$, only $-2$ and $-1$ need testing,
since the mark contribution is at most eight. The program takes
all triples of marks allowed in the two cases of the
[sign argument](../_proof.md). It keeps the cases where the
difference has the parity of the mark contribution and the
numerator is divisible by two, or by four at a wrap. There are
$27$ and $9$ such cases respectively. The program checks that
none gives a positive successor. It tests ordinary zeros using
all seven triples from $\{2,4,6\}$ with second difference zero
modulo eight, and checks which ordinary mark triples can
precede a zero.

For each word of seven exponents $f_i\in\{1,2\}$ with no adjacent
ones, try every even start $0<Y\le2^{\sum f_i}$. At each step,
take $a$ to be the greatest power of two dividing $Y$. Keep
paths with $a\in\{2,4\}$ at all departures, updating $Y$ to
$(3Y+a)/2^{f_i}$. For each pair of starts in increasing order
record the differences of the successive marks. The same exponent
word and record must always give the same positive difference of
starts. The full test has $34$ exponent words, $41888$ pairs, and
$19800$ distinct records counted separately by word. The quick
test at length four has $8$, $193$, and $152$, respectively.

Both modes enclose $\ln 2$ and $\ln 3$ using the positive series
and tail bound in the [proof](../_proof.md) and check the stated
bounds on $1+\rho$. No nontrivial positive integer cycle is
known. The tests cover local steps of the argument. They cannot
test a cycle satisfying the hypotheses, the distribution of
exceptions, or the asymptotic conclusions.
