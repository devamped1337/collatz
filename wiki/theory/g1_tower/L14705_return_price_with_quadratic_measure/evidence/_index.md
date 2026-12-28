---
name: theory/g1_tower/L14705_return_price_with_quadratic_measure/evidence
desc: |
  Exact checks of the constants 14.54, 13.88 and 51.24, of the
  failure of 13.87, of the comparison with L3803 from N = 3, and
  of both lower bounds for 1 - 3^S/2^N at small S and on the three
  returns retained by L3803.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g1_tower/L14705_return_price_with_quadratic_measure/evidence

[[theory/g1_tower/L14705_return_price_with_quadratic_measure/_index|..]]

[[theory/g1_tower/L14705_return_price_with_quadratic_measure/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L14705_return_price_with_quadratic_measure/evidence/main.py
~~~

The full run takes under a minute. With `--quick` the instances
stop at $S=10^3$ and the run takes under a second. The program uses
Python integers and fractions and the repository checker, and needs
no external data. Logarithms are enclosed between two rationals by
the series of $2\operatorname{atanh}(1/3)$ and
$2\operatorname{atanh}(1/5)$.

It checks:

* $\log_2(16460/\ln2)<14.54$, $\log_2(16460/\ln3)<13.88$,
  $\log_2(16460/\ln3)>13.87$, $3^{10000}>2^{15849}$ and
  $54-\frac{25}6\log_2a<51.24$;
* $3^{1230}>2^{1270}$, so $2\log_2N+13.88<14.3\log_2N+1.18$ for
  $N\ge3$;
* for every $S\le10^4$ and the least $N$ with $2^N>3^S$, that
  $\Lambda>\ln2/(16460S)$ and $\Lambda>2^{-54}S^{-25/6}$; a larger
  $N$ only increases $\Lambda$;
* on the three returns of L3803 with $(r,N,S,\min K)$ equal to
  $(7,1539,971,183)$, $(94,24727,15601,235)$ and
  $(91,24727,15601,241)$, that $\Lambda>\ln2/(16460S)$ and
  $\theta\kappa<2\log_2N-\log_2h+13.88$ at every floor $h\le\kappa$.

The first two items are the finite facts of the
[proof](../_proof.md). The last two test the statement on small
cases; the proof does not use them.
