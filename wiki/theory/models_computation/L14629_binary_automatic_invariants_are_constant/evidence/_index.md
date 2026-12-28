---
name: theory/models_computation/L14629_binary_automatic_invariants_are_constant/evidence
desc: |
  Complete search of the binary sections of low level for eight primes
  and both signs, the inverse construction of every section, the
  failure at 1093, and the residue graphs behind the period argument.
tags: []
sources: []
created: 2026-12-24T09:53:55Z
updated: 2026-12-24T09:55:28Z
---

# theory/models_computation/L14629_binary_automatic_invariants_are_constant/evidence

[[theory/models_computation/L14629_binary_automatic_invariants_are_constant/_index|..]]

[[theory/models_computation/L14629_binary_automatic_invariants_are_constant/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14629_binary_automatic_invariants_are_constant/evidence/main.py
~~~

Allow thirty seconds. With `--quick` each level is lower by one and
the moduli stop at 25. The program uses Python integers and the
repository checker and needs no external data. It checks:

* for $p=3,5,7,11,17,23,31,73$ and both signs, that the pairs
  $(k,r)$ of the binary sections with $1\le k\le K$ are exactly those
  with $r\bmod p\in H$. The level $K$ is 7 at $p=3$ and falls to 2 at
  $p=73$;
* for every one of these pairs, that the inverse construction of the
  proof gives an odd $s_0<2^A$ with $T^A(s_0)=r$, $k$ odd terms and
  $A\le kpo$, and that the word lifts to $s_0+2^An$;
* that $2^{p-1}\equiv1\pmod{p^2}$ at $1093$ and $3511$, and that at
  $1093$ the binary words reach exactly $132860$ of the $398216$
  pairs with $1\le k\le2$ and $r\bmod p\in H$;
* for the eight primes and every odd $q\le61$, that the residues modulo
  $pq$ over $H$ are one component under $y\mapsto2y$ and
  $y\mapsto(py+c)/2$. This is clause (b) for those periods. At offset 5
  and $p=3$, $q=5$ there is more than one component.

The searches are complete at each level, and they do not prove the
statements at all levels or for all periods. No check tests Cobham's
theorem, and clause (c) is not tested. No nonconstant invariant of
$3x+1$ is known.
