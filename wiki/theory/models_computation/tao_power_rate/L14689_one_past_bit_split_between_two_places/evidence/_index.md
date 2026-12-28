---
name: theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/evidence
desc: |
  The entropy identity at the real place for step densities, and
  the approach of the 3-adic share to its value.
tags: []
sources: []
created: 2026-12-24T10:41:11Z
updated: 2026-12-24T10:41:27Z
---

# theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/evidence

[[theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/_index|..]]

[[theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/evidence/main.py|main.py]]: ...

***

Run from the repository root. Allow one minute.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/evidence/main.py
~~~

No step of the proof uses the output of the [program](main.py).

* **Real place.** Let $U$ be uniform on $[0,1]$ and let $Y_n$ be its
  image under $n$ fair branches, the last applied chosen by $b_1$.
  Its law has a step density with integer data in units of $2^{-n}$.
  With $h_n$ its differential entropy, the change of variables of the
  proof gives $I(b_1;Y_n)=1-\theta/2+h_n-h_{n-1}$. For $n\le16$ the
  mass is one exactly, and the identity holds within $10^{-9}$ in
  floating point. The information is $0.6666...$ at $n=2$ and
  $0.2600...$ at $n=16$, beside $1-\theta/2=0.2075...$. The run does
  not decide its limit.
* **3-adic place, exact.** The laws of $V\bmod3^k$ come from their
  stationary equation. For $k\le6$, in fractions, the law is positive
  on the units, has mass one, satisfies the equation and projects to
  the law at depth $k-1$. For $k=3$ a count over all $2^{16}$ words
  of length 16 agrees with it, up to the mass of words with fewer
  than three ones.
* **3-adic place, floating point.** This tests the identity
  $H(b_1\mid V\bmod3^k)=1-\tfrac12(H_k-H_{k-1})$, with $H_k$ the
  entropy of $V\bmod3^k$, which is on file in L15046. For $k\le13$
  it holds within $10^{-9}$. The values fall from $0.5408...$ at
  $k=1$ to $0.2190...$ at $k=13$ and stay above the limit
  $0.2075...$. The sums are not enclosed by interval arithmetic.
* **Observation.** From 400000 seeded real values in 400 bins of
  equal count, the estimate of $H(b_1\mid Y)$ is $0.7916$, beside
  $\theta/2=0.7924...$. Binning raises the entropy and sampling
  lowers its estimate. No check reads this number.

With `--quick` the depths and the sample are smaller and the run
takes a few seconds. The two shares are limit statements. They are
proved on the [proof page](../_proof.md) and are not decided by the
run.
