---
name: theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/evidence
desc: |
  Exact comparisons of balanced words, the cut before the
  endpoint, and signed strict rows with and without a mark.
  Consecutive members of the same progression have opposite
  next signs.
tags: []
sources: []
created: 2026-12-26T23:15:19Z
updated: 2026-12-26T23:15:19Z
---

# theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/evidence

[[theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/_index|..]]

[[theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/evidence/main.py
```
or add `--quick`. The two runs took about one second or less.
The program uses the repository tools, integers, and rational
arithmetic. It checks the following identities in the
[[theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/_proof|proof]].

* On the first binary period at every positive even $H$ through
  14, or 8 in quick mode, use all words with exactly $H/2$ odd
  departures. Reconstruct the residue and endpoint from the odd
  positions, check the sign after adding a period, and check the
  unique prefix and suffix cut by taking powers of order 128.
  Compute (10) and (16) separately from the actual departures.
* At each odd target $1\le z\le25$, enumerate the strict inverse
  paths through the same depth. For every duration and count
  compare the direct signed reciprocal sum to the convolution
  (5) from odd starts. Repeat from count two with the mark
  $D_1>1-1/(4z)$, equivalent to an inverse gap greater than
  two. This tests the starting row as well as the later errors.
* On $2^d\le z<2^{d+1}$ with $d=12$, or $d=8$ in quick mode,
  group odd $z$ by a forward word of length 1 through $d/4$
  satisfying (9) and a strict inverse word from an odd start
  of length 0 through $d/4$. Check the spacing of successive
  members, the endpoint increment, alternation of the next
  sign, and decrease of the reciprocal weight.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Balanced words | 4,706 | 98 |
| Duration and count rows including marked rows | 2,743 | 949 |
| Marked rows with a nonzero signed sum | 243 | 44 |
| Paths excluded by the mark at counts at least two | 150 | 16 |
| Successive progression pairs | 9,370 | 336 |

These checks use finite ranges. They give no bound on the
asymptotic errors or on the densities in the limits.
