---
name: theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/evidence
desc: |
  Check the mixed carry and the message variance identity.
  Reverse short pairs by active stretches and compare the
  gap with a lazy walk using exact second differences.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/evidence

[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|..]]

[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/evidence/main.py
```

Both modes take a few seconds or less. All arithmetic uses
integers and rational numbers with the shared checking harness.

For §1 of the [[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_proof|proof]],
check every $0\le r<2^a3^b$ with $0\le a\le9$ and
$0\le b\le3$. Compare the lift at $u=71$ with direct
iteration, check the endpoint range, and sum the additive
terms at each $(a,b)$ for their exact mean. There are
$40920$ cases. With `--quick` the maxima are $5,2$ and
the count is $819$.

For the visit to $5$ take $16\le u<24$ and
$(a,b)=(3,0),(0,2),(3,1)$. Send $r$ modulo $1,3,5$
in turn, giving $216$ message classes across these tests.
Refine each by the odd count of the low block. Compare
the sum of squared deviations on each refined class with
the number of ordered label changes divided by twice the
class size. Check that refinement never increases the
loss and sometimes decreases it. Each visit test must
reach $1$ or $5$ within the loop.

For the [[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/moves|fair-bit argument]]
take $2^n\le x<2^{n+1}$ and $|z|\le2^{\lfloor n/2\rfloor}$.
The full run uses $n=8$ and $8448$ pairs, the quick run
$n=5$ and $288$. Decode $x+z$ from the final gap and
ordered intercept, the active stretches, and the initial
value's index on each reverse interval. For an active
stretch with endpoint $Y$, count $j$, and length $l$,
index backwards from $\lfloor 2^l Y/3^j\rfloor$. The
program checks the offset bound on this sample.

For each shift compare the measured mean of
$\min(2,|D_n|)$ with the lazy walk mean plus the sum
of the signed second-difference corrections in §4.
Check the sign on every inactive date and that some
correction there is strictly negative. The program
clears the powers of four in the averaging operator.

These are finite identity checks. They do not test the
exceptional probabilities, asymptotic prediction error,
or a component missing one.
