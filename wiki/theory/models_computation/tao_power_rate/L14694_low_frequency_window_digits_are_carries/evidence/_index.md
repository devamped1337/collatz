---
name: theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/evidence
desc: |
  Integer arithmetic checks the carries of every unit modulo
  3^10, the window digits of every low frequency through n = 35
  and of seeded ones through n = 400, and the converse for every
  unit at five settings.
tags: []
sources: []
created: 2026-12-24T10:38:15Z
updated: 2026-12-24T10:38:46Z
---

# theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/evidence

[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|..]]

[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/evidence/main.py
~~~

Allow one minute. With `--quick` the ranges are smaller and the run
takes a few seconds. The program uses Python integers and the
repository checker, and it needs no external data. It checks:

* for every unit modulo $3^{10}$, that the carries have size at most
  three, that the first is $\pm1$, that they expand the unit as in
  (a), and that distinct units have distinct carries;
* for all 12616 low frequencies with $n\le35$, that the first
  nonzero digit stands at $\nu_3(r)$ and is $\pm1$, that the digits
  are the carries of $u$ for every $p<L$ with $L$ the largest
  integer for which $4^L|q_j|<1/2$, and that this $L$ is at least
  $n^{4/5}/10$ rounded down;
* the same for 2000 seeded low frequencies with $60\le n\le400$;
* that the size condition cannot be moved from $L$ to $L-1$: at 242
  of the 12616 frequencies the next digit differs from the carry;
* for every unit modulo $3^L$ at the settings
  $(n,j,L)=(60,3,6)$, $(80,10,7)$, $(120,20,8)$, $(200,40,6)$ and
  $(90,0,9)$, that the frequency built in (c) is low and has the
  carries of that unit as its digits.

The cutoff $2^{\theta n/2-n^{4/5}}$ is irrational in general. The
program replaces $n^{4/5}$ by a dyadic number just above it and
compares integer powers, so every frequency tested is low. For
$n\le35$ it also checks with a dyadic number just below $n^{4/5}$ that
no low frequency is left out.

No check reaches the equivalence (d) for all $L$ or the estimate in
(e). CD(P) is a statement about all large $L$, and no finite run
tests it.
