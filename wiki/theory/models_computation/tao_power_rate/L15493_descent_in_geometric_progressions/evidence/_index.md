---
name: theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/evidence
desc: |
  Compare the split character arguments with direct iteration.
  Check the half-period identity and the floor correction at
  each record of the shortcut multiplier.
tags: []
sources: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/evidence

[[theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/_index|..]]

[[theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/evidence/main.py
```
or add `--quick`. Both runs take under a second here.
All operations are on integers.

For $4\le s\le11$ and $b=0,1,-2,17$ enumerate all residues
$x\bmod 2^s$ with $x-b$ odd. Compute $c_U$ from the one positions
of the first $\ell=\lceil s/2\rceil$ parities and the input $y$
to the second block by iteration. Compare $(x-b)/c_U$ modulo
$2^s$ with the element $1+2^\ell y/(3^j c_U)$ used in
[the character sum](../_proof.md) §3. Count words and check the
frequency multiplicity separately at each first weight $j$.
The full run covers $8160$ residues with shifts counted separately.
The quick run stops at $s=8$ and covers $992$.

For $q=3,5,11,13$ also check the half-period identity at these
moduli. For those bases, $r=1,3,17$, $1\le n\le24$, and
$b=-4,-1,0,1,4$, take every positive $rq^n+b$. Compare the exact
iterates through date $36$ with the floor and accumulated
correction at each new minimum of the slope in
[the local word proof](../windows.md) §5. The quick run takes
$n\le8$ and dates through $12$. With $b=0$ the bound on the
added integer is $\lfloor t/3\rfloor+1$ at records. At date
two from three, a nonrecord, the difference is
$8-\lfloor27/4\rfloor=2$, exceeding this bound.

These checks verify finite identities. They do not test the
asymptotic estimates or Korobov's theorem.
