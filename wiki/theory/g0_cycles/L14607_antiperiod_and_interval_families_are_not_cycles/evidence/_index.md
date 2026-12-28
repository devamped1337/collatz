---
name: theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/evidence
desc: |
  Checks the floor comparisons of the proof and tests the small members
  of the three families directly: none is the word of a positive 3x+1
  cycle.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:25:52Z
---

# theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/evidence

[[theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/_index|..]]

[[theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/evidence/main.py
~~~

It takes about five seconds. With `--quick` it uses smaller
parameters and takes under a second. The program uses Python
integers and the repository checker and reads no data.

A positive word $w$ with $D=2^A-3^K>0$ is the word of a positive
integer cycle exactly when $D$ divides its carry
$C(w)=\sum_{i<K}3^{K-1-i}2^{S_i}$. The program builds each word from
its definition and checks:

* the floor comparisons $2^{24}>330750$, $12276\ge1636$,
  $12276\ge2\cdot200$ and $12276\ge2\cdot818$, and the slope
  comparison $(3\cdot330750+1)^5<2^8\cdot330750^5$ of clause (c);
* a control: the word $(2)$ of the trivial cycle is found to be a
  cycle word;
* (a) the half counts of L11669, and that none of the 12760 words
  $UV$ with $u+v+w\le60$ and $H>0$ is a cycle word;
* (b) that none of the 27852 words $W$ with $s+p\le70$, $0<c<s$ and
  $D>0$ is a cycle word;
* (b) that among the 1375 words $W$ with $s+p\le26$ and $D>0$, the
  1051 whose shortcut parity word has no rising block, no segment of $h$
  steps with $J$ odd steps and $3^J>3\cdot2^h$, are exactly those with
  $c\le3p$, $s-c\le3p$ and $s\le5p$, which the paper's lemma on rising
  blocks on cycles already excludes;
* (c) the half counts of L11674, and that none of the 858 words $UV$
  with $s+p\le40$ and $H>0$ is a cycle word, with the order index $j$
  running from $0$ and from $1$.

These are finite cases. Every larger member rests on the
[proof](../_proof.md), L11669, L11673, L11674, L13628 and L14600.
