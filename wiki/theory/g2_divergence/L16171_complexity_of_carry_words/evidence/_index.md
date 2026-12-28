---
name: theory/g2_divergence/L16171_complexity_of_carry_words/evidence
desc: |
  Bound a rational function on 20,000 closed cells. Check
  carry words, suffix witnesses and date allocations.
tags: []
sources: []
created: 2026-12-27T10:46:49Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16171_complexity_of_carry_words/evidence

[[theory/g2_divergence/L16171_complexity_of_carry_words/_index|..]]

[[theory/g2_divergence/L16171_complexity_of_carry_words/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16171_complexity_of_carry_words/evidence/main.py
~~~

Allow several seconds. The program uses Python integers, exact
fractions, the repository checker and the arithmetic helper in
[[theory/g2_divergence/L16170_excess_over_all_components/evidence/_index|the excess certificate]].

**Separation.** For every $20000\le j<40000$ the program bounds
the absolute numerator factors on the closed cell with endpoints
$j/10000$ and $(j+1)/10000$ by their separate endpoint maxima.
It uses the left endpoint in the denominator. After clearing
denominators it checks the strict bound $1/(144\cdot10^{37})$,
then the power comparison at $14/5$ for exponent 62. The proof
supplies the integral and the denominator clearing argument.

**Words.** Take each positive odd start below 8192, resolutions
1, 2 and 5 and lengths 1, 2, 3, 5, 8, 13 and 21. Including the
empty prefix, the span of the differences between clock advance
and uncorrected rotation must be less than one for a mechanical
word. The program compares the corresponding powers of two by
exact fractions. For each of the 9,746 nonmechanical cases it
requires a suffix with a wrong backward floor and scaled
correction at least half the minimum rotation distance. The
counts include repeated sites and several lengths per start.

**Dates.** For every positive odd start below 4096 take the first
24 odd departures at each scale $2^{-l}$ for $0\le l\le12$.
The assigned dates must increase strictly. The test bounds the
reciprocal cost of nongood sites assigned beyond the last odd
departure and checks the good mass. Of 26,624 cases, 21,447 have
at least twice the scale in total reciprocal mass.

With `--quick` both start bounds become 256. All cells, resolutions,
lengths and scales remain. The finite samples do not establish
the simultaneous hitting set or the asymptotic word count.
