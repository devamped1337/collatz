---
name: theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/evidence
desc: |
  Erase the earliest ones, compare growing difference sets,
  and check the first correction by expanding the independent
  prefix probability.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/evidence

[[theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/_index|..]]

[[theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full run takes about 15 seconds on a busy host.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/evidence/main.py --quick
~~~

The checks use integers and exact fractions. Take
$L=13$ or $L=9$ in quick mode. Use every length
$1\le t\le L$ and omission count $0\le r\le L$.
Group words beginning in one by count $a$ and numerator
modulo $3^{\max(a-r,0)}$. For $a>r$ check that erasing
the first $r$ ones preserves the residue and last bit.
Count split classes with both final bits for $0<r<a$.

Check that each class has distinct numerators. Use one
representative per last bit within each class, since
changing the reference word translates both difference
sets by the same amount for a common final bit. Check
inclusion from the preceding prefix, even differences,
and strict growth exactly on a split. Include $a<r$,
where the differences are multiplied by $3^{r-a}$.

At every length $2\le s\le L$ and count $1\le n<s$,
take every prefix length and every possible count
after the first one, including prefixes of zero layer
probability. Compare the frequency of a specified prefix
to the exact product probability with its correction
for sampling without replacement. Expand the independent
mass as a polynomial in $p$ to test the derivative
formula in
[[theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/_proof|Section 3 of the proof]].
These checks do not test convergence, uniformity in
the number omitted, or the entropy constant.

| Check | Quick | Full |
| --- | ---: | ---: |
| Erased projections | 2,304 | 53,248 |
| Split classes with omissions | 65 | 566 |
| Strict growth at tested representatives | 504 | 3,024 |
| Prefix probability and derivative comparisons | 990 | 4,095 |
