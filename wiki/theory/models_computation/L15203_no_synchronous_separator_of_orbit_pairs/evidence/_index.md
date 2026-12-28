---
name: theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/evidence
desc: |
  Exact integer checks of the power lemma, the set Y, the landings
  and forced pairs for eleven maps and settings, the state transfer,
  and the refutation of every complete deterministic automaton with
  two states for three maps.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/evidence

[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_index|..]]

[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/evidence/main.py|main.py]]: ...

***

Run from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/evidence/main.py
```

The full run takes under a minute on one processor and modest
memory. The option `--quick` shortens the ranges. Of the eleven
settings for Sections 3 and 4 it leaves out those whose exponent
exceeds 5000. The other landings are built in both modes, also with
larger exponents. The program uses the standard library and the
repository checker. All arithmetic is on Python integers, and the
random samples have fixed seeds.

**What is checked.** The section numbers are those of the
[proof](../_proof.md).

- Section 1: the residues near one are powers of $c$, by listing the
  powers modulo $a^N$, for $a\le30$ and $c\le23$ in the range of the
  run. A control shows that a smaller exponent $s$ fails for
  $(a,c)=(3,10)$.
- Section 2: the test modulo $A$ agrees with the definition of $Y$ at
  a higher power of $a$, on a full period, for the parameters of the
  maps below and four more. For $a=3$, $c=2$ the set is the one named
  in part (iv).
- Sections 3 and 4: for eleven settings the start $x$ is built with
  the parameters of the proof. The branch path, the sizes, membership
  in $Y$ and the forced pairs of a chain of two members are confirmed
  by iterating the map itself above the threshold. The settings
  include $T$ in bases 2 and 8, $3x-1$, $3x+5$, $3x+9$, $5x+1$, $7x+1$,
  $15x-7$, a map modulo three, a descent by 4 read in base 8, and the
  map with $3n+1$ and $n/2$ as separate steps.
- Section 5: the end state of a paired word depends only on the state
  after the low block and on the top, on random automata in bases 2, 3
  and 4 with both paddings.
- Part (i) for two states: every complete deterministic automaton with
  two states that reads zero-padded binary numerals low digit first and
  accepts the forced orbit pairs accepts a reversed one. This runs
  through all 256 transition tables and all accepting sets. The chains
  are $2,3$ and a number of 35 binary digits for $5x+1$, a chain of
  three members for $7x+1$, and $2,227$ for $T$. A control shows that
  the first two members leave a separator for $5x+1$ and for $7x+1$.
- Forced pairs above the listed cycles of $3x-1$ and $5x+1$, with the
  thresholds 136 and 208.
- Section 8, first example: for six choices of $(a,b,d,c)$ and the
  threshold, the descent and the growing branch hold as orbit pairs
  above the threshold, by iterating the map. The automaton in base $c$
  agrees with the order, and the order contains the steps in the tested
  range. A control shows a case where the branch fails for this map
  because the common prime divides $b$.
- Section 8, second and third examples: the automaton of the second
  agrees with its order, the orbit of $cy$ misses $y$ for small $c$ and
  odd $y$, and both orders contain the steps in the tested range.
- Section 8, fourth example: for six choices of $(a,0,d,c)$ and the
  threshold, the descent and the branch hold as orbit pairs above the
  threshold, by iterating the map. The automaton in base $c$ agrees with
  the order, and the order contains the steps in the tested range. Two
  controls show that the order misses a step of the branch
  $(5n+1)/3$ and that the map for $c=d=2$ misses the descent.

**What is not checked.** No automaton with more than two states is
refuted by computation, since the chains grow too fast. Automata with
two states that are nondeterministic or incomplete are not tested. For
$T$ some of them accept $(8,2)$ and refuse $(512,227)$. The general
statement, the transitive clause of part (ii) and part (iii) rest on
the proof.
