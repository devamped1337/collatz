---
name: theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/evidence
desc: |
  Exact construction of the transported start for every class
  modulo 2^a 3^b in a small range and every odd target prime to
  three up to a bound, and the counting steps on predecessors
  of five targets. No proper invariant set is available to test
  the bound for invariant sets.
tags: []
sources: []
created: 2026-12-24T09:51:33Z
updated: 2026-12-24T09:54:20Z
---

# theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/evidence

[[theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/_index|..]]

[[theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/evidence/main.py
~~~

Allow one minute. With `--quick` the exponents, the targets and the
cutoff are smaller and the run takes a few seconds. The program uses
Python integers and the repository checker, reads no data and compares
integers only.

It checks:

* for every class modulo $2^a3^b$ with $a\le3$, $b\le2$ and every odd
  $w\le61$ prime to three, that the $x(w)$ of the proof is a positive
  integer in the class, that it reaches $w$ after $a+e$ steps with
  $s+1$ odd sites, that the number of steps and the ratio $x(w)/w$
  respect the stated bounds, and that the map is injective;
* that 2 has order $2\cdot3^{k-1}$ modulo $3^k$ for $k\le8$;
* the identities $T(4v+1)=4T(v)$ and $T^3(4v+1)=T(v)$ for odd
  $v<20000$, with $4v+1$ odd, prime to three when $3\mid v$ and at most
  $5v$;
* for the predecessors of $y\in\{2,5,7,11,17\}$ through $2^{20}$, that
  those in $(Z/2,Z]$ have distinct odd parts at each $Z=2^j$, and that
  each class modulo $1,2,3,4$ or $6$ holds at least as many of them
  through $X=2^{20}$ as there are odd ones prime to three through
  $X/G$.

The set of predecessors of one target is closed under predecessors, so
the last check follows the injection used in (b) on a set that is known
completely. It is not invariant. For the class 3 modulo 4 and the odd
classes modulo 6 the number $G$ exceeds $2^{20}$, and there the check
says nothing. The program does not test the constant
$c$ of L14132 or the passage to densities. No nonempty invariant
set other than the set of all positive integers is known.
