---
name: theory/g2_divergence/L16199_squared_slope_maxima_through_157/evidence
desc: |
  Check the moving maximum through depth 46 and the lead at one
  through depth 157 by a first-hit census with upward rounded charges.
tags: []
sources: []
created: 2026-12-27T11:49:53Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16199_squared_slope_maxima_through_157/evidence

[[theory/g2_divergence/L16199_squared_slope_maxima_through_157/_index|..]]

[[theory/g2_divergence/L16199_squared_slope_maxima_through_157/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16199_squared_slope_maxima_through_157/evidence/main.py
~~~

Allow several minutes and 5 GiB of available memory for the full run.
The 16-bit cache alone occupies 3,758,096,384 bytes. Use the repository
checker, `scripts/collatz_controls.py` and 64-bit NumPy. All comparisons
use integers and fractions. With `--quick` allow a few seconds for the
direct tests, the small census and the survival calculation only.

**Direct tests.** Start at every odd integer through 8191. At each
depth $m=1,\ldots,46$ sum $9^m/(y^2 4^G)$ by endpoint $y$, where
$G$ is total duration. The top mass must beat the next by more than
$1/16382$, the allowance for omitted starts. Check the winner against
the trajectory of 27 for depths 14 to 40 and against one otherwise.
At depth 85, restricting the starts to odds through 32767, check
that 53 beats every other observed endpoint including one. This is a
truncated comparison.

**First hits.** Compare the cache with direct iteration on all odd
starts below $2^{17}$, grouping masses and counts by first date at
one and tracking mass passing through 53. For the full run take
$C=7\cdot2^{29}-1$ and include all 1,879,048,192 odd starts from one
through $C$. Store first date, duration residual and passage flag.
Use low bits for jumps of at most 15 shortcut steps, with Python
integers for large inputs to a jump. Check field ranges, 8771 occupied
records, maximum first date 394 and maximum duration 656. Reconstruct
the rational masses by date from the records.

**Tail bounds.** Group the $2^{25}$ odd parity words of length 26
by capped odd count and minimum slope through the allowed prefixes.
Check both sums of scaled slopes and their squares, then the survival
bound rounded up to 19173 in units of $10^{-15}$.
In the full run build the 13 entry tables with 40 upper iterations
per level rounded up in units of $2^{-18}$. Process the 91,126,605
labels with first date at least 127 in batches, checking the signed
64-bit sum range before each addition. The largest computed date total
occurs at 140 and rounds up to 2225 in units of $10^{-15}$. Only totals at dates 140 and
above need to be complete.

**Full comparison.** At every depth from 41 through 157 compare the
enumerated mass at one with the rival bounds. Use $1/(2C)$ for the
omitted mass through depth 138. Thereafter add the appropriate entry
charge before maximizing and the survival bound afterwards. Check the
strict lead before rounding. At 13 sample depths check the root floor,
rival ceiling, lag and margin floor. The least certified margin occurs
at 157 and rounds down to 5890 in units of $10^{-15}$. The lag maximizes
an upper bound and need not identify a runner-up.

The proof supplies the omitted-mass inequalities. These checks give
no conclusion beyond 157 or on convergence from arbitrary starts.
