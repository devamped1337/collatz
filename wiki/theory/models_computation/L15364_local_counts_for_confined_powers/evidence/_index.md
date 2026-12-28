---
name: theory/models_computation/L15364_local_counts_for_confined_powers/evidence
desc: |
  Test the renewal pairing by direct summation over first
  returns. Check the logarithmic margins in the activity and
  subset estimates. Build all centered carry blocks at two
  small cutoffs in each of the two bases.
created: 2026-12-26T09:44:08Z
updated: 2026-12-26T09:44:08Z
---

# theory/models_computation/L15364_local_counts_for_confined_powers/evidence

[[theory/models_computation/L15364_local_counts_for_confined_powers/_index|..]]

[[theory/models_computation/L15364_local_counts_for_confined_powers/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/L15364_local_counts_for_confined_powers/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/L15364_local_counts_for_confined_powers/evidence/main.py --quick
```

Both modes run the full check with integers, rational arithmetic,
and the shared tools package. Allow a few seconds. No external
data are needed.

For the [[theory/models_computation/L15364_local_counts_for_confined_powers/_proof|renewal bound]]
the program generates the return lengths through 132 from the
endpoint digits. It checks the return probability, the sum for
skipped marks, and the exponent margin. It also computes the
majorant by expanding one return at a time, without grouping
by first passage across a mark. For $n$ digits left, add one
unfinished prefix and the continuations for all first returns.
If the current date is marked, subtract $4/25$ of the weight
of a continuation with $n-3$ digits left. These are unnormalized
sums, so the reduction becomes $4r^3/25$ after normalizing.
The two expansions agree on the suffix after $000$ or $100$
because no intervening date is marked. Four patterns use spacing
32 or 33 and a last mark three or 33 dates before the end.
The program checks the majorant through 132 digits in each case.

For the
[[theory/models_computation/L15364_local_counts_for_confined_powers/activity|degree-two argument]]
enclose $\ln2$ and $\ln3$ with the first 16 odd powers of
$(x-1)/(x+1)$ in the series for $\ln x$ and a geometric
tail. Check both strict logarithmic margins and the leading
surplus of variables over equations for each allowed degree
and order. In the subset estimate bound $\ln(C+1)$ using
the bit length of $C+1$ and check both $\beta$ and the
saving $\gamma\beta\,100000^2/6>1$.

For Section 6 take $h=2,3$ and $N=64h$. Compute phases from (4)
on the grid with denominator $q^N$ for every frequency from
zero through $q^h$. Reversing and centering gives integral
carries. Of the 121 and 182 possible starts of the first
segment, the numbers of injective blocks are 120 and 177
for $q=2$, and 121 and 182 for $q=8$. Repeat at frequencies
$1+p^N t$ for $0\le t\le q^h$. This tests a frequency
difference much larger than the index difference. The counts
are 120 and 182 for $q=2$, and 112 and 173 for $q=8$.

The finite checks test the estimates used in the proof.
They do not reach the asymptotic regime, prove activity or
frequency recovery at arbitrary scales, or test the count
on every progression.
