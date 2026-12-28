---
name: theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/evidence
desc: |
  Certify the period ceilings under L328 and under the quadratic
  constants at every depth from 18 to 999, check the tail at depth
  1000, and show where the method stops: depth 17, and depth 212
  under L328 alone.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-26T02:21:15Z
---

# theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/evidence

[[theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/_index|..]]

[[theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/evidence/main.py
~~~

The full run takes a few seconds. With `--quick` the depths stop
at 120. The program uses Python integers and fractions and the
repository checker, and needs no external data.

It checks:

* $693/1000<2(1/3+1/81+1/1215)<\ln2$ and $3^{200}<2^{317}$;
* for every depth $18\le d\le999$: the least ceiling $T_1(d)$ that
  the Lemma of the [proof](../_proof.md) certifies under L328, with
  the power $133/10$ compared through tenth powers, has
  $dT_1(d)\le2^{8192}$; and the least ceiling $T_2(d)$ it certifies
  under the constants of Corollary 6.2 has
  $3^d-3\ge(16460\cdot1000/693)\,dT_2(d)$. For each integer power $L\ge1$
  in increasing order the search checks $T=\lceil S_+ L\rceil$.
  This is the first integer with $\lfloor T/S_+\rfloor=L$ since
  $S_+>1$. While that floor is fixed the right side increases,
  so only this first integer can give the least success. The
  zero power fails. The search terminates because $2^L$ eventually
  exceeds either fixed power of $\lceil S_+ L\rceil$ times its
  fixed constant. At depth 59 the quadratic test passes at 3025,
  fails at 3100 and passes at 3119. A binary search could skip the
  least ceiling.
* the tail at $d=1000$: $2^{983.95}>1000^{63.84}$,
  $1+317d/200\le1.6d$, $720/\ln2+1<2^{10.03}$,
  $16.05\ge1.6\cdot10.03$, $63.84=1.6\cdot39.9$,
  $63.84/\ln2<1000$, $720/\ln2<1039$,
  $(3^{1000}-3)^{10}>1039^{10}\cdot1000^{399}$ and $39.9/1000<\ln3$;
* the controls: the quadratic constants do not exclude $d=17$, and
  under L328 alone $d=212$ is not excluded while $d=213$ is.

The first three items are the finite facts of the proof. The
controls show where the method stops; the proof does not use them.
