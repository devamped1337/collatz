---
name: theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/evidence
desc: |
  Trace finite inverse segments, cut at each kind of minimum,
  and maximize the exponent on integer rows with exact arithmetic.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/evidence

[[theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/_index|..]]

[[theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/evidence/main.py
```

or add `--quick`. Both modes use integers, fractions, and the
repository evidence helpers. Allow a few seconds.

**Inverse segments.** Starting at every positive odd target
$y\le19$, take all inverse words of lengths zero through 20,
or through 10 in quick mode. Replay each start forward and
check the target, the odd count, and the height stopped at
$y$, using both the forward product and the ratio $2^t/3^r$
for the remaining $t$ steps with $r$ odd departures. Cut at
the first least value and at the least stopped height. Check
the parity and unit tests at each cut and strict positivity
of $h-\theta l$ for all nonempty suffixes up to it, in the
notation of Section 2 of the [proof](../_proof.md).
The two cuts differ on 1,092 of 13,233 segments, or on 47
of 707 in quick mode. These counts include repeated visits
in the cycle of one.

**Optimization.** Enumerate positive integer lengths $t$
through 48, or 16 in quick mode, and counts $0\le r\le t$
with $2^t\ge3^r$. For $r/t\le1/2$ exponentiate $t f(r/t)$
in base two to give
$$
 \frac{t^t}{r^r(t-r)^{t-r}3^r},\qquad 0^0=1.
$$
For $r/t>1/2$ use the bound $2^t/3^r$ from tilt one.
Compare the largest score under each of the following
budgets $(U,2^D)$ with $2^{E(U,D)}$ as evaluated in (10).
Each budget has an integer optimizer.

- Use $(t,2^t/3^r)$ for $1/4\le r/t\le1/2$.
- At $r/t=1/2$ and $t$ below the limit also increase the time
  budget to the limit.
- At $r/t=1/4$ also increase $2^D$ to $2^t$.

This gives 347 budgets or 51 in quick mode. The finite
tests cover steps of the proof. They reach no example of
an escaping component and do not certify the asymptotics.
