---
name: theory/g0_cycles/L14603_unconditional_profile_exclusions/evidence
desc: |
  Finds every gap-free coprime count pair with K <= 29 and checks
  exactly that no positive profile with at most three intervals at
  those counts gives an ordinary source.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:25:52Z
---

# theory/g0_cycles/L14603_unconditional_profile_exclusions/evidence

[[theory/g0_cycles/L14603_unconditional_profile_exclusions/_index|..]]

[[theory/g0_cycles/L14603_unconditional_profile_exclusions/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14603_unconditional_profile_exclusions/evidence/main.py
~~~

It takes about ten seconds. With `--quick` it stops at $K=17$ and
takes about a second. The program uses Python integers and the
repository checker and reads no data.

It checks:

* for every $K$ from $2$ to $29$ and every coprime total $A$ with
  $3^K<2^A<4^K$, whether $(A,K)$ is gap-free, by exact comparison of
  $2^b3^K$ with $2^A3^j$ at $b=\mathrm{bitlength}(3^j)$; the pairs found
  are $(5,3)$, $(8,5)$, $(27,17)$ and $(46,29)$, each at
  $A=\lceil K\log_23\rceil$;
* at each pair, every set $I$ with at most three intervals: it keeps
  the profiles with positive exponents and checks that
  $D=2^A-3^K$ divides none of their carries, by prefix sums of the
  carry weights mod $D$; at $(46,29)$ there are 62083 positive
  profiles, 136 of them single intervals;
* the step that puts the minimum at the root: at every pair,
  $2^{\lfloor At/K\rfloor}<3^t$ for $0<t<K$, and at the pairs with
  $K\le17$, following the rational labels of all 2168 positive
  profiles, that the root label $C/D$ is the strict least;
* that the quick test of positive exponents agrees with the
  definition on a sample;
* a control: the counts $(A,K)=(2,1)$ with $I$ empty give the trivial
  cycle, which the test finds ordinary.

These are finite cases of both clauses. Every larger $K$ rests on the
[proof](../_proof.md), L2921, L2972 and L2979.
