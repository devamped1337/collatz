---
name: theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/evidence
desc: |
  Compare reflected signed sums to direct arrivals
  with four offset cuts. Check finite tilted minima,
  the relative size at a cut, and the lap criterion
  on symbolic words of positive excess.
tags: []
sources: []
created: 2026-12-27T02:26:09Z
updated: 2026-12-27T02:26:09Z
---

# theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/evidence

[[theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/_index|..]]

[[theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/evidence/main.py
```
or add `--quick`. Both modes use integers and exact
fractions and take a few seconds or less.

Generate all strict arrivals through length 20 at
$1,2,3,5,17,41,99,2^{120}+1$ by prepending parents,
testing the size inequality with sixteenth powers.
Replay each path forward to check the maximum and
the offset, including its shift on an odd parent.
Compare the signed expansion in
[[theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/_proof|L15879 (4)]]
with direct counts at every admissible height for
$U=0$, $U\le1/8$, $1/8<U\le1/2$, and all offsets.

At each even length $2\le n\le14$ test every
$1\le y\le2^n$ with a weak middle word ending at
zero excess and an odd site. Compare the earliest
minimum on the finite path with the two inequalities
on the cut. Test (7) and the count conversion at
$p=n+2$ without imposing the critical cutoff.

For every sign word of length $P\le11$ with $m$
positive signs and $2m>P$, $3^m<2^P$, count record
positions. At each record prepend each of four words
with drawdowns zero, one, three, and zero. Check the
barrier condition for one through four laps against
the maximum of the whole word. Quick mode uses length
bounds 10, 8, and 7 for the three parts.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Strict arrivals | 6981 | 380 |
| Reflected sums | 3872 | 1152 |
| Finite cuts | 304 | 4 |
| Sign words | 899 | 45 |
| Lap tests | 18640 | 720 |

The words need not be integer cycles. No extra cycle,
discounted series, or asymptotic estimate is tested.
