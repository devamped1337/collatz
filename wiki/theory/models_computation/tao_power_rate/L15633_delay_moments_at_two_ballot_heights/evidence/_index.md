---
name: theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/evidence
desc: |
  Compare direct first visits with a split at an
  auxiliary set of sites. Check the ratios giving
  the two limiting coefficients.
tags: []
sources: []
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/evidence

[[theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/_index|..]]

[[theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.


Using rational arithmetic, enumerate first visits to
one through date 22, or 12 with `--quick`. Compare
their reciprocal masses with a split at first visit
to $\{1,5,7,11,13,15,17,21,27,85\}$. The algebra of
[[theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/_proof|the proof, equation (1)]]
works for any cut set containing one. These extra
sites exercise nonzero date shifts and rejected
suffixes without assuming other tilted heads exist.
Check all heights from zero through the date.

Separately use binomial differences to verify
$$
 \frac{P_{t-1}(h+\epsilon)}{P_t(h)}-1
             =\epsilon\frac{t+1-(h+1)^2}{t(h+1)}
$$
for both signs at all $1\le t\le64$, $0\le h\le t$,
$h\equiv t\bmod2$, including boundary steps.
Quick mode stops at $t=20$.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Height and date cells | 276 | 91 |
| Allowed prefix rows ending outside one | 271 | 37 |
| Rejected prefix rows | 17 | 11 |
| Ratios | 2176 | 240 |

The finite identities do not test any infinite
head sum, limit, or rate.
