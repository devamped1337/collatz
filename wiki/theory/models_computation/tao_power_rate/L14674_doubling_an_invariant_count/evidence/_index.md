---
name: theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/evidence
desc: |
  The parity identity is checked at every X through 20000 on
  four sets closed under doubling. The counting step is checked
  on the three basins of the control map 3x-1. A printed ratio
  for 3x+1 is an observation at one size.
tags: []
sources: []
created: 2026-12-24T10:46:02Z
updated: 2026-12-24T10:46:59Z
---

# theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/evidence

[[theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/_index|..]]

[[theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/evidence/main.py
~~~

Allow one minute. With `--quick` the table stops at 2000 in place
of 20000. The program uses Python integers and the repository
checker, reads no data, and draws its random sets from fixed
seeds.

**The identity.** Clause (a) is checked at every $1\le X\le20000$
for four sets $B$ with $n\in B$ if and only if $2n\in B$. One is
given by the odd part of $n$ modulo 7. The other three choose the
odd parts at random.

**The control map $3x-1$.** No nonconstant invariant set of $3x+1$
is known, so clause (b) has no known instance beyond the two
trivial sets. The map $3x-1$ has the cycles through 1, 5 and 17,
and it sends $2n+1$ to $3n+1$. The claim is not proved for it. The
program follows complete trajectories and checks that $n$ and
$3n+1$ lie in one basin whenever they coalesce by date 200. For
each basin it checks the identity and the bound
$\mathrm{Lo}(X)+\mathrm{Up}(X)\le W'(X)$ at every $X\le20000$. Here
$W'(X)$ counts the $n\le X$ for which $n$ and $3n+1$ have not
coalesced by date 200.

**The printed line.** For $3x+1$ the program prints the number of
$n\le20000$ for which $n$ and $3n+2$ have not coalesced by date 400,
divided by $20000/\sqrt{\log_220000}$. No check reads this number.
It is an observation at one size and gives no estimate of $L(1,2)$.

The [[theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/_proof|proof]]
does not use the computation.
