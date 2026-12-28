---
name: theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/evidence
desc: |
  A stored file holds a finite derivation for each of the 121
  terminal relations with b at most 4. The program replays every
  step in exact arithmetic. It also finds a coalescing word for
  each of the 780 pairs of labels of level at most three.
tags: []
sources: []
created: 2026-12-24T10:46:02Z
updated: 2026-12-24T10:46:59Z
---

# theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/evidence

[[theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/_index|..]]

[[theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/evidence/main.py
~~~

Allow one minute. With `--quick` only the first 20 derivations are
replayed. The program uses Python integers and the repository
checker and reads the file `assets/derivations.xz`, whose layout is
described in the README beside it.

Clause (a) rests on this computation. It checks:

* the action of the five substitutions on labels against the
  shortcut map on integers, for levels at most 5 and
  $0\le n<24$;
* every step of the 121 derivations, by the rules in the
  [[theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/_proof|proof]].
  How the file was found plays no part in the check;
* that each derivation ends at $(1,1)\sim(1,2)$ or at a relation
  whose derivation comes earlier in the file;
* that the 121 pairs $(b,K)$ with $b\le4$ occur once each and the
  file holds nothing else;
* as a control, that each derivation fails when its hypothesis
  $x\sim y$ is replaced by the empty relation $x\sim x$.

For clause (b) it finds, for each of the 780 pairs of different
labels of level at most three, a shortest binary word that carries
them to one label. The word has length at most 11 in every case.
The program checks that the pair of labels before the last letter
has the form $(b+1,3K+1),(b,K)$, and that the word agrees with the
two orbits. These cases illustrate (b). The proof of (b) does not
use them.

The derivations use labels of level at most 12, and at most 14 for
the pair $(4,0)$. These bounds come from the search and are not part
of the claim.
