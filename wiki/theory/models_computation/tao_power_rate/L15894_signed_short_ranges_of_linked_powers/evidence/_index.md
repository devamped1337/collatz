---
name: theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/evidence
desc: |
  Compare the signed deletions computed by inversion
  with both the signed shortcut counts and the difference
  of unsigned counts. Check three sign reversals.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/evidence

[[theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/_index|..]]

[[theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.
All arithmetic is integral.

For a predecessor $x=2^k u$ with $u$ odd, $U(x)=y$
requires $2^k$ to divide $y$ and $u=(2y/2^k-1)/3$.
Keep exactly the integral quotients. Use this inversion
to compute each signed term. Independently, follow the
shortcut map from each start through $X$ and count at
each date by cross multiplication. Repeat the unsigned
count at $X/2$.

Check (5) of the
[[theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/_proof|proof]]
for every $0\le R\le n$ and the even-start subtraction
in (9) for $R<n$. At $R=n$ also compare with forward
iteration of $U$ through the original threshold $2^b$.
Use $0\le m,b\le13$ in full mode, through seven in
quick mode, and the following rows (only the first in
quick mode). Check all cutoffs in each row and these
particular values.

| $m$ | $b$ | $R$ | $F(R)$ | $F(n)$ |
|---:|---:|---:|---:|---:|
| 22 | 18 | 24 | $-3$ | $2$ |
| 23 | 19 | 24 | $-6$ | $3$ |
| 28 | 23 | 27 | $-9$ | $7$ |

Full mode covers 2,880 partial sums in 5,764 checks.
Quick mode covers 553 in 1,108 checks. These comparisons
test exact identities. They do not check the asymptotic
estimates or the behavior of an escaping orbit.
