---
name: theory/g2_divergence/L14648_late_first_descents_on_every_interval/evidence
desc: |
  Exact checks of the constants of the proof and of the step from
  a late first descent to a high count of odd terms, on every
  start below 2^20. Counts of late starts in small blocks are
  printed as observations only.
tags: []
sources: []
created: 2026-12-24T09:58:48Z
updated: 2026-12-24T09:59:16Z
---

# theory/g2_divergence/L14648_late_first_descents_on_every_interval/evidence

[[theory/g2_divergence/L14648_late_first_descents_on_every_interval/_index|..]]

[[theory/g2_divergence/L14648_late_first_descents_on_every_interval/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14648_late_first_descents_on_every_interval/evidence/main.py
~~~

The run takes about half a minute. With `--quick` the starts stop at
$2^{14}$. The program uses Python integers and rationals and the
repository checker, and it reads no data.

**What is checked.**

1. $\nu=\tfrac{44}{25}(\overline R+10^{-6})$ is
   $\tfrac{5761472256199}{6250000000000}$, and $\nu<0.92183557$.
2. $2^{485}>3^{306}$, and $\tfrac{306}{485}>\tfrac{15773}{25000}$.
3. $(7/5)^{100}<3^{31}$.
4. $e<2.744=(7/5)^3$, from the series of $e$ with a bound for its tail.
5. $q(\tfrac{306}{485}-\tfrac{15773}{25000})\ge\tfrac{31}{100}$ at
   $q=39566$ and not at $q=39565$.
6. The inequality $7\cdot3^a>5\cdot2^q$ of Lemma 1 of the
   [[theory/g2_divergence/L14648_late_first_descents_on_every_interval/_proof|proof]],
   for every start $x<2^{20}$ and every $q\le\min(x,35)$ with
   $D(x)>q$.

**What is printed.** For $4\le h\le20$, the largest number of starts
with $D(x)>\tfrac{44}{25}h$ in a block $[m2^h,(m+1)2^h)$ below $2^{20}$,
beside $2^{0.92183557h}$. In this range every count is below the
bound. No check reads these counts.

**What the run cannot show.** The threshold of the claim is not
effective, and the sizes above are far below the size $q\ge39566$
that the proof needs. The printed counts are not evidence for the
claim. The certificate of L13632 and clause (c) of L13533 are inputs
and are not tested here. The evidence program of L13632 checks its
certificate.
