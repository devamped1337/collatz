---
name: theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/evidence
desc: |
  Test common lifts, cancellation under a later rational
  translation and the intercept bound at a common cut.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/evidence

[[theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/_index|..]]

[[theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full check takes about one second.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/evidence/main.py --quick
~~~

These are exact checks of finite steps in the
[[theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/_proof|proof]].
They do not test the Subspace Theorem, frequency savings
or asymptotic agreement in total variation.

## One word

At every length $n$ from one through ten (six in quick
mode), use all $1\le u\le 2^n$ and shifts
$0,1,2^n,2^n+1$. Check the two lifts of §1 and persistence
for the first pair. The two disjoint pair tests always
agree. At $n=3$ only $u=4$ succeeds, with site and count
$(2,1)$ for the first pair and $(5,1)$ for the other. The
joint probability is $1/8$. Independent words would give
$1/64$. This illustrates the distinction at one finite length.

## Later translations

At every even date $s$ from four through the limit use
all $1\le u\le2^s$ and integers $1\le p<s/2$. Compare
$u,u+(4/3)^p$ using integer numerators over $3^{s/2}$.
Check the exact displacement of §2 at date $2p$. When
site and count agree at $s$, add $(4/3)^{s/2}$ to both
original starts. Require agreement three steps past $s$.

## Common cut

At each length $t$ through the limit use all low words
and shifts $0,1,1,3,2^t+5$. Anchor at the first row of
minimum count. For the common fractions $0,1/3,2/3$,
calculate the ideal intercept in (4) and the actual site.
Check the bound from §4 using the exact additive offset
in place of $N^{10}$. Then change the upper quotient
from zero to seven and check that the displacement and
prefix count are unchanged.

| Check | Quick | Full |
| --- | ---: | ---: |
| Words | 126 | 2,046 |
| Rational shifts | 144 | 5,008 |
| Later translations on agreements | 15 | 740 |
| Cut comparisons | 1,890 | 30,690 |
| Shifts below the anchor | 489 | 8,019 |
