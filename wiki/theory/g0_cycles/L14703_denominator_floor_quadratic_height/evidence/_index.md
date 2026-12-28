---
name: theory/g0_cycles/L14703_denominator_floor_quadratic_height/evidence
desc: |
  Exact checks of the constants 5938, 12.54, 17.54 and 57.01,
  and tests of the height ceilings, the master floor and the
  unit seam floor on every primitive word of length at most 14
  and on seam moves of balanced words.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g0_cycles/L14703_denominator_floor_quadratic_height/evidence

[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_index|..]]

[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14703_denominator_floor_quadratic_height/evidence/main.py
~~~

The full run takes under a minute. With `--quick` the words stop
at length 10 and the seam words at $n\le26$, and the run takes about
a second. The program uses Python integers and fractions and the
repository checker, and needs no external data. The bounds for $\ln2$
come from the series of $2\operatorname{atanh}(1/3)$.

It checks:

* $(1+8230/\ln2)/2<5938$, $\log_25938<12.54$,
  $16(1+8230/\ln2)<189992<2^{17.54}$ and
  $\log_2(4(1+2^{-53}))+55<57.01$;
* for every primitive binary word of length $n\le14$ and weight
  $1\le K<n$, of both signs of $\Delta$: that the states form a
  cycle, $H(w)<5938\cdot2^{D_+(w)}k^2$,
  $H(w)<2^{D_+(w)+53}k^{31/6}$, and
  $q(w)\cdot5938\cdot2^{D_+(w)}k^2>2^L3^b$ at every pair of
  rotations, which is the floor of (1) at that pair. Powers with the
  rational exponent $D_+(w)$ are compared after raising both sides to
  its denominator;
* for coprime $18\le n\le44$, the balanced word and its primitive
  one-step seam moves, at $r=0$ and $r=1$ wherever
  $r+1\le n/(2\log_2K+17.54)$: that $(q\cdot189992\cdot K^2)^{r+1}>2^n$,
  which is the floor of (3).

The first item holds the constants of the
[proof](../_proof.md). The other two test the statement on small
words; the proof does not use them.
