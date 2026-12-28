---
name: theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/evidence
desc: |
  Integer enumeration checks the image density, the absence of
  proper invariant unions of classes for every modulus through
  600, the parity bijection, the reachability of one fixed class
  and the exact laws of the 3-adic sum through modulus 729.
tags: []
sources: []
created: 2026-12-24T09:56:25Z
updated: 2026-12-24T09:57:08Z
---

# theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/evidence

[[theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/_index|..]]

[[theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/evidence/main.py
~~~

The run takes a few seconds. With `--quick` the ranges are smaller.
The program uses Python integers and fractions
and the repository checker and needs no external data.

For $c=1$ and $c=-1$ it checks:

* a class modulo $N$ has four preimages among the classes modulo
  $2N$ when it lies over $2c$ modulo three and one otherwise, for
  every multiple $N$ of three through 600, which is clause (a) on
  classes;
* no union of classes modulo $N$ except the empty and the full one
  is invariant, for every $N$ through 600. For $3x+5$ a proper
  invariant union exists whenever $5$ divides $N$;
* the first $m$ parities and the class modulo $2^m$ determine each
  other, and the $m$-th iterate is affine on the class with slope
  $3^j$, for $m$ through 11;
* the first return map fixes $-c$, and the first two return maps
  lead every class modulo $N$ to $-c$, for every odd $N$ through
  1201.

For $c=1$ it also checks:

* the products of $n$ return maps with gaps at most three take the
  same values, with multiplicity, as the series with the gaps
  reversed, for $n$ through six;
* the exact law of the sum (1) modulo $3^n$ has mass one, agrees
  with the law modulo $3^{n-1}$ and is invariant under one fair
  step, for $n$ through six. Modulo nine it is
  $(0,8,16,0,11,4,0,2,22)/63$ on the classes $0,\ldots,8$;
* two return steps from the uniform law modulo 45 give that law
  modulo nine times the uniform law modulo five.

These are finite levels of the claim. They do not show that the
densities converge, which the
[[theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/_proof|proof]]
takes from its input, and they do not prove ergodicity. The last
lines print the mean distance between successive densities. No check
reads them.
